CREATE DATABASE IF NOT EXISTS tlacuachin;

USE tlacuachin;
-- Definir los valores por omisión como para tablas pequeñas

DROP TABLE IF EXISTS rol;

CREATE TABLE rol (
  id int NOT NULL AUTO_INCREMENT,
  nombre varchar(10) NOT NULL,
  descripcion varchar(20) NOT NULL,
  PRIMARY KEY (id)
);

INSERT INTO rol (nombre, descripcion) VALUES 
  ('admin', 'Administrador'), 
  ('worker', 'Trabajador'), 
  ('client', 'Cliente');

--- Primero inicializar, luego dejar que flask cree las demás tablas.

