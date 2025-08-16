import requests

class Report:
    
    def __init__(self):
        self.__url = 'https://documents-api.wildberries.ru/api/v1/documents/list'
        self.__token = 'eyJhbGciOiJFUzI1NiIsImtpZCI6IjIwMjUwMjE3djEiLCJ0eXAiOiJKV1QifQ.eyJlbnQiOjEsImV4cCI6MTc1ODMyMTc4MywiaWQiOiIwMTk1Yjg0Yy05Y2M0LTcyNmMtYTZiMC0zMGQyNzE0MmM0OGIiLCJpaWQiOjEyNjAzNzE5LCJvaWQiOjEyODc5MiwicyI6MTA3Mzc0NjAyMCwic2lkIjoiZDJmZTQ5NTctNjM2Yy00MmMwLWEzMDItYjUzOTI5MGEwZDFlIiwidCI6ZmFsc2UsInVpZCI6MTI2MDM3MTl9.-XTA__Q8kRAxNaRw-yoKEITVTMCrOEJVD1M6U0P8TS7dsKV55mJb31VDmfcJR0KpAdCoqjv47mlJ6dtDBXr5Uw'
        
    def get_reports_by_api(self):
        headersAuth = {
            'Authorization': 'Bearer '+ self.__token,
        }
        
        response = requests.get(self.__url, headers=headersAuth)        
        self.__reports = response.json()['data']['documents']        
        
    def set_token(self, token):
        self.__token = token
    
    def filter_by_category(self, category):
        self.__reports = list(filter(lambda document: document['category'] == category, self.__reports))
    
    def filter_by_numbers(self):
        pass
    
    def get_reports(self):
        return self.__reports
    
    