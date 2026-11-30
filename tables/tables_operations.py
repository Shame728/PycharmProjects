import copy


class Table:
    def __init__(self, headers=None, rows=None, col_types=None):
        self.headers = list(headers) if headers is not None else []
        self.rows = list(rows) if rows is not None else []

        col_count = (len(self.headers) if self.headers else (len(self.rows[0])) if self.rows else 0)

        if col_types is not None:
            self.col_types = dict(col_types)
        else:
            self.col_types = {i: str for i in range(col_count)}

    def get_rows_by_number(self, start, stop=None, copy_table=False):
        if stop is None:
            selected_rows = [self.rows[start - 1]]
        else:
            selected_rows = self.rows[start - 1:stop - 1]

        if copy_table:
            return Table(
                headers=copy.deepcopy(self.headers),
                rows=copy.deepcopy(selected_rows),
                col_types=copy.deepcopy(self.col_types)
            )
        else:
            return Table(
                headers=self.headers,
                rows=selected_rows,
                col_types=self.col_types
            )

    def get_rows_by_index(self, *args, copy_table=False):
        selected_rows = [row for row in self.rows if row and row[0] in args]
        if copy_table:
            return Table(
                headers=copy.deepcopy(self.headers),
                rows=copy.deepcopy(selected_rows),
                col_types=copy.deepcopy(self.col_types)
            )
        else:
            return Table(
                headers=self.headers,
                rows=selected_rows,
                col_types=self.col_types
            )
    def get_column_types(self, by_number=True):
        if by_number:
            return dict(self.col_types)
        return {self.headers[idx]: c_type for idx, c_type in self.col_types.items()}

