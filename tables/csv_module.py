import csv
import os
from tables_operations import Table

def load_table(filepath, delimiter=';', encoding='utf-8', has_header=True):
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"CSV-файл '{filepath}' не найден.")
    with open(filepath, mode='r', encoding=encoding, newline='') as file:
        raw_data = list(csv.reader(file, delimiter=delimiter))
    if not raw_data:
        raise ValueError(f"CSV-файл '{filepath}' пуст.")

    data = []
    for row in raw_data:
        clean_row = [None if (cell == '' or cell == 'None') else cell for cell in row]
        data.append(clean_row)

    if has_header:
        headers = data.pop(0)
        return Table(headers, data)
    else:
        return Table([], data)

def save_table(table, filepath, delimiter=';', encoding='utf-8'):
    if not isinstance(table, Table):
        raise TypeError("Ожидался объект класса Table.")
    if not table.headers and not table.rows:
        raise ValueError("Нельзя сохранить пустую таблицу в CSV.")
    with open(filepath, mode='w', encoding=encoding, newline='') as file:
        writer = csv.writer(file, delimiter=delimiter)
        if table.headers:
            writer.writerow(table.headers)
        for row in table.rows:
            # Сохраняем None как пустую ячейку ''
            csv_row = ['' if cell is None else cell for cell in row]
            writer.writerow(csv_row)
