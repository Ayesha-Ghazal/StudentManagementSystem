import pyodbc

connection = pyodbc.connect(
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=DESKTOP-LS1M4HB\\SQLEXPRESS;"
    "DATABASE=StudentDB;"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)

print("SQL Server Connected Successfully!")

connection.close()