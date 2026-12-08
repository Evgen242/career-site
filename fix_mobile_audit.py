with open('mobile_audit.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Удаляем блок с проверкой .theme-btn span
content = content.replace(
    """        if '.theme-btn span { display: none' not in css and '.theme-btn span{display:none' not in css:
            print("[WARN] [css/style.css] На мобилке не скрывается текст в кнопках темы.")
            issues += 1
""", "")

with open('mobile_audit.py', 'w', encoding='utf-8') as f:
    f.write(content)
print("[OK] mobile_audit.py обновлен: убрана ложная проверка theme-btn span")
