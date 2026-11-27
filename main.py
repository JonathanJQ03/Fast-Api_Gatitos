from re import S
from fastapi import FastAPI
from pydantic import BaseModel
#Creación de la instancia de la API
app = FastAPI()
#Tener una lista de gatitos para almacenar los gatitos para probar el CRUD
gatitosHardcodeados = [
    {
        "nombre": "Garfield",
        "raza": "Siames",
        "descripcion": "Garfield es un gatito siamés de color naranja con ojos azules y una personalidad juguetona.",
        "edad": 5,
        "meses": 60,
        "adoptado": False
    },
    {
        "nombre": "Tom",
        "raza": "Siames",
        "descripcion": "Tom es un gatito siamés de color naranja con ojos azules y una personalidad juguetona.",
        "edad": 5,
        "meses": 60,
        "adoptado": False
    },
    {
        "nombre": "Garfield Two",
        "raza": "Siames",
        "descripcion": "Garfield es un gatito siamés de color naranja con ojos azules y una personalidad juguetona.",
        "edad": 5,
        "meses": 60,
        "adoptado": False
    }
]
#Modelo Base del Cuerpo de los Gatitos
class Gatito(BaseModel):
    nombre: str
    raza: str
    descripcion: str
    edad: int
    meses: int
    adoptado: bool

#Endpoint raiz y lo que debe retornar mediante una funcion
@app.get("/")
def read_root():
    return {"Adopta un gatito": "Bienvenido a la pagina de adopción de gatitos"}

@app.get("/todos-los-gatitos")
def obtener_gatitos():
    return gatitosHardcodeados

@app.post("/gatitos/")
#Enviar directamente todo el objeto Gatito
#El objeto es "gatito" pero el tipo de dato es el modelo que se ha declarado "Gatito"
async def crear_gatito(gatito : Gatito):
   gatitosHardcodeados.append(gatito)
   return {"mensaje": "Gatito creado correctamente", "gatito": gatito}


