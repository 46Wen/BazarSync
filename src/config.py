"""Configuración central de BazarSync.

Los parámetros de conexión a MySQL se leen de variables de entorno (o de un
fichero ``.env`` en la raíz del proyecto), de modo que no hay credenciales
escritas en el código. Copia ``.env.example`` a ``.env`` y ajústalo.
"""
import os
from pathlib import Path

import mysql.connector

RAIZ_PROYECTO = Path(__file__).resolve().parent.parent
ASSETS_DIR = RAIZ_PROYECTO / "assets"


def _cargar_env(ruta=RAIZ_PROYECTO / ".env"):
    """Carga un fichero .env sencillo (CLAVE=valor) sin dependencias externas."""
    if not ruta.exists():
        return
    for linea in ruta.read_text(encoding="utf-8").splitlines():
        linea = linea.strip()
        if not linea or linea.startswith("#") or "=" not in linea:
            continue
        clave, valor = linea.split("=", 1)
        os.environ.setdefault(clave.strip(), valor.strip().strip('"').strip("'"))


_cargar_env()

DB_CONFIG = {
    "host": os.getenv("BAZARSYNC_DB_HOST", "127.0.0.1"),
    "port": int(os.getenv("BAZARSYNC_DB_PORT", "3306")),
    "user": os.getenv("BAZARSYNC_DB_USER", "root"),
    "password": os.getenv("BAZARSYNC_DB_PASSWORD", ""),
    "database": os.getenv("BAZARSYNC_DB_NAME", "BazarSync"),
}


def conectar():
    """Devuelve una nueva conexión a la base de datos MySQL de BazarSync."""
    return mysql.connector.connect(**DB_CONFIG)


def ruta_asset(nombre):
    """Ruta absoluta a un recurso gráfico (funciona desde cualquier directorio)."""
    return str(ASSETS_DIR / nombre)
