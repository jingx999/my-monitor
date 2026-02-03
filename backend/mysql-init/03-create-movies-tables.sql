USE movies;

-- movies
-- movieId
-- title
-- genres
CREATE TABLE IF NOT EXISTS movies (
    movieId INT PRIMARY KEY,
    title VARCHAR(255) COMMENT '电影标题，支持多语言',
    genres VARCHAR(255) COMMENT '电影类型'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- links
-- movieId
-- imdbId
-- tmdbId
CREATE TABLE IF NOT EXISTS links (
    id INT AUTO_INCREMENT PRIMARY KEY,
    movieId INT,
    imdbId INT,
    tmdbId INT,
    FOREIGN KEY (movieId) REFERENCES movies(movieId)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ratings
-- userId
-- movieId
-- rating
-- timestamp
CREATE TABLE IF NOT EXISTS ratings (
    id INT AUTO_INCREMENT PRIMARY KEY,
    userId INT,
    movieId INT,
    rating DECIMAL(5,2),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (movieId) REFERENCES movies(movieId)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- tags
-- userId
-- movieId
-- tag
-- timestamp
CREATE TABLE IF NOT EXISTS tags (
    id INT AUTO_INCREMENT PRIMARY KEY,
    userId INT,
    movieId INT,
    tag VARCHAR(255) COMMENT '电影标签',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (movieId) REFERENCES movies(movieId)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
