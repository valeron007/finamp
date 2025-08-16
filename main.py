import requests
import re
# import openpyxl 
from openpyxl import Workbook
from src.report import Report
from src.finamp import Finamp

# token = "eyJhbGciOiJFUzI1NiIsImtpZCI6IjIwMjUwMjE3djEiLCJ0eXAiOiJKV1QifQ.eyJlbnQiOjEsImV4cCI6MTc1ODMyMTc4MywiaWQiOiIwMTk1Yjg0Yy05Y2M0LTcyNmMtYTZiMC0zMGQyNzE0MmM0OGIiLCJpaWQiOjEyNjAzNzE5LCJvaWQiOjEyODc5MiwicyI6MTA3Mzc0NjAyMCwic2lkIjoiZDJmZTQ5NTctNjM2Yy00MmMwLWEzMDItYjUzOTI5MGEwZDFlIiwidCI6ZmFsc2UsInVpZCI6MTI2MDM3MTl9.-XTA__Q8kRAxNaRw-yoKEITVTMCrOEJVD1M6U0P8TS7dsKV55mJb31VDmfcJR0KpAdCoqjv47mlJ6dtDBXr5Uw"
# api_url = "https://documents-api.wildberries.ru/api/v1/documents/list"
# api_cat = "https://documents-api.wildberries.ru/api/v1/category/list"

# headersAuth = {
#     'Authorization': 'Bearer '+ token,
# }

# params = {'category': 'Weekly implementation report'}
# # filter = 'category="Weekly implementation report"'
# payload = {'category':'Offsetting act'}

# response = requests.get(api_url, headers=headersAuth)

# # response = requests.head(api_url, headers=headersAuth)
# data = response.json()['data']['documents']
# print(len(data))
# category = 'Weekly implementation report'
# result = list(filter(lambda document: document['category'] == category, data))
# print(len(result))

# report = Report()
# report.get_reports_by_api()
# report.filter_by_category('Weekly implementation report')
# reports = report.get_reports()

# print(reports)
# with open("category.json", "w") as f:
#     f.write(str(response.json()))

# report_book = Workbook()

# titles = reports[0].keys()

# def create_titles(report_sheet):
#     row_title = 1
    
#     for index, title in enumerate(titles):
#         report_sheet.cell(row=row_title, column=index + 1).value = title

# def create_report_cell(report_sheet, values):
#     row = 2
    
#     for index, value in enumerate(values):        
#         if isinstance(value, list):
#             value = value[0]
        
#         report_sheet.cell(row=row, column=index + 1).value = value
              

# for report in reports:    
#     sheet = report_book.create_sheet(report['serviceName'])
#     create_titles(sheet)
#     create_report_cell(sheet, report.values())
    
    
# report_book.save('andryuschenko_valeriy.xlsx')

finamp = Finamp()



