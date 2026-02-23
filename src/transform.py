import pandas as pd
import numpy as np

def clean_data(df):
    """Estandariza tipos de datos y maneja nulos."""
    df = df.copy()
    
    # Convertir a datetime seguro
    date_cols = ['OrderDate', 'RequiredDate', 'ShippedDate']
    for col in date_cols:
        df[col] = pd.to_datetime(df[col], errors='coerce')
    
    # Llenar nulos numéricos con 0 si es necesario
    df['Discount'] = df['Discount'].fillna(0.0)
    
    return df

def calculate_kpis(df):
    """Genera métricas financieras nuevas."""
    # 1. Monto Bruto (Antes de descuento)
    df['gross_amount'] = df['UnitPrice'] * df['Quantity']
    
    # 2. Monto Neto (Lo que realmente ingresó)
    df['net_amount'] = df['gross_amount'] * (1 - df['Discount'])
    
    # 3. Lead Time (Días que tardó en enviarse)
    # Si no se ha enviado (ShippedDate es NaT), ponemos -1 o nulo
    df['days_to_ship'] = (df['ShippedDate'] - df['OrderDate']).dt.days
    
    return df

def apply_audit_rules(df):
    """
    NÚCLEO DEL PROYECTO: Reglas de negocio para auditoría.
    Genera flags para que el auditor revise.
    """
    # Inicializamos columnas de auditoría
    df['is_suspicious'] = False
    df['audit_reason'] = ""
    
    # --- REGLA 1: Descuentos Excesivos (> 20%) ---
    # En muchas empresas, descuentos > 20% requieren aprobación gerencial.
    mask_high_discount = df['Discount'] > 0.20
    df.loc[mask_high_discount, 'is_suspicious'] = True
    df.loc[mask_high_discount, 'audit_reason'] += "High Discount; "
    
    # --- REGLA 2: Viaje en el tiempo (Enviado antes de pedir) ---
    mask_time_travel = df['ShippedDate'] < df['OrderDate']
    df.loc[mask_time_travel, 'is_suspicious'] = True
    df.loc[mask_time_travel, 'audit_reason'] += "Time Travel Error; "
    
    # --- REGLA 3: Precios Irregulares (Negativos o Cero) ---
    mask_free = df['UnitPrice'] <= 0
    df.loc[mask_free, 'is_suspicious'] = True
    df.loc[mask_free, 'audit_reason'] += "Invalid Price; "

    # Limpieza final del string de razones (quitar el "; " final)
    df['audit_reason'] = df['audit_reason'].str.strip("; ")
    
    return df

def run_transformations(df_raw):
    """Orquestador de transformaciones."""
    if df_raw is None or df_raw.empty:
        print("⚠️ DataFrame vacío, saltando transformación.")
        return None

    print(f"🔄 Transformando {len(df_raw)} filas...")
    
    # Pipeline de ejecución
    df = clean_data(df_raw)
    df = calculate_kpis(df)
    df = apply_audit_rules(df)
    
    # Selección y Renombre de columnas para el DWH (Estándar snake_case)
    # Aquí preparamos la tabla final 'Fact_Sales_Audit'
    final_columns = {
        'OrderID': 'order_id',
        'ProductID': 'product_id',
        'CustomerID': 'customer_id',
        'EmployeeID': 'employee_id',
        'OrderDate': 'order_date',
        'ShippedDate': 'shipped_date',
        'UnitPrice': 'unit_price',
        'Quantity': 'quantity',
        'Discount': 'discount',
        'gross_amount': 'gross_amount',
        'net_amount': 'net_amount',
        'days_to_ship': 'days_to_ship',
        'is_suspicious': 'is_suspicious',
        'audit_reason': 'audit_reason'
    }
    
    # Filtramos solo las columnas que existen y renombramos
    df_final = df[final_columns.keys()].rename(columns=final_columns)
    
    suspicious_count = df_final['is_suspicious'].sum()
    print(f"✅ Transformación lista. Se detectaron {suspicious_count} transacciones sospechosas.")
    
    return df_final