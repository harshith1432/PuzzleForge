document.addEventListener('DOMContentLoaded', () => {
    const wordInputs = document.getElementById('wordInputs');
    const addWordBtn = document.getElementById('addWord');
    const generateBtn = document.getElementById('generateBtn');
    const emptyState = document.getElementById('emptyState');
    const gridArea = document.getElementById('gridArea');
    const loader = document.getElementById('loader');
    const crosswordGrid = document.getElementById('crosswordGrid');
    const acrossClues = document.getElementById('acrossClues');
    const downClues = document.getElementById('downClues');
    const exportSection = document.getElementById('exportSection');

    // Add another word input
    addWordBtn.addEventListener('click', () => {
        const div = document.createElement('div');
        div.className = 'relative group';
        div.innerHTML = `
            <input type="text" placeholder="Another word" class="word-input w-full bg-slate-900/50 border border-slate-700 rounded-xl px-4 py-3 text-sm focus:border-indigo-500 outline-none transition-all uppercase">
            <button class="absolute right-3 top-1/2 -translate-y-1/2 p-1 text-slate-500 hover:text-red-400 opacity-0 group-hover:opacity-100 transition-all remove-word">
                <i data-lucide="x" class="w-4 h-4"></i>
            </button>
        `;
        wordInputs.appendChild(div);
        lucide.createIcons();

        div.querySelector('.remove-word').addEventListener('click', () => div.remove());
    });

    // Generate Puzzle
    generateBtn.addEventListener('click', async () => {
        const inputs = Array.from(document.querySelectorAll('.word-input'));
        const words = inputs.map(i => i.value.trim().toUpperCase()).filter(w => w.length > 1);

        if (words.length < 2) {
            alert('Please enter at least 2 words to generate a crossword.');
            return;
        }

        // UI States
        emptyState.classList.add('hidden');
        gridArea.classList.add('hidden');
        loader.classList.remove('hidden');
        generateBtn.disabled = true;

        try {
            const response = await fetch('/generate', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ words })
            });

            if (!response.ok) throw new Error('Generation failed');

            const data = await response.json();
            renderGrid(data);
            renderClues(data.words);

            gridArea.classList.remove('hidden');
            exportSection.classList.remove('hidden');
            document.getElementById('solutionToggleArea').classList.remove('hidden');
        } catch (error) {
            console.error(error);
            alert('Error generating crossword. Try with different words.');
            emptyState.classList.remove('hidden');
        } finally {
            loader.classList.add('hidden');
            generateBtn.disabled = false;
        }
    });

    function renderGrid(data) {
        const { matrix, width, height } = data;
        crosswordGrid.innerHTML = '';
        crosswordGrid.style.gridTemplateColumns = `repeat(${width}, 1fr)`;

        matrix.forEach((row, y) => {
            row.forEach((char, x) => {
                const cell = document.createElement('div');
                cell.className = `grid-cell ${char ? 'occupied' : ''}`;

                if (char) {
                    cell.dataset.char = char;
                    // Find if this cell has a number
                    const wordAt = data.words.find(w => w.x === x && w.y === y);
                    if (wordAt) {
                        const numSpan = document.createElement('span');
                        numSpan.className = 'cell-number';
                        numSpan.textContent = wordAt.number;
                        cell.appendChild(numSpan);
                    }
                    // Characters are hidden by default for the "Empty Puzzle" view
                }

                // Add staggered animation delay
                cell.style.animationDelay = `${(x + y) * 20}ms`;
                crosswordGrid.appendChild(cell);
            });
        });
    }

    function renderClues(words) {
        acrossClues.innerHTML = '';
        downClues.innerHTML = '';

        // Sort clues by number
        const across = words.filter(w => w.dir === 'H').sort((a, b) => a.number - b.number);
        const down = words.filter(w => w.dir === 'V').sort((a, b) => a.number - b.number);

        across.forEach(w => {
            const li = document.createElement('li');
            li.className = 'clue-item';
            li.innerHTML = `<strong>${w.number}.</strong> Clue for <span class="text-slate-300">${w.word}</span>`;
            acrossClues.appendChild(li);
        });

        down.forEach(w => {
            const li = document.createElement('li');
            li.className = 'clue-item';
            li.innerHTML = `<strong>${w.number}.</strong> Clue for <span class="text-slate-300">${w.word}</span>`;
            downClues.appendChild(li);
        });
    }

    // Theme Toggle
    const themeToggle = document.getElementById('themeToggle');
    if (themeToggle) {
        themeToggle.addEventListener('click', () => {
            const isDark = document.body.classList.contains('bg-slate-950');
            if (isDark) {
                document.body.classList.replace('bg-slate-950', 'bg-slate-50');
                document.body.classList.replace('text-slate-100', 'text-slate-900');
                themeToggle.innerHTML = '<i data-lucide="sun" class="w-5 h-5 text-amber-500"></i>';
            } else {
                document.body.classList.replace('bg-slate-50', 'bg-slate-950');
                document.body.classList.replace('text-slate-900', 'text-slate-100');
                themeToggle.innerHTML = '<i data-lucide="moon" class="w-5 h-5"></i>';
            }
            lucide.createIcons();
        });
    }

    // Answer Toggle
    const toggleAnswers = document.getElementById('toggleAnswers');
    if (toggleAnswers) {
        toggleAnswers.addEventListener('change', (e) => {
            const cells = document.querySelectorAll('.grid-cell.occupied');
            cells.forEach(cell => {
                const existingNum = cell.querySelector('.cell-number');
                cell.textContent = '';
                if (existingNum) cell.appendChild(existingNum);

                if (e.target.checked) {
                    cell.append(cell.dataset.char);
                }
            });
        });
    }
});

function exportPuzzle(format) {
    if (document.getElementById('gridArea').classList.contains('hidden')) {
        alert('Please generate a puzzle first.');
        return;
    }

    // Create a hidden anchor element
    const link = document.createElement('a');
    link.style.display = 'none';
    link.href = `/export?format=${format}`;
    link.setAttribute('download', `crossword.${format}`);

    // Add to document, click and remove
    document.body.appendChild(link);
    link.click();

    // Small timeout to ensure browser starts the download
    setTimeout(() => {
        document.body.removeChild(link);
    }, 100);
}
