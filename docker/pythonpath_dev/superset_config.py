import os

# ---------------------------------------------------------
# 1. CRITICAL: PROXY & HTTPS FIXES
# ---------------------------------------------------------
# Tells Superset to trust Nginx headers (fixes 401/Invalid Password)
ENABLE_PROXY_FIX = True
# Enforce HTTPS for all internal links
PREFERRED_URL_SCHEME = 'https'

# ---------------------------------------------------------
# 2. CORE SETTINGS
# ---------------------------------------------------------
SECRET_KEY = os.environ.get("SUPERSET_SECRET_KEY", "CHANGE_THIS_TO_A_LONG_RANDOM_STRING")
ROW_LIMIT = 5000

# ---------------------------------------------------------
# 3. IFRAME LOGIN & COOKIE FIXES (The "Nuclear" Option)
# ---------------------------------------------------------
# DISABLING CSRF IS REQUIRED FOR IFRAME LOGINS TO WORK
# This fixes the "Invalid Password" loop
WTF_CSRF_ENABLED = False

# Cookie settings to allow cross-domain embedding
SESSION_COOKIE_SAMESITE = 'None'  # Must be string 'None'
SESSION_COOKIE_SECURE = True      # Must be True for 'None' to work
SESSION_COOKIE_HTTPONLY = True    # Good for security

# Allow Public users to view dashboards (Optional but recommended)
PUBLIC_ROLE_LIKE_GAMMA = True

# ---------------------------------------------------------
# 4. SECURITY & EMBEDDING (TALISMAN)
# ---------------------------------------------------------
TALISMAN_ENABLED = True

TALISMAN_CONFIG = {
    # Remove strict policies that block iframes
    "content_security_policy": None,
    "frame_options": None,
    "force_https": True
}

# ---------------------------------------------------------
# 5. CORS (Cross-Origin Resource Sharing)
# ---------------------------------------------------------
ENABLE_CORS = True
CORS_OPTIONS = {
    "supports_credentials": True,
    "allow_headers": ["*"],
    "resources": ["*"],
    "origins": ["http://localhost:3000", "https://localhost:3000", "*"] 
}

# Enable the Embedded feature flag (for specific embedded dashboards)
FEATURE_FLAGS = {
    "EMBEDDED_SUPERSET": True
}

# ---------------------------------------------------------
# 6. DATABASE & PERFORMANCE
# ---------------------------------------------------------
SQLLAB_ASYNC_TIME_LIMIT_SEC = 60 * 60 * 6
