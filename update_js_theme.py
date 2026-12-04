with open('js/main.js', 'r', encoding='utf-8') as f:
    js = f.read()

# Заменяем старый блок с логикой темы на новый
old_block_start = "    // 3. Переключатель тем"
if old_block_start in js:
    js = js[:js.find(old_block_start)]

js += """    // 3. Segmented Control для тем (System / Light / Dark)
    const themeBtns = document.querySelectorAll('.theme-btn');
    const mediaQuery = window.matchMedia('(prefers-color-scheme: dark)');

    function applyTheme(theme) {
        let isLight = false;
        if (theme === 'light') {
            isLight = true;
        } else if (theme === 'system') {
            isLight = !mediaQuery.matches; // Если ОС темная, isLight = false
        }
        
        if (isLight) {
            document.body.classList.add('light-theme');
        } else {
            document.body.classList.remove('light-theme');
        }

        // Подсветка активной кнопки
        themeBtns.forEach(btn => {
            if (btn.getAttribute('data-theme') === theme) {
                btn.classList.add('active');
            } else {
                btn.classList.remove('active');
            }
        });
    }

    // Инициализация при загрузке
    const savedTheme = localStorage.getItem('theme') || 'dark';
    applyTheme(savedTheme);

    // Обработка кликов
    themeBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            const newTheme = btn.getAttribute('data-theme');
            localStorage.setItem('theme', newTheme);
            applyTheme(newTheme);
        });
    });

    // Слушаем изменение системной темы
    mediaQuery.addEventListener('change', () => {
        if (localStorage.getItem('theme') === 'system') {
            applyTheme('system');
        }
    });
});"""

with open('js/main.js', 'w', encoding='utf-8') as f:
    f.write(js)
print("✅ JS обновлен")
