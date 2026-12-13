import cloudinary.uploader


from flask import Blueprint, request
from pydantic import ValidationError

from app.extensions import db
from app.models import Categoria, Marca, Equipo
from app.schemas import CategoriaSchema, MarcaSchema, EquipoSchema

categorias_bp = Blueprint("categorias", __name__)


#--------------CRUD_CATEGORIAS--------------
#CREAR REGISTRO

@categorias_bp.route("/categorias", methods=["POST"])
def crear_categoria():
    try:
        datos_json = request.get_json(silent=True) or {}
        datos = CategoriaSchema(**datos_json)

        nueva_categoria = Categoria(
            nombre=datos.nombre,
            descripcion=datos.descripcion
        )

        db.session.add(nueva_categoria)
        db.session.commit()

        return {
            "mensaje": "Categoría registrada correctamente",
            "categoria": {
                "id": nueva_categoria.id,
                "nombre": nueva_categoria.nombre,
                "descripcion": nueva_categoria.descripcion
            }
        }, 201

    except ValidationError as error:
        return {
            "mensaje": "Error de validación",
            "errores": error.errors()
        }, 400
        
#leer los REGISTROS

@categorias_bp.route("/categorias", methods=["GET"])
def listar_categorias():
    categorias = Categoria.query.all()

    resultado = []

    for categoria in categorias:
        resultado.append({
            "id": categoria.id,
            "nombre": categoria.nombre,
            "descripcion": categoria.descripcion
        })

    return {
        "mensaje": "Categorías obtenidas correctamente",
        "categorias": resultado
    }, 200
    
#LEER POR # ID

@categorias_bp.route("/categorias/<int:id>", methods=["GET"])
def obtener_categoria(id):
    categoria = db.session.get(Categoria, id)

    if categoria is None:
        return {
            "mensaje": "Categoría no encontrada"
        }, 404

    return {
        "mensaje": "Categoría obtenida correctamente",
        "categoria": {
            "id": categoria.id,
            "nombre": categoria.nombre,
            "descripcion": categoria.descripcion
        }
    }, 200
    
    
#------ACTUALIZAR------

@categorias_bp.route("/categorias/<int:id>", methods=["PUT"])
def actualizar_categoria(id):
    categoria = db.session.get(Categoria, id)

    if categoria is None:
        return {"mensaje": "Categoría no encontrada"}, 404

    try:
        datos = CategoriaSchema(**request.get_json(silent=True) or {})

        categoria.nombre = datos.nombre
        categoria.descripcion = datos.descripcion

        db.session.commit()

        return {
            "mensaje": "Categoría actualizada correctamente",
            "categoria": {
                "id": categoria.id,
                "nombre": categoria.nombre,
                "descripcion": categoria.descripcion
            }
        }, 200

    except ValidationError as error:
        return {
            "mensaje": "Error de validación",
            "errores": error.errors()
        }, 400
        
# ------Eliminar--

@categorias_bp.route("/categorias/<int:id>", methods=["DELETE"])
def eliminar_categoria(id):
    categoria = db.session.get(Categoria, id)

    if categoria is None:
        return {
            "mensaje": "Categoría no encontrada"
        }, 404

    db.session.delete(categoria)
    db.session.commit()

    return {
        "mensaje": "Categoría eliminada correctamente"
    }, 200
    
#------------------------ CRUD DE MARCAS---------------------------------


#----------AGREGAR
@categorias_bp.route("/marcas", methods=["POST"])
def crear_marca():
    try:
        datos_json = request.get_json(silent=True) or {}
        datos = MarcaSchema(**datos_json)

        nueva_marca = Marca(
            nombre=datos.nombre,
            pais=datos.pais
        )

        db.session.add(nueva_marca)
        db.session.commit()

        return {
            "mensaje": "Marca registrada correctamente",
            "marca": {
                "id": nueva_marca.id,
                "nombre": nueva_marca.nombre,
                "pais": nueva_marca.pais
            }
        }, 201

    except ValidationError as error:
        return {
            "mensaje": "Error de validación",
            "errores": error.errors()
        }, 400


