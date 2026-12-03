import csv_module
import pickle_module
from tables_operations import Table

# 1. Создаем таблицу с пропусками (None и неполная последняя строка)
r1 = [1, "Анна", None]
r2 = [2, None, 30]
r3 = [3]  # Неполная строка — должна автоматически дополниться [3, None, None]

t = Table(headers=["ID", "Имя", "Возраст"], rows=[r1, r2, r3])
print("--- 1. Исходная таблица с None ---")
t.print_table()

# 2. Сохраняем в CSV и загружаем обратно (пустые ячейки должны снова стать None)
csv_module.save_table(t, "with_none.csv")
t_csv = csv_module.load_table("with_none.csv")

# 3. Задаем типы столбцов (None не должен вызывать ошибку при приведении к int)
t_csv.set_column_types({"ID": int, "Возраст": int}, by_number=False)
print("\n--- 2. Значения столбца 'Возраст' (включая None) ---")
ages = t_csv.get_values("Возраст")
print("Возраста:", ages, "| Типы:", [type(x) for x in ages])

# 4. Проверяем set_values и set_value с передачей None
t_csv.set_values(["Анна", "Иван", None], column="Имя")
one_row = t_csv.get_rows_by_number(1, copy_table=False)
one_row.set_value(None, column="Возраст")  # Обнуляем возраст у Ивана

print("\n--- 3. Таблица после изменения через set_values и set_value(None) ---")
t_csv.print_table()
print("Одиночное значение get_value('Возраст') у Ивана:", one_row.get_value("Возраст"))

# 5. Проверяем поиск строк, где первый столбец равен None
t_csv.get_rows_by_number(2, copy_table=False).set_value(None, column="ID")
none_rows = t_csv.get_rows_by_index(None)
print("\n--- 4. Строка, найденная по ID = None ---")
none_rows.print_table()
