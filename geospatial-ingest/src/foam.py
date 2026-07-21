import foam
from src.config import FOAM_API_KEY, DEPLOYMENT_ENV

foam.init(
    service_name="geospatial-ingest",
    api_key=FOAM_API_KEY,
    is_production=(DEPLOYMENT_ENV == "prod"),
    enable_db_instrumentation=True,
)