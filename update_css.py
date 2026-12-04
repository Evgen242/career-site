with open('css/style.css', 'r', encoding='utf-8') as f:
    css = f.read()

# Удаляем старые стили кнопки, если они есть
import re
css = re.sub(r'\.theme-toggle\s*\{[^}]*\}', '', css)
css = re.sub(r'\.theme-toggle:hover\s*\{[^}]*\}', '', css)

new_css = """
/* --- Обновленный стиль кнопки темы (UI/UX) --- */
.theme-toggle {
    background: transparent;
    border: 1px solid var(--border);
    border-radius: 50%;
    width: 36px;
    height: 36px;
    display: flex;
    align-items: center;
    justify-content: center;
    cursor: pointer;
    color: var(--muted);
    padding: 0;
    transition: all 0.3s ease;
    margin-right: 10px;
}
.theme-toggle:hover {
    color: var(--accent);
    border-color: var(--accent);
    transform: rotate(15deg) scale(1.05);
}
.theme-toggle svg {
    transition: all 0.3s ease;
}
/* Скрываем луну в темной теме, показываем солнце */
body:not(.light-theme) .icon-moon { display: none !important; }
body:not(.light-theme) .icon-sun { display: block; }

/* Скрываем солнце в светлой теме, показываем луну */
body.light-theme .icon-sun { display: none !important; }
body.light-theme .icon-moon { display: block; }
body.light-theme .theme-toggle:hover { transform: rotate(-15deg) scale(1.05); }
"""

with open('css/style.css', 'w', encoding='utf-8') as f:
    f.write(css + new_css)
print("✅ CSS стили обновлены")
