import csv


def extract_csv(file_path,encoding="utf-8", delimiter=";"):
    try:
        with open(file_path, "r", encoding=encoding, newline="") as file:
        
            reader = csv.DictReader(file,delimiter=delimiter)

            file_data = []

            for row in reader:

                file_data.append({k.lower(): v for k, v in row.items()})


    except FileNotFoundError:
        print(f"Файл не найден: {file_path}")
        raise

    except PermissionError:
        print(f"Нет прав на чтение файла: {file_path}")
        raise

    except UnicodeDecodeError:
        print(f"Ошибка кодировки файла: {file_path}")
        raise

    except csv.Error:
        print(f"Ошибка чтения CSV: {file_path}")
        raise

    except OSError:
        print(f"Ошибка файловой системы: {file_path}")
        raise

    except Exception as e:
        print(e)
        raise

    finally:
        if file is not None:
            file.close()


    return file_data


if __name__ == "__main__":
    data = extract_csv("data/ft_balance_f.csv")
    print(data[0])
    print(len(data))