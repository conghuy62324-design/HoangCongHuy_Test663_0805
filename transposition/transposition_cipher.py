import math


class TranspositionCipher:
    def encrypt(self, text, key):
        self._validate_key(key)
        if not text:
            return ""

        columns = [""] * key
        for column_index in range(key):
            pointer = column_index
            while pointer < len(text):
                columns[column_index] += text[pointer]
                pointer += key

        return "".join(columns)

    def decrypt(self, text, key):
        self._validate_key(key)
        if not text:
            return ""

        num_columns = math.ceil(len(text) / key)
        num_rows = key
        shaded_boxes = (num_columns * num_rows) - len(text)

        plaintext_columns = [""] * num_columns
        column = 0
        row = 0

        for symbol in text:
            plaintext_columns[column] += symbol
            column += 1

            if column == num_columns or (
                column == num_columns - 1 and row >= num_rows - shaded_boxes
            ):
                column = 0
                row += 1

        return "".join(plaintext_columns)

    def _validate_key(self, key):
        if not isinstance(key, int) or key <= 0:
            raise ValueError("Key must be a positive integer.")
