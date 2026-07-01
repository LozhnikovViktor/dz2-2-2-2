import re
import os


def extract_dates_from_log(file_path: str) -> list:

    date_pattern = r'\b\d{4}-(?:0[1-9]|1[0-2])-(?:0[1-9]|[12]\d|3[01])\b'

    dates = []


    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
            # Поиск всех совпадений в содержимом файла
            dates = re.findall(date_pattern, content)
    except FileNotFoundError:
        print(f"Ошибка: файл '{file_path}' не найден")
    except IOError as e:
        print(f"Ошибка чтения файла: {e}")

    return dates


def create_sample_log(file_path: str) -> None:

    sample_content = """[2024-04-25 10:15:30] INFO: System started.
[25.04.2024] Old format date, should be ignored.
[2024-04-26 14:00:00] ERROR: Disk space low.
Some random text without dates.
[2025-12-31] New Year event scheduled.
"""
    with open(file_path, 'w', encoding='utf-8') as file:
        file.write(sample_content)
    print(f"Создан тестовый файл: {file_path}\n")



if __name__ == "__main__":
    log_file = "server.log"


    create_sample_log(log_file)


    found_dates = extract_dates_from_log(log_file)


    print(f"Найденные даты: {found_dates}")