CREATE DATABASE IF NOT EXISTS userdb;
USE userdb;

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100)
);

INSERT INTO users (name, email) VALUES
('Kusum Rajput', 'kusum@gmail.com'),
('Dev User', 'dev@gmail.com');
