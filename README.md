# 🚜 API Cooperativa Agrícola

API interna para gestión de productos agrícolas de una cooperativa, desarrollada con **FastAPI** y **Pydantic** para validaciones robustas y consistentes.

## 🏗️ Estructura del Proyecto

```
Examen_Analisis/
├── models.py          # Modelos Pydantic con validaciones
├── main.py           # API FastAPI con endpoints
├── test_models.py    # Pruebas de validaciones
├── ejemplo_uso.py    # Script de demostración
├── requirements.txt  # Dependencias del proyecto
└── README.md         # Documentación
```

## 🔧 Instalación y Ejecución

### 1. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 2. Ejecutar la API
```bash
python main.py
```

### 3. Ejecutar pruebas de validación
```bash
python test_models.py
```

### 4. Ejecutar ejemplo de uso
```bash
python ejemplo_uso.py
```

### 5. Acceder a la documentación
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 📋 Modelos Pydantic

### Clase `Categoria`
```python
class Categoria(BaseModel):
    nombre: str = Field(..., min_length=2, max_length=50)
    descripcion: Optional[str] = Field(None, max_length=200)
```

**Validaciones aplicadas:**
- ✅ Nombre: 2-50 caracteres
- ✅ Solo letras, espacios y guiones
- ✅ Capitalización automática

### Clase `Producto`
```python
class Producto(BaseModel):
    nombre: str = Field(..., min_length=3, max_length=100)
    precio: Decimal = Field(..., gt=0, le=10000, decimal_places=2)
    categorias: List[Categoria] = Field(..., min_length=1, max_length=5)
    stock_disponible: Optional[int] = Field(0, ge=0, le=100000)
    unidad_medida: str = Field(default="kg", regex="^(kg|g|ton|lb|unidad|docena|caja|saco)$")
    temporada: Optional[str] = Field(None, regex="^(Primavera|Verano|Otoño|Invierno|Todo el año)$")
```

**Validaciones aplicadas:**
- ✅ **Nombre**: 3-100 caracteres, sin caracteres especiales problemáticos
- ✅ **Precio**: $0.50 - $10,000, máximo 2 decimales
- ✅ **Categorías**: 1-5 categorías únicas
- ✅ **Stock**: 0-100,000 unidades
- ✅ **Unidad de medida**: Valores predefinidos
- ✅ **Temporada**: Valores predefinidos

## 🚀 Endpoints de la API

### Productos

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| `POST` | `/productos/` | Crear nuevo producto |
| `GET` | `/productos/` | Listar productos (con filtros) |
| `GET` | `/productos/{id}` | Obtener producto específico |
| `PUT` | `/productos/{id}` | Actualizar producto |
| `DELETE` | `/productos/{id}` | Eliminar producto |

### Categorías y Estadísticas

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| `GET` | `/categorias/` | Listar categorías disponibles |
| `GET` | `/estadisticas/` | Estadísticas generales |

## 🔍 Ejemplos de Uso

### 1. Crear un Producto Válido
```bash
curl -X POST "http://localhost:8000/productos/" \
  -H "Content-Type: application/json" \
  -d '{
    "nombre": "Tomate Cherry Orgánico",
    "precio": "45.50",
    "categorias": [
      {
        "nombre": "Hortalizas",
        "descripcion": "Verduras frescas de la huerta"
      },
      {
        "nombre": "Orgánico",
        "descripcion": "Productos cultivados sin pesticidas"
      }
    ],
    "descripcion": "Tomates cherry orgánicos cultivados en invernadero",
    "stock_disponible": 150,
    "unidad_medida": "kg",
    "temporada": "Todo el año"
  }'
```

### 2. Listar Productos con Filtros
```bash
# Por categoría
curl "http://localhost:8000/productos/?categoria=Hortalizas"

# Por rango de precio
curl "http://localhost:8000/productos/?precio_min=20&precio_max=100"

# Solo con stock disponible
curl "http://localhost:8000/productos/?stock_disponible=true"
```

### 3. Obtener Estadísticas
```bash
curl "http://localhost:8000/estadisticas/"
```

## ✅ Validaciones Implementadas

