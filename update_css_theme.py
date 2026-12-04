import re

with open('css/style.css', 'r', encoding='utf-8') as f:
    css = f.read()

# Удаляем все старые стили, связанные с .theme-toggle (включая svg)
css = re.sub(r'/\* --- Обновленный стиль кнопки темы \(UI/UX\) --- \*/.*?(?=/\*|$)', '', css, flags=re.DOTALL)
css = re.sub(r'\.theme-toggle.*?\{[^}]*\}', '', css)
css = re.sub(r'\.icon-sun.*?\{[^}]*\}', '', css)
css = re.sub(r'\.icon-moon.*?\{[^}]*\}', '', css)

new_css = """
/* --- Segmented Control для выбора темы --- */
.theme-switcher {
    display: flex;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 4px;
    gap: 4px;
    margin-right: 15px;
}

.theme-btn {
    background: transparent;
    border: none;
    color: var(--muted);
    padding: 6px 10px;
    border-radius: 6px;
    cursor: pointer;
    display: flex;
    align-items: center;
    gap: 6px;
    font-size: 0.85rem;
    font-family: inherit;
    transition: all 0.2s ease;
}

.theme-btn:hover {
    color: var(--text);
}

/* Активное состояние кнопки (выбрано пользователем) */
.theme-btn.active {
    background: var(--border);
    color: var(--text);
    box-shadow: 0 1px 3px rgba(0,0,0,0.2);
}

/* На мобилках прячем текст, оставляем только иконки */
@media (max-width: 768px) {
    .theme-btn span { display: none; }
    .theme-btn { padding: 8px; }
}

/* Светлая тема */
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
body.light-theme .theme-btn.active { background: #eaeef2; }
"""

with open('css/style.css', 'w', encoding='utf-8') as f:
    f.write(css + new_css)
print("✅ CSS обновлен")
