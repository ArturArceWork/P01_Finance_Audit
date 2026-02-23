import pandas as pd

import sys
import os
sys.path.append(os.path.abspath('..'))

from src.connection import get_db_connection

def load_query(sql_filename):
    """
    Lee un archivo .sql de la carpeta sql/ y retorna el texto de la consulta.
    """
    # Construir ruta absoluta para evitar errores de "archivo no encontrado"
    base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    file_path = os.path.join(base_path, 'sql', sql_filename)
    
    with open(file_path, 'r') as file:
        return file.read()

def extract_northwind_data():
    """
    Ejecuta la consulta maestra y extrae los datos crudos de Northwind.
    Retorna: DataFrame de Pandas.
    """
    print("⏳ Iniciando extracción de datos desde Northwind...")
    
    # 1. Obtener conexión a la fuente (Source)
    engine = get_db_connection('DB_NAME_SOURCE')
    
    if not engine:
        return None

    try:
        # 2. Leer el SQL
        query = load_query('extract_raw_data.sql')
        
        # 3. Ejecutar y convertir a DataFrame
        # pd.read_sql es muy eficiente usando SQLAlchemy
        df = pd.read_sql(query, engine)
        
        print(f"✅ Extracción completada. Filas obtenidas: {len(df)}")
        return df

    except Exception as e:
        print(f"❌ Error durante la extracción: {e}")
        return None

# Bloque para probar este script individualmente
if __name__ == "__main__":
    df_test = extract_northwind_data()
    if df_test is not None:
        print("\n--- Vista Previa de los Datos (Primeras 5 filas) ---")
        print(df_test.head())
        print("\n--- Info del DataFrame ---")
        print(df_test.info())