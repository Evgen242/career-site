import subprocess
import sys

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

scripts = [
    ("Общий аудит (HTML/CSS/JS)", "audit.py"),
    ("Глобальный аудит проекта", "global_audit.py"),
    ("Аудит мобильного адаптива", "mobile_audit.py"),
    ("Аудит текстов", "text_audit.py")
]

def run_script(name, script):
    print(f"\n{'='*50}")
    print(f"ЗАПУСК: {name} ({script})")
    print(f"{'='*50}\n")
    
    # Запускаем с явной кодировкой utf-8
    result = subprocess.run(
        [sys.executable, script], 
        capture_output=True, 
        text=True, 
        encoding='utf-8',
        errors='replace'
    )
    print(result.stdout)
    if result.stderr:
        print("STDERR:", result.stderr)
    return result.returncode

print("ЗАПУСК ПОЛНОГО АУДИТА ПРОЕКТА...\n")

all_ok = True
for name, script in scripts:
    code = run_script(name, script)
    if code != 0:
        all_ok = False

print(f"\n{'='*50}")
if all_ok:
    print("РЕЗУЛЬТАТ: ВСЕ АУДИТЫ ПРОЙДЕНЫ УСПЕШНО (0 КРИТИЧЕСКИХ ОШИБОК)")
else:
    print("РЕЗУЛЬТАТ: ОБНАРУЖЕНЫ ПРОБЛЕМЫ. ПРОВЕРЬТЕ ВЫВОД ВЫШЕ.")
print(f"{'='*50}\n")
