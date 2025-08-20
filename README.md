Proyecto de Detección de Amenazas con IA

Este proyecto es parte del reto "Desenvolvedor - IA - ES - Reto Paul" y consiste en desarrollar una API con FastAPI para detección de anomalías en registros de acceso utilizando un modelo Isolation Forest.

Arquitectura y Componentes

La aplicación está compuesta por los siguientes módulos principales:

- app/main.py: Define la API (FastAPI) con los endpoints `/health` y `/analyze`.
- app/model.py: Contiene la lógica para cargar y ejecutar el modelo de detección.
- app/train.py: Script para entrenar el modelo de Isolation Forest a partir de datos de registros de acceso.
- models/: Carpeta donde se guarda el modelo entrenado (`isoforest.joblib`).
- tests/sample_payload.json: Datos de prueba con registros ficticios.
- docs/: Carpeta para almacenar evidencias y documentación.

Flujo de funcionamiento:
1. El usuario envía datos JSON de eventos de acceso al endpoint `/analyze`.
2. La API pasa estos datos al modelo entrenado.
3. El modelo genera puntajes de anomalía y clasifica cada evento como seguro o amenaza.
4. La respuesta incluye un resumen y acciones sugeridas.


Conjunto de Datos

Para este reto se utilizó un conjunto de datos ficticio de registros de acceso, inspirado en datasets públicos de Kaggle sobre tráfico de red y eventos de login.  
Se emplean datos sintéticos para garantizar privacidad y facilitar pruebas reproducibles.

Ejecución Local (sin Docker)

1. Clonar o descargar el proyecto

´´´bash
git clone https://github.com/laurarc88/ml-Desafio---Desenvolvedor---IA---ES---Reto-Paul.git
cd ml-Desafio---Desenvolvedor---IA---ES---Reto-Paul/reto-ia

2. Crear y activar entorno virtual

´´´bash
python3 -m venv ~/.venvs/reto-ia
source ~/.venvs/reto-ia/bin/activate

3. Instalar dependencias

´´´bash
pip install -r requirements.txt

4. Entrenar el modelo

´´´bash
python -m app.train

5. Iniciar el servidor

´´´bash
uvicorn app.main:app --reload

6. Probar el endpoint

´´´bash
curl -s -X POST http://127.0.0.1:8000/analyze   -H "Content-Type: application/json"   -d @tests/sample_payload.json

---
Evidencias

- Captura de OpenAPI (captura_openapi.png): Interfaz automática de la API (Swagger UI).
- Ejemplo de respuesta (ejemplo_respuesta.json):Salida de ejemplo con eventos clasificados.
- Captura de análisis con formato (captura_analyze.png): Visualización de los resultados del análisis.

Todas las evidencias se encuentran en la carpeta docs/.

Todas las evidencias están en la carpeta "docs/"
