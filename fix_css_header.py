import re

with open('css/style.css', 'r', encoding='utf-8') as f:
    css = f.read()

# Находим блок со стилями навигации и заменяем его на новый
new_nav_css = """
/* --- Навигация (Flexbox layout) --- */
nav {
    background-color: var(--surface);
    border-bottom: 1px solid var(--border);
    padding: 0 2rem;
    position: sticky;
    top: 0;
    z-index: 100;
    display: flex;
    justify-content: space-between;
    align-items: center;
    height: 64px;
}

.logo {
    color: var(--text);
    font-weight: bold;
    font-size: 1.2rem;
    text-decoration: none;
    white-space: nowrap;
}

.nav-right {
    display: flex;
    align-items: center;
    gap: 2rem;
}

.nav-links {
    display: flex;
    list-style: none;
    gap: 1.5rem;
    align-items: center;
}

.nav-links a {
    color: var(--muted);
    font-weight: 500;
    text-decoration: none;
    transition: color 0.2s;
}

.nav-links a:hover, .nav-links a.active {
    color: var(--accent);
}

.menu-toggle {
    display: none;
    background: none;
    border: none;
    color: var(--text);
    font-size: 1.5rem;
    cursor: pointer;
}

/* --- Адаптив для навигации --- */
@media (max-width: 900px) {
    nav {
        padding: 0 1rem;
        flex-wrap: wrap;
        height: auto;
        min-height: 64px;
        padding-top: 10px;
        padding-bottom: 10px;
    }
    
    .logo {
        order: 1;
    }
    
    .menu-toggle {
        display: block;
        order: 2;
    }
    
    .nav-right {
        order: 3;
        width: 100%;
        flex-direction: column;
        align-items: flex-start;
        gap: 1rem;
        margin-top: 1rem;
        display: none; /* Скрываем по умолчанию */
    }
    
    .nav-right.show {
        display: flex; /* Показываем при клике на бургер */
    }
    
    .nav-links {
        flex-direction: column;
        width: 100%;
        gap: 0.5rem;
    }
    
    .nav-links li {
        width: 100%;
    }
    
    .nav-links a {
        display: block;
        padding: 0.5rem 0;
    }
    
    .theme-switcher {
        margin-top: 0.5rem;
        width: 100%;
        justify-content: space-between;
    }
}
"""

# Заменяем старые стили nav и media query для мобилки на новые
css = re.sub(r'/\* Навигация \*/.*?(?=/\* Контент \*/)', new_nav_css, css, flags=re.DOTALL)

with open('css/style.css', 'w', encoding='utf-8') as f:
    f.write(css)
print("✅ CSS для шапки обновлен")
