// Section rail on long pages (project pages, write-ups): one short bar per section down the
// right edge, like the trim. The bar of the section you are reading is longer and azure;
// hovering the rail shows every section's name. Sections opt in with data-toc="Short label".
(function () {
  var sections = Array.prototype.slice.call(document.querySelectorAll('section[id][data-toc]'));
  if (sections.length < 3) return;

  var nav = document.createElement('nav');
  nav.className = 'toc-rail';
  nav.setAttribute('aria-label', 'On this page');
  var list = document.createElement('ol');
  var links = sections.map(function (s) {
    var li = document.createElement('li');
    var a = document.createElement('a');
    a.href = '#' + s.id;
    a.innerHTML = '<span class="toc-bar" aria-hidden="true"></span><span class="toc-label"></span>';
    a.querySelector('.toc-label').textContent = s.getAttribute('data-toc');
    li.appendChild(a);
    list.appendChild(li);
    return a;
  });
  nav.appendChild(list);
  document.body.appendChild(nav);

  // The current section is the last one whose top has passed a line 35% down the window.
  var current = -1;
  var update = function () {
    var line = window.innerHeight * 0.35;
    var idx = -1;
    sections.forEach(function (s, i) { if (s.getBoundingClientRect().top <= line) idx = i; });
    // Above the first section (still in the hero) the rail stays out of the way.
    nav.classList.toggle('is-visible', idx >= 0 || window.scrollY > 200);
    if (idx === current) return;
    current = idx;
    links.forEach(function (a, i) {
      if (i === idx) a.setAttribute('aria-current', 'location');
      else a.removeAttribute('aria-current');
    });
  };
  var ticking = false;
  window.addEventListener('scroll', function () {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(function () { ticking = false; update(); });
  }, { passive: true });
  window.addEventListener('resize', update);
  update();

  // Clicking the section you are already on replays its trim, as on the home page.
  nav.addEventListener('click', function (e) {
    var a = e.target.closest('a');
    if (a && a.getAttribute('href') === location.hash) {
      var t = document.getElementById(location.hash.slice(1));
      if (t) t.classList.toggle('trim-replay');
    }
  });
})();
