

import time
import csv
import pymysql
# import pandas as pd
from tqdm import tqdm
from pathlib import Path

DB_CONFIG = {
    'host': '127.0.0.1',
    'port': 3306,
    'user': 'devuser',
    'password': 'devpass',
    'database': 'movies',
    'charset': 'utf8mb4'
}

data_table_map = {
    "01-movies": "movies",
    "02-links": "links",
    "03-ratings": "ratings",
    "04-tags": "tags"
}


def read_csv_file(file_path):
    all_data = []
    with open(file_path, 'rt', encoding='utf-8') as f_csv:
        csv_reader = csv.DictReader(f_csv)
        for row in csv_reader:
            # print(row)
            all_data.append(row)
            # break
    return all_data


def main():
    conn = pymysql.connect(**DB_CONFIG)
    movie_file_path = Path("/home/xy/下载/ml-32m")
    csv_files = sorted(movie_file_path.glob("*.csv"))
    # print(csv_files)
    for item in csv_files:
        print(item.stem)
        table_name = data_table_map.get(item.stem, "")
        print(table_name)
        all_data = read_csv_file(item)
        if table_name == "movies":
            try:
                with conn.cursor() as cursor:
                    for one_set in tqdm(all_data):
                        # print(one_set)
                        cursor.execute("""
                            INSERT INTO movies (movieId, title, genres)
                            VALUES (%s,%s,%s)
                        """, (one_set.get("movieId", ""),one_set.get("title", ""), one_set.get("genres", "")))
                        # break
                conn.commit()
            except Exception as e:
                print(f"数据表写入数据报错: {table_name} ...")
                print(e)

        if table_name == "links":
            try:
                with conn.cursor() as cursor:
                    for one_set in tqdm(all_data):
                        # print(one_set)
                        imdbId = one_set.get("imdbId", None) if one_set.get("imdbId", None).strip() != '' else None
                        tmdbId = one_set.get("tmdbId", None) if one_set.get("tmdbId", None).strip() != '' else None
                        cursor.execute("""
                            INSERT INTO links (movieId, imdbId, tmdbId)
                            VALUES (%s,%s,%s)
                        """, (one_set.get("movieId", ""),imdbId,tmdbId))
                        # break
                conn.commit()
            except Exception as e:
                print(f"数据表写入数据报错: {table_name} ...")
                print(e)


        if table_name == "ratings":
            try:
                with conn.cursor() as cursor:
                    for one_set in tqdm(all_data):
                        # print(one_set)
                        cursor.execute("""
                            INSERT INTO ratings (userId, movieId, rating, created_at)
                            VALUES (%s,%s,%s,FROM_UNIXTIME(%s))
                        """, (one_set.get("userId", ""),one_set.get("movieId", ""), one_set.get("rating", ""),one_set.get("timestamp", "")))
                        # break
                conn.commit()
            except Exception as e:
                print(f"数据表写入数据报错: {table_name} ...")
                print(e)


        if table_name == "tags":
            try:
                with conn.cursor() as cursor:
                    for one_set in tqdm(all_data):
                        # print(one_set)
                        cursor.execute("""
                            INSERT INTO tags (userId, movieId, tag, created_at)
                            VALUES (%s,%s,%s,FROM_UNIXTIME(%s))
                        """, (one_set.get("userId", ""),one_set.get("movieId", ""), one_set.get("tag", ""),one_set.get("timestamp", "")))
                        # break
                conn.commit()
            except Exception as e:
                print(f"数据表写入数据报错: {table_name} ...")
                print(e)


if __name__ == '__main__':
    start_time = time.time()
    main()
    print("电影数据导入成功......")
    print(f"cost time: {(time.time() - start_time):.2f} s......")

