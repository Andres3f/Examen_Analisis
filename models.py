from pydantic import BaseModel, Field, field_validator
from typing import List, Optional
from decimal import Decimal
import re

class Categoria(BaseModel):
    """Modelo para categorías de productos agrícolas"""
    nombre: str = Field(
        ..., 
        min_length=2, 
        max_length=50,
        description="Nombre de la categoría del producto"
    )
    descripcion: Optional[str] = Field(
        None, 
        max_length=200,
        description="Descripción opcional de la categoría"
    )
    
    @field_validator('nombre')
    @classmethod
    def validar_nombre_categoria(cls, v):
        # Validar que solo contenga letras, espacios y guiones
        if not re.match(r'^[a-zA-ZáéíóúÁÉÍÓÚñÑ\s\-]+$', v):
            raise ValueError('El nombre de la categoría solo puede contener letras, espacios y guiones')
        return v.title()  # Capitalizar primera letra de cada palabra

class Producto(BaseModel):
    """Modelo para productos agrícolas de la cooperativa"""
    nombre: str = Field(
        ..., 
        min_length=3, 
        max_length=100,
        description="Nombre del producto agrícola"
    )
    precio: Decimal = Field(
        ..., 
        gt=0, 
        le=10000,
        decimal_places=2,
        description="Precio del producto en pesos (máximo 10,000)"
    )
    categorias: List[Categoria] = Field(
        ..., 
        min_length=1, 
        max_length=5,
        description="Lista de categorías del producto (mínimo 1, máximo 5)"
    )
    descripcion: Optional[str] = Field(
        None, 
        max_length=500,
        description="Descripción opcional del producto"
    )
    stock_disponible: Optional[int] = Field(
        0, 
        ge=0, 
        le=100000,
        description="Cantidad disponible en stock (0-100,000)"
    )
    unidad_medida: str = Field(
        default="kg",
        pattern=r"^(kg|g|ton|lb|unidad|docena|caja|saco)$",
        description="Unidad de medida del producto"
    )
    temporada: Optional[str] = Field(
        None,
        pattern=r"^(Primavera|Verano|Otoño|Invierno|Todo el año)$",
        description="Temporada de cosecha del producto"
    )
    
    @field_validator('nombre')
    @classmethod
    def validar_nombre_producto(cls, v):
        # Validar que no contenga caracteres especiales problemáticos
        if re.search(r'[<>"\']', v):
            raise ValueError('El nombre del producto no puede contener caracteres especiales como < > " \'')
        return v.strip()
    
    @field_validator('precio')
    @classmethod
    def validar_precio_realista(cls, v):
        # Validar que el precio sea realista para productos agrícolas
        if v < Decimal('0.50'):
            raise ValueError('El precio mínimo debe ser $0.50')
        if v > Decimal('10000'):
            raise ValueError('El precio máximo permitido es $10,000')
        return v
    
    @field_validator('categorias')
    @classmethod
    def validar_categorias_unicas(cls, v):
        # Validar que no haya categorías duplicadas
        nombres = [cat.nombre.lower() for cat in v]
        if len(nombres) != len(set(nombres)):
            raise ValueError('No pueden existir categorías duplicadas')
        return v
    
    @field_validator('stock_disponible')
    @classmethod
    def validar_stock_realista(cls, v):
        # Validar que el stock sea realista
        if v > 100000:
            raise ValueError('El stock máximo permitido es 100,000 unidades')
        return v
    
    class Config:
        """Configuración del modelo"""
        json_schema_extra = {
            "example": {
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
            }
        }
