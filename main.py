import requests
import re
# import openpyxl 
from openpyxl import Workbook
from src.report import Report
from src.finamp import Finamp

report_book = Workbook()

report = Report()
report.get_reports_by_api()
report.filter_by_category('Weekly implementation report')
reports = report.get_reports()

titles = reports[0].keys()

def create_titles(report_sheet):
    row_title = 1
    
    for index, title in enumerate(titles):
        report_sheet.cell(row=row_title, column=index + 1).value = title

def create_report_cell(report_sheet, values):
    row = 2
    
    for index, value in enumerate(values):        
        if isinstance(value, list):
            value = value[0]
        
        report_sheet.cell(row=row, column=index + 1).value = value
              

for report in reports:    
    sheet = report_book.create_sheet(report['serviceName'])
    create_titles(sheet)
    create_report_cell(sheet, report.values())
    
    
report_book.save('andryuschenko_valeriy.xlsx')

# объект для создания сущности в базе данных
# finamp = Finamp()

