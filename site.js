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

  // Projects page: All / Shipped / Planned filter. The chips ship hidden, so without
  // JavaScript every card shows and there are no buttons that do nothing.
  var chips = document.querySelectorAll('[data-filter]');
  if (chips.length) {
    var bar = chips[0].parentElement;
    bar.hidden = false;
    var apply = function (value) {
      chips.forEach(function (c) { c.setAttribute('aria-pressed', c.getAttribute('data-filter') === value ? 'true' : 'false'); });
      document.querySelectorAll('.layer-group').forEach(function (group) {
        var shown = 0;
        group.querySelectorAll('.project-card').forEach(function (card) {
          var keep = value === 'all' || card.getAttribute('data-status') === value;
          card.hidden = !keep;
          if (keep) shown++;
        });
        group.hidden = shown === 0;
      });
    };
    chips.forEach(function (c) {
      c.addEventListener('click', function () { apply(c.getAttribute('data-filter')); });
    });
  }
})();
