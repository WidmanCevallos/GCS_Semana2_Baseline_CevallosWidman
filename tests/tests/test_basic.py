import sys
import os

# Añadir la carpeta src al camino de búsqueda para poder importar main
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from main import generar_turno

def test_funcionamiento_basico():
    resultado = generar_turno(10)
    assert "10" in resultado
    print("✅ Test de integridad: PASADO")

if __name__ == "__main__":
    test_funcionamiento_basico()