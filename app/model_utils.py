
import joblib
import re
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer

stop_words_es = set(stopwords.words('spanish'))
custom_stopwords = {'señor', 'señora', 'estimado', 'estimada', 'cordial', 'saludo',
                    'atentamente', 'favor', 'gracias', 'muchas', 'desde', 'ya'}
stop_words_es.update(custom_stopwords)

# Cargar modelo y vectorizador
modelo = joblib.load("modelo_pqr.pkl")  # Asegúrate de guardar el vectorizador con el modelo

def limpiar_texto(texto):
    texto = texto.lower()
    texto = re.sub(r'[^a-záéíóúñü\s]', '', texto)
    palabras = texto.split()
    palabras = [p for p in palabras if p not in stop_words_es]
    return ' '.join(palabras)

def predecir(texto):
    texto_limpio = limpiar_texto(texto)
    return modelo.predict([texto_limpio])[0]
