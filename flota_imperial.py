from enum import Enum
from abc import ABC, abstractmethod

# ENUMERACIONES 

class Ubicacion(Enum):
    ENDOR = "Endor"
    CUMULO_RAIMOS = "Cúmulo Raimos"
    NEBULOSA_KALIIDA = "Nebulosa Kaliida"

class ClaseNave(Enum):
    EJECUTOR = "Ejecutor"
    ECLIPSE = "Eclipse"
    SOBERANO = "Soberano"

#CLASES ABSTRACTAS 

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

#SUBCLASES CONCRETAS

class EstacionEspacial(Nave):
    def __init__(self, nombre: str, catalogo_repuestos: list,
                 tripulacion: int, pasaje: int, ubicacion: Ubicacion):
        super().__init__(nombre, catalogo_repuestos)
        self._tripulacion = tripulacion
        self._pasaje = pasaje
        self._ubicacion = ubicacion

    def descripcion(self) -> str:
        return (f"[EstacionEspacial] {self._nombre} | "
                f"Tripulación: {self._tripulacion} | "
                f"Pasaje: {self._pasaje} | "
                f"Ubicación: {self._ubicacion.value}")


class NaveEstelar(Nave):
    def __init__(self, nombre: str, catalogo_repuestos: list,
                 tripulacion: int, pasaje: int, clase: ClaseNave):
        super().__init__(nombre, catalogo_repuestos)
        self._tripulacion = tripulacion
        self._pasaje = pasaje
        self._clase = clase

    def descripcion(self) -> str:
        return (f"[NaveEstelar] {self._nombre} | "
                f"Clase: {self._clase.value} | "
                f"Tripulación: {self._tripulacion} | "
                f"Pasaje: {self._pasaje}")


class CazaEstelar(Nave, UnidadCombate):
    def __init__(self, nombre: str, catalogo_repuestos: list,
                 dotacion: int, id_combate: str, clave_cifrada: int):
        Nave.__init__(self, nombre, catalogo_repuestos)
        UnidadCombate.__init__(self, id_combate, clave_cifrada)
        self._dotacion = dotacion

    def descripcion(self) -> str:
        return (f"[CazaEstelar] {self._nombre} | "
                f"Dotación: {self._dotacion} | "
                f"ID Combate: {self._id_combate} | "
                f"Clave Cifrada: {self._clave_cifrada}")

