import os

files = ['audit.py', 'global_audit.py', 'mobile_audit.py', 'text_audit.py']

for file in files:
    if not os.path.exists(file):
        continue
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Если настройки кодировки еще нет, добавляем её в начало
    if 'sys.stdout.reconfigure' not in content:
        # Находим первый импорт
        lines = content.split('\n')
        insert_idx = 0
        for i, line in enumerate(lines):
            if line.startswith('import ') or line.startswith('from '):
                insert_idx = i
                break
        
        # Вставляем настройку после последнего импорта
        new_lines = lines[:insert_idx] + [
            'import sys',
            'if sys.platform == "win32":',
            '    sys.stdout.reconfigure(encoding="utf-8")',
            ''
        ] + lines[insert_idx:]
        
        content = '\n'.join(new_lines)
        
    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"[OK] Добавлена поддержка UTF-8: {file}")
