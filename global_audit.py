import os
import re
import sys

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

def audit():
    print("[INFO] ЗАПУСК ГЛОБАЛЬНОГО АУДИТА ПРОЕКТА...\n")
    issues = 0
    html_files = [f for f in os.listdir('.') if f.endswith('.html')]
    
    for file in html_files:
        with open(file, 'r', encoding='utf-8') as f:
            content = f.read()

        if 'name="viewport"' not in content:
            print(f"[FAIL] [{file}] Отсутствует meta viewport.")
            issues += 1

        links = re.findall(r'href="([^"]+\.html)"', content)
        for link in links:
            if not os.path.exists(link) and link != '404.html':
                print(f"[FAIL] [{file}] Битая ссылка: {link}")
                issues += 1

        if '<main' not in content:
            print(f"[WARN] [{file}] Отсутствует тег <main>.")
            issues += 1

    if os.path.exists('css/style.css'):
        with open('css/style.css', 'r', encoding='utf-8') as f:
            css = f.read()
        if css.count('{') != css.count('}'):
            print("[FAIL] [css/style.css] Непарные фигурные скобки.")
            issues += 1

    print(f"\n[STAT] ИТОГО НАЙДЕНО ПРОБЛЕМ: {issues}")
    if issues == 0:
        print("[DONE] ПРОЕКТ ИДЕАЛЕН!")

if __name__ == "__main__":
    audit()
