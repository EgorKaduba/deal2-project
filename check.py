import subprocess, sys, os, importlib.util

def run(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True).stdout

errors = []

# 1. Оба файла есть
for f in ("discount.py", "greeting.py"):
    if not os.path.exists(f):
        errors.append(f"Нет файла {f} в папке проекта")

# 2. Коммиты из веток есть в main
log = run("git log --oneline main")
if "discount" not in log.lower() and "new year discount" not in log.lower():
    errors.append("В main нет коммита из ветки feature/discount")
if "greeting" not in log.lower() and "new year greeting" not in log.lower():
    errors.append("В main нет коммита из ветки feature/greeting")

# 3. Функции работают
if os.path.exists("discount.py"):
    try:
        spec = importlib.util.spec_from_file_location("discount", "discount.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        if abs(mod.apply_discount(1000) - 850.0) > 0.01:
            errors.append("apply_discount(1000) вернула не 850.0")
    except Exception as e:
        errors.append(f"Ошибка при импорте discount.py: {e}")

if os.path.exists("greeting.py"):
    try:
        spec = importlib.util.spec_from_file_location("greeting", "greeting.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        if mod.happy_new_year("Иван") != "С Новым годом, Иван!":
            errors.append("happy_new_year('Иван') вернула не 'С Новым годом, Иван!'")
    except Exception as e:
        errors.append(f"Ошибка при импорте greeting.py: {e}")

# 4. Нет конфликтных маркеров
for f in ("discount.py", "greeting.py"):
    if os.path.exists(f):
        with open(f, encoding="utf-8") as fh:
            if "<<<<<<<" in fh.read():
                errors.append(f"В {f} остались конфликтные маркеры")

if errors:
    print("❌ Дело 2 не сдано:")
    for e in errors:
        print("  -", e)
    sys.exit(1)
else:
    print("✅ Дело 2 сдано! Молодцы.")
    sys.exit(0)