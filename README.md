# Proyecto ETL - Predicción de Ventas (KB Fábrica Software)

Este proyecto resuelve el caso de estudio propuesto en la prueba de Analista de Datos de **KB Fábrica Software**, implementando un flujo completo de análisis y predicción de ventas para una empresa de ropa para lluvia.

---

## 📌 Objetivo

- Realizar un **proceso ETL** (Extracción, Transformación, Carga)
- Aplicar un modelo de IA (regresión lineal)
- Almacenar los datos en **PostgreSQL**
- Respaldar automáticamente en **Supabase**
- Visualizar con un **dashboard en Looker Studio**

---

## 🧱 Estructura del Proyecto

```
kb_fabrica/
├── data/
│   └── ventas.csv              # CSV simulado de ventas
├── etl/
│   └── main_etl.py             # Script principal del ETL
├── .env                        # Variables de entorno (conexión DB)
├── requirements.txt            # Librerías necesarias
├── README.md                   # Documentación técnica
├── SQL/
│   └── cosulta.sql       	# Consulta SQL

```

---

## ⚙️ Requisitos

- Python 3.8 o superior
- PostgreSQL instalado localmente
- Cuenta gratuita en Supabase
- Conexión a internet para usar API Open-Meteo

---

## 🧪 Instalación y Configuración

1. Clona o descarga el proyecto.
2. Crea un entorno virtual:

```bash
python -m venv env
source env/bin/activate        # Linux/Mac
env\Scripts\activate         # Windows
```

3. Instala las dependencias:

```bash
pip install -r requirements.txt
```

4. Configura la conexión a PostgreSQL en el archivo `.env`:

```env
DB_URI=postgresql+psycopg2://postgres:TU_CONTRASENA@localhost:5432/kb_fabrica
```

> Puedes cambiar esta URI por la de Supabase si quieres cargar directamente allá.

---

## 🚀 Ejecución del ETL

Simplemente ejecuta:

```bash
python etl/main_etl.py
```

Esto hará lo siguiente:
- Carga el CSV `ventas.csv`
- Consulta el clima diario desde Open-Meteo
- Une datos de ventas + clima
- Entrena modelo de regresión lineal
- Predice ventas (`sales_prediction`)
- Guarda los resultados en la tabla `sales_predictions` de PostgreSQL

---

## 🧩 Esquema de la tabla en PostgreSQL

```sql
CREATE TABLE sales_predictions (
  id SERIAL PRIMARY KEY,
  date DATE,
  product_id INT,
  sales INT,
  price FLOAT,
  category VARCHAR(50),
  temperature FLOAT,
  sales_prediction FLOAT
);
```

---

## 🔁 Consulta de error promedio por categoría

```sql
SELECT 
  category,
  AVG(ABS(sales - sales_prediction)) AS avg_error
FROM sales_predictions
GROUP BY category;
```

---

## ☁️ Respaldos automáticos en Supabase

1. Crear un proyecto en [https://supabase.com](https://supabase.com)
2. Crear la tabla `sales_predictions` con el mismo esquema.
3. Obtener el string de conexión y colocarlo en `.env`.
4. Ejecutar el ETL para subir los datos directamente o usar:

```bash
pg_dump -t sales_predictions -U postgres -d kb_fabrica > respaldo.sql
psql "postgresql://postgres:TU_CONTRASENA@db.XXXXX.supabase.co:5432/postgres" < respaldo.sql
```

---

## 📊 Dashboard en Looker Studio

1. Ir a [https://lookerstudio.google.com](https://lookerstudio.google.com)
2. Conectar con tu base de datos PostgreSQL (local o Supabase)
3. Crear un dashboard con:
   - Gráfico de líneas: `sales` vs `sales_prediction`
   - Tabla: error promedio por categoría
   - Mapa de calor: ventas vs temperatura
   - Filtros por fecha y categoría

---

## ✅ Entregables

- Script ETL completo (`etl/main_etl.py`)
- Tabla PostgreSQL `sales_predictions`
- Consulta SQL del error promedio
- Respaldo automático en Supabase
- Dashboard compartido públicamente en Looker Studio (https://lookerstudio.google.com/reporting/5f0c5613-4552-43b6-962e-d44c7535aa1d)
- Documentación técnica (`README.md`)

---

## 📌 Notas

- Se usó la API gratuita de [Open-Meteo](https://open-meteo.com/)
- Se recomienda usar entornos virtuales para aislar dependencias
---

¡Gracias por revisar este proyecto! 🚀
