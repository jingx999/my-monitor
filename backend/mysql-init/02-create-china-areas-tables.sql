USE china_areas;

-- 创建表-省
CREATE TABLE IF NOT EXISTS province (
    code CHAR(6) PRIMARY KEY,
    name VARCHAR(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 市
CREATE TABLE IF NOT EXISTS city (
    code CHAR(6) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    province_code CHAR(6) NOT NULL,
    FOREIGN KEY (province_code) REFERENCES province(code)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 县
CREATE TABLE IF NOT EXISTS county (
    code CHAR(6) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    city_code CHAR(6) NOT NULL,
    province_code CHAR(6) NOT NULL,
    FOREIGN KEY (city_code) REFERENCES city(code)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 乡镇
CREATE TABLE IF NOT EXISTS town (
    code CHAR(9) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    county_code CHAR(6) NOT NULL,
    city_code CHAR(6) NOT NULL,
    province_code CHAR(6) NOT NULL,
    FOREIGN KEY (county_code) REFERENCES county(code)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 村庄
CREATE TABLE IF NOT EXISTS village (
    code CHAR(12) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    town_code CHAR(9) NOT NULL,
    county_code CHAR(6) NOT NULL,
    city_code CHAR(6) NOT NULL,
    province_code CHAR(6) NOT NULL,
    FOREIGN KEY (town_code) REFERENCES town(code)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
