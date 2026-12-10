from datetime import datetime
import csv_module
import pickle_module
import txt_module
from tables_operations import Table


row1 = [1, 'Анна', 170.5, True, '2026-12-01 10:00:00']
row2 = [2, 'Иван', None, False, '2026-12-05 14:30:00']
row3 = [3, 'Елена', 165.2, True]

t = Table(headers=['ID', 'Имя', 'Рост', 'Активен', 'Дата'], rows=[row1, row2, row3])

t.print_table()
print()

csv_module.save_table(t, 'test_table.csv')
pickle_module.save_table(t, 'test_table.pkl')
txt_module.save_table(t, 'test_table.txt')


t_csv = csv_module.load_table('test_table.csv', auto_types=True)
print('типы по именам (auto_types=True):', t_csv.get_column_types(by_number=False))
print('типы по номерам (auto_types=True):', t_csv.get_column_types(by_number=True))
print()

t_manual = csv_module.load_table('test_table.csv', auto_types=False)
t_manual.set_column_types({'ID': int, 'Дата': datetime}, by_number=False)
print('Типы после ручного set_column_types:', t_manual.get_column_types(by_number=False))


t_manual.auto_detect_column_types()
print('Типы после вызова auto_detect_column_types():', t_manual.get_column_types(by_number=False))
print()


print('Столбец Рост:', t_csv.get_values('Рост'))
print('Столбец Дата:', t_csv.get_values('Дата'))
print()

t_csv.set_values([171.0, '182.5', None], column='Рост')
print('Рост после set_values:', t_csv.get_values('Рост'))


ivan_row = t_csv.get_rows_by_number(1, copy_table=False)
print('Имя до изменения (get_value):', ivan_row.get_value('Имя'))
ivan_row.set_value('Иван Петров', column='Имя')
print('Имя после set_value:', ivan_row.get_value('Имя'))
print()

print('Основная таблица (Иван обновился из-за copy_table=False):')
t_csv.print_table()

copy_t = t_csv.get_rows_by_index(1, 3, copy_table=True)
anna_copy = copy_t.get_rows_by_number(0, copy_table=False)
anna_copy.set_value('АННА_КОПИЯ', column='Имя')

print('\nТаблица-копия:')
copy_t.print_table()
print('\nОсновная таблица (Анна осталась прежней):')
t_csv.print_table()
print()


p1_rows = [[10, 'Москва'], [20, 'Владимир']]
p2_rows = [[30, 'Казань'], [40, 'Екатеринбург']]
p1 = Table(headers=['Код', 'Город'], rows=p1_rows)
p2 = Table(headers=['Код', 'Город'], rows=p2_rows)

csv_module.save_table(p1, 'part1.csv')
csv_module.save_table(p2, 'part2.csv')
pickle_module.save_table(p1, 'part1.pkl')
pickle_module.save_table(p2, 'part2.pkl')

merged_csv = csv_module.load_table('part1.csv', 'part2.csv', auto_types=True)
print('Объединенная таблица из 2 CSV:')
merged_csv.print_table()
print()
merged_pkl = pickle_module.load_table('part1.pkl', 'part2.pkl', auto_types=True)
print('Объединенная таблица из 2 Pickle:')
merged_pkl.print_table()
print()

no_head_rows = [[100, 'Первый'], [200, 'Второй']]
no_head = Table(rows=no_head_rows)
csv_module.save_table(no_head, 'no_head.csv')
loaded_no_head = csv_module.load_table('no_head.csv', has_header=False, auto_types=True)
print('Таблица без заголовков (has_header=False):')
loaded_no_head.print_table()
print('Типы столбцов:', loaded_no_head.get_column_types(by_number=True), '\n')


wrong_table = Table(headers=['Код', 'Страна'], rows=[[50, 'Россия']])
csv_module.save_table(wrong_table, 'wrong.csv')
pickle_module.save_table(wrong_table, 'wrong.pkl')

try:
    t_csv.get_rows_by_number(0, 100)
except IndexError as e:
    print(e)

try:
    t_csv.get_rows_by_index(999)
except ValueError as e:
    print(e)

try:
    loaded_no_head.get_column_types(by_number=False)
except ValueError as e:
    print(e)

try:
    t_csv.set_column_types({'Имя': int}, by_number=False)
except ValueError as e:
    print(e)

try:
    t_csv.get_values('НесуществующийСтолбец')
except ValueError as e:
    print(e)

try:
    t_csv.get_value(0)
except ValueError as e:
    print(e)

try:
    t_csv.set_values([1, 2], column=0)
except ValueError as e:
    print(e)

try:
    t_csv.set_value(1, column=0)
except ValueError as e:
    print(e)

try:
    Table().print_table()
except ValueError as e:
    print(e)

try:
    Table().auto_detect_column_types()
except ValueError as e:
    print(e)

try:
    csv_module.load_table('part1.csv', 'wrong.csv')
except ValueError as e:
    print(e)

try:
    csv_module.load_table('net_takogo_faila.csv')
except FileNotFoundError as e:
    print(e)

try:
    csv_module.save_table(Table(), 'empty.csv')
except ValueError as e:
    print(e)

try:
    pickle_module.load_table('part1.pkl', 'wrong.pkl')
except ValueError as e:
    print(e)

try:
    pickle_module.save_table([1, 2, 3], 'bad.pkl')
except TypeError as e:
    print(e)

try:
    txt_module.save_table(Table(), 'empty.txt')
except ValueError as e:
    print(e)