#-----------LISTAR_TODO
@categorias_bp.route("/marcas", methods=["GET"])
def listar_marcas():
    marcas = Marca.query.all()

    resultado = []

    for marca in marcas:
        resultado.append({
            "id": marca.id,
            "nombre": marca.nombre,
            "pais": marca.pais
        })

    return {
        "mensaje": "Marcas obtenidas correctamente",
        "marcas": resultado
    }, 200


#------------CONSULTAR X ID
@categorias_bp.route("/marcas/<int:id>", methods=["GET"])
def obtener_marca(id):
    marca = db.session.get(Marca, id)

    if marca is None:
        return {
            "mensaje": "Marca no encontrada"
        }, 404

    return {
        "mensaje": "Marca obtenida correctamente",
        "marca": {
            "id": marca.id,
            "nombre": marca.nombre,
            "pais": marca.pais
        }
    }, 200


#-------------Actualizar
@categorias_bp.route("/marcas/<int:id>", methods=["PUT"])
def actualizar_marca(id):
    marca = db.session.get(Marca, id)

    if marca is None:
        return {
            "mensaje": "Marca no encontrada"
        }, 404

    try:
        datos_json = request.get_json(silent=True) or {}
        datos = MarcaSchema(**datos_json)

        marca.nombre = datos.nombre
        marca.pais = datos.pais

        db.session.commit()

        return {
            "mensaje": "Marca actualizada correctamente",
            "marca": {
                "id": marca.id,
                "nombre": marca.nombre,
                "pais": marca.pais
            }
        }, 200

    except ValidationError as error:
        return {
            "mensaje": "Error de validación",
            "errores": error.errors()
        }, 400


#--------------- DELETE
@categorias_bp.route("/marcas/<int:id>", methods=["DELETE"])
def eliminar_marca(id):
    marca = db.session.get(Marca, id)

    if marca is None:
        return {
            "mensaje": "Marca no encontrada"
        }, 404

    db.session.delete(marca)
    db.session.commit()

    return {
        "mensaje": "Marca eliminada correctamente"
    }, 200

#------------------------------------DE EQUIPOS ---------------------------------


# POST: Registrar un equipo
@categorias_bp.route("/equipos", methods=["POST"])
def crear_equipo():
    try:
        datos_json = request.get_json(silent=True) or {}
        datos = EquipoSchema(**datos_json)

        # Verificar que exista la categoría
        categoria = db.session.get(Categoria, datos.categoria_id)

        if categoria is None:
            return {"mensaje": "La categoría no existe"}, 404

        # Verificar que exista la marca
        marca = db.session.get(Marca, datos.marca_id)

        if marca is None:
            return {"mensaje": "La marca no existe"}, 404

        nuevo_equipo = Equipo(
            nombre=datos.nombre,
            modelo=datos.modelo,
            descripcion=datos.descripcion,
            precio=datos.precio,
            stock=datos.stock,
            categoria_id=datos.categoria_id,
            marca_id=datos.marca_id
        )

        db.session.add(nuevo_equipo)
        db.session.commit()

        return {
            "mensaje": "Equipo registrado correctamente",
            "equipo": {
                "id": nuevo_equipo.id,
                "nombre": nuevo_equipo.nombre,
                "modelo": nuevo_equipo.modelo,
                "descripcion": nuevo_equipo.descripcion,
                "precio": nuevo_equipo.precio,
                "stock": nuevo_equipo.stock,
                "categoria_id": nuevo_equipo.categoria_id,
                "marca_id": nuevo_equipo.marca_id
            }
        }, 201

    except ValidationError as error:
        return {
            "mensaje": "Error de validación",
            "errores": error.errors()
        }, 400


# GET: Listar todos los equipos
@categorias_bp.route("/equipos", methods=["GET"])
def listar_equipos():
    equipos = Equipo.query.all()

    resultado = []

    for equipo in equipos:
        resultado.append({
            "id": equipo.id,
            "nombre": equipo.nombre,
            "modelo": equipo.modelo,
            "descripcion": equipo.descripcion,
            "precio": equipo.precio,
            "stock": equipo.stock,
            "categoria": equipo.categoria.nombre,
            "marca": equipo.marca.nombre,
            "imagen_url": equipo.imagen_url
        })

    return {
        "mensaje": "Equipos obtenidos correctamente",
        "equipos": resultado
    }, 200


