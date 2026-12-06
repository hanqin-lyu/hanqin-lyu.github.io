// Shared page behaviour for the home page and the list pages (projects, labs, certifications).
(function () {
  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)');

  // Replay the section trim when the link to the section you are already on is clicked again.
  document.addEventListener('click', function (e) {
    var link = e.target.closest('a[href^="#"]');
    if (!link || link.getAttribute('href') !== location.hash) return;
    var target = document.getElementById(location.hash.slice(1));
    if (target) target.classList.toggle('trim-replay');
  });

  // Clicking a project card: open the trim under its title, then go to the project page,
  // where the page title closes the same trim. Modified clicks and reduced motion go straight through.
  // "60-sec briefing →" inside a card goes to the same page, straight to its briefing (#briefing).
  document.addEventListener('click', function (e) {
    var card = e.target.closest('a.project-card');
    if (!card || e.defaultPrevented || e.button !== 0) return;
    var toBriefing = !!e.target.closest('[data-briefing]');
    var dest = card.href + (toBriefing ? '#briefing' : '');
    if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) {
      if (toBriefing) { e.preventDefault(); window.open(dest, '_blank', 'noopener'); }
      return;
    }
    var title = card.querySelector('.trim');
    if (!title || reduceMotion.matches) {
      if (toBriefing) { e.preventDefault(); window.location.href = dest; }
      return;
    }
    e.preventDefault();
    title.classList.add('trim-play');
    setTimeout(function () { window.location.href = dest; }, 600);
  });
  // Coming back with the browser's Back button: reset the card so it can play again.
  window.addEventListener('pageshow', function () {
    document.querySelectorAll('.trim-play').forEach(function (el) { el.classList.remove('trim-play'); });
  });

  // Projects page: tracks down the side. Hovering, focusing or clicking a track shows its
  // projects; arrow keys move between tracks. Without JavaScript every panel shows in turn.
  var tracks = document.querySelector('[data-tracks]');
  if (tracks) {
    var list = tracks.querySelector('[role="tablist"]');
    var tabs = Array.prototype.slice.call(tracks.querySelectorAll('[role="tab"]'));
    var panels = tracks.querySelectorAll('[role="tabpanel"]');
    var select = function (tab, focus) {
      var key = tab.getAttribute('data-track');
      if (tracks.getAttribute('data-active') === key && tracks.classList.contains('is-ready')) return;
      tracks.setAttribute('data-active', key);
      tabs.forEach(function (t) {
        var on = t === tab;
        t.setAttribute('aria-selected', on ? 'true' : 'false');
        t.tabIndex = on ? 0 : -1;
      });
      panels.forEach(function (p) { p.hidden = p.getAttribute('data-track') !== key; });
      if (focus) tab.focus();
    };
    list.hidden = false;
    var start = tabs.filter(function (t) { return '#' + t.getAttribute('data-track') === location.hash; })[0] || tabs[0];
    select(start);
    tracks.classList.add('is-ready');
    var hoverTimer;
    tabs.forEach(function (tab, i) {
      // A short pause so sweeping the pointer past a track on the way to the cards doesn't switch.
      tab.addEventListener('mouseenter', function () {
        clearTimeout(hoverTimer);
        hoverTimer = setTimeout(function () { select(tab); }, 90);
      });
      tab.addEventListener('mouseleave', function () { clearTimeout(hoverTimer); });
      tab.addEventListener('click', function () { select(tab); });
      tab.addEventListener('focus', function () { select(tab); });
      tab.addEventListener('keydown', function (e) {
        var next = { ArrowDown: i + 1, ArrowRight: i + 1, ArrowUp: i - 1, ArrowLeft: i - 1, Home: 0, End: tabs.length - 1 }[e.key];
        if (next === undefined) return;
        e.preventDefault();
        select(tabs[(next + tabs.length) % tabs.length], true);
      });
    });
  }

  // Write-ups page: category filter chips over the table. One chip on at a time; "All" resets.
  // The choice is kept in the URL hash (labs.html#intel) so a filtered view can be shared.
  // Without JavaScript the chips stay hidden and every row shows.
  var filters = document.querySelector('.lab-filters');
  if (filters) {
    var chips = Array.prototype.slice.call(filters.querySelectorAll('.filter-chip'));
    var rows = Array.prototype.slice.call(document.querySelectorAll('.lab-table tbody tr[data-cat]'));
    var status = filters.querySelector('.filter-status');
    var apply = function (cat, push) {
      if (!chips.some(function (c) { return c.getAttribute('data-cat') === cat; })) cat = 'all';
      chips.forEach(function (c) { c.setAttribute('aria-pressed', c.getAttribute('data-cat') === cat ? 'true' : 'false'); });
      var shown = 0;
      rows.forEach(function (r) {
        var on = cat === 'all' || r.getAttribute('data-cat') === cat;
        r.hidden = !on;
        if (on) shown++;
      });
      status.textContent = cat === 'all' ? '' : 'Showing ' + shown + ' of ' + rows.length;
      if (push) history.replaceState(null, '', cat === 'all' ? location.pathname : '#' + cat);
    };
    chips.forEach(function (chip) {
      chip.addEventListener('click', function () { apply(chip.getAttribute('data-cat'), true); });
    });
    filters.hidden = false;
    apply(location.hash.slice(1) || 'all', false);
  }
})();
