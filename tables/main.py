import csv_module, pickle_module, txt_module
from tables_operations import Table

headers = ["ID", "Имя", "Балл", "Сдал"]
rows = [
    ["1", "Анна", "95.5", "True"],
    ["2", "Иван", "60.0", "False"]
]

# 1. Таблица без явного указания типов (все столбцы по умолчанию str)
default_table = Table(headers, rows)
print("1. ТИПЫ ПО УМОЛЧАНИЮ:")
print("По номерам (by_number=True):", default_table.get_column_types(by_number=True))
print("По именам (by_number=False):", default_table.get_column_types(by_number=False))
print()

# 2. Таблица с заданными типами столбцов
custom_types = {0: int, 1: str, 2: float, 3: bool}
typed_table = Table(headers, rows, col_types=custom_types)

print("2. ТАБЛИЦА С ЗАДАННЫМИ ТИПАМИ:")
print("По номерам (by_number=True):", typed_table.get_column_types(by_number=True))
print("По именам (by_number=False):", typed_table.get_column_types(by_number=False))
print()

# 3. Проверка защиты от случайного изменения извне
types_dict = typed_table.get_column_types(by_number=True)
types_dict[0] = str  # Меняем тип в полученном словаре
print("3. ПРОВЕРКА ИЗОЛЯЦИИ СЛОВАРЯ:")
print("Измененный внешний словарь:", types_dict)
print("Внутренние типы таблицы (НЕ ИЗМЕНИЛИСЬ):", typed_table.get_column_types(by_number=True))
