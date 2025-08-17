from fastapi import FastAPI, HTTPException, status
from fastapi.responses import JSONResponse
from typing import List, Dict, Any
from models import Producto, Categoria
from decimal import Decimal
import uuid
from datetime import datetime

# Crear instancia de FastAPI
app = FastAPI(
    title="API Cooperativa Agrícola",
    description="API interna para gestión de productos agrícolas de la cooperativa",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Base de datos simulada en memoria
productos_db: Dict[str, Producto] = {}
categorias_db: Dict[str, Categoria] = {}

@app.get("/", tags=["Información"])
async def root():
    """Endpoint raíz con información de la API"""
    return {
        "mensaje": "Bienvenido a la API de la Cooperativa Agrícola",
        "version": "1.0.0",
        "endpoints_disponibles": [
            "/docs - Documentación interactiva",
            "/productos - Gestión de productos",
            "/categorias - Gestión de categorías"
        ]
    }

@app.post("/productos/", 
          response_model=Producto, 
          status_code=status.HTTP_201_CREATED,
          tags=["Productos"])
async def crear_producto(producto: Producto):
    """
    Crear un nuevo producto agrícola.
    
    **Validaciones automáticas incluidas:**
    - Nombre: 3-100 caracteres, sin caracteres especiales
    - Precio: $0.50 - $10,000, máximo 2 decimales
    - Categorías: 1-5 categorías únicas
    - Stock: 0-100,000 unidades
    - Unidad de medida: valores predefinidos
    - Temporada: valores predefinidos
    """
    try:
        # Generar ID único para el producto
        producto_id = str(uuid.uuid4())
        
        # Validar que no exista un producto con el mismo nombre
        for prod in productos_db.values():
            if prod.nombre.lower() == producto.nombre.lower():
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Ya existe un producto con el nombre '{producto.nombre}'"
                )
        
        # Agregar timestamp de creación
        producto_dict = producto.model_dump()
        producto_dict["id"] = producto_id
        producto_dict["fecha_creacion"] = datetime.now().isoformat()
        
        # Guardar en base de datos simulada
        productos_db[producto_id] = Producto(**producto_dict)
        
        return productos_db[producto_id]
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error interno del servidor: {str(e)}"
        )

@app.get("/productos/", 
         response_model=List[Producto], 
         tags=["Productos"])
async def listar_productos(
    categoria: str = None,
    precio_min: float = None,
    precio_max: float = None,
    stock_disponible: bool = None
):
    """
    Listar todos los productos con filtros opcionales.
    
    **Filtros disponibles:**
    - categoria: Filtrar por nombre de categoría
    - precio_min: Precio mínimo
    - precio_max: Precio máximo  
    - stock_disponible: Solo productos con stock > 0
    """
    productos = list(productos_db.values())
    
    # Aplicar filtros
    if categoria:
        productos = [p for p in productos 
                    if any(cat.nombre.lower() == categoria.lower() 
                          for cat in p.categorias)]
    
    if precio_min is not None:
        productos = [p for p in productos if p.precio >= Decimal(str(precio_min))]
    
    if precio_max is not None:
        productos = [p for p in productos if p.precio <= Decimal(str(precio_max))]
    
    if stock_disponible:
        productos = [p for p in productos if p.stock_disponible > 0]
    
    return productos

@app.get("/productos/{producto_id}", 
         response_model=Producto, 
         tags=["Productos"])
async def obtener_producto(producto_id: str):
    """Obtener un producto específico por su ID"""
    if producto_id not in productos_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Producto con ID '{producto_id}' no encontrado"
        )
    return productos_db[producto_id]

@app.put("/productos/{producto_id}", 
         response_model=Producto, 
         tags=["Productos"])
async def actualizar_producto(producto_id: str, producto: Producto):
    """
    Actualizar un producto existente.
    
    **Validaciones aplicadas:**
    - Todas las validaciones del modelo Producto
    - Verificación de existencia del producto
    - Validación de nombre único
    """
    if producto_id not in productos_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Producto con ID '{producto_id}' no encontrado"
        )
    
    # Verificar que el nuevo nombre no duplique otro producto
    for prod_id, prod in productos_db.items():
        if (prod_id != producto_id and 
            prod.nombre.lower() == producto.nombre.lower()):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Ya existe otro producto con el nombre '{producto.nombre}'"
            )
    
    # Actualizar producto
    producto_dict = producto.model_dump()
    producto_dict["id"] = producto_id
    producto_dict["fecha_actualizacion"] = datetime.now().isoformat()
    
    productos_db[producto_id] = Producto(**producto_dict)
    return productos_db[producto_id]

@app.delete("/productos/{producto_id}", 
            status_code=status.HTTP_204_NO_CONTENT,
            tags=["Productos"])
async def eliminar_producto(producto_id: str):
    """Eliminar un producto por su ID"""
    if producto_id not in productos_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Producto con ID '{producto_id}' no encontrado"
        )
    
    del productos_db[producto_id]
    return None

@app.get("/categorias/", 
         response_model=List[Categoria], 
         tags=["Categorías"])
async def listar_categorias():
    """Listar todas las categorías disponibles"""
    # Obtener categorías únicas de todos los productos
    categorias_unicas = set()
    for producto in productos_db.values():
        for categoria in producto.categorias:
            categorias_unicas.add(categoria.nombre)
    
    return [Categoria(nombre=nombre) for nombre in sorted(categorias_unicas)]

@app.get("/estadisticas/", tags=["Estadísticas"])
async def obtener_estadisticas():
    """
    Obtener estadísticas generales de la cooperativa.
    
    **Métricas incluidas:**
    - Total de productos
    - Productos por categoría
    - Rango de precios
    - Productos con stock bajo
    """
    if not productos_db:
        return {
            "total_productos": 0,
            "mensaje": "No hay productos registrados"
        }
    
    # Calcular estadísticas
    total_productos = len(productos_db)
    precios = [p.precio for p in productos_db.values()]
    precio_min = min(precios)
    precio_max = max(precios)
    precio_promedio = sum(precios) / len(precios)
    
    # Productos por categoría
    categorias_count = {}
    for producto in productos_db.values():
        for categoria in producto.categorias:
            nombre_cat = categoria.nombre
            categorias_count[nombre_cat] = categorias_count.get(nombre_cat, 0) + 1
    
    # Productos con stock bajo (menos de 10 unidades)
    productos_stock_bajo = [p for p in productos_db.values() if p.stock_disponible < 10]
    
    return {
        "total_productos": total_productos,
        "precios": {
            "minimo": float(precio_min),
            "maximo": float(precio_max),
            "promedio": round(float(precio_promedio), 2)
        },
        "productos_por_categoria": categorias_count,
        "productos_stock_bajo": len(productos_stock_bajo),
        "fecha_consulta": datetime.now().isoformat()
    }

# Manejador de excepciones personalizado para errores de validación
@app.exception_handler(ValueError)
async def validation_exception_handler(request, exc):
    """Manejar errores de validación de Pydantic"""
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "error": "Error de validación",
            "detalle": str(exc),
            "tipo": "VALIDATION_ERROR"
        }
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
