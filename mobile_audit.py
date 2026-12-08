import os
import sys

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

def audit_mobile():
    print("[MOBILE] ЗАПУСК АУДИТА МОБИЛЬНОГО АДАПТИВА...\n")
    issues = 0

    html_files = [f for f in os.listdir('.') if f.endswith('.html')]
    for file in html_files:
        with open(file, 'r', encoding='utf-8') as f:
            content = f.read()
        if 'name="viewport"' not in content:
            print(f"[FAIL] [{file}] Отсутствует meta viewport.")
            issues += 1

    if os.path.exists('css/style.css'):
        with open('css/style.css', 'r', encoding='utf-8') as f:
            css = f.read()

        if '@media (max-width: 900px)' not in css and '@media (max-width: 768px)' not in css:
            print("[FAIL] [css/style.css] Не найдены медиазапросы для мобилок.")
            issues += 1
        else:
            print("[OK] [css/style.css] Медиазапросы найдены.")

        if '.menu-toggle' not in css:
            print("[FAIL] [css/style.css] Отсутствуют стили для .menu-toggle.")
            issues += 1

    if os.path.exists('js/main.js'):
        with open('js/main.js', 'r', encoding='utf-8') as f:
            js = f.read()
        if 'menuToggle.addEventListener' not in js:
            print("[FAIL] [js/main.js] Нет обработчика клика для бургера.")
            issues += 1

    print(f"\n[STAT] ИТОГО ЗАМЕЧАНИЙ ПО АДАПТИВУ: {issues}")
    if issues == 0:
        print("[DONE] Адаптив в порядке!")

if __name__ == "__main__":
    audit_mobile()
