
(function () {
  const input = document.getElementById('search');
  if (!input) return;

  const sections = Array.from(document.querySelectorAll('h1, h2, h3'))
    .map(h => ({ el: h, text: (h.textContent || '').toLowerCase() }));

  const allBlocks = Array.from(document.querySelectorAll('main > *'))
    .filter(el => !el.matches('header#title-block-header'));

  function clearHighlights() {
    document.querySelectorAll('mark').forEach(m => {
      const parent = m.parentNode;
      parent.replaceChild(document.createTextNode(m.textContent), m);
      parent.normalize();
    });
  }

  function highlight(node, term) {
    if (node.nodeType === 3) {
      const idx = node.nodeValue.toLowerCase().indexOf(term);
      if (idx >= 0) {
        const span = document.createElement('span');
        const before = node.nodeValue.slice(0, idx);
        const match = node.nodeValue.slice(idx, idx + term.length);
        const after = node.nodeValue.slice(idx + term.length);
        const mark = document.createElement('mark');
        mark.textContent = match;
        span.appendChild(document.createTextNode(before));
        span.appendChild(mark);
        span.appendChild(document.createTextNode(after));
        node.parentNode.replaceChild(span, node);
        return true;
      }
    } else if (node.nodeType === 1 && !['SCRIPT', 'STYLE', 'MARK'].includes(node.tagName)) {
      let found = false;
      node.childNodes.forEach(c => { if (highlight(c, term)) found = true; });
      return found;
    }
    return false;
  }

  let timeout;
  input.addEventListener('input', () => {
    clearTimeout(timeout);
    timeout = setTimeout(() => {
      const q = input.value.trim().toLowerCase();
      clearHighlights();

      if (!q) {
        allBlocks.forEach(b => b.classList.remove('filtered-out'));
        return;
      }

      allBlocks.forEach(block => {
        const text = (block.textContent || '').toLowerCase();
        const match = text.includes(q);
        block.classList.toggle('filtered-out', !match);
        if (match) highlight(block, q);
      });
    }, 150);
  });

  // Active TOC link on scroll
  const tocLinks = document.querySelectorAll('#toc a');
  const observer = new IntersectionObserver(entries => {
    entries.forEach(e => {
      if (e.isIntersecting) {
        const id = e.target.id;
        tocLinks.forEach(a => a.classList.toggle('active', a.getAttribute('href') === '#' + id));
      }
    });
  }, { rootMargin: '-20% 0px -70% 0px' });

  document.querySelectorAll('main h1[id], main h2[id], main h3[id]')
    .forEach(h => observer.observe(h));
})();
