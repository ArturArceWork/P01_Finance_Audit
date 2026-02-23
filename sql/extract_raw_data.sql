-- Archivo: sql/extract_raw_data.sql
SELECT 
    -- IDs para trazabilidad
    o.OrderID,
    od.ProductID,
    o.CustomerID,
    o.EmployeeID,

    -- Fechas Críticas (para auditar tiempos de envío y registro)
    o.OrderDate,
    o.RequiredDate,
    o.ShippedDate,

    -- Métricas Financieras (Nivel Detalle)
    od.UnitPrice,
    od.Quantity,
    od.Discount,

    -- Contexto (Dimensiones)
    p.ProductName,
    c.CompanyName AS CustomerName,
    e.FirstName + ' ' + e.LastName AS EmployeeName,
    o.ShipCountry

FROM dbo.Orders o
INNER JOIN dbo.[Order Details] od ON o.OrderID = od.OrderID
LEFT JOIN dbo.Products p ON od.ProductID = p.ProductID
LEFT JOIN dbo.Customers c ON o.CustomerID = c.CustomerID
LEFT JOIN dbo.Employees e ON o.EmployeeID = e.EmployeeID