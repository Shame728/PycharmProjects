import copy
from datetime import datetime


class Table:
    def __init__(self, headers=None, rows=None, column_types=None):
        if headers is not None:
            self.headers = headers
        else:
            self.headers = []

        if rows is not None:
            self.rows = rows
        else:
            self.rows = []

        if self.headers:
            col_count = len(self.headers)
        elif self.rows:
            col_count = len(self.rows[0])
        else:
            col_count = 0

        for row in self.rows:
            if len(row) > col_count:
                col_count = len(row)

        for row in self.rows:
            while len(row) < col_count:
                row.append(None)

        if column_types is not None:
            self.column_types = column_types
        else:
            self.column_types = {i: str for i in range(col_count)}

    def get_rows_by_number(self, start, stop=None, copy_table=False):
        if not isinstance(start, int):
            raise TypeError('номер строки start должен быть целым числом')

        if stop is not None and not isinstance(stop, int):
            raise TypeError('номер строки stop должен быть целым числом')

        if start < 0 or start >= len(self.rows):
            raise IndexError('начальный номер строки start выходит за пределы таблицы')

        if stop is not None:
            if stop < start or stop > len(self.rows):
                raise IndexError('конечный номер строки stop задан неверно')

        if stop is None:
            selected_rows = [self.rows[start]]
        else:
            selected_rows = self.rows[start:stop]
        if copy_table:
            return Table(copy.deepcopy(self.headers), copy.deepcopy(selected_rows), copy.deepcopy(self.column_types))
        return Table(self.headers, selected_rows, self.column_types)

    def get_rows_by_index(self, *vals, copy_table=False):
        if not vals:
            raise ValueError('необходимо передать хотя бы одно значение для поиска по индексу')
        col_type = self.column_types.get(0, str)
        selected_rows = []
        for row in self.rows:
            if not row:
                continue
            val = row[0]
            if val is None:
                typed_val = None
            elif col_type is datetime and isinstance(val, str):
                typed_val = datetime.fromisoformat(val)
            else:
                if not isinstance(val, col_type):
                    typed_val = col_type(val)
                else:
                    typed_val = val
            if typed_val in vals:
                selected_rows.append(row)

        if not selected_rows:
            vals_str = ', '.join(map(str, vals))
            raise ValueError(f'строки со значениями {vals_str} в первом столбце не найдены')

        if copy_table:
            return Table(copy.deepcopy(self.headers), copy.deepcopy(selected_rows), copy.deepcopy(self.column_types))
        return Table(self.headers, selected_rows, self.column_types)

    def get_column_types(self, by_number=True):
        if not by_number and not self.headers:
            raise ValueError('в таблице отсутствуют заголовки')
        if by_number:
            return dict(self.column_types)

        result = {}
        for idx, col_type in self.column_types.items():
            if idx < len(self.headers):
                col_name = self.headers[idx]
                result[col_name] = col_type
        return result

    def set_column_types(self, types_dict, by_number=True):
        if not isinstance(types_dict, dict):
            raise TypeError('types_dict должен быть словарем')
        allowed_types = [int, float, bool, str, datetime]
        for num, col_type in types_dict.items():
            if col_type not in allowed_types:
                raise ValueError(f'недопустимый тип {col_type}')
            if by_number:
                if not isinstance(num, int) or isinstance(num, bool) or num < 0 or num >= len(self.column_types):
                    raise IndexError(f'индекс столбца {num} вне диапазона')
                idx = num
            else:
                if num not in self.headers:
                    raise ValueError(f'столбец {num} не найден в заголовках')
                idx = self.headers.index(num)

            for row in self.rows:
                val = row[idx]
                if val is None:
                    continue
                if col_type is bool and isinstance(val, str):
                    if val.lower() not in ('true', '1', 'false', '0'):
                        raise ValueError(f'значение {val} нельзя привести к типу bool')
                elif col_type is datetime:
                    if isinstance(val, str):
                        datetime.fromisoformat(val)
                    elif not isinstance(val, datetime):
                        raise ValueError(f'значение {val} нельзя привести к типу datetime')
                else:
                    col_type(val)

            self.column_types[idx] = col_type

    def auto_detect_column_types(self):
        if not self.rows:
            raise ValueError('нельзя автоматически определить типы столбцов, в таблице нет строк')

        for idx in range(len(self.column_types)):
            values = [row[idx] for row in self.rows if row[idx] is not None]
            if not values:
                self.column_types[idx] = str
                continue

            is_bool = True
            for val in values:
                if isinstance(val, bool):
                    continue
                if isinstance(val, str) and val.lower() in ('true', 'false'):
                    continue
                is_bool = False
                break
            if is_bool:
                self.column_types[idx] = bool
                continue

            is_int = True
            for val in values:
                if isinstance(val, bool):
                    is_int = False
                    break
                try:
                    int(val)
                except (ValueError, TypeError):
                    is_int = False
                    break
            if is_int:
                self.column_types[idx] = int
                continue


            is_float = True
            for val in values:
                if isinstance(val, bool):
                    is_float = False
                    break
                try:
                    float(val)
                except (ValueError, TypeError):
                    is_float = False
                    break
            if is_float:
                self.column_types[idx] = float
                continue

            is_datetime = True
            for val in values:
                if isinstance(val, datetime):
                    continue
                if isinstance(val, str):
                    try:
                        datetime.fromisoformat(val)
                        continue
                    except ValueError:
                        pass
                is_datetime = False
                break
            if is_datetime:
                self.column_types[idx] = datetime
                continue

            self.column_types[idx] = str

        return self.get_column_types(by_number=True)

    def get_values(self, column: int | str = 0):
        if isinstance(column, int) and not isinstance(column, bool):
            if column < 0 or column >= len(self.column_types):
                raise IndexError(f'индекс столбца {column} вне диапазона')
            idx = column
        elif isinstance(column, str):
            if column not in self.headers:
                raise ValueError(f'нет столбца {column}')
            idx = self.headers.index(column)
        else:
            raise TypeError('столбец должен задаваться целым числом или строкой')

        target_type = self.column_types.get(idx, str)
        result = []
        for row in self.rows:
            val = row[idx]
            if val is None:
                result.append(None)
            elif target_type is bool and isinstance(val, str):
                low_val = val.lower()
                if low_val in ('true', '1'):
                    result.append(True)
                elif low_val in ('false', '0'):
                    result.append(False)
                else:
                    raise ValueError(f'невозможно привести {val} к типу bool')
            elif target_type is datetime:
                if isinstance(val, datetime):
                    result.append(val)
                elif isinstance(val, str):
                    result.append(datetime.fromisoformat(val))
                else:
                    raise ValueError(f'невозможно привести {val} к типу datetime')
            else:
                result.append(target_type(val))
        return result

    def get_value(self, column: int | str = 0):
        if len(self.rows) != 1:
            raise ValueError('get_value применима только к таблице из одной строки')
        return self.get_values(column)[0]

    def set_values(self, values, column: int | str = 0):
        if len(values) != len(self.rows):
            raise ValueError('количество переданных значений не совпадает с количеством строк в таблице')
        if isinstance(column, int) and not isinstance(column, bool):
            if column < 0 or column >= len(self.column_types):
                raise IndexError(f'столбец {column} вне диапазона')
            idx = column
        elif isinstance(column, str):
            if column not in self.headers:
                raise ValueError(f'столбец "{column}" не найден')
            idx = self.headers.index(column)
        else:
            raise TypeError('столбец должен задаваться int или str')

        target_type = self.column_types.get(idx, str)
        for row, val in zip(self.rows, values):
            if val is None:
                row[idx] = None
            elif target_type is bool and isinstance(val, str):
                low_val = val.lower()
                if low_val in ('true', '1'):
                    row[idx] = True
                elif low_val in ('false', '0'):
                    row[idx] = False
                else:
                    raise ValueError(f'невозможно привести {val} к типу bool')
            elif target_type is datetime:
                if isinstance(val, datetime):
                    row[idx] = val
                elif isinstance(val, str):
                    row[idx] = datetime.fromisoformat(val)
                else:
                    raise ValueError(f'невозможно привести {val} к типу datetime')
            else:
                row[idx] = target_type(val)

    def set_value(self, value, column: int | str = 0):
        if len(self.rows) != 1:
            raise ValueError('set_value применима только к таблице из одной строки')
        self.set_values([value], column)

    def print_table(self):
        if not self.headers and not self.rows:
            raise ValueError('Передана пустая таблица')
        if self.headers:
            print(" ".join(map(str, self.headers)))
        for row in self.rows:
            print(" ".join(map(str, row)))

