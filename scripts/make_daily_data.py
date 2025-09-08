from pathlib import Path
from datetime import datetime as dt
from datetime import timedelta
from typing import List


DATA_BASE_DIR = Path('./data/ml-10M100K')
MOVIES_PATH = DATA_BASE_DIR / 'movies.dat'
RATINGS_PATH = DATA_BASE_DIR / 'ratings.dat'

RATINGS_DAILY_PATH = Path('./data/daily_data')

print(MOVIES_PATH, RATINGS_PATH)

def arrange_ratings_by_date(file_path: Path) -> None:
    '''Передаем путь к файлу и разбиваем файл на рейтинги по дням
       UserID::MovieID::Rating::Timestamp - колонки

       CSV на выходе имеет структуру:
       LineNo,UserID,MovieID,Rating
    '''
    with open(file_path, newline='') as file_to_read:
        for i in range(5):
            day_file: dt = dt.now().date() + timedelta(days=i)
            file_to_write_path: Path = RATINGS_DAILY_PATH / f'ratings-{day_file}.csv'
            print(file_to_write_path)

            with open(file_to_write_path, 'w', newline='') as file_to_write:
                print('lineNo', 'UserID', 'MovieID', 'Rating', sep=',', file=file_to_write)

                for j, row in enumerate(file_to_read):
                    userID, movieID, rating, _ = row.strip().split('::')
                    print(j, userID, movieID, rating, sep=',', file=file_to_write)

                    if j == 2_000_000:
                        break

if __name__ == '__main__':
    arrange_ratings_by_date(RATINGS_PATH)
     