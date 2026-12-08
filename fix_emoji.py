import os

files_to_fix = ['audit.py', 'global_audit.py', 'mobile_audit.py', 'text_audit.py']

# Словарь замен: эмодзи -> безопасный текст
replacements = {
    '🔍': '[INFO]',
    '📱': '[MOBILE]',
    '📝': '[TEXT]',
    '✅': '[OK]',
    '❌': '[FAIL]',
    '⚠️': '[WARN]',
    '🎉': '[DONE]',
    '📊': '[STAT]'
}

for filename in files_to_fix:
    if not os.path.exists(filename):
        continue
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()
    
    for emoji, text in replacements.items():
        content = content.replace(emoji, text)
        
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"[OK] Очищен от эмодзи: {filename}")
