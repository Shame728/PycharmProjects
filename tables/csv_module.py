import csv
import os
from tables_operations import Table


def load_table(*filepaths, delimiter=';', encoding='utf-8', has_header=True, auto_types=False):
    if not filepaths:
        raise ValueError('путь к csv файликам не указан')

    base_headers = None
    expected_col_count = None
    all_rows = []

    for filepath in filepaths:
        if not os.path.exists(filepath):
            raise FileNotFoundError(f'csv файлик {filepath} не найден')
        with open(filepath, mode='r', encoding=encoding, newline='') as file:
            raw_data = list(csv.reader(file, delimiter=delimiter))
        if not raw_data:
            raise ValueError(f'csv файлик {filepath} пуст')

        data = []
        for row in raw_data:
            clean_row = []
            for cell in row:
                if cell.strip() == '' or cell.strip() == 'None':
                    clean_row.append(None)
                else:
                    clean_row.append(cell)
            data.append(clean_row)

        if has_header:
            current_headers = data.pop(0)
            if base_headers is None:
                base_headers = current_headers
                expected_col_count = len(base_headers)
            elif current_headers != base_headers:
                raise ValueError(
                    f'Несоответствие структуры столбцов в файле {filepath}:'
                    f'ожидалось {base_headers}, получено {current_headers}'
                )
        else:
            if data:
                current_col_count = len(data[0])
            else:
                current_col_count = 0
            if expected_col_count is None:
                base_headers = []
                expected_col_count = current_col_count
            elif current_col_count != expected_col_count:
                raise ValueError(
                    f'Несоответствие количества столбцов в файле {filepath}:'
                    f'ожидалось {expected_col_count}, получено {current_col_count}'
                )

        for row in data:
            if len(row) > expected_col_count:
                raise ValueError(f'В файле {filepath} строка с лишними столбцами')

        all_rows.extend(data)

    table = Table(base_headers, all_rows)
    if auto_types and table.rows:
        table.auto_detect_column_types()
    return table


def save_table(table, filepath, delimiter=';', encoding='utf-8'):
    if not isinstance(table, Table):
        raise TypeError('Ожидался объект класса Table')
    if not table.headers and not table.rows:
        raise ValueError('Нельзя сохранить пустую таблицу в csv')
    with open(filepath, mode='w', encoding=encoding, newline='') as file:
        writer = csv.writer(file, delimiter=delimiter)
        if table.headers:
            writer.writerow(table.headers)
        for row in table.rows:
            csv_row = []
            for cell in row:
                if cell is None:
                    csv_row.append('')
                else:
                    csv_row.append(cell)
            writer.writerow(csv_row)
