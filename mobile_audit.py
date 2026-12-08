import os
import re

def audit_mobile():
    print("[MOBILE] ЗАПУСК АУДИТА МОБИЛЬНОГО АДАПТИВА...\n")
    issues = 0

    # 1. Проверка HTML на наличие viewport
    html_files = [f for f in os.listdir('.') if f.endswith('.html')]
    for file in html_files:
        with open(file, 'r', encoding='utf-8') as f:
            content = f.read()
        if 'name="viewport"' not in content:
            print(f"[FAIL] [{file}] Отсутствует meta viewport.")
            issues += 1

    # 2. Проверка CSS
    if os.path.exists('css/style.css'):
        with open('css/style.css', 'r', encoding='utf-8') as f:
            css = f.read()

        # Проверяем наличие медиазапросов
        if '@media (max-width: 900px)' not in css and '@media (max-width: 768px)' not in css:
            print("[FAIL] [css/style.css] Не найдены медиазапросы для мобилок.")
            issues += 1
        else:
            print("[OK] [css/style.css] Медиазапросы найдены.")

        # Проверяем, что бургер скрыт на десктопе и показан на мобилке
        if '.menu-toggle { display: none' not in css and '.menu-toggle { display: block' not in css:
             # Ищем любые правила для .menu-toggle
             if '.menu-toggle' not in css:
                 print("[FAIL] [css/style.css] Отсутствуют стили для .menu-toggle (бургер).")
                 issues += 1

        # Проверяем, что навигация скрывается на мобилке
        if '.nav-right { display: none' not in css and 'nav ul { display: none' not in css:
            print("[WARN] [css/style.css] Не найдено правило скрытия меню на мобилке (может быть перекрыто).")
            issues += 1

        # Проверяем, что есть стили для переключателя тем на мобилке
        if '.theme-btn span { display: none' not in css:
            print("[WARN] [css/style.css] На мобилке не скрывается текст в кнопках темы (может быть тесно).")
            issues += 1

    # 3. Проверка JS (обработчик меню)
    if os.path.exists('js/main.js'):
        with open('js/main.js', 'r', encoding='utf-8') as f:
            js = f.read()
        if 'menuToggle.addEventListener' not in js:
            print("[FAIL] [js/main.js] Нет обработчика клика для бургера.")
            issues += 1

    print(f"\n[STAT] ИТОГО ЗАМЕЧАНИЙ ПО АДАПТИВУ: {issues}")

if __name__ == "__main__":
    audit_mobile()
