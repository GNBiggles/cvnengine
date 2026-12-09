// Theme: dark by default (like the launcher), light remembered per browser.
(function () {
  var root = document.documentElement, btn = document.querySelector('.theme');
  function label() { if (btn) btn.textContent = root.classList.contains('light') ? 'Dark mode' : 'Light mode'; }
  label();
  if (btn) btn.addEventListener('click', function () {
    root.classList.toggle('light');
    try { localStorage.setItem('vn-theme', root.classList.contains('light') ? 'light' : 'dark'); } catch (e) {}
    label();
  });
  // Plugin store search and filter
  var q = document.getElementById('q');
  if (q) {
    var items = [].slice.call(document.querySelectorAll('.plugin')), filter = 'all', empty = document.getElementById('none');
    function apply() {
      var t = q.value.trim().toLowerCase(), shown = 0;
      items.forEach(function (el) {
        var ok = (!t || el.textContent.toLowerCase().indexOf(t) >= 0) && (filter === 'all' || el.dataset.kind === filter);
        el.style.display = ok ? '' : 'none'; if (ok) shown++;
      });
      empty.style.display = shown ? 'none' : '';
    }
    q.addEventListener('input', apply);
    [].forEach.call(document.querySelectorAll('.filters a'), function (a) {
      a.addEventListener('click', function (e) {
        e.preventDefault(); filter = a.dataset.f;
        [].forEach.call(document.querySelectorAll('.filters a'), function (b) { b.classList.toggle('on', b === a); });
        apply();
      });
    });
  }
})();

// First-visit logo intro: plays the reveal video, swaps its last frame for real elements at the same spots,
// then the mark and the name fly into the top bar. The <head> script decides whether it plays (html.intro).
(function () {
  var root = document.documentElement, intro = document.getElementById('intro');
  if (!intro || !root.classList.contains('intro')) return;
  try { localStorage.setItem('cvn-intro-seen', '1'); } catch (e) {}
  var video = intro.querySelector('video'), lockup = intro.querySelector('.lockup');
  var mark = lockup.querySelector('.lock-mark'), name = lockup.querySelector('.lock-name'), sub = lockup.querySelector('.lock-sub');
  var light = root.classList.contains('light');
  var navMark = document.getElementById('navMark'), navText = document.querySelector('#navText ' + (light ? '.light-only' : '.dark-only'));
  var FLY_AT = 5.9, flying = false, done = false;
  if (/intro=hold/.test(location.search)) { video.remove(); lockup.style.visibility = 'visible'; return; } // for checking the alignment

  function fly(fast) {
    if (flying) return; flying = true;
    video.pause();
    lockup.style.visibility = 'visible';
    // The video failed or never started: fade it out under the finished lockup.
    if (fast) { video.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 250, fill: 'forwards' });
                [mark, name, sub].forEach(function (el) { el.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 250 }); }); }
    else video.style.visibility = 'hidden';
    var curve = { duration: 900, delay: fast ? 200 : 0, easing: 'cubic-bezier(.65,0,.25,1)', fill: 'forwards' };
    function to(el, target) {
      var a = el.getBoundingClientRect(), b = target.getBoundingClientRect();
      return el.animate([{ transformOrigin: 'top left', transform: 'none' },
        { transformOrigin: 'top left', transform: 'translate(' + (b.left - a.left) + 'px,' + (b.top - a.top) + 'px) scale(' + (b.height / a.height) + ')' }], curve);
    }
    var m = to(mark, navMark);
    to(name, navText);
    // On a light page the white name turns into the dark nav name as it lands.
    if (light) name.animate([{ filter: 'none' }, { filter: 'invert(.85)' }], curve);
    sub.animate([{ opacity: 1, transform: 'none' }, { opacity: 0, transform: 'translateY(-12px)' }], { duration: 300, fill: 'forwards' });
    intro.animate([{ backgroundColor: '#000' }, { backgroundColor: 'rgba(0,0,0,0)' }], { delay: curve.delay + 300, duration: 600, fill: 'forwards' });
    sound.hidden = true;
    m.onfinish = finish;
  }
  function finish() { if (done) return; done = true; root.classList.remove('intro'); intro.remove(); }

  video.addEventListener('timeupdate', function () { if (video.currentTime >= FLY_AT) fly(false); });
  video.addEventListener('ended', function () { fly(false); });
  video.addEventListener('error', function () { fly(true); }, true);
  var sound = intro.querySelector('.intro-sound');
  function start() {
    video.muted = false;
    var p = video.play();
    if (p && p.catch) p.catch(function () {
      video.muted = true;
      sound.hidden = false;
      var q = video.play(); if (q && q.catch) q.catch(function () { fly(true); });   // even muted autoplay refused
    });
  }
  // Any click or key during the intro turns the sound on (it never skips the intro).
  function unmute() { video.muted = false; sound.hidden = true; }
  intro.addEventListener('click', unmute);
  window.addEventListener('keydown', unmute, { once: true });
  start();
  setTimeout(function () { if (!flying && video.currentTime === 0) fly(true); }, 4000); // video never started
})();
