# Figuras del libro

Los scripts de esta carpeta generan las figuras SVG que usa el libro, en `src/img/unidadN/`.

| Script | Figuras |
|---|---|
| `u1_u2.py` | 1.1 algoritmo de la división, 1.2 Euclides como teselado, 1.3 diofánticas y ternas pitagóricas, 1.4 triángulo de Brahmagupta, 2.1 el n-ésimo primo, 2.2 criba de Eratóstenes |
| `u3_u4.py` | 3.1 triángulo de Pascal módulo p, 3.2 collares de Fermat, 4.1 la función φ |
| `u5_u6.py` | 5.1 reloj módulo 5, 5.2 tabla de ℤ₁₂, 5.3 teorema chino del resto, 6.1 convergentes y Pell, 6.2 curva elíptica |

`estilo.py` fija la paleta, la tipografía y la forma de guardar (texto como texto, identificadores estables), de modo que volver a correr un script sin cambios no altera el SVG.

Para regenerarlas:

```
cd graficas
python3 u1_u2.py && python3 u3_u4.py && python3 u5_u6.py
```

Requiere Python 3 con `numpy` y `matplotlib`. Los estilos de presentación están en `theme/figuras.css`.
