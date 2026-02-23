import os
import urllib
from sqlalchemy import create_engine
from dotenv import load_dotenv

# Cargar variables de entorno del archivo .env
load_dotenv()

def get_db_connection(db_name_key):
    """
    Crea una conexión a SQL Server usando SQLAlchemy.
    
    Args:
        db_name_key (str): 'DB_NAME_SOURCE' (Northwind) o 'DB_NAME_TARGET' (DWH)
    
    Returns:
        engine: Objeto engine de SQLAlchemy listo para usar.
    """
    
    # 1. Obtener variables del .env
    server = os.getenv("DB_SERVER")
    driver = os.getenv("DB_DRIVER")
    database = os.getenv(db_name_key)
    trust_cert = os.getenv("DB_TRUST_CERT")

    if not all([server, driver, database]):
        raise ValueError(f"Faltan variables de entorno para conectar a {db_name_key}")

    # 2. Construir el Connection String para ODBC Driver 18 con Auth de Windows
    # Nota: TrustServerCertificate=yes es obligatorio para localhost con Driver 18
    params = urllib.parse.quote_plus(
        f"DRIVER={{{driver}}};"
        f"SERVER={server};"
        f"DATABASE={database};"
        f"Trusted_Connection=yes;"
        f"TrustServerCertificate={trust_cert};"
    )

    # 3. Crear el Engine de SQLAlchemy
    # fast_executemany=True acelera muchísimo las cargas masivas
    conn_str = f"mssql+pyodbc:///?odbc_connect={params}"
    
    try:
        engine = create_engine(conn_str, fast_executemany=True)
        print(f"✅ Motor creado exitosamente para: {database}")
        return engine
    except Exception as e:
        print(f"❌ Error creando el motor para {database}: {e}")
        return None