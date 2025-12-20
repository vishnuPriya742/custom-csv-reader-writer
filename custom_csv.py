# custom_csv.py
import io

class CustomCsvWriter:
    def __init__(self, file_obj):
        self.file = file_obj

    def _escape_field(self, field):
        """
        Converts a field to a string and handles quoting/escaping.
        """
        field_str = str(field)
        
        # Rule: If data contains comma, quote, or newline, wrap it in quotes.
        # Rule: If data contains a quote, double it (" -> "") to escape it.
        if any(char in field_str for char in [',', '"', '\n', '\r']):
            field_str = field_str.replace('"', '""')  # Escape existing quotes first
            return f'"{field_str}"'                   # Then wrap in quotes
        
        return field_str

    def writerow(self, row):
        """
        Writes a single row (list of items) to the file.
        """
        # 1. Process every item in the list
        processed_row = [self._escape_field(item) for item in row]
        
        # 2. Join them with commas and add a newline at the end
        line = ",".join(processed_row) + "\n"
        self.file.write(line)

    def writerows(self, rows):
        """
        Writes a list of rows.
        """
        for row in rows:
            self.writerow(row)
# ... (Your CustomCsvWriter class is above here) ...

class CustomCsvReader:
    def __init__(self, file_obj):
        self.file = file_obj
        self._generator = self._parse_csv()

    def __iter__(self):
        return self

    def __next__(self):
        return next(self._generator)

    def _parse_csv(self):
        current_row = []
        current_field = []
        in_quotes = False
        
        while True:
            char = self.file.read(1)
            
            # End of File logic
            if not char:
                if current_field or current_row:
                    current_row.append("".join(current_field))
                    yield current_row
                break

            # Inside Quotes logic
            if in_quotes:
                if char == '"':
                    next_char = self.file.read(1)
                    if next_char == '"':
                        current_field.append('"') # It was an escaped quote
                    else:
                        in_quotes = False # Closing quote found
                        # Handle the character immediately following the quote
                        if next_char == ',':
                            current_row.append("".join(current_field))
                            current_field = []
                        elif next_char == '\n':
                            current_row.append("".join(current_field))
                            yield current_row
                            current_row = []
                            current_field = []
                else:
                    current_field.append(char)
            
            # Outside Quotes logic
            else:
                if char == '"':
                    in_quotes = True
                elif char == ',':
                    current_row.append("".join(current_field))
                    current_field = []
                elif char == '\n':
                    current_row.append("".join(current_field))
                    yield current_row
                    current_row = []
                    current_field = []
                elif char == '\r':
                    continue
                else:
                    current_field.append(char)