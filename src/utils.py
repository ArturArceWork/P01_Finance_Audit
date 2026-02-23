import logging
import os
from datetime import datetime

def setup_logger(pipeline_name="P01_Finance_Audit"):
    """
    Configura un logger que escribe en consola y en archivo.
    Ruta: data/logs/pipeline_YYYY-MM-DD.log
    """
    # 1. Crear carpeta de logs si no existe
    base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    log_dir = os.path.join(base_path, 'data', 'logs')
    os.makedirs(log_dir, exist_ok=True)
    
    # 2. Nombre del archivo diario
    date_str = datetime.now().strftime('%Y-%m-%d')
    log_filename = f"{log_dir}/pipeline_{date_str}.log"
    
    # 3. Configuración del Logger
    # Evitamos duplicar handlers si llamamos a la función varias veces
    logger = logging.getLogger(pipeline_name)
    logger.setLevel(logging.INFO)
    
    if not logger.handlers:
        # Formato: [HORA] [NIVEL] Mensaje
        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s', datefmt='%H:%M:%S')
        
        # Handler Archivo (Guarda todo)
        file_handler = logging.FileHandler(log_filename)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
        
        # Handler Consola (Para ver en vivo)
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)
    
    return logger