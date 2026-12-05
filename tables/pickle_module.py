import base64
import pickle
import os
from tables_operations import Table

def load_table(*filepaths, auto_types=False):
    if not filepaths:
        raise ValueError('Необходимо передать путь к файлу pickle.')

    base_headers = None
    base_types = None
    all_rows = []


    for filepath in filepaths:
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"Файл '{filepath}' не найден.")
        with open(filepath, mode='rb') as file:
            table = pickle.load(file)
        if not isinstance(table, Table):
            raise TypeError("Загруженный из pickle объект не является таблицей Table.")

        if base_headers is None:
            base_headers = list(table.headers)
            base_types = dict(table.column_types)
        else:
            if table.headers != base_headers or len(table.column_types) != len(base_types):
                raise ValueError(
                    f"Несоответствие структуры столбцов в файле '{filepath}': "
                    f"ожидались столбцы {base_headers}, получены {table.headers}."
                )
            if table.column_types != base_types:
                raise ValueError(
                    f"Несоответствие типов столбцов в файле '{filepath}': "
                    f"ожидались типы {base_types}, получены {table.column_types}."
                )

            all_rows.extend(table.rows)

            return Table(base_headers, all_rows, base_types)
    table = Table(base_headers, all_rows, base_types)
    if auto_types and table.rows:
        table.auto_detect_column_types()
    return table


def save_table(table, filepath):
    if not isinstance(table, Table):
        raise TypeError("Ожидался объект класса Table.")
    with open(filepath, mode='wb') as file:
        pickle.dump(table, file)
