import sys
import os

# Add current directory to path so imports work
sys.path.append(os.getcwd())

try:
    from utils.db import get_connection, resolve_host_to_ipv4
except ImportError:
    # Fallback if running from a different directory depth
    sys.path.append(os.path.join(os.getcwd(), 'backend'))
    from utils.db import get_connection, resolve_host_to_ipv4

from dotenv import load_dotenv

# Load env - explicitly look for .env in current dir
load_dotenv()

print("--- DB Connection Test ---")
host = os.getenv('DB_HOST')
print(f"DB_HOST: {host}")
print(f"DB_USER: {os.getenv('DB_USER')}")
print(f"DB_PORT: {os.getenv('DB_PORT')}")

if not host:
    print("ERROR: DB_HOST is empty. Check your .env file.")
    exit(1)

resolved_ip = resolve_host_to_ipv4(host)
print(f"Resolved IPv4: {resolved_ip}")

try:
    print("Attempting connection...")
    conn = get_connection()
    print("✅ CONNECTION SUCCESSFUL!")
    cur = conn.cursor()
    cur.execute("SELECT version();")
    print(f"Server version: {cur.fetchone()[0]}")
    conn.close()
except Exception as e:
    print(f"❌ CONNECTION FAILED: {e}")
