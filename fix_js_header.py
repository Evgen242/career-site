with open('js/main.js', 'r', encoding='utf-8') as f:
    js = f.read()

old_js = """    const menuToggle = document.querySelector('.menu-toggle');
    const navList = document.querySelector('nav ul');
    
    if (menuToggle && navList) {
        menuToggle.addEventListener('click', () => {
            const isOpen = navList.classList.toggle('show');
            menuToggle.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
        });

        navLinks.forEach(link => {
            link.addEventListener('click', () => {
                if (window.innerWidth <= 768) {
                    navList.classList.remove('show');
                    menuToggle.setAttribute('aria-expanded', 'false');
                }
            });
        });
    }"""

new_js = """    const menuToggle = document.querySelector('.menu-toggle');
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
    }"""

js = js.replace(old_js, new_js)

# Меняем селектор для ссылок (теперь они в .nav-links)
js = js.replace("document.querySelectorAll('nav ul a')", "document.querySelectorAll('.nav-links a')")

with open('js/main.js', 'w', encoding='utf-8') as f:
    f.write(js)
print("✅ JS обновлен")
