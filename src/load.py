import pandas as pd
from sqlalchemy import text
from src.connection import get_db_connection

def load_to_dwh(df, table_name='Fact_Sales_Audit'):
    """
    Carga el DataFrame transformado en la tabla destino.
    Estrategia: Append (Insertar al final).
    """
    if df is None or df.empty:
        print("⚠️ No hay datos para cargar.")
        return

    print(f"🚚 Iniciando carga de {len(df)} filas a {table_name}...")
    
    engine = get_db_connection('DB_NAME_TARGET')
    if not engine:
        return

    try:
        # ESTRATEGIA: Truncate & Load (Opcional, para desarrollo)
        # En producción real, solemos hacer "Append" incremental.
        # Aquí borramos la tabla antes de cargar para no duplicar si corres el script 2 veces.
        with engine.begin() as conn:
            conn.execute(text(f"TRUNCATE TABLE {table_name}"))
        
        # Carga masiva usando el driver optimizado
        # 'if_exists="append"' porque la tabla YA existe (la creamos en Paso 1)
        df.to_sql(
            name=table_name,
            con=engine,
            if_exists='append', 
            index=False,
            schema='dbo',
            chunksize=2000 # Lotes de 2000 filas
        )
        
        print(f"✅ Carga Exitosa en {table_name}. ¡Proyecto actualizado!")
        
    except Exception as e:
        print(f"❌ Error crítico en la carga: {e}")