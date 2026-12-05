from datetime import datetime
import csv_module
from tables_operations import Table

# 1. Создаем таблицу со всеми типами данных (включая None) и сохраняем в CSV
raw_table = Table(
    headers=["ID", "Имя", "Рост", "Активен", "Дата_регистрации", "Пустой_столбец"],
    rows=[
        [1, "Анна", 170.5, True, "2026-12-01 10:00:00", None],
        [2, "Иван", None, False, "2026-12-05 14:30:00", None],
        [3, "Елена", 165.0, True, None, None]
    ]
)
csv_module.save_table(raw_table, "auto_types_test.csv")

# 2. Загружаем из CSV с включенной опцией auto_types=True
t_auto = csv_module.load_table("auto_types_test.csv", auto_types=True)

print("--- 1. Автоматически определенные типы столбцов ---")
for col_name, col_type in t_auto.get_column_types(by_number=False).items():
    print(f"Столбец '{col_name}': {col_type}")

print("\n--- 2. Проверяем реальные типы возвращаемых значений через get_values ---")
print("ID:", t_auto.get_values("ID"), [type(x) for x in t_auto.get_values("ID")])
print("Рост:", t_auto.get_values("Рост"), [type(x) for x in t_auto.get_values("Рост")])
print("Активен:", t_auto.get_values("Активен"), [type(x) for x in t_auto.get_values("Активен")])
print("Дата:", t_auto.get_values("Дата_регистрации"), [type(x) for x in t_auto.get_values("Дата_регистрации")])

