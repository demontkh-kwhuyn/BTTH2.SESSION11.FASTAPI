CREATE DATABASE IF NOT EXISTS home;
USE home;

DROP TABLE IF EXISTS smart_home;

CREATE TABLE smart_home(
	id INT AUTO_INCREMENT PRIMARY KEY,
    plan_code VARCHAR(50) UNIQUE NOT NULL,
    plan_name VARCHAR(255) NOT NULL,
    device_quantity INT NOT NULL,
    price DOUBLE NOT NULL
);

INSERT INTO smart_home (id, plan_code, plan_name, device_quantity, price)
VALUES
(1, 'SMART-LITE', 'Gói căn hộ cơ bản', 5, 12500000.0),
(2, 'SMART-HOME', 'Gói căn hộ cơ cao', 10, 1800000.0);

SELECT * FROM smart_home;