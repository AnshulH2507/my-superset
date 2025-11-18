# docker/superset_config_docker.py

FEATURE_FLAGS = {
    "EMBEDDED_SUPERSET": True
}

ENABLE_CORS = True
CORS_OPTIONS = {
    'supports_credentials': True,
    'allow_origins': ['http://localhost:5173', 'http://localhost:3000'], # Allow your Vite/React localports
    'allow_headers': ['*'],
    'resources': [r"/api/v1/*"], 
}

# This needs to be a long random string.
# It MUST match the secret key we used earlier, or be a new specific one for Guest Tokens.
GUEST_TOKEN_JWT_SECRET = "test-secret-change-me-in-prod"
GUEST_TOKEN_JWT_ALGO = "HS256"