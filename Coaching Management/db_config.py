import mysql.connector

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="saiel",          # ⚠️ EMPTY for XAMPP
        database="mindseed",
        port=3306              # default XAMPP port
    )
