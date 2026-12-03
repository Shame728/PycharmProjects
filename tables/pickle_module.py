import pickle
import os
from tables_operations import Table

def load_table(filepath):
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Файл '{filepath}' не найден.")
    with open(filepath, mode='rb') as file:
        table = pickle.load(file)
    if not isinstance(table, Table):
        raise TypeError("Загруженный из pickle объект не является таблицей Table.")
    return table

def save_table(table, filepath):
    if not isinstance(table, Table):
        raise TypeError("Ожидался объект класса Table.")
    with open(filepath, mode='wb') as file:
        pickle.dump(table, file)
