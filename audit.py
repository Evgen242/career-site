import os
import re

def audit_files():
    print("🔍 Запуск аудита проекта...\n")
    issues_found = 0

    html_files = [f for f in os.listdir('.') if f.endswith('.html')]
    
    # 1. Проверка HTML
    for file in html_files:
        with open(file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Проверка на дубликаты viewport
        if content.count('name="viewport"') > 1:
            print(f"❌ [{file}] Найдено дублирование meta viewport!")
            issues_found += 1

        # Проверка на наличие кнопки темы
        if 'id="theme-toggle"' not in content:
            print(f"❌ [{file}] Отсутствует кнопка переключения темы.")
            issues_found += 1

        # Проверка на закрытие тегов (базовая)
        if content.count('<html') != content.count('</html>') or content.count('<body') != content.count('</body>'):
            print(f"❌ [{file}] Нарушена структура HTML (непарные теги).")
            issues_found += 1

        # Проверка на пустые ссылки или заглушки
        if 'href="#"' in content:
            print(f"⚠️ [{file}] Найдены пустые ссылки href='#'.")
            issues_found += 1

    # 2. Проверка CSS
    if os.path.exists('css/style.css'):
        with open('css/style.css', 'r', encoding='utf-8') as f:
            css = f.read()
        
        if '.theme-toggle' not in css:
            print("❌ [css/style.css] Отсутствуют стили для кнопки темы (.theme-toggle).")
            issues_found += 1
        
        if 'body.light-theme' not in css:
            print("❌ [css/style.css] Отсутствуют стили для светлой темы (body.light-theme).")
            issues_found += 1

    # 3. Проверка JS
    if os.path.exists('js/main.js'):
        with open('js/main.js', 'r', encoding='utf-8') as f:
            js = f.read()

        if 'aria-expanded' not in js:
            print("❌ [js/main.js] Отсутствует логика доступности (aria-expanded) для мобильного меню.")
            issues_found += 1
        
        if 'localStorage' not in js:
            print("❌ [js/main.js] Отсутствует сохранение темы в localStorage.")
            issues_found += 1

    print(f"\n📊 Итого найдено проблем: {issues_found}")
    
    if issues_found == 0:
        print("✅ Проект выглядит отлично! Ошибок не найдено.")
    else:
        print("🛠️ Запустите скрипт fix.py для автоматического исправления (или внесите правки вручную).")

if __name__ == "__main__":
    audit_files()
