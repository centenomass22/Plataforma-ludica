"""Utilidades criptográficas para derivar y verificar contraseñas con PBKDF2-SHA256."""

import hashlib
import hmac
import secrets

ALGORITMO = "pbkdf2_sha256"
ITERACIONES_PBKDF2 = 600_000
TAMANO_SAL_BYTES = 16


def generar_hash(contrasena: str) -> str:
    """Genera un hash PBKDF2-SHA256 con sal aleatoria en formato estándar del proyecto."""
    sal = secrets.token_bytes(TAMANO_SAL_BYTES)
    derivado = hashlib.pbkdf2_hmac(
        "sha256",
        contrasena.encode("utf-8"),
        sal,
        ITERACIONES_PBKDF2,
    )
    return f"{ALGORITMO}${ITERACIONES_PBKDF2}${sal.hex()}${derivado.hex()}"


def verificar_contrasena(contrasena: str, hash_guardado: str) -> bool:
    """Verifica en tiempo constante si la contraseña coincide con el hash guardado."""
    partes = hash_guardado.split("$")
    if len(partes) != 4:
        return False
    algoritmo, iteraciones_str, sal_hex, hash_hex = partes
    if algoritmo != ALGORITMO:
        return False
    try:
        iteraciones = int(iteraciones_str)
        sal = bytes.fromhex(sal_hex)
    except ValueError:
        return False
    calculado = hashlib.pbkdf2_hmac(
        "sha256",
        contrasena.encode("utf-8"),
        sal,
        iteraciones,
    ).hex()
    return hmac.compare_digest(calculado, hash_hex)
