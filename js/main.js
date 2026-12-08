(() => {
    const root = document.documentElement;
    const systemTheme = window.matchMedia('(prefers-color-scheme: dark)');
    const themes = ['system', 'light', 'dark'];
    let selectedTheme = 'system';

    try {
        const savedTheme = localStorage.getItem('theme');
        if (themes.includes(savedTheme)) selectedTheme = savedTheme;
    } catch {}

    function applyTheme() {
        const preferredTheme = systemTheme.matches ? 'dark' : 'light';
        root.dataset.theme = selectedTheme === 'system' ? preferredTheme : selectedTheme;
    }

    applyTheme();
    root.classList.add('js');

    systemTheme.addEventListener('change', () => {
        if (selectedTheme === 'system') applyTheme();
    });

    document.addEventListener('DOMContentLoaded', () => {
        const themeButtons = document.querySelectorAll('.theme-btn');

        function updateThemeButtons() {
            themeButtons.forEach(button => {
                button.setAttribute('aria-pressed', String(button.dataset.theme === selectedTheme));
            });
        }

        updateThemeButtons();
        themeButtons.forEach(button => {
            button.addEventListener('click', () => {
                selectedTheme = button.dataset.theme;
                try {
                    localStorage.setItem('theme', selectedTheme);
                } catch {}

                applyTheme();
                updateThemeButtons();
            });
        });

        const nav = document.querySelector('.site-nav');
        const menuToggle = nav.querySelector('.menu-toggle');
        const mobileViewport = window.matchMedia('(max-width: 900px)');

        function setMenuOpen(isOpen) {
            menuToggle.setAttribute('aria-expanded', String(isOpen));
            menuToggle.setAttribute('aria-label', isOpen ? 'Закрыть меню' : 'Открыть меню');
        }

        function isMenuOpen() {
            return menuToggle.getAttribute('aria-expanded') === 'true';
        }

        menuToggle.addEventListener('click', () => setMenuOpen(!isMenuOpen()));
        mobileViewport.addEventListener('change', () => setMenuOpen(false));

        document.addEventListener('keydown', event => {
            if (event.key === 'Escape' && isMenuOpen()) {
                setMenuOpen(false);
                menuToggle.focus();
            }
        });

        document.addEventListener('click', event => {
            if (isMenuOpen() && !nav.contains(event.target)) setMenuOpen(false);
        });
    });
})();
