from pydantic import BaseModel, Field

class CategoriaSchema(BaseModel):
    nombre: str = Field(min_length=2, max_length=100)
    descripcion: str | None = Field(default=None, max_length=255)
    
class MarcaSchema(BaseModel):
    nombre: str = Field(min_length=2, max_length=100)
    pais: str | None = Field(default=None, max_length=100)
    
class EquipoSchema(BaseModel):
    nombre: str = Field(min_length=2, max_length=100)
    modelo: str = Field(min_length=1, max_length=100)
    descripcion: str | None = Field(default=None, max_length=255)
    precio: float = Field(gt=0)
    stock: int = Field(ge=0)
    categoria_id: int = Field(gt=0)
    marca_id: int = Field(gt=0) 