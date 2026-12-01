from typing import Sequence


def calcular_promedio(numeros: Sequence[float]) -> float:
    """Calcula y devuelve el promedio aritmético de una secuencia de números.

    Args:
        numeros (Sequence[float]): Lista o secuencia de valores numéricos
            (enteros o flotantes).

    Returns:
        float: Promedio aritmético calculado como la suma de los elementos
            dividida entre el total de elementos.

    Raises:
        ValueError: Si la secuencia ``numeros`` está vacía.
    """
    # Validar que exista al menos un elemento para evitar división por cero
    if len(numeros) == 0:
        raise ValueError("No se puede calcular el promedio de una lista vacía.")

    # Sumar los elementos y dividir entre la cantidad total
    return sum(numeros) / len(numeros)


if __name__ == "__main__":
    # Ejemplo de uso con una lista de números
    valores = [8.5, 9.0, 10.0, 7.5]
    promedio = calcular_promedio(valores)
    print(f"El promedio es: {promedio:.2f}")
