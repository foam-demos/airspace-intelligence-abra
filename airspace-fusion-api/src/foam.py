import foam
from asi.settings import FOAM_COLLECTOR_TOKEN, ENVIRONMENT

foam.init(
    service_name="airspace-fusion-api",
    api_key=f"Bearer {FOAM_COLLECTOR_TOKEN}",
    is_production=(ENVIRONMENT == "production"),
    enable_db_instrumentation=True,
)