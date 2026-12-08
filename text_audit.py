import os
import re
import sys

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

STOP_WORDS = ['осуществлять', 'данный', 'является', 'в целях', 'необходимо отметить', 'следует подчеркнуть', 'в рамках', 'в процессе', 'в настоящее время']
PERSONAL_DATA = ['CUBY', 'Fornex', 'Kamatera', 'Planfix', 'Evgen242', 'MBSYS', 'PulseOps', '194.154', 'myvnc.com']
IGNORE_WORDS = ['tcp/ip', 'http/https', 'sre', 'k8s', 'devops', 'ci/cd', 'sla', 'iac', 'vps', 'db', 'api', 'ssh', 'tls', 'ssl', 'dns', 'docker', 'nginx', 'ansible', 'terraform']

def extract_text(html):
    # Удаляем nav, footer, head, script, style
    html = re.sub(r'<nav.*?>.*?</nav>', '', html, flags=re.DOTALL)
    html = re.sub(r'<footer.*?>.*?</footer>', '', html, flags=re.DOTALL)
    html = re.sub(r'<head>.*?</head>', '', html, flags=re.DOTALL)
    html = re.sub(r'<script.*?</script>', '', html, flags=re.DOTALL)
    html = re.sub(r'<style.*?</style>', '', html, flags=re.DOTALL)
    text = re.sub(r'<[^>]+>', ' ', html)
    return text

def audit_text():
    print("[TEXT] ЗАПУСК ФИНАЛЬНОГО ТЕКСТОВОГО АУДИТА...\n")
    issues = 0
    html_files = [f for f in os.listdir('.') if f.endswith('.html')]

    for file in html_files:
        with open(file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        text = extract_text(content)
        
        for word in PERSONAL_DATA:
            if word.lower() in content.lower():
                print(f"[FAIL] [{file}] Найдено скрытое упоминание: '{word}'")
                issues += 1
        
        for word in STOP_WORDS:
            if word in text.lower():
                print(f"[WARN] [{file}] Канцеляризм: '{word}'")
                issues += 1

        sentences = re.split(r'[.!?]', text)
        for s in sentences:
            words = [w for w in s.split() if len(w) > 3 and w.lower() not in IGNORE_WORDS]
            if len(words) > 20:
                print(f"[WARN] [{file}] Длинное предложение ({len(words)} слов): '{' '.join(s.split()[:5])}...'")
                issues += 1

    print(f"\n[STAT] ИТОГО: {issues} замечаний.")
    if issues == 0:
        print("[DONE] Тексты чистые и человечные!")

if __name__ == "__main__":
    audit_text()
