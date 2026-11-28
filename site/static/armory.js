for (const directory of document.querySelectorAll('[data-directory]')) {
  const form = directory.querySelector('[data-filters]');
  const search = form.querySelector('[data-search]');
  const faction = form.querySelector('[data-faction]');
  const entries = [...directory.querySelectorAll('[data-entry]')];
  function filter() {
    const query = search.value.trim().toLowerCase();
    let visible = 0;
    for (const entry of entries) {
      const matchesFaction = !faction || !faction.value || entry.dataset.factionId === faction.value;
      entry.hidden = !matchesFaction || !entry.dataset.searchText.toLowerCase().includes(query);
      if (!entry.hidden) visible++;
    }
    directory.querySelector('[data-empty]').hidden = visible !== 0;
    directory.querySelector('[data-result-count]').textContent = visible + (visible === 1 ? ' model' : ' models');
  }
  form.hidden = false;
  form.addEventListener('input', filter);
  form.addEventListener('change', filter);
  form.addEventListener('submit', event => { event.preventDefault(); filter(); });
  directory.querySelector('[data-clear]').addEventListener('click', () => { form.reset(); filter(); search.focus(); });
}
