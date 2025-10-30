
from openpyxl.reader.excel import load_workbook

class WebData:

    def __init__(self):
        self.url = "https://www.saucedemo.com/"
        self.dashboardURL = "https://www.saucedemo.com/inventory.html"
        # self.username = "standard_user"
        # self.password = "secret_sauce"

        self.fileName = "Datas/data.xlsx"
        self.sheetName = "Sheet1"
        self.workbook = load_workbook(self.fileName)
        self.sheet = self.workbook[self.sheetName]


    def rowCount(self):
        return self.sheet.max_row



    def readData(self,row, column):
        return self.sheet.cell(row=row,column=column).value

    def writeData(self, row, column, data):
        self.sheet.cell(row,column).value = data
        self.workbook.save(self.fileName)









