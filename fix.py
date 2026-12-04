import os

def fix_project():
    print("🛠️ Запуск авто-исправления...\n")
    fixed_count = 0
    html_files = [f for f in os.listdir('.') if f.endswith('.html')]

    for file in html_files:
        with open(file, 'r', encoding='utf-8') as f:
            content = f.read()

        original_content = content

        # Удаляем дубликаты viewport
        lines = content.split('\n')
        new_lines = []
        viewport_seen = False
        for line in lines:
            if 'name="viewport"' in line:
                if not viewport_seen:
                    new_lines.append(line)
                    viewport_seen = True
            else:
                new_lines.append(line)
        content = '\n'.join(new_lines)

        # Добавляем кнопку темы
        if 'id="theme-toggle"' not in content:
            content = content.replace(
                '<button class="menu-toggle"',
                '<button id="theme-toggle" class="theme-toggle" aria-label="Сменить тему">☀️</button>\n        <button class="menu-toggle"'
            )

        if content != original_content:
            with open(file, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"✅ Обновлен файл: {file}")
            fixed_count += 1

    if os.path.exists('css/style.css'):
        with open('css/style.css', 'r', encoding='utf-8') as f:
            css = f.read()

        if '.theme-toggle' not in css or 'body.light-theme' not in css:
            css += """
.theme-toggle {
    background: none;
    border: none;
    font-size: 1.2rem;
    cursor: pointer;
    color: var(--text);
    padding: 0.5rem;
    transition: transform 0.2s;
}
.theme-toggle:hover { transform: scale(1.1); }

body.light-theme {
    --bg: #f6f8fa;
    --surface: #ffffff;
    --text: #1f2328;
    --muted: #656d76;
    --border: #d0d7de;
}
body.light-theme nav a { color: var(--text); }
body.light-theme nav a.active { color: var(--accent); }
body.light-theme .card:hover { box-shadow: 0 4px 12px rgba(0,0,0,0.1); }
nav ul { transition: all 0.3s ease; }
"""
            with open('css/style.css', 'w', encoding='utf-8') as f:
                f.write(css)
            print("✅ Обновлен файл: css/style.css")
            fixed_count += 1

    if os.path.exists('js/main.js'):
        with open('js/main.js', 'r', encoding='utf-8') as f:
            js = f.read()

        if 'localStorage' not in js:
            js = """document.addEventListener('DOMContentLoaded', () => {
    const currentPath = window.location.pathname.split('/').pop() || 'index.html';
    const navLinks = document.querySelectorAll('nav a');
    
    navLinks.forEach(link => {
        if (link.getAttribute('href') === currentPath) {
            link.classList.add('active');
        }
    });

    const menuToggle = document.querySelector('.menu-toggle');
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
    }

    const themeToggle = document.getElementById('theme-toggle');
    const currentTheme = localStorage.getItem('theme') || 'dark';
    
    if (currentTheme === 'light') {
        document.body.classList.add('light-theme');
        if (themeToggle) themeToggle.textContent = '🌙';
    }

    if (themeToggle) {
        themeToggle.addEventListener('click', () => {
            document.body.classList.toggle('light-theme');
            const isLight = document.body.classList.contains('light-theme');
            localStorage.setItem('theme', isLight ? 'light' : 'dark');
            themeToggle.textContent = isLight ? '🌙' : '☀️';
        });
    }
});"""
            with open('js/main.js', 'w', encoding='utf-8') as f:
                f.write(js)
            print("✅ Обновлен файл: js/main.js")
            fixed_count += 1

    print(f"\n🎉 Исправлений применено: {fixed_count}")

if __name__ == "__main__":
    fix_project()
