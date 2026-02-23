from src.utils import setup_logger
from src.extract import extract_northwind_data
from src.transform import run_transformations
from src.load import load_to_dwh
import time

# Inicializar logger
logger = setup_logger()

def main():
    logger.info("🚀 --- INICIANDO PIPELINE DE AUDITORÍA FINANCIERA ---")
    start_time = time.time()
    
    try:
        # ---------------------------
        # PASO 1: EXTRACCIÓN
        # ---------------------------
        logger.info("Paso 1: Iniciando extracción desde Northwind...")
        df_raw = extract_northwind_data()
        
        if df_raw is None or df_raw.empty:
            logger.warning("⚠️ La extracción no trajo datos. Abortando proceso.")
            return

        logger.info(f"✅ Extracción exitosa: {len(df_raw)} filas obtenidas.")

        # ---------------------------
        # PASO 2: TRANSFORMACIÓN
        # ---------------------------
        logger.info("Paso 2: Aplicando reglas de auditoría y limpieza...")
        df_clean = run_transformations(df_raw)
        
        # Loguear cuántos casos sospechosos encontramos
        suspicious_count = df_clean['is_suspicious'].sum()
        if suspicious_count > 0:
            logger.warning(f"🚩 ALERTA: Se detectaron {suspicious_count} transacciones sospechosas.")
        else:
            logger.info("✅ No se detectaron anomalías en los datos.")

        # ---------------------------
        # PASO 3: CARGA (LOAD)
        # ---------------------------
        logger.info("Paso 3: Cargando datos al Data Warehouse...")
        load_to_dwh(df_clean)
        
        logger.info("✅ Carga finalizada correctamente.")

    except Exception as e:
        logger.error(f"❌ ERROR CRÍTICO EN EL PIPELINE: {e}", exc_info=True)
    
    finally:
        # Calcular duración
        duration = round(time.time() - start_time, 2)
        logger.info(f"🏁 Proceso finalizado en {duration} segundos.")

if __name__ == "__main__":
    main()