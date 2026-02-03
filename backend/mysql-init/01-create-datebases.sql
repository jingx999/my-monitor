-- 创建两个数据库
CREATE DATABASE IF NOT EXISTS china_areas CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE DATABASE IF NOT EXISTS movies CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

-- 授权用户（确保devuser能访问）
GRANT ALL PRIVILEGES ON china_areas.* TO 'devuser'@'%';
GRANT ALL PRIVILEGES ON movies.* TO 'devuser'@'%';
FLUSH PRIVILEGES;
