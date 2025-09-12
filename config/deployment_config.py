"""
Deployment configuration for Currency Exchange Agent
"""

# Google Cloud Project Configuration
PROJECT_ID = "ai-gov-project-471313"
LOCATION = "us-central1"
STAGING_BUCKET = "gs://1031865284301_us_import_content_with_faq_csv"

# Agent Configuration
AGENT_DISPLAY_NAME = "currency_exchange_agent"
AGENT_DESCRIPTION = "A currency exchange rate assistant"

# Endpoint Configuration
ENDPOINT_DISPLAY_NAME = "currency-exchange-agent-endpoint"
MACHINE_TYPE = "e2-standard-4"
MIN_REPLICA_COUNT = 1
MAX_REPLICA_COUNT = 3

# Dependencies
REQUIREMENTS = [
    "requests>=2.25.0",
    "urllib3>=1.21.1"
]

# Container Configuration
CONTAINER_ARGS = {
    "python_version": "3.10"
}

# Deployment Metadata
DEPLOYMENT_METADATA = {
    "version": "1.0.0",
    "author": "Currency Exchange Team",
    "created_date": "2025-09-11",
    "environment": "production"
}
