import os

from google.oauth2 import service_account
from googleapiclient.discovery import build
from dotenv import load_dotenv

load_dotenv()

SERVICE_ACCOUNT_FILE = os.getenv("SERVICE_ACCOUNT_FILE")
SPREADSHEET_ID = os.getenv("SPREADSHEET_ID")
SHEET_NAME = os.getenv("SHEET_NAME")


def get_spreadsheet_data():
    """Fetch spreadsheet data using service account"""
    # Define the scopes
    SCOPES = ['https://www.googleapis.com/auth/spreadsheets.readonly']

    # Authenticate using service account
    credentials = service_account.Credentials.from_service_account_file(
        SERVICE_ACCOUNT_FILE,
        scopes=SCOPES
    )

    # Build the service with credentials
    service = build('sheets', 'v4', credentials=credentials)

    all_rows = service.spreadsheets().values().get(
        spreadsheetId=SPREADSHEET_ID,
        range=SHEET_NAME
    ).execute()['values']

    headers = all_rows[0]
    return all_rows, headers


def add_row_to_spreadsheet(row_data):
    """Add a new row to the spreadsheet

    Args:
        row_data (list): List of values to add as a new row
    """
    # Define the scopes (needs write permission)
    SCOPES = ['https://www.googleapis.com/auth/spreadsheets']

    # Authenticate using service account
    credentials = service_account.Credentials.from_service_account_file(
        SERVICE_ACCOUNT_FILE,
        scopes=SCOPES
    )

    # Build the service with credentials
    service = build('sheets', 'v4', credentials=credentials)

    # Prepare the data
    body = {
        'values': [row_data]
    }

    # Append the row
    result = service.spreadsheets().values().append(
        spreadsheetId=SPREADSHEET_ID,
        range=SHEET_NAME,
        valueInputOption='RAW',
        body=body
    ).execute()

    print(f"Added row: {row_data}")
    print(f"Updated cells: {result.get('updates').get('updatedCells')}")
    return result


def edit_row_in_spreadsheet(row_number, row_data):
    """Edit an existing row in the spreadsheet

    Args:
        row_number (int): Row number to edit (1-indexed, where 1 is the header)
        row_data (list): List of values to replace the row with
    """
    # Define the scopes (needs write permission)
    SCOPES = ['https://www.googleapis.com/auth/spreadsheets']

    # Authenticate using service account
    credentials = service_account.Credentials.from_service_account_file(
        SERVICE_ACCOUNT_FILE,
        scopes=SCOPES
    )

    # Build the service with credentials
    service = build('sheets', 'v4', credentials=credentials)

    # Define the range for the specific row
    range_name = f"{SHEET_NAME}!A{row_number}:{chr(64 + len(row_data))}{row_number}"

    # Prepare the data
    body = {
        'values': [row_data]
    }

    # Update the row
    result = service.spreadsheets().values().update(
        spreadsheetId=SPREADSHEET_ID,
        range=range_name,
        valueInputOption='RAW',
        body=body
    ).execute()

    print(f"Edited row {row_number}: {row_data}")
    print(f"Updated cells: {result.get('updatedCells')}")
    return result



# Example usage
all_rows, headers = get_spreadsheet_data()
print(all_rows)

# Edit an entire row (row 2, which is the first data row after headers)
edited_row = ["NewValue1", "NewValue2", "NewValue3"]
edit_row_in_spreadsheet(2, edited_row)

