with open('audit.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Меняем проверку кнопки темы
content = content.replace(
    "if 'id=\"theme-toggle\"' not in content:",
    "if 'class=\"theme-switcher\"' not in content and 'id=\"theme-toggle\"' not in content:"
)

# Меняем проверку стилей темы в CSS
content = content.replace(
    "if '.theme-toggle' not in css:",
    "if '.theme-switcher' not in css and '.theme-toggle' not in css:"
)

with open('audit.py', 'w', encoding='utf-8') as f:
    f.write(content)
print("[OK] audit.py обновлен под новый дизайн (theme-switcher)")
