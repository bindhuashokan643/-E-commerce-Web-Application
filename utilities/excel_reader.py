from openpyxl import load_workbook



class ExcelReader:



    @staticmethod
    def get_data(path, sheet):
        wb = load_workbook(path)

        ws=wb[sheet]
        rows =[]
        for row in ws.iter_rows(min_row=2,max_col=3,values_only=True):
            rows.append(row)
        return rows

