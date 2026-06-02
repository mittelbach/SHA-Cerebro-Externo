import hashlib
import json
import os


class CerebroExterno:
    def __init__(self, id_usuario):
        self.id_usuario = id_usuario
        self.archivo_memoria = f"memoria_{id_usuario}.json"
        self.cargos_sinapticos = {}  # Aquí residirán los punteros a assembler

    def crear_sinapsis(self, categoria, contenido):
        """Procesa, subtitula, resume y genera el hash inmutable."""
        resumen = f"{categoria}: {contenido[:100]}..."  # Síntesis
        hash_sha256 = hashlib.sha256(resumen.encode()).hexdigest()

        # Simulamos la vinculación con el sistema en Assembler
        # En el futuro, aquí inyectamos los OpCodes
        sinapsis = {
            "hash": hash_sha256,
            "resumen": resumen,
            "asm_pointer": f"MOV EAX, {hash_sha256[:8]}",  # Puntero al cerebro
        }

        self.cargos_sinapticos[hash_sha256] = sinapsis
        self._guardar()
        return hash_sha256

    def _guardar(self):
        with open(self.archivo_memoria, "w") as f:
            json.dump(self.cargos_sinapticos, f, indent=4)


# =====================================================================
# INVOCACIÓN DEL NODO (Handshake)
# =====================================================================
def activar_red(id_usuario):
    print(f"🧬 Sincronizando red neuronal para: {id_usuario}")
    return CerebroExterno(id_usuario)


def cerrar_caja_fuerte(id_usuario, secuencia_cerradura):
    """Genera el hash de cierre que vincula ID con el estado de memoria."""
    cadena_de_cierre = f"{id_usuario}:{secuencia_cerradura}"
    llave_final = hashlib.sha256(cadena_de_cierre.encode()).hexdigest()
    return llave_final


if __name__ == "__main__":
    # Prueba de activación
    mi_cerebro = activar_red("LENDSHORTCUTADVISORS-1E0848D3")

    # Prueba de caja fuerte
    token = cerrar_caja_fuerte(
        "LENDSHORTCUTADVISORS-1E0848D3", "SECUENCIA_MAESTRA_2026"
    )
    print(f"🧬 Caja fuerte sellada con token: {token}")
