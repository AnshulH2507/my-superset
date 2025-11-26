import os

# ---------------------------------------------------------
# 1. CORE & SECURITY
# ---------------------------------------------------------
# A random secret key to sign cookies.
# In production, this should be set as an Env Var, but for this setup,
# we will set a default if the env var is missing.
SECRET_KEY = os.environ.get("SUPERSET_SECRET_KEY", "CHANGE_THIS_TO_A_LONG_RANDOM_STRING")

# Disable the "Row Limit" warning for large datasets
ROW_LIMIT = 5000
# COOKIE SETTINGS FOR HTTPS
    SESSION_COOKIE_SAMESITE = 'None'
    SESSION_COOKIE_SECURE = True
    SESSION_COOKIE_HTTPONLY = True
# ---------------------------------------------------------
# 2. EMBEDDING & CORS (Critical for Phase 5)
# ---------------------------------------------------------
# Allow your frontend (Vercel) to talk to Superset
ENABLE_CORS = True
CORS_OPTIONS = {
    "supports_credentials": True,
    "allow_headers": ["*"],
    "resources": ["*"],
    "origins": ["http://localhost:3000", "*"] 
}

# Enable the Embedded feature flag
FEATURE_FLAGS = {
    "EMBEDDED_SUPERSET": True
}

# ---------------------------------------------------------
# 3. PUBLIC ACCESS (Talisman & Headers)
# ---------------------------------------------------------
# Since you are accessing via HTTP (IP address) initially, 
# we disable Talisman to prevent HTTPS enforcement errors.
# Once you have a domain + SSL, set this to True.
TALISMAN_ENABLED = True 

# Allow Superset to be displayed in an iframe (Essential for embedding)
HTTP_HEADERS = {
    "X-Frame-Options": "ALLOWALL"
}

# ---------------------------------------------------------
# 4. DATABASE
# ---------------------------------------------------------
# Increase timeout for long queries (optional but good for analytics)
SQLLAB_ASYNC_TIME_LIMIT_SEC = 60 * 60 * 6  # 6 hours
