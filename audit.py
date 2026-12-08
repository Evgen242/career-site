import os
import sys

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

def audit_files():
    print("[INFO] Запуск аудита проекта...\n")
    issues_found = 0
    html_files = [f for f in os.listdir('.') if f.endswith('.html')]
    
    for file in html_files:
        with open(file, 'r', encoding='utf-8') as f:
            content = f.read()

        if content.count('name="viewport"') > 1:
            print(f"[FAIL] [{file}] Найдено дублирование meta viewport!")
            issues_found += 1

        # Проверяем наличие переключателя тем (новый класс или старый id)
        if 'class="theme-switcher"' not in content and 'id="theme-toggle"' not in content:
            print(f"[FAIL] [{file}] Отсутствует переключатель темы.")
            issues_found += 1

        if content.count('<html') != content.count('</html>') or content.count('<body') != content.count('</body>'):
            print(f"[FAIL] [{file}] Нарушена структура HTML (непарные теги).")
            issues_found += 1

        if 'href="#"' in content:
            print(f"[WARN] [{file}] Найдены пустые ссылки href='#'.")
            issues_found += 1

    if os.path.exists('css/style.css'):
        with open('css/style.css', 'r', encoding='utf-8') as f:
            css = f.read()
        
        if '.theme-switcher' not in css and '.theme-toggle' not in css:
            print("[FAIL] [css/style.css] Отсутствуют стили для переключателя тем.")
            issues_found += 1
        
        if 'body.light-theme' not in css:
            print("[FAIL] [css/style.css] Отсутствуют стили для светлой темы.")
            issues_found += 1

    if os.path.exists('js/main.js'):
        with open('js/main.js', 'r', encoding='utf-8') as f:
            js = f.read()

        if 'aria-expanded' not in js:
            print("[FAIL] [js/main.js] Отсутствует логика доступности (aria-expanded).")
            issues_found += 1
        
        if 'localStorage' not in js:
            print("[FAIL] [js/main.js] Отсутствует сохранение темы в localStorage.")
            issues_found += 1

    print(f"\n[STAT] Итого найдено проблем: {issues_found}")
    if issues_found == 0:
        print("[DONE] Проект выглядит отлично! Ошибок не найдено.")

if __name__ == "__main__":
    audit_files()