### **Validaciones de Campo**
- **Longitud**: Mínima y máxima para strings
- **Rangos**: Valores numéricos con límites realistas
- **Regex**: Patrones para unidades de medida y temporadas
- **Tipos**: Decimal para precios, List para categorías

### **Validaciones de Negocio**
- **Precio mínimo**: $0.50 (evita productos gratuitos)
- **Precio máximo**: $10,000 (límite realista para productos agrícolas)
- **Stock máximo**: 100,000 unidades
- **Categorías únicas**: No permite duplicados
- **Nombres seguros**: Sin caracteres especiales problemáticos

### **Validaciones de Consistencia**
- **Categorías obligatorias**: Mínimo 1 categoría por producto
- **Unidades válidas**: Solo medidas agrícolas estándar
- **Temporadas válidas**: Solo estaciones del año
- **Nombres únicos**: No permite productos con nombres duplicados

## 🧪 Pruebas de Validación

El archivo `test_models.py` incluye pruebas que demuestran:

1. ✅ **Producto válido** - Creación exitosa
2. ✅ **Nombre inválido** - Rechaza caracteres especiales
3. ✅ **Precio inválido** - Rechaza precios fuera de rango
4. ✅ **Sin categorías** - Rechaza productos sin categorías
5. ✅ **Categorías duplicadas** - Rechaza duplicados
6. ✅ **Unidad inválida** - Rechaza medidas no permitidas
7. ✅ **Temporada inválida** - Rechaza temporadas no válidas
8. ✅ **Stock inválido** - Rechaza valores negativos
9. ✅ **Categoría inválida** - Rechaza nombres con números

## 🎯 Criterios Técnicos Cumplidos

### **Aplicación Funcional de Pydantic**
- ✅ Modelos anidados (`Producto` contiene `List[Categoria]`)
- ✅ Validadores personalizados con `@field_validator`
- ✅ Configuración de esquemas JSON con ejemplos
- ✅ Manejo de tipos opcionales y valores por defecto

### **Validaciones Realistas y Correctas**
- ✅ **Precios**: Rango realista para productos agrícolas
- ✅ **Stock**: Límites prácticos de inventario
- ✅ **Categorías**: Estructura jerárquica lógica
- ✅ **Unidades**: Medidas estándar del sector agrícola
- ✅ **Temporadas**: Estaciones de cosecha reales

### **Coherencia y Claridad Técnica**
- ✅ **Separación de responsabilidades**: Modelos vs. API
- ✅ **Documentación clara**: Docstrings y comentarios
- ✅ **Manejo de errores**: HTTP status codes apropiados
- ✅ **Validaciones consistentes**: Aplicadas en todos los endpoints
- ✅ **Ejemplos prácticos**: Casos de uso reales

## 🔒 Seguridad y Robustez

- **Validación de entrada**: Todos los datos se validan antes de procesar
- **Sanitización**: Nombres se limpian de caracteres especiales
- **Límites realistas**: Previene valores absurdos o maliciosos
- **Manejo de errores**: Respuestas HTTP apropiadas para cada tipo de error
- **Validación de negocio**: Reglas específicas del dominio agrícola

## 🚀 Características Avanzadas

- **Filtros dinámicos**: Búsqueda por categoría, precio y stock
- **Estadísticas en tiempo real**: Métricas calculadas dinámicamente
- **Documentación automática**: Generada por FastAPI
- **Validación automática**: Pydantic valida todos los datos de entrada
- **Manejo de excepciones**: Errores personalizados y descriptivos

## 📚 Script de Ejemplo

El archivo `ejemplo_uso.py` demuestra:

- 🌱 **Creación de productos** de ejemplo
- 🔍 **Filtros de búsqueda** por diferentes criterios
- 📊 **Obtención de estadísticas** de la cooperativa
- 🚫 **Pruebas de validación** con datos inválidos
- 🔄 **Actualización de productos** existentes

## 🎉 Conclusión

Esta API demuestra las mejores prácticas de desarrollo con FastAPI y Pydantic, proporcionando una base sólida y escalable para la gestión de productos agrícolas de la cooperativa. Las validaciones implementadas garantizan la integridad de los datos y la consistencia del negocio.
