create database auth_db;
use auth_db;

INSERT INTO users (email, password_hash)
VALUES
('student01@gmail.com', '$2b$12$78MhSneqt.erygwYFVpXHOOaSgqi9iub/Bdnx9Y00FFhF6UXEtZvG'),
('student02@gmail.com', '$2b$12$78MhSneqt.erygwYFVpXHOOaSgqi9iub/Bdnx9Y00FFhF6UXEtZvG'),
('admin@gmail.com', '$2b$12$78MhSneqt.erygwYFVpXHOOaSgqi9iub/Bdnx9Y00FFhF6UXEtZvG'),
('student03@gmail.com', '$2b$12$78MhSneqt.erygwYFVpXHOOaSgqi9iub/Bdnx9Y00FFhF6UXEtZvG');