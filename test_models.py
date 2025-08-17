"""
Archivo de pruebas para demostrar las validaciones de Pydantic
Ejecutar con: python test_models.py
"""

from models import Producto, Categoria
from decimal import Decimal

def test_producto_valido():
    """Prueba: Crear un producto válido"""
    try:
        producto = Producto(
            nombre="Manzana Golden",
            precio=Decimal("25.50"),
            categorias=[
                Categoria(nombre="Frutas", descripcion="Frutas frescas")
            ],
            descripcion="Manzanas golden orgánicas",
            stock_disponible=100,
            unidad_medida="kg",
            temporada="Otoño"
        )
        print("✅ Producto válido creado correctamente")
        print(f"   Nombre: {producto.nombre}")
        print(f"   Precio: ${producto.precio}")
        print(f"   Categorías: {[cat.nombre for cat in producto.categorias]}")
        return True
    except Exception as e:
        print(f"❌ Error inesperado: {e}")
        return False

def test_producto_nombre_invalido():
    """Prueba: Nombre de producto inválido"""
    try:
        producto = Producto(
            nombre="<script>alert('xss')</script>",  # Nombre con caracteres especiales
            precio=Decimal("25.50"),
            categorias=[Categoria(nombre="Frutas")]
        )
        print("❌ Debería haber fallado por nombre inválido")
        return False
    except Exception as e:
        print("✅ Validación funcionó: Nombre con caracteres especiales rechazado")
        print(f"   Error: {e}")
        return True

def test_producto_precio_invalido():
    """Prueba: Precio inválido"""
    try:
        producto = Producto(
            nombre="Manzana",
            precio=Decimal("0.25"),  # Precio muy bajo
            categorias=[Categoria(nombre="Frutas")]
        )
        print("❌ Debería haber fallado por precio muy bajo")
        return False
    except Exception as e:
        print("✅ Validación funcionó: Precio mínimo rechazado")
        print(f"   Error: {e}")
        return True

def test_producto_sin_categorias():
    """Prueba: Producto sin categorías"""
    try:
        producto = Producto(
            nombre="Manzana",
            precio=Decimal("25.50"),
            categorias=[]  # Lista vacía de categorías
        )
        print("❌ Debería haber fallado por falta de categorías")
        return False
    except Exception as e:
        print("✅ Validación funcionó: Producto sin categorías rechazado")
        print(f"   Error: {e}")
        return True

def test_categorias_duplicadas():
    """Prueba: Categorías duplicadas"""
    try:
        producto = Producto(
            nombre="Manzana",
            precio=Decimal("25.50"),
            categorias=[
                Categoria(nombre="Frutas"),
                Categoria(nombre="Frutas")  # Categoría duplicada
            ]
        )
        print("❌ Debería haber fallado por categorías duplicadas")
        return False
    except Exception as e:
        print("✅ Validación funcionó: Categorías duplicadas rechazadas")
        print(f"   Error: {e}")
        return True

def test_unidad_medida_invalida():
    """Prueba: Unidad de medida inválida"""
    try:
        producto = Producto(
            nombre="Manzana",
            precio=Decimal("25.50"),
            categorias=[Categoria(nombre="Frutas")],
            unidad_medida="metro"  # Unidad no permitida
        )
        print("❌ Debería haber fallado por unidad de medida inválida")
        return False
    except Exception as e:
        print("✅ Validación funcionó: Unidad de medida inválida rechazada")
        print(f"   Error: {e}")
        return True

def test_temporada_invalida():
    """Prueba: Temporada inválida"""
    try:
        producto = Producto(
            nombre="Manzana",
            precio=Decimal("25.50"),
            categorias=[Categoria(nombre="Frutas")],
            temporada="Enero"  # Temporada no permitida
        )
        print("❌ Debería haber fallado por temporada inválida")
        return False
    except Exception as e:
        print("✅ Validación funcionó: Temporada inválida rechazada")
        print(f"   Error: {e}")
        return True

def test_stock_invalido():
    """Prueba: Stock inválido"""
    try:
        producto = Producto(
            nombre="Manzana",
            precio=Decimal("25.50"),
            categorias=[Categoria(nombre="Frutas")],
            stock_disponible=-5  # Stock negativo
        )
        print("❌ Debería haber fallado por stock negativo")
        return False
    except Exception as e:
        print("✅ Validación funcionó: Stock negativo rechazado")
        print(f"   Error: {e}")
        return True

def test_categoria_nombre_invalido():
    """Prueba: Nombre de categoría inválido"""
    try:
        categoria = Categoria(
            nombre="Frutas123",  # Números no permitidos
            descripcion="Descripción válida"
        )
        print("❌ Debería haber fallado por números en nombre de categoría")
        return False
    except Exception as e:
        print("✅ Validación funcionó: Números en nombre de categoría rechazados")
        print(f"   Error: {e}")
        return True

def main():
    """Ejecutar todas las pruebas"""
    print("🧪 INICIANDO PRUEBAS DE VALIDACIÓN PYDANTIC")
    print("=" * 50)
    
    pruebas = [
        test_producto_valido,
        test_producto_nombre_invalido,
        test_producto_precio_invalido,
        test_producto_sin_categorias,
        test_categorias_duplicadas,
        test_unidad_medida_invalida,
        test_temporada_invalida,
        test_stock_invalido,
        test_categoria_nombre_invalido
    ]
    
    exitosas = 0
    total = len(pruebas)
    
    for prueba in pruebas:
        print(f"\n🔍 Ejecutando: {prueba.__name__}")
        print("-" * 30)
        if prueba():
            exitosas += 1
        print()
    
    print("=" * 50)
    print(f"📊 RESULTADOS: {exitosas}/{total} pruebas exitosas")
    
    if exitosas == total:
        print("🎉 ¡Todas las validaciones funcionan correctamente!")
    else:
        print("⚠️  Algunas validaciones fallaron")

if __name__ == "__main__":
    main()
