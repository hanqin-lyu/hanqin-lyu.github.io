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

  // Start the trim without holding up native link navigation.
  // "60-sec briefing →" inside a card goes to the same page, straight to its briefing (#briefing).
  document.addEventListener('click', function (e) {
    var card = e.target.closest('a.project-card');
    if (!card || e.defaultPrevented || e.button !== 0) return;
    var toBriefing = !!e.target.closest('[data-briefing]');
    if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) {
      if (toBriefing) { e.preventDefault(); window.open(card.href + '#briefing', '_blank', 'noopener'); }
      return;
    }
    var title = card.querySelector('.trim');
    if (title && !reduceMotion.matches) title.classList.add('trim-play');
    if (toBriefing) {
      e.preventDefault();
      window.location.href = card.href + '#briefing';
    }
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

  // Search the published list locally. Keep category links such as labs.html#intel working.
  var filters = document.querySelector('.lab-filters');
  if (filters) {
    var search = document.querySelector('.lab-search');
    var input = search.querySelector('input');
    var reset = search.querySelector('.search-reset');
    var results = document.getElementById('write-ups');
    var chips = Array.prototype.slice.call(filters.querySelectorAll('.filter-chip'));
    // Read the visible columns once, before hiding rows. innerText separates IDs split by <br>.
    var rows = Array.prototype.map.call(results.querySelectorAll('tbody tr[data-cat]'), function (row) {
      var text = Array.prototype.slice.call(row.cells, 0, -1).map(function (cell) {
        return cell.innerText;
      }).join(' ');
      return { row: row, category: row.dataset.cat, text: text.toLowerCase() };
    });
    var status = filters.querySelector('.filter-status');
    var apply = function () {
      var cat = location.hash.slice(1);
      if (!chips.some(function (chip) { return chip.dataset.cat === cat; })) cat = 'all';
      var terms = input.value.toLowerCase().match(/\S+/g) || [];
      var counts = { all: 0 };
      var shown = 0;
      rows.forEach(function (entry) {
        var match = terms.every(function (term) { return entry.text.includes(term); });
        if (match) {
          counts.all++;
          counts[entry.category] = (counts[entry.category] || 0) + 1;
        }
        entry.row.hidden = !match || (cat !== 'all' && entry.category !== cat);
        if (!entry.row.hidden) shown++;
      });
      chips.forEach(function (chip) {
        chip.setAttribute('aria-pressed', chip.dataset.cat === cat ? 'true' : 'false');
        chip.querySelector('.count').textContent = counts[chip.dataset.cat] || 0;
      });
      reset.hidden = cat === 'all' && !input.value;
      results.hidden = !shown;
      status.classList.toggle('no-matches', !shown);
      if (!shown) {
        status.textContent = counts.all ? 'No matches in this category. Select All to see matching write-ups.' :
          'No matching write-ups. Try another title, tool or ATT&CK ID.';
      } else {
        status.textContent = reset.hidden ? '' : 'Showing ' + shown + ' of ' + rows.length;
      }
    };
    var selectCategory = function (cat) {
      var url = new URL(location.href);
      url.hash = cat === 'all' ? '' : cat;
      history.replaceState(history.state, '', url);
      apply();
    };
    chips.forEach(function (chip) {
      chip.addEventListener('click', function () { selectCategory(chip.dataset.cat); });
    });
    input.addEventListener('input', apply);
    reset.addEventListener('click', function () {
      input.value = '';
      selectCategory('all');
      input.focus();
    });
    window.addEventListener('pageshow', apply);
    window.addEventListener('hashchange', apply);
    search.hidden = false;
    filters.hidden = false;
    apply();
  }

  // Write-ups page, Tools: one card per tool, collapsed on load; each header opens its own card.
  // "Expand all" / "Collapse all" sets every card. A link to a row (labs.html#tool-volatility-windows-pstree)
  // or to a card (#tool-kql) opens that card and scrolls to it. Without JavaScript every card stays open.
  var toolsSection = document.querySelector('.lab-tools');
  if (toolsSection) {
    var heads = Array.prototype.slice.call(toolsSection.querySelectorAll('.tool-head'));
    var toggleAll = toolsSection.querySelector('.tools-toggle');
    var setOpen = function (head, open) {
      head.setAttribute('aria-expanded', open ? 'true' : 'false');
      document.getElementById(head.getAttribute('aria-controls')).hidden = !open;
    };
    var syncToggle = function () {
      var allOpen = heads.every(function (h) { return h.getAttribute('aria-expanded') === 'true'; });
      toggleAll.textContent = allOpen ? 'Collapse all' : 'Expand all';
      toggleAll.setAttribute('aria-expanded', allOpen ? 'true' : 'false');
    };
    var openTarget = function () {
      var id = location.hash.slice(1);
      // #tools: the browser scrolled there before the cards collapsed, so scroll again.
      if (id === 'tools') { toolsSection.scrollIntoView(); return; }
      if (id.indexOf('tool-') !== 0) return;
      var target = document.getElementById(id);
      var card = target && target.closest('.tool-card');
      if (!card) return;
      setOpen(card.querySelector('.tool-head'), true);
      syncToggle();
      target.scrollIntoView({ block: target === card ? 'start' : 'center' });
    };
    heads.forEach(function (head) {
      setOpen(head, false);
      head.addEventListener('click', function () {
        setOpen(head, head.getAttribute('aria-expanded') !== 'true');
        syncToggle();
      });
    });
    toggleAll.setAttribute('aria-controls', heads.map(function (h) { return h.getAttribute('aria-controls'); }).join(' '));
    toggleAll.addEventListener('click', function () {
      var open = toggleAll.getAttribute('aria-expanded') !== 'true';
      heads.forEach(function (h) { setOpen(h, open); });
      syncToggle();
    });
    toggleAll.hidden = false;
    syncToggle();
    openTarget();
    window.addEventListener('hashchange', openTarget);
  }
})();
