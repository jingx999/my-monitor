from flask import Flask, request, jsonify
import pymysql
import math
import os


app = Flask(__name__)

# 判断是否在 Docker 环境（可通过环境变量控制）
IS_DOCKER = os.getenv("DOCKER_ENV", "false").lower() == "true"


# 数据库配置
DB_CONFIG = {
    'host': 'db' if IS_DOCKER else '127.0.0.1',
    'port': 3306,
    'user': 'devuser',
    'password': 'devpass',
    'charset': 'utf8mb4',
}


def get_db_connection(db_name):
    """
    获取指定数据库的链接
    """
    conn = pymysql.connect(**DB_CONFIG,  database=db_name)
    return conn


# 获取所有省份
@app.route('/api/provinces', methods=['GET'])
def get_provices():
    q = request.args.get('q', '').strip()
    conn = get_db_connection('china_areas')
    try:
        with conn.cursor() as cursor:
            if q:
                cursor.execute("SELECT code, name FROM province WHERE name LIKE %s", (f"%{q}%"))
            else:
                cursor.execute("""
                    SELECT code, name FROM province
                """)
            data = cursor.fetchall()
            return jsonify(data)
    except Exception as e:
        return jsonify(f"访问数据库报错: {e}")
    finally:
        conn.close()

# 获取某一个省下面的市
@app.route('/api/cities', methods=['GET'])
def get_cities():
    parent_id = request.args.get('parent_id', type=int)
    q = request.args.get('q', '').strip()

    if not parent_id:
        return jsonify({"error": "parent_id is required"}), 400
    
    conn = get_db_connection("china_areas")
    try:
        with conn.cursor() as cursor:
            if q:
                cursor.execute("SELECT code, name FROM  city WHERE province_code=%s AND name LIKE %s", (parent_id, f"{q}"))
            else:
                cursor.execute("SELECT code, name FROM city WHERE province_code = %s", (parent_id,))
            data = cursor.fetchall()
        return jsonify(data)
    finally:
        conn.close()


# 获取某市下面的县
@app.route('/api/county', methods=['GET'])
def get_counties():
    parent_id = request.args.get('parent_id', type=int)
    q = request.args.get('q', '').strip()

    if not parent_id:
        return jsonify({"error": "parent_id is required"}), 400
    conn = get_db_connection('china_areas')
    try:
        with conn.cursor() as cursor:
            if q:
                cursor.execute("SELECT code, name FROM county WHERE city_code=%s AND name LIKE %s", (parent_id, f"%{q}%"))
            else:
                cursor.execute("SELECT code, name FROM county WHERE city_code=%s", (parent_id,))
            data = cursor.fetchall()
        return jsonify(data)
    finally:
        conn.close()


# 获取某县下的乡/镇/街道
@app.route('/api/town', methods=['GET'])
def get_town():
    parent_id = request.args.get('parent_id', type=int)
    q = request.args.get('q', '').strip()

    if not parent_id:
        return jsonify({"error": "parent_id is required"}), 400
    
    conn = get_db_connection('china_areas')
    try:
        with conn.cursor() as cursor:
            if q:
                cursor.execute("SELECT code, name FROM town WHERE county_code=%s AND name LIKE %s", (parent_id, f"%{q}%"))
            else:
                cursor.execute("SELECT code, name FROM town WHERE county_code=%s", (parent_id,))
            data = cursor.fetchall()
        return jsonify(data)
    finally:
        conn.close()


# 获取某乡下的村/社区
@app.route('/api/village', methods=['GET'])
def get_village():
    parent_id = request.args.get('parent_id', type=int)
    q = request.args.get('q', '').strip()

    if not parent_id:
        return jsonify({"error": "parent_id is required"}), 400
    
    conn = get_db_connection('china_areas')
    try:
        with conn.cursor() as cursor:
            if q:
                cursor.execute("SELECT code, name FROM village WHERE town_code%s AND name LIKE %s", (parent_id, f"%{q}%"))
            else:
                cursor.execute("SELECT code, name FROM village WHERE town_code=%s", (parent_id,))
            data = cursor.fetchall()
        return jsonify(data)
    finally:
        conn.close()


# 查询电影数据
@app.route('/api/movies', methods=['GET'])
def get_movies():
    # 获取分页参数
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)

    # 安全限制：防止 per_page 过大
    if per_page < 1:
        per_page = 1
    if per_page > 100:
        per_page = 100
    
    offset = (page - 1) * per_page

    # 查询电影总数
    count_sql = "SELECT COUNT(*) AS total FROM movies"
    # 基础查询
    data_sql = """
        SELECT movieId, title, genres
        FROM movies
        LIMIT %s OFFSET %s
    """
    
    try:
        conn = get_db_connection('movies')
        with conn.cursor() as cursor:
            cursor.execute(count_sql)
            total = cursor.fetchone()[0]

            cursor.execute(data_sql, (per_page, offset))
            movies = cursor.fetchall()

            total_pages = math.ceil(total/per_page) if total > 0 else 0

        return jsonify({
            "code": 200,
            "message": "success",
            "data": {
                "page": page,
                "per_page": per_page,
                "total_pages": total_pages,
                "items": movies,
                "total": total
            }
        }), 200
    except Exception as e:
        return jsonify({
            "code": 500,
            "message": f"Database error: {str(e)}",
            "data": None
        }), 500
    finally:
        conn.close()

# 查询指定电影的详细信息
@app.route('/api/movie_info', methods=['GET'])
def get_movie_info():
    movie_id = request.args.get('movie_id', type=int)
    if not movie_id:
        return jsonify({"error": "movie_id is required"}), 400
    
    try:
        conn = get_db_connection('movies')
        with conn.cursor() as cursor:
            cursor.execute("SELECT userId, rating, created_at FROM ratings WHERE movieId = %s", (movie_id))
            ratings = cursor.fetchall()

            cursor.execute("SELECT imdbId, tmdbId FROM links WHERE movieId = %s", (movie_id))
            links = cursor.fetchall()

            cursor.execute("SELECT userId, tag, created_at FROM tags WHERE movieId = %s", (movie_id))
            tags = cursor.fetchall()

        result = {
            "ratings": ratings,
            "links": links,
            "tags": tags
        }
        return jsonify(result), 200
    except Exception as e:
        return jsonify({"error message": f"{e}"}), 500


if __name__ == '__main__':
    app.run(
        debug=True,
        host='0.0.0.0',
        port=5000
    )

