import foam
from config import FOAM_API_KEY, IS_PRODUCTION

foam.init(
    service_name="flight-trajectory-service",
    api_key=FOAM_API_KEY,
    is_production=IS_PRODUCTION,
    enable_db_instrumentation=True,
)