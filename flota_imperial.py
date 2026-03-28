from enum import Enum
from abc import ABC, abstractmethod

# ── ENUMERACIONES ──────────────────────────────────────────────

class Ubicacion(Enum):
    ENDOR = "Endor"
    CUMULO_RAIMOS = "Cúmulo Raimos"
    NEBULOSA_KALIIDA = "Nebulosa Kaliida"

class ClaseNave(Enum):
    EJECUTOR = "Ejecutor"
    ECLIPSE = "Eclipse"
    SOBERANO = "Soberano"

# ── CLASES ABSTRACTAS ──────────────────────────────────────────

class UnidadCombate(ABC):
    def __init__(self, id_combate: str, clave_cifrada: int):
        self._id_combate = id_combate
        self._clave_cifrada = clave_cifrada

class Nave(ABC):
    def __init__(self, nombre: str, catalogo_repuestos: list):
        self._nombre = nombre
        self._catalogo_repuestos = catalogo_repuestos

    @abstractmethod
    def descripcion(self) -> str:
        pass

    