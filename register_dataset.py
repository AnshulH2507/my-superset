import requests
import json

# --- CONFIGURATION (Update these!) ---
SUPERSET_URL = "http://localhost:8088"
USERNAME = "adminuser"
PASSWORD = "admin123"  # <-- Put your actual password here
DATABASE_ID = 2                   # <-- Put your actual DB ID here (from your error log, it looked like 2)

PARQUET_FILE_PATH = "s3://processed-data/occurrence.parquet"
VIEW_NAME = "occurrence_view"
# -------------------------------------

def main():
    # 1. Create a Session (This works like a browser, saving cookies automatically)
    session = requests.Session()
    
    # --- Step A: Login ---
    print(f"--- Logging in as {USERNAME} ---")
    login_url = f"{SUPERSET_URL}/api/v1/security/login"
    payload = {
        "username": USERNAME,
        "password": PASSWORD,
        "provider": "db",
        "refresh": True
    }
    
    try:
        # We use session.post instead of requests.post
        response = session.post(login_url, json=payload)
        response.raise_for_status()
        access_token = response.json().get("access_token")
        print("✅ Login Successful (Session Cookie Saved)")
    except Exception as e:
        print(f"❌ Login Failed: {e}")
        print(response.text)
        return

    # --- Step B: Get CSRF Token ---
    print("\n--- Fetching CSRF Token ---")
    csrf_url = f"{SUPERSET_URL}/api/v1/security/csrf_token/"
    headers = {"Authorization": f"Bearer {access_token}"}
    
    try:
        # The session automatically sends the cookie we got from login
        response = session.get(csrf_url, headers=headers)
        response.raise_for_status()
        csrf_token = response.json().get("result")
        print("✅ CSRF Token Retrieved")
    except Exception as e:
        print(f"❌ CSRF Fetch Failed: {e}")
        print(response.text)
        return

    # --- Step C: Register the View ---
    print(f"\n--- Registering View '{VIEW_NAME}' on DB {DATABASE_ID} ---")
    execute_url = f"{SUPERSET_URL}/api/v1/sqllab/execute/"
    
    sql_command = f"""
    CREATE OR REPLACE VIEW "{VIEW_NAME}" AS 
    SELECT * FROM '{PARQUET_FILE_PATH}';
    """
    
    payload = {
        "database_id": DATABASE_ID,
        "sql": sql_command,
        "schema": "main",
        "select_as_cta": False,
        "ctas_method": "TABLE",
        "runAsync": False,
        # "json": True
    }
    
    # We send BOTH the Bearer token AND the CSRF token
    # The Session object handles the Cookies for us silently
    headers = {
        "Authorization": f"Bearer {access_token}",
        "X-CSRFToken": csrf_token,
        "Content-Type": "application/json",
        "Referer": SUPERSET_URL
    }
    
    try:
        response = session.post(execute_url, json=payload, headers=headers)
        response.raise_for_status()
        print("✅ --- SUCCESS! ---")
        print(f"View '{VIEW_NAME}' registered.")
        # print("Response:", response.json()) # Uncomment to see full data
    except Exception as e:
        print(f"❌ SQL Execution Failed: {e}")
        print(f"Superset Error: {response.text}")

if __name__ == "__main__":
    main()