use foam_rust::{Config, init};
use crate::config::{FOAM_API_KEY, IS_PROD};

pub fn setup_observability() {
    init(Config {
        service_name: "optimization-engine".to_string(),
        api_key: FOAM_API_KEY.to_string(),
        is_production: *IS_PROD,
    });
}