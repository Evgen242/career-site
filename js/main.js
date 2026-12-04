document.addEventListener('DOMContentLoaded', () => {
    // 1. Подсветка активного пункта меню
    const currentPath = window.location.pathname.split('/').pop() || 'index.html';
    const navLinks = document.querySelectorAll('.nav-links a');
    
    navLinks.forEach(link => {
        if (link.getAttribute('href') === currentPath) {
            link.classList.add('active');
        }
    });

    // 2. Мобильное меню
    const menuToggle = document.querySelector('.menu-toggle');
    const navRight = document.querySelector('.nav-right');
    
    if (menuToggle && navRight) {
        menuToggle.addEventListener('click', () => {
            const isOpen = navRight.classList.toggle('show');
            menuToggle.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
        });

        navLinks.forEach(link => {
            link.addEventListener('click', () => {
                if (window.innerWidth <= 900) {
                    navRight.classList.remove('show');
                    menuToggle.setAttribute('aria-expanded', 'false');
                }
            });
        });
    }

    // 3. Segmented Control для тем (System / Light / Dark)
    const themeBtns = document.querySelectorAll('.theme-btn');
    const mediaQuery = window.matchMedia('(prefers-color-scheme: dark)');

    function applyTheme(theme) {
        let isLight = false;
        
        if (theme === 'light') {
            isLight = true;
        } else if (theme === 'system') {
            isLight = !mediaQuery.matches;
        }
        
        if (isLight) {
            document.body.classList.add('light-theme');
        } else {
            document.body.classList.remove('light-theme');
        }

        themeBtns.forEach(btn => {
            if (btn.getAttribute('data-theme') === theme) {
                btn.classList.add('active');
            } else {
                btn.classList.remove('active');
            }
        });
    }

    const savedTheme = localStorage.getItem('theme') || 'dark';
    applyTheme(savedTheme);

    themeBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            const newTheme = btn.getAttribute('data-theme');
            localStorage.setItem('theme', newTheme);
            applyTheme(newTheme);
        });
    });

    mediaQuery.addEventListener('change', () => {
        if (localStorage.getItem('theme') === 'system') {
            applyTheme('system');
        }
    });
});
