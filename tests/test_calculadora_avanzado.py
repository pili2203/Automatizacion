import pytest
from calculadora import sumar, restar, multiplicar, dividir

#------FIXTURES--------

##esto crea una fixture que devuelve una tupla (20,5), sirve apra evitar repetir estos daros en multiples test

@pytest.fixture    
def numeros_enteros():
    """prepara dos entereos comunes."""
    return 20,500

@pytest.fixture
def numeros_decimales():
    """Prepara dos números decimales para pruebas de precisión."""
    return 0.1, 0.2

# ----- TESTS CON FIXTURES -----

##usamos la fixture asi

def test_dividir_enteros(numeros_enteros):
    a,b = numeros_enteros
    assert dividir (a,b) == 0.04

def test_multiplicar_enteros(numeros_enteros):
    """Test que usa la fixture de números enteros para probar la multiplicación."""
    a, b = numeros_enteros
    assert multiplicar(a, b) == 10000

# ----- TESTS PARAMETRIZADOS -----

"""@pytest.mark.parametrize Parametrizacion y markers: Probar multiples valores en su  solo test"""

@pytest.mark.parametrize (
    "a,b,esperado",
    [
        (1,2,3),
        (-1,-1,-2),
        (2.5,0.5,3),
        (0,0,0)
    ]
)
def test_suma_varios(a,b,esperado):
    assert sumar(a,b) == esperado

@pytest.mark.parametrize(
    "a,b,esperado", 
    [
        (10, 5, 5),     # Enteros positivos
        (-1, -2, 1),    # Enteros negativos
        (3.5, 1.5, 2),  # Decimales
        (0, 0, 0)       # Caso cero
    ]
)
def test_restar_varios(a, b, esperado):
    """Test parametrizado que prueba la función restar con diversos valores."""
    assert restar(a, b) == esperado


# ----- TESTS CON ETIQUETAS (MARKS) -----

## @pytest.mark.<etiqueta>  Agrupar o filtrar tests
## las etiquetas(smoke,exeption,etc) permite filtrar que test ejecutar

@pytest.mark.smoke()     ##pytest -v -m smoke "solo ejecuta tests criticos"
def test_sumar_smoke():
    assert sumar (5,5) == 10

@pytest.mark.smoke
def test_restar_smoke():
    """Test básico etiquetado como 'smoke' para pruebas rápidas."""
    assert restar(10, 8) == 2

@pytest.mark.exception   ## pytest -v -m exception "solo ejecuta tests que validan errores"
def test_dividir_por_cero():
    with pytest.raises(ValueError) as excifo:
        dividir(1,0)
    assert "no se puede dividir por cero" in str(excifo.value)

# ----- TESTS CON ASERCIONES DE PRECISIÓN -----

def test_multiplicar_preciso(numeros_decimales):
    """Test que verifica la precisión de multiplicación con números decimales."""
    a, b = numeros_decimales
    resultado = multiplicar(a, b)
    # Usando pytest.approx para comparación con tolerancia
    assert resultado == pytest.approx(0.02, abs=1e-8)

def test_dividir_preciso():
    """Test que verifica la precisión en división con resultado periódico."""
    resultado = dividir(1, 3)
    # Usando pytest.approx para comparación con tolerancia relativa
    assert resultado == pytest.approx(0.333333, rel=1e-4)
