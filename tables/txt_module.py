from tables_operations import Table

def save_table(table, filepath, encoding='utf-8'):
    if not isinstance(table, Table):
        raise TypeError("Ожидался объект класса Table.")
    if not table.headers and not table.rows:
        raise ValueError("Нельзя сохранить пустую таблицу в текстовый файл.")
    with open(filepath, mode='w', encoding=encoding) as file:
        if table.headers:
            file.write(" ".join(map(str, table.headers)) + "\n")
        for row in table.rows:
            file.write(" ".join(map(str, row)) + "\n")
