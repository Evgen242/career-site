with open('js/main.js', 'r', encoding='utf-8') as f:
    js = f.read()

js = js.replace("if (themeToggle) themeToggle.textContent = '🌙';", "// Иконки переключаются через CSS")
js = js.replace("themeToggle.textContent = isLight ? '🌙' : '☀️';", "// Иконки переключаются через CSS")

with open('js/main.js', 'w', encoding='utf-8') as f:
    f.write(js)
print("✅ JS обновлен (убраны эмодзи)")
