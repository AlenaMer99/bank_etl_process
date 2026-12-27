from decimal import Decimal
from datetime import datetime

def transform_data(data,config):

    transformed = []

    for row in data:
        new_row = {}

        for k,v in row.items():
            k = k.lower()

            if v == "":
                v = None
            elif k in config["int_columns"]:
                v = int(v)
            elif k in config["decimal_columns"]:
                v = Decimal(v)
            elif k in config["date_columns"]:
                v = datetime.strptime(v, config["date_format"]).date()

            new_row[k] = v
        transformed.append(new_row)

    return transformed


if __name__ == "__main__":
    from extract import extract_csv
    from config import TABLES

    for table_name, config in TABLES.items():

        data = extract_csv(
            config["file_path"],
            config["encoding"],
            config["delimiter"]
        )

        result = transform_data(data, config)

        print(table_name)
        print(result[0])
        print(len(result))
        print()
        




      
