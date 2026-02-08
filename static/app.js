document.addEventListener('DOMContentLoaded', () => {
  const exprInput = document.getElementById('expr');
  const calcBtn = document.getElementById('calc');
  const clearBtn = document.getElementById('clear');
  const resultEl = document.getElementById('result');
  const historyEl = document.getElementById('history');

  function pushHistory(expr, res) {
    const li = document.createElement('li');
    li.textContent = `${expr} → ${res}`;
    historyEl.prepend(li);
  }

  async function calculate() {
    const expr = exprInput.value.trim();
    if (!expr) return;
    resultEl.textContent = 'Calculating…';
    try {
      const r = await fetch('/api/calc', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ expr }),
      });
      const j = await r.json();
      if (j.error) {
        resultEl.textContent = 'Error: ' + j.error;
        pushHistory(expr, 'Error');
      } else {
        resultEl.textContent = j.result;
        pushHistory(expr, j.result);
      }
    } catch (err) {
      resultEl.textContent = 'Network error';
      pushHistory(expr, 'Network error');
    }
  }

  calcBtn.addEventListener('click', calculate);
  exprInput.addEventListener('keydown', (e) => {
    if (e.key === 'Enter') calculate();
  });
  clearBtn.addEventListener('click', () => {
    exprInput.value = '';
    resultEl.textContent = 'Result will appear here';
  });
});
