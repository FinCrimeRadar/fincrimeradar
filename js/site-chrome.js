/**
 * site-chrome.js
 *
 * Single source of truth for the nav, mobile nav, footer, and cookie banner
 * used across every page on fincrimeradar.org.
 *
 * Each page must include two empty mount points and this script:
 *   <div id="site-nav"></div>
 *   ...page content...
 *   <div id="site-footer"></div>
 *   <script defer src="/js/site-chrome.js"></script>
 *
 * Editing the nav or footer for the whole site now means editing
 * /partials/nav.html or /partials/footer.html once, not every page.
 */

(function () {
  'use strict';

  var NAV_PARTIAL_URL = '/partials/nav.html';
  var FOOTER_PARTIAL_URL = '/partials/footer.html';
  // Minimal inline fallbacks used only if a partial fails to load,
  // so a network blip never leaves a page with no way home and no legal footer.
  var FALLBACK_NAV =
    '<nav><a class="nav-brand" href="/"><span class="nav-name">FinCrimeRadar</span></a>' +
    '<div class="nav-links"><a href="/">Back to home</a></div></nav>';

  var FALLBACK_FOOTER =
    '<footer class="site-footer"><div class="site-footer-inner">' +
    '<a href="/" class="site-footer-brand">FinCrimeRadar</a>' +
    '<nav class="site-footer-links" aria-label="Footer">' +
    '<a href="/" class="footer-link">Home</a> <a href="/privacy.html" class="footer-link">Privacy</a> ' +
    '<a href="/terms.html" class="footer-link">Terms</a> <button type="button" class="footer-link" data-fcr-consent-open hidden>Analytics preferences</button></nav>' +
    '<div class="site-footer-bottom"><p class="site-footer-copyright">© 2026 FinCrimeRadar</p>' +
    '<p class="site-footer-legal">FinCrimeRadar Ltd · Registered in England and Wales · Company number 17324449 · ' +
    'Registered office: 128 City Road, London, EC1V 2NX</p></div>' +
    '</div></footer>';

  /**
   * Fetches a partial and injects it into the given mount element.
   * Falls back to inline markup on any network or HTTP error so the
   * page never renders with a missing nav or footer.
   */
  function loadPartial(url, mountId, fallbackHtml) {
    var mount = document.getElementById(mountId);
    if (!mount) return Promise.resolve();

    return fetch(url, { cache: 'default' })
      .then(function (response) {
        if (!response.ok) {
          throw new Error('Partial fetch failed: ' + url + ' (' + response.status + ')');
        }
        return response.text();
      })
      .then(function (html) {
        mount.innerHTML = html;
      })
      .catch(function (error) {
        console.error(error);
        mount.innerHTML = fallbackHtml;
      });
  }

  function toggleMobileNav() {
    var nav = document.getElementById('mobileNav');
    var btn = document.getElementById('navHamburger');
    if (!nav || !btn) return;
    var open = nav.classList.toggle('open');
    btn.innerHTML = open ? '&#10005;' : '&#9776;';
    document.body.style.overflow = open ? 'hidden' : '';
  }

  function closeMobileNavOnOutsideClick(event) {
    var nav = document.getElementById('mobileNav');
    var btn = document.getElementById('navHamburger');
    if (nav && nav.classList.contains('open') && !nav.contains(event.target) && event.target !== btn) {
      nav.classList.remove('open');
      if (btn) btn.innerHTML = '&#9776;';
      document.body.style.overflow = '';
    }
  }

  // ---------------------------------------------------------------------------
  // Analytics consent interface.
  //
  // The decision itself lives in /js/consent.js (window.fcrConsent). This file only
  // draws the banner, decides when to show it, and wires the footer control.
  // Analytics only: a Google consent tool, when enabled, owns advertising and TCF consent. It is
  // read (ping) so the two interfaces do not stack, and is never written to,
  // forced visible, or imitated. See CLAUDE.md's consent architecture note.
  // ---------------------------------------------------------------------------

  // Google's consent tool is switched off while no page carries advertising: no page loads it,
  // so there is nothing to wait for. Advertising activation must set this to true in the
  // same change that restores the tool; the CMP handling below is kept for that.
  var ADS_CONSENT_ENABLED = false;

  // Google's consent tool left an FCCDCF cookie behind. Expire it by overwriting it. This code does not
  // read it, or deliberately send or log its value. The browser may still attach an existing copy to
  // requests made before this runs.
  if (!ADS_CONSENT_ENABLED) {
    try {
      var expired = 'FCCDCF=; Max-Age=0; Path=/';
      document.cookie = expired;
      if (/(^|\.)fincrimeradar\.org$/.test(window.location.hostname)) document.cookie = expired + '; Domain=.fincrimeradar.org';
    } catch (error) { /* cookies blocked: nothing was stored to remove */ }
  }

  // Bounds on waiting for Google's CMP. None of these waits can last forever: a
  // missing, blocked or silent CMP must not suppress the analytics choice.
  var CMP_LOAD_WAIT_MS = 2500;   // longest wait for __tcfapi to exist and report as loaded
  var CMP_PING_TIMEOUT_MS = 1500; // longest wait for any single ping callback
  var CMP_WATCH_FAST_MS = 30000;  // for this long after our banner shows, poll fast; after it, poll slowly (never stop while the prompt is pending)
  var CMP_WATCH_POLL_MS = 250;
  var CMP_WATCH_SLOW_POLL_MS = 1000;
  var CMP_POLL_MS = 500;          // re-check interval while the CMP shows its own interface

  var BANNER_CSS =
    '#cookieBanner{position:fixed;left:0;right:0;bottom:0;z-index:9999;box-sizing:border-box;background:#0f2044;color:#e2e8f0;' +
    'border-top:1px solid #1d3a6e;box-shadow:0 -4px 20px rgba(0,0,0,.3);padding:1rem 1.5rem calc(1rem + env(safe-area-inset-bottom));' +
    'display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:1rem;max-height:90vh;overflow-y:auto;' +
    'font-family:Inter,system-ui,sans-serif}' +
    '#cookieBanner[hidden]{display:none}' +
    '#cookieBanner .fcr-consent-copy{flex:1 1 280px;min-width:0}' +
    '#cookieBanner .fcr-consent-title{font-size:14px;font-weight:600;color:#fff;margin:0 0 4px}' +
    '#cookieBanner .fcr-consent-text{font-size:13px;line-height:1.5;color:#cbd5e1;margin:0}' +
    '#cookieBanner .fcr-consent-text a{color:#93c5fd;text-decoration:underline}' +
    '#cookieBanner .fcr-consent-state{font-size:13px;color:#fff;margin:6px 0 0}' +
    '#cookieBanner .fcr-consent-actions{display:flex;gap:8px;flex:0 0 auto}' +
    '#cookieBanner .fcr-consent-btn{box-sizing:border-box;min-height:44px;min-width:152px;padding:10px 18px;margin:0;border-radius:6px;' +
    'border:2px solid #fff;background:#fff;color:#0f2044;font:600 14px/1.2 Inter,system-ui,sans-serif;cursor:pointer;text-transform:none;letter-spacing:0}' +
    '#cookieBanner .fcr-consent-btn:hover{background:#e2e8f0;border-color:#e2e8f0}' +
    '#cookieBanner button,#cookieBanner button:hover,#cookieBanner button:active,[data-fcr-consent-open],[data-fcr-consent-open]:hover,[data-fcr-consent-open]:active{transform:none;box-shadow:none}' +
    '#cookieBanner .fcr-consent-btn:focus-visible,#cookieBanner .fcr-consent-close:focus-visible{outline:3px solid #93c5fd;outline-offset:2px}' +
    '#cookieBanner .fcr-consent-close{background:none;border:0;color:#cbd5e1;font-size:13px;text-decoration:underline;cursor:pointer;' +
    'min-height:44px;padding:0 8px;font-family:inherit}' +
    '.fcr-consent-live{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}' +
    '[data-fcr-consent-open]{background:none;border:0;padding:0;margin:0;font:inherit;color:inherit;cursor:pointer;text-decoration:inherit;text-align:left;justify-content:flex-start}' +
    '[data-fcr-consent-open][hidden]{display:none!important}' +
    '@media (max-width:600px){#cookieBanner{padding:1rem 1rem calc(1rem + env(safe-area-inset-bottom))}' +
    '#cookieBanner .fcr-consent-actions{flex:1 1 100%;flex-direction:column}#cookieBanner .fcr-consent-btn{width:100%}}';

  var banner = null;
  var liveRegion = null;
  var openerFocus = null;
  var stopCmpWait = null;
  var stopCmpWatch = null;
  var started = false;

  function consent() {
    return window.fcrConsent || null;
  }

  // Also needed by the footer control on pages where no banner is ever built, so it is
  // added at init, not with the banner. brand.css restyles bare <button>, so the control
  // resets every property it would otherwise inherit.
  function ensureStyle() {
    if (document.getElementById('fcr-consent-style')) return;
    var style = document.createElement('style');
    style.id = 'fcr-consent-style';
    style.textContent = BANNER_CSS;
    document.head.appendChild(style);
  }

  function buildBanner() {
    if (banner) return banner;
    // Anything already carrying this id (an older inline banner) must not coexist with ours.
    var stale = document.querySelectorAll('#cookieBanner');
    for (var i = 0; i < stale.length; i++) stale[i].parentNode.removeChild(stale[i]);

    banner = document.createElement('div');
    banner.id = 'cookieBanner';
    banner.hidden = true;
    banner.setAttribute('role', 'dialog');
    banner.setAttribute('aria-modal', 'false');
    banner.setAttribute('aria-labelledby', 'fcrConsentTitle');
    banner.setAttribute('tabindex', '-1');
    banner.innerHTML =
      '<div class="fcr-consent-copy">' +
        '<p class="fcr-consent-title" id="fcrConsentTitle">Analytics cookies</p>' +
        '<p class="fcr-consent-text">We use Google Analytics to understand how visitors use FinCrimeRadar. ' +
        'Nothing is sent to Google Analytics unless you allow it. This choice covers analytics only. ' +
        'See our <a href="/privacy.html">Privacy Policy</a>.</p>' +
        '<p class="fcr-consent-state" id="fcrConsentState" hidden></p>' +
      '</div>' +
      '<div class="fcr-consent-actions">' +
        '<button type="button" class="fcr-consent-btn" data-fcr-consent="reject">Reject analytics</button>' +
        '<button type="button" class="fcr-consent-btn" data-fcr-consent="accept">Allow analytics</button>' +
        '<button type="button" class="fcr-consent-close" data-fcr-consent="close" hidden>Close</button>' +
      '</div>';
    document.body.appendChild(banner);

    liveRegion = document.createElement('div');
    liveRegion.className = 'fcr-consent-live';
    liveRegion.setAttribute('role', 'status');
    document.body.appendChild(liveRegion);
    return banner;
  }

  function reserveSpace() {
    // Keeps the last lines of the page reachable while the banner is fixed over them.
    document.body.style.paddingBottom = banner && !banner.hidden ? banner.offsetHeight + 'px' : '';
  }

  function showBanner(preferences) {
    buildBanner();
    var api = consent();
    var state = banner.querySelector('#fcrConsentState');
    var close = banner.querySelector('.fcr-consent-close');
    if (preferences) {
      var current = api && api.decision();
      state.textContent = current === 'accepted' ? 'Analytics is currently on.'
        : current === 'rejected' ? 'Analytics is currently off.' : 'You have not made an analytics choice yet.';
      state.hidden = false;
      close.hidden = false;
    } else {
      state.hidden = true;
      close.hidden = true;
    }
    banner.hidden = false;
    reserveSpace();
    if (preferences) banner.focus();
  }

  function hideBanner() {
    if (!banner) return;
    banner.hidden = true;
    reserveSpace();
  }

  function onChoice(kind) {
    var api = consent();
    if (!api) return;
    if (kind === 'accept') api.accept();
    else if (kind === 'reject') api.reject();
    hideBanner();
    if (liveRegion) {
      liveRegion.textContent = (kind === 'accept' ? 'Analytics allowed.' : 'Analytics rejected.') +
        (api.persisted() ? '' : ' Your browser is blocking storage, so this choice applies to this page view only.');
    }
    if (openerFocus && document.contains(openerFocus)) openerFocus.focus();
    openerFocus = null;
  }

  function openPreferences(opener) {
    if (!consent()) return;
    if (stopCmpWait) stopCmpWait(); // a pending first-visit prompt would otherwise duplicate this one
    if (stopCmpWatch) stopCmpWatch();
    openerFocus = opener || null;
    showBanner(true);
  }

  // The only code that calls the CMP. At most one ping is ever outstanding on the page: while one is
  // unanswered, further requests are answered 'busy' without calling __tcfapi again. done(ping, how)
  // runs once per request, how being 'answer', 'timeout', 'error', 'absent' or 'busy'. A callback
  // that arrives after its timeout goes to onLate(ping) only; it never starts anything.
  var pingOutstanding = false;
  function pingCmp(timeoutMs, done, onLate) {
    if (typeof window.__tcfapi !== 'function') return done(null, 'absent');
    if (pingOutstanding) return done(null, 'busy');
    pingOutstanding = true;
    var settled = false;
    var guard = setTimeout(function () {
      if (settled) return;
      settled = true;
      done(null, 'timeout');
    }, timeoutMs);
    try {
      window.__tcfapi('ping', 2, function (ping) {
        pingOutstanding = false;
        if (settled) {
          if (onLate) onLate(ping);
          return;
        }
        settled = true;
        clearTimeout(guard);
        done(ping, 'answer');
      });
    } catch (error) {
      pingOutstanding = false;
      if (settled) return;
      settled = true;
      clearTimeout(guard);
      done(null, 'error');
    }
  }

  /**
   * Calls show() once Google's CMP is not displaying its own interface, or once the
   * CMP has proved it is absent, blocked or unresponsive. Bounded in every branch:
   *  - __tcfapi never appears, or only ever reports a stub: show after CMP_LOAD_WAIT_MS.
   *  - a ping callback never fires: show after CMP_PING_TIMEOUT_MS.
   *  - the CMP reports displayStatus 'visible': keep polling while it keeps answering.
   * Only ping is called. getTCData is deprecated and nothing here writes TCF state.
   * One timer is ever pending: each step schedules the next one itself, and only from its own callback.
   */
  function whenCmpIsClear(show) {
    var done = false;
    var timer = null;
    var started = Date.now();

    function finish() {
      if (done) return;
      done = true;
      clearTimeout(timer);
      document.removeEventListener('pagehide', finish);
      stopCmpWait = null;
      if (finish.show) show();
    }
    finish.show = true;

    function again(ms) {
      if (done) return;
      clearTimeout(timer);
      timer = setTimeout(tick, ms);
    }

    function tick() {
      timer = null;
      if (done) return;
      var loadTimedOut = Date.now() - started >= CMP_LOAD_WAIT_MS;
      pingCmp(CMP_PING_TIMEOUT_MS, function (ping, how) {
        if (done) return;
        if (how === 'absent' || how === 'busy') return loadTimedOut ? finish() : again(100);
        if (how !== 'answer') return finish(); // timed out or threw: do not wait on it
        var visible = ping && ping.displayStatus === 'visible';
        var stub = !ping || ping.cmpLoaded === false || ping.cmpStatus === 'stub';
        if (visible) again(CMP_POLL_MS);
        else if (stub && !loadTimedOut) again(100);
        else finish();
      });
    }

    stopCmpWait = function () { finish.show = false; finish(); };
    document.addEventListener('pagehide', stopCmpWait);
    tick();
  }

  /**
   * Keeps watching after our first-visit prompt is up. A CMP that was slow, or whose ping
   * answered late, may open its own interface afterwards: while it is visible our prompt steps
   * aside (nothing is stored, it is not a choice), and it returns once the CMP is clear and there
   * is still no decision. Ends only on a decision, pagehide or the preferences view opening,
   * never on a clock: a CMP opened minutes later (for example from the footer link) is still given
   * the screen, and the prompt returns when it closes.
   *
   * Exactly one scheduled poll and at most one outstanding ping: poll() is only ever run by the one
   * timer, the timer is re-armed only from the callback of the request that poll made, and a late
   * answer updates state but schedules nothing.
   */
  function watchCmpAfterShow(api) {
    if (stopCmpWatch) stopCmpWatch();
    var timer = null;
    var ended = false;
    var suppressed = false;
    var begun = Date.now();

    function end() {
      if (ended) return;
      ended = true;
      clearTimeout(timer);
      timer = null;
      document.removeEventListener('pagehide', end);
      document.removeEventListener('fcr-consent-change', end);
      stopCmpWatch = null; // still suppressed here: the CMP interface stays on screen alone, and the footer control remains
    }
    function setVisible(visible) {
      if (ended) return;
      if (visible && !suppressed && banner && !banner.hidden && banner.querySelector('.fcr-consent-close').hidden) {
        suppressed = true;
        hideBanner();
      } else if (!visible && suppressed) {
        suppressed = false;
        if (!api.decision()) showBanner(false);
      }
    }
    function schedule() {
      if (ended) return;
      clearTimeout(timer);
      timer = setTimeout(poll, Date.now() - begun < CMP_WATCH_FAST_MS ? CMP_WATCH_POLL_MS : CMP_WATCH_SLOW_POLL_MS);
    }
    function poll() {
      timer = null;
      if (ended) return;
      pingCmp(800, function (ping, how) {
        if (ended) return;
        if (how === 'answer') setVisible(!!ping && ping.displayStatus === 'visible');
        else if (how !== 'busy') setVisible(false); // timed out, threw or gone: nothing is displaying
        schedule(); // the one place the next poll is scheduled
      }, function (ping) {
        setVisible(!!ping && ping.displayStatus === 'visible'); // a late answer: state only
      });
    }

    stopCmpWatch = end;
    document.addEventListener('pagehide', end);
    document.addEventListener('fcr-consent-change', end);
    schedule();
  }

  function revealControls() {
    var buttons = document.querySelectorAll('[data-fcr-consent-open]');
    for (var i = 0; i < buttons.length; i++) buttons[i].hidden = false;
  }

  // Runs at DOMContentLoaded and never waits for the nav or footer fetches: a slow or failed
  // partial must not delay or suppress the first-visit prompt. The footer control is
  // revealed again when its partial arrives.
  function initConsent() {
    var api = consent();
    if (!api || started) return; // a page without consent.js has no analytics choice to make
    started = true;
    ensureStyle();
    revealControls();

    document.addEventListener('click', function (event) {
      var target = event.target && event.target.closest ? event.target.closest('[data-fcr-consent],[data-fcr-consent-open]') : null;
      if (!target) return;
      if (target.hasAttribute('data-fcr-consent-open')) {
        event.preventDefault();
        openPreferences(target);
        return;
      }
      var kind = target.getAttribute('data-fcr-consent');
      if (kind === 'close') {
        hideBanner();
        if (openerFocus && document.contains(openerFocus)) openerFocus.focus();
        openerFocus = null;
      } else {
        onChoice(kind);
      }
    });
    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && banner && !banner.hidden && !banner.querySelector('.fcr-consent-close').hidden) {
        hideBanner();
        if (openerFocus && document.contains(openerFocus)) openerFocus.focus();
        openerFocus = null;
      }
    });
    // A choice made in another tab closes this tab's prompt.
    document.addEventListener('fcr-consent-change', function (event) {
      if (stopCmpWait) stopCmpWait();
      hideBanner();
      // A valid choice was lost (storage cleared or corrupted elsewhere): ask again.
      if (event.detail && event.detail.decision === null) promptFirstVisit(api);
    });

    promptFirstVisit(api);
  }

  // Only an explicit stored choice dismisses the first-visit prompt. Nothing else does.
  function promptFirstVisit(api) {
    if (!api.collects || api.decision()) return;
    if (!ADS_CONSENT_ENABLED) return showBanner(false);
    whenCmpIsClear(function () {
      if (api.decision()) return;
      showBanner(false);
      watchCmpAfterShow(api);
    });
  }

  /**
   * Collapses a pathname to a canonical form so "/", "/index.html", and
   * "/foo.html/" all compare equal to their counterparts. Used to match
   * nav link hrefs against the current page regardless of which of these
   * equivalent forms either side happens to be written in.
   */
  function normalizePath(path) {
    path = path.replace(/\/index\.html$/, '/');
    if (path.length > 1 && path.charAt(path.length - 1) === '/') {
      path = path.slice(0, -1);
    }
    return path || '/';
  }

  /**
   * Marks whichever injected nav link points at the current page as
   * active. Works against whatever anchors happen to exist in #site-nav,
   * desktop nav-links and mobile-nav alike, so it isn't tied to Variant
   * A's specific link set and keeps working once other nav variants are
   * added. The CTA link is deliberately skipped, it's an action button,
   * not a "you are here" indicator, on every variant seen so far.
   */
  function applyActiveNavState() {
    var mount = document.getElementById('site-nav');
    if (!mount) return;

    var currentPath = normalizePath(window.location.pathname);
    var links = mount.querySelectorAll('a[href]');

    for (var i = 0; i < links.length; i++) {
      var link = links[i];
      if (link.classList.contains('nav-cta')) continue;

      var linkPath;
      try {
        linkPath = normalizePath(new URL(link.getAttribute('href'), window.location.origin).pathname);
      } catch (error) {
        continue;
      }

      if (linkPath === currentPath) {
        link.classList.add('active');
      }
    }
  }

  /**
   * Optional per-page footer disclaimer. A page opts in by placing
   * <div id="page-disclaimer" data-disclaimer="..."></div> just above
   * its #site-footer mount. If that element isn't present, this is a
   * no-op and the footer renders with no disclaimer, unchanged from
   * today's behavior for every page that doesn't use the slot.
   */
  function applyPageDisclaimer() {
    var source = document.getElementById('page-disclaimer');
    if (!source) return;

    var text = source.getAttribute('data-disclaimer');
    if (!text) return;

    // Prefer the padded inner wrapper so the disclaimer lines up with the
    // rest of the footer's content instead of running edge to edge; falls
    // back to the footer element itself only if a partial-fetch error left
    // FALLBACK_FOOTER's markup unrecognised.
    var footer = document.querySelector('#site-footer .site-footer-inner') || document.querySelector('#site-footer footer');
    if (!footer) return;

    footer.appendChild(document.createElement('br'));
    footer.appendChild(document.createElement('br'));

    var span = document.createElement('span');
    span.style.fontSize = '12px';
    span.style.color = '#9ca3af';
    span.textContent = text;
    footer.appendChild(span);
  }

  // Exposed because the injected nav markup calls it via an inline onclick attribute.
  window.toggleMobileNav = toggleMobileNav;

  function start() {
    initConsent();
    // The footer control appears as soon as the footer does, whatever the nav request is doing.
    var navReady = loadPartial(NAV_PARTIAL_URL, 'site-nav', FALLBACK_NAV);
    var footerReady = loadPartial(FOOTER_PARTIAL_URL, 'site-footer', FALLBACK_FOOTER).then(revealControls);
    Promise.all([navReady, footerReady]).then(function () {
      applyActiveNavState();
      applyPageDisclaimer();
      document.addEventListener('click', closeMobileNavOnOutsideClick);
    });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
  else start();
})();

