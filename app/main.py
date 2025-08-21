from fastapi import FastAPI
from pydantic import BaseModel, Field
from model_utils import predecir  # Asegúrate de tener esta función definida correctamente

# Inicialización de la app con detalles visuales
app = FastAPI(
    title="API Clasificadora de PQR",
    description="""
    Esta API clasifica textos ingresados como **Petición**, **Queja** o **Reclamo** (PQR) 
    utilizando un modelo de procesamiento de lenguaje natural.

    Puedes probar el clasificador enviando un texto en el campo correspondiente.
    """,
    version="1.0.0",
    swagger_ui_parameters={
        "docExpansion": "none",              # Contrae los endpoints por defecto
        "defaultModelsExpandDepth": -1,      # Oculta los modelos por defecto
        "displayRequestDuration": True       # Muestra la duración de cada request
    }
)

# Modelo de entrada con ejemplo
class EntradaTexto(BaseModel):
    texto: str = Field(
        ...,
        title="Texto del usuario",
        example="Quiero reportar una falla en el servicio de atención al cliente"
    )

# Modelo de salida para la respuesta
class SalidaClasificacion(BaseModel):
    clasificación: str

# Endpoint de clasificación
@app.post(
    "/clasificar",
    response_model=SalidaClasificacion,
    tags=["Clasificación"],
    summary="Clasifica texto como Petición, Queja o Reclamo",
    description="Recibe un texto libre y devuelve su clasificación automática como P, Q o R."
)
def clasificar_texto(data: EntradaTexto):
    resultado = predecir(data.texto)
    return {"clasificación": resultado}
