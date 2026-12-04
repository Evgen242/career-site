import os

# Читаем новый блок навигации из index.html
with open('index.html', 'r', encoding='utf-8') as f:
    index_content = f.read()

start = index_content.find('<nav>')
end = index_content.find('</nav>') + 6
new_nav = index_content[start:end]

# Применяем к остальным файлам
html_files = ['404.html', 'practice.html', 'projects.html', 'resources.html', 'roadmap.html', 'skills.html']

for file in html_files:
    if os.path.exists(file):
        with open(file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        start = content.find('<nav>')
        end = content.find('</nav>')
        
        if start != -1 and end != -1:
            content = content[:start] + new_nav + content[end+6:]
            with open(file, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"✅ Обновлена навигация в {file}")
        else:
            print(f"⚠️ Не найден nav в {file}")