# GET: Consultar equipo por ID
@categorias_bp.route("/equipos/<int:id>", methods=["GET"])
def obtener_equipo(id):
    equipo = db.session.get(Equipo, id)

    if equipo is None:
        return {"mensaje": "Equipo no encontrado"}, 404

    return {
        "mensaje": "Equipo obtenido correctamente",
        "equipo": {
            "id": equipo.id,
            "nombre": equipo.nombre,
            "modelo": equipo.modelo,
            "descripcion": equipo.descripcion,
            "precio": equipo.precio,
            "stock": equipo.stock,
            "categoria": equipo.categoria.nombre,
            "marca": equipo.marca.nombre,
            "imagen_url": equipo.imagen_url
        }
    }, 200


# PUT: Actualizar equipo
@categorias_bp.route("/equipos/<int:id>", methods=["PUT"])
def actualizar_equipo(id):
    equipo = db.session.get(Equipo, id)

    if equipo is None:
        return {"mensaje": "Equipo no encontrado"}, 404

    try:
        datos_json = request.get_json(silent=True) or {}
        datos = EquipoSchema(**datos_json)

        categoria = db.session.get(Categoria, datos.categoria_id)
        if categoria is None:
            return {"mensaje": "La categoría no existe"}, 404

        marca = db.session.get(Marca, datos.marca_id)
        if marca is None:
            return {"mensaje": "La marca no existe"}, 404

        equipo.nombre = datos.nombre
        equipo.modelo = datos.modelo
        equipo.descripcion = datos.descripcion
        equipo.precio = datos.precio
        equipo.stock = datos.stock
        equipo.categoria_id = datos.categoria_id
        equipo.marca_id = datos.marca_id

        db.session.commit()

        return {
            "mensaje": "Equipo actualizado correctamente",
            "equipo": {
                "id": equipo.id,
                "nombre": equipo.nombre,
                "modelo": equipo.modelo,
                "descripcion": equipo.descripcion,
                "precio": equipo.precio,
                "stock": equipo.stock,
                "categoria_id": equipo.categoria_id,
                "marca_id": equipo.marca_id
            }
        }, 200

    except ValidationError as error:
        return {
            "mensaje": "Error de validación",
            "errores": error.errors()
        }, 400


# DELETE: Eliminar equipo
@categorias_bp.route("/equipos/<int:id>", methods=["DELETE"])
def eliminar_equipo(id):
    equipo = db.session.get(Equipo, id)

    if equipo is None:
        return {"mensaje": "Equipo no encontrado"}, 404

    db.session.delete(equipo)
    db.session.commit()

    return {
        "mensaje": "Equipo eliminado correctamente"
    }, 200

#--

# POST: Subir imagen de un equipo a Cloudinary
@categorias_bp.route("/equipos/<int:id>/imagen", methods=["POST"])
def subir_imagen_equipo(id):
    equipo = db.session.get(Equipo, id)

    if equipo is None:
        return {"mensaje": "Equipo no encontrado"}, 404

    if "imagen" not in request.files:
        return {"mensaje": "No se encontró ninguna imagen"}, 400

    archivo = request.files["imagen"]

    if archivo.filename == "":
        return {"mensaje": "No se seleccionó ningún archivo"}, 400

    

    try:
        resultado = cloudinary.uploader.upload(
            archivo,
            folder="inventario_equipos",
            public_id=None
        )

        equipo.imagen_url = resultado["secure_url"]

        db.session.commit()

        return {
            "mensaje": "Imagen subida correctamente",
            "imagen_url": equipo.imagen_url
        }, 200

    except Exception as error:
        db.session.rollback()
        return {
            "mensaje": "Error al subir la imagen",
            "detalle": str(error)
        }, 500
