import gspread
from oauth2client.service_account import ServiceAccountCredentials

def save_metadata(data):
    scope = ["https://spreadsheets.google.com/feeds"]
    creds = ServiceAccountCredentials.from_json_keyfile_name("creds.json", scope)
    client = gspread.authorize(creds)

    sheet = client.open("ResumeData").sheet1
    sheet.append_row([str(data)])