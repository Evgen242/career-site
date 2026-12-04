import os

# Новый правильный блок навигации
new_nav = '''<nav>
        <a href="index.html" class="logo">DevOps Career</a>
        
        <button class="menu-toggle" aria-label="Открыть меню">☰</button>
        
        <div class="nav-right">
            <ul class="nav-links">
                <li><a href="index.html">Главная</a></li>
                <li><a href="roadmap.html">Роадмап</a></li>
                <li><a href="skills.html">Навыки</a></li>
                <li><a href="projects.html">Проекты</a></li>
                <li><a href="practice.html">Практика</a></li>
                <li><a href="resources.html">Ресурсы</a></li>
            </ul>

            <div class="theme-switcher" role="group" aria-label="Выбор темы">
                <button class="theme-btn" data-theme="system" title="Системная">
                    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="3" width="20" height="14" rx="2" ry="2"></rect><line x1="8" y1="21" x2="16" y2="21"></line><line x1="12" y1="17" x2="12" y2="21"></line></svg>
                    <span>System</span>
                </button>
                <button class="theme-btn" data-theme="light" title="Светлая">
                    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="5"></circle><line x1="12" y1="1" x2="12" y2="3"></line><line x1="12" y1="21" x2="12" y2="23"></line><line x1="4.22" y1="4.22" x2="5.64" y2="5.64"></line><line x1="18.36" y1="18.36" x2="19.78" y2="19.78"></line><line x1="1" y1="12" x2="3" y2="12"></line><line x1="21" y1="12" x2="23" y2="12"></line><line x1="4.22" y1="19.78" x2="5.64" y2="18.36"></line><line x1="18.36" y1="5.64" x2="19.78" y2="4.22"></line></svg>
                    <span>Light</span>
                </button>
                <button class="theme-btn" data-theme="dark" title="Тёмная">
                    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"></path></svg>
                    <span>Dark</span>
                </button>
            </div>
        </div>
    </nav>'''

html_files = [f for f in os.listdir('.') if f.endswith('.html')]

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    start = content.find('<nav>')
    end = content.find('</nav>')
    
    if start != -1 and end != -1:
        content = content[:start] + new_nav + content[end+6:]
        with open(file, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"✅ Обновлена шапка в {file}")
