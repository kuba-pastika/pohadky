// Sledování místa v textu: slova z rozpoznávače se párují se známým textem.
(function (root) {
  const norm = s => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]/g, '');
  const tokens = s => s.split(/\s+/).map(norm).filter(Boolean);
  function similar(a, b) {
    if (a === b) return true;
    const n = Math.min(a.length, b.length);
    if (n < 4) return false;
    let p = 0; while (p < n && a[p] === b[p]) p++;
    return p >= Math.max(4, Math.max(a.length, b.length) - 3);
  }
  // Vrátí novou pozici (index dalšího očekávaného slova).
  // Skok dopředu o víc než 1 slovo vyžaduje dvě shodná slova po sobě.
  function advance(words, pos, heard) {
    for (let i = 0; i < heard.length; i++) {
      for (let j = pos; j < Math.min(pos + 25, words.length); j++) {
        if (!similar(words[j], heard[i])) continue;
        const near = j - pos <= 1;
        const pair = i + 1 < heard.length && j + 1 < words.length && similar(words[j + 1], heard[i + 1]);
        if (near || pair) { pos = j + 1; break; }
      }
    }
    return pos;
  }
  const api = { norm, tokens, similar, advance };
  if (typeof module !== 'undefined') module.exports = api; else root.Match = api;
})(this);
