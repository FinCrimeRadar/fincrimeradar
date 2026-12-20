(function () {
  'use strict';

  var GUIDE_ID = 'the_invisible_bank';
  var sentEvents = {};

  // Events this guide may send, and nothing else. No selections, grades, scores or case text are ever sent.
  var ALLOWED_EVENTS = ['scenario_complete', 'counterfactual_complete', 'knowledge_check_complete', 'card_export'];

  function consentGranted() {
    try {
      return localStorage.getItem('fcr_cookie_consent_v2') === 'accepted';
    } catch (error) {
      return false;
    }
  }

  // Sends at most once per key per page load. A send that did not happen (no consent, no analytics,
  // or an analytics error) does not use up the key.
  function emitAggregateEvent(key, name, parameters) {
    if (sentEvents[key] || ALLOWED_EVENTS.indexOf(name) === -1) return;
    if (!consentGranted() || typeof window.gtag !== 'function') return;
    try {
      window.gtag('event', name, parameters);
      sentEvents[key] = true;
    } catch (error) {
      // Analytics failure must never affect the guide.
    }
  }

  // Stand-in for optional feedback or status markup, so a missing node cannot throw.
  function safe(node) {
    return node || { textContent: '', dataset: {}, removeAttribute: function () {}, appendChild: function () {} };
  }

  var menuButton = document.getElementById('navHamburger');
  var mobileNav = document.getElementById('mobileNav');
  if (menuButton && mobileNav) {
    menuButton.addEventListener('click', function () {
      var open = mobileNav.classList.toggle('open');
      menuButton.setAttribute('aria-expanded', String(open));
    });
    // The shared site chrome can also close the menu (outside tap), so keep aria-expanded in step with the class.
    new MutationObserver(function () {
      menuButton.setAttribute('aria-expanded', String(mobileNav.classList.contains('open')));
    }).observe(mobileNav, { attributes: true, attributeFilter: ['class'] });
  }

  // Each decision form owns one option-analysis set. The counterfactual sits inside the Scenario B
  // section, so the set is found by data-optfb-for rather than by the enclosing section.
  function analysisSet(form) {
    return document.querySelector('.ib-optfb-set[data-optfb-for="' + form.dataset.scenarioId + '"]');
  }

  function clearDecision(form) {
    var feedback = form.querySelector('.ib-feedback');
    if (feedback) {
      feedback.textContent = '';
      feedback.removeAttribute('data-state');
    }
    form.querySelectorAll('.ib-option').forEach(function (option) {
      option.removeAttribute('data-selected');
    });
    var set = analysisSet(form);
    if (set) {
      // Changing the choice withdraws the verdict and the analyses until the decision is recorded again.
      set.removeAttribute('data-revealed');
      set.querySelectorAll('.ib-optfb').forEach(function (block) {
        block.removeAttribute('data-selected');
      });
    }
  }

  document.querySelectorAll('[data-decision-form]').forEach(function (form) {
    form.addEventListener('change', function () {
      clearDecision(form);
    });

    form.addEventListener('submit', function (event) {
      event.preventDefault();
      var selected = form.querySelector('input[type="radio"]:checked');
      var feedback = safe(form.querySelector('.ib-feedback'));
      var scenarioId = form.dataset.scenarioId;
      if (!selected) {
        feedback.textContent = 'Choose an option before recording the decision.';
        feedback.dataset.state = 'caution';
        return;
      }

      clearDecision(form);
      selected.closest('.ib-option').setAttribute('data-selected', 'true');

      var target = null;
      var set = analysisSet(form);
      if (set) {
        set.setAttribute('data-revealed', 'true');
        set.querySelectorAll('.ib-optfb').forEach(function (block) {
          if (block.dataset.option === selected.value) {
            block.setAttribute('data-selected', 'true');
            block.setAttribute('tabindex', '-1');
            target = block;
          }
        });
      }

      var grade = ['best', 'incomplete', 'unsupported'].indexOf(selected.dataset.grade) !== -1 ? selected.dataset.grade : null;
      feedback.textContent = 'Recorded: ' + (selected.dataset.gradeLabel || '') + '. ';
      if (target && target.id) {
        var link = document.createElement('a');
        link.href = '#' + target.id;
        link.textContent = 'Read the analysis of your choice';
        feedback.appendChild(link);
      }
      if (grade) {
        feedback.dataset.state = grade;
        // Completion only. The grade is shown on the page and is never transmitted.
        emitAggregateEvent(
          'scenario:' + scenarioId,
          scenarioId === 'counterfactual' ? 'counterfactual_complete' : 'scenario_complete',
          { guide_id: GUIDE_ID, scenario_id: scenarioId }
        );
      }
    });
  });

  var QUESTIONS = ['q1', 'q2', 'q3', 'q4', 'q5', 'q6'];
  var knowledgeForm = document.getElementById('knowledgeForm');
  if (knowledgeForm) {
    knowledgeForm.addEventListener('change', function () {
      var feedback = safe(document.getElementById('knowledgeFeedback'));
      feedback.textContent = '';
      feedback.removeAttribute('data-state');
    });

    knowledgeForm.addEventListener('submit', function (event) {
      event.preventDefault();
      var selected = QUESTIONS.map(function (name) {
        return knowledgeForm.querySelector('input[name="' + name + '"]:checked');
      });
      var feedback = safe(document.getElementById('knowledgeFeedback'));
      var missing = selected.filter(function (answer) { return !answer; }).length;
      if (missing) {
        feedback.textContent = 'Answer all six questions before scoring. ' + missing + ' still to answer.';
        feedback.dataset.state = 'caution';
        return;
      }
      var score = selected.filter(function (answer) { return answer.dataset.correct === 'true'; }).length;
      feedback.textContent = 'Score: ' + score + ' of 6. This measures comprehension of the guide only. The answer notes below the questions set out the Source, Application and Action for each.';
      feedback.dataset.state = score >= 5 ? 'best' : 'caution';
      emitAggregateEvent('knowledge', 'knowledge_check_complete', { guide_id: GUIDE_ID });
    });
  }

  // Card layout. The same routine measures and paints, so the card height always matches the fonts drawn.
  var CARD_INSET = 64;
  var ICON_SPACE = 48;

  function wrapLines(context, text, maxWidth) {
    var words = text.trim().split(/\s+/);
    var lines = [];
    var current = '';
    words.forEach(function (word) {
      var trial = current ? current + ' ' + word : word;
      if (context.measureText(trial).width > maxWidth && current) {
        lines.push(current);
        current = word;
      } else {
        current = trial;
      }
    });
    if (current) lines.push(current);
    return lines;
  }

  function drawWrapped(context, text, x, y, maxWidth, lineHeight, paint) {
    var lines = wrapLines(context, text, maxWidth);
    if (paint) {
      lines.forEach(function (line, index) {
        context.fillText(line, x, y + index * lineHeight);
      });
    }
    return y + lines.length * lineHeight;
  }

  function flowCard(context, pattern, textX, top, contentWidth, paint) {
    var textWidth = contentWidth - CARD_INSET;
    var textY = top + 38;
    var icon = pattern.querySelector('.ib-icon');

    if (paint) context.fillStyle = '#071d2b';
    context.font = '28px Arial';
    if (paint && icon) context.fillText(icon.textContent, textX, textY);
    context.font = '700 27px Arial';
    textY = drawWrapped(context, pattern.querySelector('h3').textContent, textX + ICON_SPACE, textY, textWidth - ICON_SPACE, 34, paint) + 6;

    if (paint) context.fillStyle = '#48616b';
    context.font = '20px Arial';
    textY = drawWrapped(context, pattern.querySelector('.ib-metaphor').textContent, textX, textY, textWidth, 28, paint) + 10;

    pattern.querySelectorAll('.ib-lines div').forEach(function (line) {
      var label = line.querySelector('dt').textContent + ':';
      context.font = '700 19px Arial';
      var labelWidth = context.measureText(label + ' ').width;
      if (paint) {
        context.fillStyle = '#0f5e57';
        context.fillText(label, textX, textY);
        context.fillStyle = '#203842';
      }
      context.font = '19px Arial';
      textY = drawWrapped(context, line.querySelector('dd').textContent, textX + labelWidth, textY, textWidth - labelWidth, 27, paint) + 8;
    });
    return textY;
  }

  function exportClosingPatterns() {
    var status = safe(document.getElementById('saveFrameworkStatus'));
    var source = document.getElementById('ibClosingPatterns');
    var patterns = source ? Array.from(source.querySelectorAll('.ib-pattern')) : [];
    if (!patterns.length) {
      status.textContent = 'Export unavailable.';
      return;
    }
    try {
      var width = 1200;
      var margin = 72;
      var contentWidth = width - margin * 2;
      var textX = margin + 32;
      var measure = document.createElement('canvas').getContext('2d');
      var cards = patterns.map(function (pattern) {
        return { node: pattern, height: flowCard(measure, pattern, textX, 0, contentWidth, false) - 9 };
      });

      var titleText = 'The Invisible Bank: Investigating Professional Money Laundering Networks';
      measure.font = '700 38px Georgia';
      var titleLines = wrapLines(measure, titleText, contentWidth);
      var headerBottom = 112 + (titleLines.length - 1) * 46 + 38;
      var firstCardY = headerBottom + 34;
      var height = firstCardY + cards.reduce(function (total, card) {
        return total + card.height + 24;
      }, 0) + 72;
      var canvas = document.createElement('canvas');
      canvas.width = width;
      canvas.height = height;
      var ctx = canvas.getContext('2d');

      ctx.fillStyle = '#071d2b';
      ctx.fillRect(0, 0, width, height);
      ctx.fillStyle = '#99f6e4';
      ctx.font = '700 22px Arial';
      ctx.fillText('FINCRIMERADAR · FRAMEWORK', margin, 58);
      ctx.fillStyle = '#ffffff';
      ctx.font = '700 38px Georgia';
      titleLines.forEach(function (line, index) {
        ctx.fillText(line, margin, 112 + index * 46);
      });
      ctx.fillStyle = '#c8e5df';
      ctx.font = '22px Arial';
      ctx.fillText('Risk, Signal, Response', margin, headerBottom);

      var y = firstCardY;
      cards.forEach(function (card) {
        ctx.fillStyle = '#ffffff';
        ctx.fillRect(margin, y, contentWidth, card.height);
        ctx.fillStyle = '#0f766e';
        ctx.fillRect(margin, y, 8, card.height);
        ctx.fillStyle = '#071d2b';
        flowCard(ctx, card.node, textX, y, contentWidth, true);
        y += card.height + 24;
      });

      ctx.fillStyle = '#99f6e4';
      ctx.font = '18px Arial';
      ctx.fillText('fincrimeradar.org', margin, height - 34);

      canvas.toBlob(function (blob) {
        if (!blob) {
          status.textContent = 'Export unavailable.';
          return;
        }
        var url = URL.createObjectURL(blob);
        var link = document.createElement('a');
        link.href = url;
        link.download = 'the-invisible-bank-guide-summary.png';
        document.body.appendChild(link);
        link.click();
        link.remove();
        setTimeout(function () { URL.revokeObjectURL(url); }, 1000);
        status.textContent = 'Summary image created.';
        emitAggregateEvent('export', 'card_export', { guide_id: GUIDE_ID });
      }, 'image/png');
    } catch (error) {
      status.textContent = 'Export unavailable.';
    }
  }

  var saveButton = document.getElementById('saveFrameworkImage');
  if (saveButton) saveButton.addEventListener('click', exportClosingPatterns);

  // Set last, once every handler is attached. The buttons and the hidden option analyses depend on this
  // class, so a script that fails part way leaves the buttons hidden and every analysis visible.
  document.documentElement.classList.add('js');
}());
