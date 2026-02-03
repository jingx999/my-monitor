import json
import time
import pymysql
from pathlib import Path
from tqdm import tqdm


DB_CONFIG = {
    'host': '127.0.0.1',
    'port': 3306,
    'user': 'devuser',
    'password': 'devpass',
    'database': 'china_areas',
    'charset': 'utf8mb4'
}

db_data_map = {
    "01-provinces": "province",
    "02-cities": "city",
    "03-areas": "county",
    "04-streets": "town",
    "05-villages": "village"
}

def main():
    """
    main
    """
    conn = pymysql.connect(**DB_CONFIG)

    old_data_path = Path("/home/xy/下载/Administrative-divisions-of-China-2.7.0/dist")
    json_files = sorted(old_data_path.glob('*.json'))
    for item in json_files:
        # print(item.stem)
        table_name = db_data_map.get(item.stem)
        print(table_name)
        with open(item, 'rt', encoding='utf-8') as f_json:
            one_json_data = json.load(f_json)
        if table_name == "province":
            try:
                with conn.cursor() as cursor:
                    for one_set in tqdm(one_json_data):
                        # print(one_set)
                        cursor.execute("""
                            INSERT INTO province (code,name)
                            VALUES (%s,%s)
                        """, (one_set.get("code", ""),one_set.get("name", "")))
                        # break
                conn.commit()
            except Exception as e:
                print(f"数据表写入数据报错: {table_name} ...")
                print(e)

        if table_name == "city":
            try:
                with conn.cursor() as cursor:
                    for one_set in tqdm(one_json_data):
                        # print(one_set)
                        cursor.execute("""
                            INSERT INTO city (code,name,province_code)
                            VALUES (%s,%s,%s)
                        """, (one_set.get("code", ""),one_set.get("name", ""),one_set.get("provinceCode", "")))
                        # break
                conn.commit()
            except Exception as e:
                print(f"数据表写入数据报错: {table_name} ...")
                print(e)

        if table_name == "county":
            try:
                with conn.cursor() as cursor:
                    for one_set in tqdm(one_json_data):
                        # print(one_set)
                        cursor.execute("""
                            INSERT INTO county (code,name,city_code,province_code)
                            VALUES (%s,%s,%s,%s)
                        """, (one_set.get("code", ""),one_set.get("name", ""),one_set.get("cityCode", ""),one_set.get("provinceCode", "")))
                        # break
                conn.commit()
            except Exception as e:
                print(f"数据表写入数据报错: {table_name} ...")
                print(e)

        if table_name == "town":
            try:
                with conn.cursor() as cursor:
                    for one_set in tqdm(one_json_data):
                        # print(one_set)
                        cursor.execute("""
                            INSERT INTO town (code,name,county_code,city_code,province_code)
                            VALUES (%s,%s,%s,%s,%s)
                        """, (one_set.get("code", ""),one_set.get("name", ""),one_set.get("areaCode", ""),one_set.get("cityCode", ""),one_set.get("provinceCode", "")))
                        # break
                conn.commit()
            except Exception as e:
                print(f"数据表写入数据报错: {table_name} ...")
                print(e)

        if table_name == "village":
            try:
                with conn.cursor() as cursor:
                    for one_set in tqdm(one_json_data):
                        # print(one_set)
                        cursor.execute("""
                            INSERT INTO village (code,name,town_code,county_code,city_code,province_code)
                            VALUES (%s,%s,%s,%s,%s,%s)
                        """, (one_set.get("code", ""),one_set.get("name", ""),one_set.get("streetCode", ""),one_set.get("areaCode", ""),one_set.get("cityCode", ""),one_set.get("provinceCode", "")))
                        # break
                conn.commit()
            except Exception as e:
                print(f"数据表写入数据报错: {table_name} ...")
                print(e)

    conn.close()


if __name__ == '__main__':
    start_time = time.time()
    main()
    print("中国行政区域数据导入成功......")
    print(f"cost time: {(time.time() - start_time):.2f} s......")

