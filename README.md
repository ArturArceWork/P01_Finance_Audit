# P01 Finance Audit Pipeline

## Descripción
Pipeline de Ingeniería de Datos diseñado para auditar transacciones financieras. Extrae datos transaccionales de **Northwind** (SQL Server), aplica reglas de negocio para detección de anomalías y carga un modelo dimensional en un Data Warehouse.

## Arquitectura
1. **Extracción:** SQL Query eficiente sobre Northwind.
2. **Transformación (Python/Pandas):**
   - Limpieza de fechas y tipos.
   - Cálculo de KPIs (Net Amount, Lead Time).
   - **Auditoría:** Detección de descuentos excesivos (>20%), precios negativos y errores de fechas.
3. **Carga:** Ingesta incremental a SQL Server (DWH).
4. **Orquestación:** Script en Python con sistema de Logging detallado.

## Tecnologías
- Python 3.12 (Pandas, SQLAlchemy, PyODBC)
- SQL Server 2025 Enterprise
- Conda Environment

## Cómo ejecutar
1. Configurar credenciales en `.env`
2. Instalar dependencias: `conda env create -f environment.yml`
3. Correr pipeline: `python main.py`