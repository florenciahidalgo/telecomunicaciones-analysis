-- 0. Limpiar las tablas si existen (en orden inverso para no romper llaves foráneas)
DROP TABLE IF EXISTS Fact_Consumo;
DROP TABLE IF EXISTS Dim_Cliente;
DROP TABLE IF EXISTS Dim_Servicio;

-- ==========================================
-- 1. CREAR Y LLENAR DIM_SERVICIO
-- ==========================================
CREATE TABLE Dim_Servicio (
    ID_Servicio INT IDENTITY(1,1) PRIMARY KEY,
    Tipo_Contrato VARCHAR(50),
    Servicio_Internet VARCHAR(50)
);

INSERT INTO Dim_Servicio (Tipo_Contrato, Servicio_Internet)
SELECT Tipo_Contrato, Servicio_Internet
FROM clientes_telco
GROUP BY Tipo_Contrato, Servicio_Internet;

-- ==========================================
-- 2. CREAR Y LLENAR DIM_CLIENTE
-- ==========================================
CREATE TABLE Dim_Cliente (
    ID_Cliente VARCHAR(50) NOT NULL PRIMARY KEY,
    Edad INT,
    Genero VARCHAR(50),
    Antiguedad_Meses INT,
    Churn VARCHAR(10)
);

INSERT INTO Dim_Cliente (ID_Cliente, Edad, Genero, Antiguedad_Meses, Churn)
SELECT 
    CAST(ID_Cliente AS VARCHAR(50)), 
    Edad, 
    CAST(Genero AS VARCHAR(50)), 
    Antiguedad_Meses, 
    CAST(Churn AS VARCHAR(10))
FROM clientes_telco;

-- ==========================================
-- 3. CREAR Y LLENAR FACT_CONSUMO
-- ==========================================
CREATE TABLE Fact_Consumo (
    ID_Cliente VARCHAR(50) NOT NULL,
    ID_Servicio INT NOT NULL,
    Consumo_Datos_GB FLOAT,
    Llamadas_Soporte_Tecnico INT,
    Cargo_Mensual_USD FLOAT,
    CONSTRAINT FK_Fact_Cliente FOREIGN KEY (ID_Cliente) REFERENCES Dim_Cliente(ID_Cliente),
    CONSTRAINT FK_Fact_Servicio FOREIGN KEY (ID_Servicio) REFERENCES Dim_Servicio(ID_Servicio)
);

INSERT INTO Fact_Consumo (ID_Cliente, ID_Servicio, Consumo_Datos_GB, Llamadas_Soporte_Tecnico, Cargo_Mensual_USD)
SELECT 
    CAST(c.ID_Cliente AS VARCHAR(50)),
    s.ID_Servicio,
    c.Consumo_Datos_GB,
    c.Llamadas_Soporte_Tecnico,
    c.Cargo_Mensual_USD
FROM clientes_telco c
INNER JOIN Dim_Servicio s 
    ON CAST(c.Tipo_Contrato AS VARCHAR(50)) = s.Tipo_Contrato 
    AND CAST(c.Servicio_Internet AS VARCHAR(50)) = s.Servicio_Internet;