"""
Módulo de utilidades para la conexión a la base de datos.
Este módulo provee la funcionalidad para conectarse a una base de datos PostgreSQL utilizando psycopg2.
Incluye la carga de variables de entorno desde un archivo .env para obtener las credenciales de la base de datos."""
import psycopg2
import os 
import socket
from dotenv import load_dotenv

load_dotenv()

def resolve_host_to_ipv4(host):
    """Resuelve un hostname a una dirección IPv4."""
    try:
        # getaddrinfo con AF_INET fuerza IPv4
        addr_info = socket.getaddrinfo(host, None, socket.AF_INET)
        # El primer resultado es suficiente (familia, tipo, proto, canonname, sockaddr)
        # sockaddr es (address, port) para AF_INET
        return addr_info[0][4][0]
    except Exception as e:
        print(f"Error resolviendo IPv4 para {host}: {e}")
        # Si falla, devolvemos el host original y dejamos que psycopg2 lo intente
        return host

#Se carga la conexion a la base de datos
def get_connection():
    """Establece una conexión a la base de datos PostgreSQL utilizando las credenciales del entorno."""
    
    # Resolver host a IPv4 para evitar intentos de conexión IPv6 fallidos en Docker
    raw_host = os.getenv('DB_HOST')
    ipv4_host = resolve_host_to_ipv4(raw_host)

    conn = {
            'host': ipv4_host,
            'dbname': os.getenv('DB_NAME'),
            'user': os.getenv('DB_USER'),
            'password': os.getenv('DB_PASSWORD'),
            'port':os.getenv('DB_PORT')}
    return psycopg2.connect(**conn)

import json

def null_parse(value):
    """
    Convierte valores 'nulos' representados como texto, JSON vacíos, listas o dicts vacíos a None de Python
    """
    if value is None:
        return None

    # Si es lista o dict vacíos, también retorna None
    if isinstance(value, (list, dict)) and len(value) == 0:
        print('si')
        return None

    if isinstance(value, str):
        v = value.strip().lower()
        if v in ('null', 'none', ''):
            return None
        try:
            parsed = json.loads(value)
            if parsed == {} or parsed == []:
                return None
        except Exception:
            pass

    return value


