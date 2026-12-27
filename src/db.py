import os
from dotenv import load_dotenv
import psycopg
from load import load_upsert
from extract import extract_csv


def get_connection():

    #формирование словаря параметров#
    load_dotenv()
    mapping = {
        "dbname": "DB_NAME",
        "host": "DB_HOST",
        "port": "DB_PORT",
        #"user": "DB_USER",
       # "password": "DB_PASSWORD",
    }

    db_config = {}

    for k, v in mapping.items():
        db_config[k] = os.getenv(v)
    # установка соединения#
    connection = psycopg.connect(**db_config,user="postgres", password="161199")
    return connection


if __name__ == "__main__":
    connection = get_connection()
    print("Подключение успешно")
    cursor = connection.cursor()
    cursor.execute("SELECT current_database() UNION ALL SELECT current_database();") 
    result = cursor.fetchone()
    print(result)
    cursor.close()
    

    load_upsert(connection,"ft_balance_f",extract_csv("data/ft_balance_f.csv"),["on_date","account_rk"])
    connection.close()