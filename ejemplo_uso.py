"""
Script de ejemplo para demostrar el uso de la API de la Cooperativa Agrícola
Ejecutar después de iniciar la API con: python main.py
"""

import requests
import json
from decimal import Decimal

# Configuración
BASE_URL = "http://localhost:8000"
HEADERS = {"Content-Type": "application/json"}

def print_separator(title):
    """Imprimir separador con título"""
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}")

def print_response(response, operation):
    """Imprimir respuesta de la API"""
    if response.status_code in [200, 201]:
        print(f"✅ {operation} exitoso")
        if response.json():
            print(f"   Respuesta: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    else:
        print(f"❌ {operation} falló")
        print(f"   Status: {response.status_code}")
        print(f"   Error: {response.text}")

def crear_productos_ejemplo():
    """Crear productos de ejemplo para la cooperativa"""
    print_separator("CREANDO PRODUCTOS DE EJEMPLO")
    
    productos_ejemplo = [
        {
            "nombre": "Tomate Cherry Orgánico",
            "precio": "45.50",
            "categorias": [
                {"nombre": "Hortalizas", "descripcion": "Verduras frescas de la huerta"},
                {"nombre": "Orgánico", "descripcion": "Productos cultivados sin pesticidas"}
            ],
            "descripcion": "Tomates cherry orgánicos cultivados en invernadero",
            "stock_disponible": 150,
            "unidad_medida": "kg",
            "temporada": "Todo el año"
        },
        {
            "nombre": "Manzana Golden",
            "precio": "28.75",
            "categorias": [
                {"nombre": "Frutas", "descripcion": "Frutas frescas de temporada"},
                {"nombre": "Tradicional", "descripcion": "Variedades clásicas"}
            ],
            "descripcion": "Manzanas golden tradicionales de la región",
            "stock_disponible": 200,
            "unidad_medida": "kg",
            "temporada": "Otoño"
        },
        {
            "nombre": "Lechuga Romana",
            "precio": "15.00",
            "categorias": [
                {"nombre": "Hortalizas", "descripcion": "Verduras frescas de la huerta"},
                {"nombre": "Hojas Verdes", "descripcion": "Verduras de hoja"}
            ],
            "descripcion": "Lechuga romana fresca y crujiente",
            "stock_disponible": 80,
            "unidad_medida": "unidad",
            "temporada": "Primavera"
        }
    ]
    
    productos_creados = []
    
    for i, producto_data in enumerate(productos_ejemplo, 1):
        print(f"\n🌱 Creando producto {i}: {producto_data['nombre']}")
        
        response = requests.post(
            f"{BASE_URL}/productos/",
            headers=HEADERS,
            json=producto_data
        )
        
        print_response(response, f"Creación de {producto_data['nombre']}")
        
        if response.status_code == 201:
            productos_creados.append(response.json())
    
    return productos_creados

def listar_productos_con_filtros():
    """Demostrar filtros de búsqueda"""
    print_separator("FILTROS DE BÚSQUEDA")
    
    # Filtro por categoría
    print("\n🔍 Filtrando por categoría 'Hortalizas':")
    response = requests.get(f"{BASE_URL}/productos/?categoria=Hortalizas")
    print_response(response, "Filtro por categoría")
    
    # Filtro por rango de precio
    print("\n💰 Filtrando por precio entre $20 y $50:")
    response = requests.get(f"{BASE_URL}/productos/?precio_min=20&precio_max=50")
    print_response(response, "Filtro por rango de precio")
    
    # Filtro por stock disponible
    print("\n📦 Filtrando solo productos con stock disponible:")
    response = requests.get(f"{BASE_URL}/productos/?stock_disponible=true")
    print_response(response, "Filtro por stock disponible")

def obtener_estadisticas():
    """Obtener estadísticas de la cooperativa"""
    print_separator("ESTADÍSTICAS DE LA COOPERATIVA")
    
    response = requests.get(f"{BASE_URL}/estadisticas/")
    print_response(response, "Obtención de estadísticas")

def probar_validaciones():
    """Probar validaciones de Pydantic"""
    print_separator("PRUEBAS DE VALIDACIÓN")
    
    # Producto con precio inválido
    print("\n🚫 Probando producto con precio inválido (muy bajo):")
    producto_invalido = {
        "nombre": "Producto Test",
        "precio": "0.25",  # Precio muy bajo
        "categorias": [{"nombre": "Test"}]
    }
    
    response = requests.post(
        f"{BASE_URL}/productos/",
        headers=HEADERS,
        json=producto_invalido
    )
    
    if response.status_code == 422:
        print("✅ Validación funcionó: Precio muy bajo rechazado")
        error_data = response.json()
        print(f"   Error: {error_data['detail'][0]['msg']}")
    else:
        print("❌ Validación falló: Debería haber rechazado el precio")
    
    # Producto sin categorías
    print("\n🚫 Probando producto sin categorías:")
    producto_sin_categorias = {
        "nombre": "Producto Sin Categoría",
        "precio": "25.00",
        "categorias": []  # Lista vacía
    }
    
    response = requests.post(
        f"{BASE_URL}/productos/",
        headers=HEADERS,
        json=producto_sin_categorias
    )
    
    if response.status_code == 422:
        print("✅ Validación funcionó: Producto sin categorías rechazado")
        error_data = response.json()
        print(f"   Error: {error_data['detail'][0]['msg']}")
    else:
        print("❌ Validación falló: Debería haber rechazado el producto")

def actualizar_producto():
    """Demostrar actualización de productos"""
    print_separator("ACTUALIZACIÓN DE PRODUCTOS")
    
    # Primero obtener un producto existente
    response = requests.get(f"{BASE_URL}/productos/")
    if response.status_code == 200 and response.json():
        producto = response.json()[0]
        producto_id = producto.get("id")
        
        if producto_id:
            print(f"\n🔄 Actualizando producto: {producto['nombre']}")
            
            # Datos de actualización
            datos_actualizacion = {
                "nombre": f"{producto['nombre']} - ACTUALIZADO",
                "precio": str(float(producto['precio']) + 5.00),
                "categorias": producto['categorias'],
                "stock_disponible": producto['stock_disponible'] + 50,
                "unidad_medida": producto['unidad_medida'],
                "temporada": producto['temporada']
            }
            
            response = requests.put(
                f"{BASE_URL}/productos/{producto_id}",
                headers=HEADERS,
                json=datos_actualizacion
            )
            
            print_response(response, "Actualización de producto")
        else:
            print("⚠️  No se pudo obtener ID del producto para actualizar")
    else:
        print("⚠️  No hay productos para actualizar")

def main():
    """Función principal del ejemplo"""
    print("🚜 EJEMPLO DE USO - API COOPERATIVA AGRÍCOLA")
    print("=" * 60)
    print("Este script demuestra las funcionalidades de la API")
    print("Asegúrate de que la API esté ejecutándose en http://localhost:8000")
    
    try:
        # Verificar que la API esté funcionando
        response = requests.get(f"{BASE_URL}/")
        if response.status_code != 200:
            print(f"❌ Error: La API no está disponible en {BASE_URL}")
            print("   Ejecuta primero: python main.py")
            return
        
        print("✅ API disponible y funcionando")
        
        # Ejecutar demostraciones
        productos = crear_productos_ejemplo()
        listar_productos_con_filtros()
        obtener_estadisticas()
        probar_validaciones()
        actualizar_producto()
        
        print_separator("DEMOSTRACIÓN COMPLETADA")
        print("🎉 Se han demostrado todas las funcionalidades de la API")
        print(f"📚 Documentación disponible en: {BASE_URL}/docs")
        
    except requests.exceptions.ConnectionError:
        print("❌ Error: No se puede conectar a la API")
        print("   Asegúrate de que esté ejecutándose en http://localhost:8000")
    except Exception as e:
        print(f"❌ Error inesperado: {e}")

if __name__ == "__main__":
    main()
