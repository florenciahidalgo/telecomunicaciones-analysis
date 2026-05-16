Data Pipeline End-to-End: Análisis de Retención (Churn) en Telecomunicaciones

Este proyecto es la implementación de un flujo de datos completo (ETL, Modelado y BI) diseñado para analizar transacciones de telecomunicaciones, detectar ineficiencias operativas y descubrir las causas raíz de la fuga de clientes.

## El Reto de Negocio
La empresa presentaba una tasa de abandono desconocida. A través de este proyecto se identificó un **Churn crítico del 25.4%**, lo que representa más de **$30,000 USD en ingresos perdidos**. El cruce de variables permitió diagnosticar que los contratos "Mes a Mes" y la alta recurrencia de llamadas al soporte técnico son los principales detonantes de las cancelaciones.

## Estructura del Proyecto

A continuación, se presenta la estructura del repositorio, separada por las capas del pipeline de datos:

```text
PROYECTO_TELECOMUNICACIONES/
├── 📄 README.md
├── 📁 data/
│   ├── 📄 dataset_telecomunicaciones.xlsx
│   └── 📄 dataset_telecomunicaciones_limpio.xlsx
├── 📁 scripts/
│   ├── 📄 datos.py
│   ├── 📄 limpieza.py
│   └── 📄 cargar_sql.py
├── 📁 sql/
│   └── 📄 telecom.sql
├── 📁 dashboard/
│   └── 📄 analisis_churn.pbix
└── 📁 images/
    └── 📄 fondo.PNG



 Descripción Técnica por Capas
1. Extracción y Transformación (Python)
Ubicado en la carpeta scripts/.
•	datos.py: Generación y simulación de los datos base (+1,500 registros transaccionales).
•	limpieza.py: Script con Pandas y NumPy para la limpieza de datos. Se aplicó imputación estadística (mediana) para el manejo de valores nulos sin distorsionar la facturación general, exportando el resultado a la carpeta data/.
•	cargar_sql.py: Automatización de la conexión y carga de datos hacia el motor relacional.
2. Almacenamiento y Modelado (SQL Server)
Ubicado en la carpeta sql/.
•	telecom.sql: Script DDL para diseñar una arquitectura escalable orientada al análisis (OLAP). Implementación de un Star Schema (Esquema Estrella) con llaves primarias y foráneas para optimizar el rendimiento.
3. Visualización y Business Intelligence (Power BI)
Ubicado en la carpeta dashboard/.
•	analisis_churn.pbix: Dashboard interactivo conectado al Esquema Estrella. Utiliza funciones DAX (Filter Context) para formular KPIs dinámicos, incluyendo la tasa de abandono y el cálculo de ingresos perdidos.


Autor
Este proyecto ha sido desarrollado por Renato Alonso Uipan Mantari.