/* Keyboard access for click-only controls (FAQ rows, checklist items, step
   headers, flip cards). Any element that carries an inline onclick but is
   not natively interactive gets role="button", tabindex="0", Enter and
   Space activation, and a state attribute kept in step with the class the
   page's own toggle function flips. Existing mouse behaviour is untouched.
   Lives here, not in brand.js, because every page loads this file. */
(function(){
  "use strict";
  var NATIVE={A:1,BUTTON:1,INPUT:1,SELECT:1,TEXTAREA:1,SUMMARY:1};
  var ON=/(^|\s)(open|flipped|expanded|checked|done|active)(\s|$)/;
  function isOn(n){return !!(n&&n.className&&typeof n.className==='string'&&ON.test(n.className));}
  var seq=0;
  function enhance(){
    document.querySelectorAll('[onclick]').forEach(function(el){
      if(NATIVE[el.tagName]||el.hasAttribute('role')||el.hasAttribute('tabindex')) return;
      var cls=typeof el.className==='string'?el.className:'';
      var expands=/(^|\s)faq-q(\s|$)|-head(\s|$)/.test(cls)&&!!el.nextElementSibling;
      var check=/(^|\s)(cl-box|checklist-item)(\s|$)/.test(cls);
      var attr=check?'aria-checked':expands?'aria-expanded':'aria-pressed';
      var peers=[el,el.nextElementSibling,el.parentElement];
      var sync=function(){el.setAttribute(attr,peers.some(isOn)?'true':'false');};
      el.setAttribute('role',check?'checkbox':'button');
      el.setAttribute('tabindex','0');
      if(check&&!el.textContent.trim()&&el.nextElementSibling){
        var t=el.nextElementSibling; if(!t.id) t.id='fcr-cl-'+(++seq);
        el.setAttribute('aria-labelledby',t.id);
      }
      sync();
      if('MutationObserver' in window){
        var mo=new MutationObserver(sync);
        peers.forEach(function(p){if(p) mo.observe(p,{attributes:true,attributeFilter:['class']});});
        el.querySelectorAll('[class]').forEach(function(c){mo.observe(c,{attributes:true,attributeFilter:['class']});});
      }
      el.addEventListener('keydown',function(ev){
        if(ev.target!==el) return;
        if(ev.key==='Enter'||ev.key===' '||ev.key==='Spacebar'){ev.preventDefault();el.click();}
      });
    });
  }
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',enhance);
  else enhance();
})();

/* Mark links that are the whole content of a list item or table cell, so the target-size CSS
   touches only standalone links and never links inside running prose. */
(function(){
  function mark(){
    document.querySelectorAll('main li>a:only-child,aside li>a:only-child,td>a:only-child').forEach(function(a){
      if(a.parentNode.textContent.trim()===a.textContent.trim()) a.classList.add('fcr-solo-link');
    });
  }
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',mark); else mark();
})();
