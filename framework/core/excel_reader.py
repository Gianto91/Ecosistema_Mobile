import openpyxl

class ExcelReader:
    @staticmethod
    def get_sheet_names(file_path):
        try:
            workbook = openpyxl.load_workbook(file_path, read_only=True)
            sheet_names = list(workbook.sheetnames)
            workbook.close()
            return sheet_names
        except Exception as e:
            print(f"Error leyendo hojas del Excel: {e}")
            return []

    @staticmethod
    def get_data(file_path, sheet_name="Hoja1"):
        try:
            workbook = openpyxl.load_workbook(file_path)
            sheet = workbook[sheet_name]
            
            # Obtenemos los nombres de las cabeceras (primera fila)
            headers = [cell.value for cell in sheet[1]]
            data = []

            # Iteramos desde la segunda fila
            for row in sheet.iter_rows(min_row=2, values_only=True):
                # Ignorar filas completamente vacías
                if all(cell is None for cell in row):
                    continue
                # Creamos un diccionario vinculando cabecera con valor
                row_data = dict(zip(headers, row))
                data.append(row_data)

            workbook.close()
            return data
        except Exception as e:
            print(f"Error leyendo el Excel: {e}")
            return []