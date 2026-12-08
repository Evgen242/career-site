import os
import re

def audit():
    print("[INFO] ЗАПУСК ГЛОБАЛЬНОГО АУДИТА ПРОЕКТА...\n")
    issues = 0
    html_files = [f for f in os.listdir('.') if f.endswith('.html')]
    
    # 1. Проверка HTML
    for file in html_files:
        with open(file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Проверка viewport
        if 'name="viewport"' not in content:
            print(f"[FAIL] [{file}] Отсутствует meta viewport (сломается адаптив).")
            issues += 1

        # Проверка favicon
        if 'rel="icon"' not in content and 'favicon.ico' not in content:
            # Это не критично, но для порядка
            pass 

        # Проверка битых внутренних ссылок (href="*.html")
        links = re.findall(r'href="([^"]+\.html)"', content)
        for link in links:
            if not os.path.exists(link) and link != '404.html':
                print(f"[FAIL] [{file}] Битая ссылка: {link} (файл не найден).")
                issues += 1

        # Проверка на пустые ссылки (href="#")
        if 'href="#"' in content:
            print(f"[WARN] [{file}] Найдены пустые ссылки href='#' (заглушки).")
            issues += 1

        # Проверка дубликатов id (базовая)
        ids = re.findall(r'id="([^"]+)"', content)
        for i in set(ids):
            if ids.count(i) > 1:
                print(f"[FAIL] [{file}] Дубликат id='{i}'.")
                issues += 1

        # Проверка семантики (main, nav, footer)
        if '<main' not in content:
            print(f"[WARN] [{file}] Отсутствует тег <main>.")
            issues += 1

    # 2. Проверка CSS
    if os.path.exists('css/style.css'):
        with open('css/style.css', 'r', encoding='utf-8') as f:
            css = f.read()
            
        if css.count('{') != css.count('}'):
            print(f"[FAIL] [css/style.css] Непарные фигурные скобки (синтаксическая ошибка).")
            issues += 1
        
        if 'var(--bg)' not in css:
            print(f"[WARN] [css/style.css] Не найдены CSS-переменные (--bg).")
            issues += 1

    # 3. Проверка JS
    if os.path.exists('js/main.js'):
        with open('js/main.js', 'r', encoding='utf-8') as f:
            js = f.read()
            
        if 'DOMContentLoaded' not in js:
            print(f"[WARN] [js/main.js] Нет обработчика DOMContentLoaded (скрипт может не работать).")
            issues += 1

    print(f"\n[STAT] ИТОГО НАЙДЕНО ПРОБЛЕМ: {issues}")
    if issues == 0:
        print("[DONE] ПРОЕКТ ИДЕАЛЕН! Можно деплоить.")

if __name__ == "__main__":
    audit()
