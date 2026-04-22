CREATE DATABASE IF NOT EXISTS tlacuachin;

USE tlacuachin;
-- Definir los valores por omisión como para tablas pequeñas

DROP TABLE IF EXISTS rol;

CREATE TABLE rol (
  id int NOT NULL AUTO_INCREMENT,
  nombre varchar(10) NOT NULL,
  descripcion varchar(20) NOT NULL,
  PRIMARY KEY (id),
  UNIQUE KEY nombre (nombre)
);

INSERT INTO rol (nombre, descripcion) VALUES 
  ('ADMIN', 'Administrador'), 
  ('WORKER', 'Trabajador'), 
  ('CLIENT', 'Cliente');

CREATE TABLE tipo_pago (
  id int NOT NULL AUTO_INCREMENT,
  nombre varchar(15) NOT NULL,
  status tinyint(1) NOT NULL DEFAULT 1,
  PRIMARY KEY (id),
  UNIQUE KEY nombre (nombre)
);

INSERT INTO tipo_pago (nombre) VALUES 
  ('EFECTIVO'), 
  ('TARJETA'), 
  ('TRANSFERENCIA'),
  ('OTRO');

CREATE TABLE tipo_producto (
  id int NOT NULL AUTO_INCREMENT,
  nombre varchar(20) NOT NULL,
  status tinyint(1) NOT NULL DEFAULT 1,
  PRIMARY KEY (id),
  UNIQUE KEY nombre (nombre)
);

INSERT INTO tipo_producto (nombre) VALUES 
  ('CHICO'), 
  ('MEDIANO'), 
  ('GRANDE');
