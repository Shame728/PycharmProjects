from datetime import datetime
import csv_module
import pickle_module
import txt_module
from tables_operations import Table

print("==========================================================")
print("1. СОЗДАНИЕ ТАБЛИЦЫ, ПОДДЕРЖКА None И СОХРАНЕНИЕ В ФАЙЛЫ")
print("==========================================================")

r1 = [101, "Анна", 170.5, True, "2026-12-01 10:00:00"]
r2 = [102, "Иван", None, False, "2026-12-05 14:30:00"]
r3 = [103, "Елена", 165.2, True]  # Неполная строка — дополнится None

t = Table(
    headers=["ID", "Имя", "Рост", "Активен", "Дата"],
    rows=[r1, r2, r3]
)
print("Исходная таблица:")
t.print_table()

# Сохраняем в CSV, Pickle и TXT
csv_module.save_table(t, "full_test.csv")
pickle_module.save_table(t, "full_test.pkl")
txt_module.save_table(t, "full_test.txt")
print("\n[OK] Файлы full_test.csv, full_test.pkl и full_test.txt сохранены.")


print("\n==========================================================")
print("2. АВТООПРЕДЕЛЕНИЕ ТИПОВ (auto_types=True) И datetime")
print("==========================================================")

t_auto = csv_module.load_table("full_test.csv", auto_types=True)
print("Автоматически определенные типы столбцов:")
print(t_auto.get_column_types(by_number=False))

dates = t_auto.get_values("Дата")
print("Значения 'Дата':", dates)
print("Типы в 'Дата':", [type(d) for d in dates])




print("\n==========================================================")
print("3. ОПЕРАЦИИ get_values / set_values / get_value / set_value")
print("==========================================================")

print("Значения 'Рост' (с учетом None):", t_auto.get_values("Рост"))
t_auto.set_values([171.0, 182.5, None], column="Рост")
print("Обновленный столбец 'Рост':", t_auto.get_values("Рост"))

# Берем одну строку (Иван) и проверяем get_value / set_value
one_row = t_auto.get_rows_by_number(1, copy_table=False)
print("Одиночное имя (get_value):", one_row.get_value("Имя"))
one_row.set_value("Иван (обновлен)", column="Имя")
print("Одиночное имя после set_value:", one_row.get_value("Имя"))


print("\n==========================================================")
print("4. ВЫБОРКА СТРОК И ПРЕДСТАВЛЕНИЯ (copy_table=False / True)")
print("==========================================================")

print("--- Выборка по индексу (101 и 103) с copy_table=True (независимая копия) ---")
copy_t = t_auto.get_rows_by_index(101, 103, copy_table=True)
copy_t.get_rows_by_number(0, copy_table=False).set_value("АННА_КОПИЯ", column="Имя")
copy_t.print_table()

print("\n--- Исходная таблица (Иван обновился из-за copy_table=False, Анна не изменилась) ---")
t_auto.print_table()


print("\n==========================================================")
print("5. ЗАГРУЗКА ИЗ НЕСКОЛЬКИХ ФАЙЛОВ И РАБОТА БЕЗ ЗАГОЛОВКОВ")
print("==========================================================")

row_a = [1, "Владимир"]
row_b = [2, "Москва"]
row_c = [3, "Казань"]
row_d = [4, "Сочи"]

p1 = Table(headers=["ID", "Город"], rows=[row_a, row_b])
p2 = Table(headers=["ID", "Город"], rows=[row_c, row_d])

csv_module.save_table(p1, "part1.csv")
csv_module.save_table(p2, "part2.csv")

merged_csv = csv_module.load_table("part1.csv", "part2.csv", auto_types=True)
print("Объединенная таблица из 2 CSV-файлов:")
merged_csv.print_table()



pickle_module.save_table(p1, "part1.pkl")
pickle_module.save_table(p2, "part2.pkl")



merged_pkl = pickle_module.load_table("part1.pkl", "part2.pkl", auto_types=True)
print("\nОбъединенная таблица из 2 Pickle-файлов:")
merged_pkl.print_table()


no_head_t = Table(rows=[[10, "Тест1"], [20, "Тест2"]])
csv_module.save_table(no_head_t, "no_head.csv")
loaded_no_head = csv_module.load_table("no_head.csv", has_header=False, auto_types=True)
print("\nЗагруженная таблица без заголовков (has_header=False):")
loaded_no_head.print_table()
print("Типы по номерам:", loaded_no_head.get_column_types(by_number=True))


print("\n==========================================================")
print("6. ПРОВЕРКА ВСЕХ ИСКЛЮЧИТЕЛЬНЫХ СИТУАЦИЙ")
print("==========================================================")

wrong_cols_t = Table(headers=["ID", "Страна"], rows=[[5, "Россия"]])
csv_module.save_table(wrong_cols_t, "wrong_cols.csv")
pickle_module.save_table(wrong_cols_t, "wrong_cols.pkl")

exception_tests = [
    ("get_rows_by_number (выход за границы)", lambda: t_auto.get_rows_by_number(0, 50)),
    ("get_rows_by_index (несуществующий ID)", lambda: t_auto.get_rows_by_index(999)),
    ("get_column_types (имена при отсутствии шапки)", lambda: loaded_no_head.get_column_types(by_number=False)),
    ("set_column_types (несовместимый тип int для текста)", lambda: t_auto.set_column_types({"Имя": int}, by_number=False)),
    ("get_values (несуществующий столбец)", lambda: t_auto.get_values("Несуществующий")),
    ("get_value (больше 1 строки)", lambda: t_auto.get_value(0)),
    ("set_values (неверная длина списка)", lambda: t_auto.set_values([1, 2], column=0)),
    ("set_value (больше 1 строки)", lambda: t_auto.set_value(1, column=0)),
    ("print_table (пустая таблица)", lambda: Table().print_table()),
    ("auto_detect_column_types (пустая таблица)", lambda: Table().auto_detect_column_types()),
    ("csv_module.load_table (несовпадение столбцов)", lambda: csv_module.load_table("part1.csv", "wrong_cols.csv")),
    ("csv_module.load_table (файл не найден)", lambda: csv_module.load_table("missing_file.csv")),
    ("csv_module.save_table (пустая таблица)", lambda: csv_module.save_table(Table(), "empty.csv")),
    ("pickle_module.load_table (несовпадение столбцов)", lambda: pickle_module.load_table("part1.pkl", "wrong_cols.pkl")),
    ("pickle_module.save_table (не объект Table)", lambda: pickle_module.save_table([1, 2], "bad.pkl")),
    ("txt_module.save_table (пустая таблица)", lambda: txt_module.save_table(Table(), "empty.txt")),
]

for test_name, action in exception_tests:
    try:
        action()
        print(f"[ПРОВАЛ] {test_name}: исключение не вызвано!")
    except Exception as e:
        print(f"[OK] {test_name} -> {type(e).__name__}: {e}")
