# 5.4 Unidades módulo n y congruencias lineales

## El grupo de unidades \\(\mathbb{Z}_n^\ast\\)

**Definición.** Un elemento \\(a\in\mathbb{Z}\\) (o su clase de congruencia módulo \\(n\\)) se llama una **unidad módulo \\(n\\)** si existe \\(b\in\mathbb{Z}\\) tal que \\(ab\equiv1\pmod n\\); a tal \\(b\\) se le llama un **inverso de \\(a\\) módulo \\(n\\)**. El conjunto de las clases de unidades módulo \\(n\\) se denota
\\[ \mathbb{Z}_n^\ast = \\{a\in\\{0,1,\dots,n-1\\} : a \text{ es unidad módulo } n\\}. \\]

**Proposición 5.22.** *\\(a\\) es unidad módulo \\(n\\) si y solo si \\(\gcd(a,n)=1\\). En consecuencia, \\(|\mathbb{Z}_n^\ast|=\varphi(n)\\), y el inverso de una unidad es único módulo \\(n\\).*

*Demostración.* Si \\(\gcd(a,n)=1\\), por el Corolario 1.18, existen \\(x,y\in\mathbb{Z}\\) con \\(ax+ny=1\\); reduciendo módulo \\(n\\), \\(ax\equiv1\pmod n\\), así que \\(b=x\\) es un inverso de \\(a\\). Recíprocamente, si \\(ab\equiv1\pmod n\\), entonces \\(n\mid(ab-1)\\), digamos \\(ab-1=nk\\), es decir, \\(ab-nk=1\\); por la Proposición 1.32, esto implica \\(\gcd(a,n)\mid1\\), luego \\(\gcd(a,n)=1\\).

La cardinalidad \\(|\mathbb{Z}_n^\ast|=\varphi(n)\\) es entonces inmediata de la definición de φ (Sección 4.2). Para la unicidad del inverso: si \\(ab\equiv1\pmod n\\) y \\(ab'\equiv1\pmod n\\), entonces \\(ab\equiv ab'\pmod n\\), y como \\(\gcd(a,n)=1\\), la Proposición 5.1(vi) permite cancelar \\(a\\), dando \\(b\equiv b'\pmod n\\). \\(\blacksquare\\)

**Observación 5.23.** El conjunto \\(\mathbb{Z}_n^\ast\\), con la multiplicación módulo \\(n\\), forma un **grupo abeliano finito** de orden \\(\varphi(n)\\) (cerradura: producto de unidades es unidad, por la Proposición 1.19(vi)-tipo argumento con primos; asociatividad y conmutatividad heredadas de \\(\mathbb{Z}\\); neutro \\(1\\); inversos por la Proposición 5.22). El Teorema de Euler (Teorema 5.10) es, en este lenguaje, la afirmación de que **todo elemento de un grupo finito de orden \\(m\\) satisface \\(g^m=e\\)** (el elemento neutro), aplicada a \\(\mathbb{Z}_n^\ast\\); esta es una de las conexiones más directas entre la teoría de números elemental y la teoría de grupos, que se explora con más profundidad en cursos de álgebra abstracta.

<figure class="figura">
<img src="../img/unidad5/unidades-modulo-12.svg" alt="Tabla de multiplicar módulo 12 con las unidades 1, 5, 7 y 11 resaltadas" width="520">
<figcaption><strong>Figura 5.2.</strong> Tabla de multiplicar de \(\mathbb{Z}_{12}\). Las unidades \(1,5,7,11\) (en azul) son las clases con \(\gcd(a,12)=1\), y hay \(\varphi(12)=4\). Cada fila de una unidad contiene un 1 (su inverso, en naranja), y los productos entre unidades vuelven a ser unidades. Las filas de los demás elementos nunca alcanzan el 1.</figcaption>
</figure>

## Congruencias lineales

**Definición.** Una **congruencia lineal** es una expresión de la forma \\(ax\equiv b\pmod n\\), donde \\(a,b,n\\) son enteros dados (\\(n>0\\), \\(a\ne0\\)) y \\(x\\) es la incógnita. Dos soluciones \\(x_1,x_2\\) se consideran **la misma solución** si \\(x_1\equiv x_2\pmod n\\); así, "el número de soluciones" de una congruencia lineal se entiende siempre como el número de soluciones incongruentes módulo \\(n\\), es decir, distintas dentro de un sistema completo de residuos.

**Proposición 5.24 (existencia y número de soluciones).** *Sean \\(a,b,n\in\mathbb{Z}\\), \\(n>0\\), \\(a\ne0\\), y sea \\(d=\gcd(a,n)\\). La congruencia \\(ax\equiv b\pmod n\\) tiene solución si y solo si \\(d\mid b\\). En tal caso, tiene exactamente \\(d\\) soluciones incongruentes módulo \\(n\\).*

*Demostración.* La congruencia \\(ax\equiv b\pmod n\\) tiene solución \\(x\\) si y solo si existe \\(y\in\mathbb{Z}\\) tal que \\(b-ax=ny\\), es decir, si y solo si la ecuación diofántica \\(ax+ny=b\\) tiene solución. Por el Teorema 1.33 (Unidad 1), esto ocurre si y solo si \\(d=\gcd(a,n)\mid b\\).

Supongamos ahora \\(d\mid b\\). Por el Teorema 1.33, todas las soluciones \\(x\\) de \\(ax+ny=b\\) (para algún \\(y\\)) son de la forma
\\[ x = x_0 + \frac nd\\, t, \qquad t\in\mathbb{Z}, \\]
donde \\(x_0\\) es una solución particular. Por la Proposición 5.8 (con \\(b\\) ahí sustituido por \\(x_0\\)), los valores \\(x_0, x_0+\frac nd, x_0+2\frac nd,\dots,x_0+(d-1)\frac nd\\) son dos a dos **incongruentes módulo \\(n\\)**, y todo entero de la forma \\(x_0+\frac nd t\\) es congruente módulo \\(n\\) con exactamente uno de ellos. Por tanto, hay exactamente \\(d\\) soluciones incongruentes módulo \\(n\\). \\(\blacksquare\\)

**Corolario 5.25.** *Si \\(\gcd(a,n)=1\\), la congruencia \\(ax\equiv b\pmod n\\) tiene solución única módulo \\(n\\) para cualquier \\(b\\).*

Este corolario justifica formalmente el paso, usado sin demostrar en el Teorema 5.17 (Wilson): la existencia y unicidad del inverso multiplicativo de cada \\(a\in\\{1,\dots,p-1\\}\\) módulo un primo \\(p\\).

**Ejemplo 5.26.** Resolvamos la congruencia lineal \\(72x\equiv8\pmod{28}\\). Como se calculó en el Ejemplo 1.34 (Unidad 1), \\(d=\gcd(72,28)=4\\), y \\(4\mid8\\), así que la congruencia tiene exactamente \\(4\\) soluciones módulo \\(28\\). Resolviendo la ecuación diofántica asociada \\(72x+28y=8\\) (Ejemplo 1.34), obtuvimos la solución general
\\[ x=4+7t, \qquad t\in\mathbb{Z}. \\]
Es decir, \\(x\equiv4\pmod7\\), lo que —expresado módulo \\(28\\), como pide el enunciado original— da las \\(4\\) soluciones incongruentes:
\\[ x\equiv4,\ 11,\ 18,\ 25 \pmod{28}. \\]

Este ejemplo ilustra el principio general (Proposición 5.24): la congruencia \\(ax\equiv b\pmod n\\) siempre se reduce a una congruencia de la forma \\(x\equiv x_0\pmod{n/d}\\) (equivalentemente, a \\(d\\) clases residuales módulo \\(n\\)), lo que —junto con el resultado análogo para **sistemas** de tales congruencias— motiva directamente el Teorema Chino del Resto de la siguiente sección.

## Base prima y base compuesta: divisores de cero

**Definición.** Un entero \\(a\not\equiv0\pmod n\\) es un **divisor de cero módulo \\(n\\)** si existe \\(b\not\equiv0\pmod n\\) tal que \\(ab\equiv0\pmod n\\).

**Proposición (unidades y divisores de cero).** *Sean \\(n>1\\), \\(a\not\equiv0\pmod n\\) y \\(d=\gcd(a,n)\\). Si \\(d=1\\), \\(a\\) es unidad y no es divisor de cero; si \\(d>1\\), \\(a\\) es divisor de cero y no es unidad.*

*Demostración.* Si \\(d>1\\), sea \\(b=n/d\\). Entonces \\(0<b<n\\), así que \\(b\not\equiv0\\), y \\(ab=\frac ad\cdot n\equiv0\pmod n\\): \\(a\\) es divisor de cero, y por la Proposición 5.22 no es unidad. Si \\(d=1\\), \\(a\\) es unidad (Proposición 5.22), y si \\(ab\equiv0\\), al multiplicar por \\(a^{-1}\\) resulta \\(b\equiv0\\); luego \\(a\\) no es divisor de cero. \\(\blacksquare\\)

**Corolario (base prima).** *Para \\(n>1\\), son equivalentes: (i) \\(n\\) es primo; (ii) toda clase no nula de \\(\mathbb{Z}_n\\) es unidad; (iii) \\(\mathbb{Z}_n\\) no tiene divisores de cero.*

*Demostración.* (i)\\(\Rightarrow\\)(ii): si \\(n=p\\) es primo y \\(1\le a\le p-1\\), entonces \\(\gcd(a,p)=1\\). (ii)\\(\Rightarrow\\)(iii) es la proposición anterior. (iii)\\(\Rightarrow\\)(i): si \\(n=rs\\) con \\(1<r,s<n\\), entonces \\(r\cdot s\equiv0\pmod n\\) con \\(r,s\not\equiv0\\). \\(\blacksquare\\)

En una base prima, por lo tanto, se puede cancelar y dividir entre cualquier elemento no nulo, como en los números racionales (en lenguaje algebraico, \\(\mathbb{Z}_p\\) es un *campo*). En una base compuesta conviven las unidades con los divisores de cero, y estos últimos no admiten inverso. Las tablas de \\(\mathbb{Z}_7\\) y \\(\mathbb{Z}_6\\) de la Sección 5.1 muestran las dos situaciones.

**Cálculo del inverso sin tanteo.** Si \\(\gcd(a,n)=1\\), hay dos métodos analíticos para obtener \\(a^{-1}\\):

1. **Algoritmo de Euclides extendido** (Sección 1.4): se obtienen \\(u,v\\) con \\(au+nv=1\\), y al reducir módulo \\(n\\), \\(a^{-1}\equiv u\\). Es el método de la demostración de la Proposición 5.22.
2. **Teorema de Euler** (Teorema 5.10): como \\(a\cdot a^{\varphi(n)-1}=a^{\varphi(n)}\equiv1\\), se tiene \\(a^{-1}\equiv a^{\varphi(n)-1}\pmod n\\); si \\(n=p\\) es primo, \\(a^{-1}\equiv a^{p-2}\pmod p\\) (Fermat).

Euclides es el más eficiente para módulos grandes; Euler exige conocer \\(\varphi(n)\\), es decir, la factorización de \\(n\\) (Sección 4.2).

**Los tres casos de \\(ax\equiv c\pmod n\\).** Sea \\(a\not\equiv0\\) y \\(g=\gcd(a,n)\\). Según que el resultado \\(c\\) del producto sea el neutro multiplicativo, el neutro aditivo u otro valor, la Proposición 5.24 da:

| | \\(g=1\\) (\\(a\\) es unidad) | \\(g>1\\) (\\(a\\) es divisor de cero) |
|:-|:-|:-|
| \\(ax\equiv1\\) | solución única: \\(x\equiv a^{-1}\\) | no tiene solución, pues \\(g\nmid1\\) |
| \\(ax\equiv0\\) | solo la trivial: \\(x\equiv0\\) | \\(g\\) soluciones: \\(x\equiv0\pmod{n/g}\\), varias no triviales |
| \\(ax\equiv c\\), \\(c\not\equiv0,1\\) | solución única: \\(x\equiv a^{-1}c\\) | hay solución si y solo si \\(g\mid c\\), y entonces son \\(g\\) |

En el último caso con \\(g\mid c\\), se divide todo entre \\(g\\): la congruencia \\(\frac agx\equiv\frac cg\pmod{\frac ng}\\) tiene a \\(\frac ag\\) como unidad módulo \\(\frac ng\\), y su solución da las \\(g\\) soluciones módulo \\(n\\). En una base prima solo se presenta la primera columna.

**Ejemplo (base prima: \\(n=31\\), \\(a=12\\)).** Euclides: \\(31=2\cdot12+7\\), \\(12=1\cdot7+5\\), \\(7=1\cdot5+2\\), \\(5=2\cdot2+1\\). Despejando hacia arriba,
\\[ 1=5-2\cdot2=3\cdot5-2\cdot7=3\cdot12-5\cdot7=13\cdot12-5\cdot31, \\]
así que \\(12^{-1}\equiv13\pmod{31}\\). Comprobación: \\(12\cdot13=156=5\cdot31+1\\); también \\(12^{29}\equiv13\pmod{31}\\), como predice Fermat. Entonces \\(12x\equiv1\\) da \\(x\equiv13\\); \\(12x\equiv0\\) solo tiene \\(x\equiv0\\); y \\(12x\equiv5\\) da \\(x\equiv13\cdot5=65\equiv3\pmod{31}\\) (en efecto, \\(12\cdot3=36=31+5\\)).

**Ejemplo (base compuesta: \\(n=40\\)).** Con \\(a=7\\), \\(g=1\\): de \\(40=5\cdot7+5\\), \\(7=1\cdot5+2\\), \\(5=2\cdot2+1\\) se obtiene \\(1=3\cdot40-17\cdot7\\), así que \\(7^{-1}\equiv-17\equiv23\pmod{40}\\) (\\(7\cdot23=161=4\cdot40+1\\); con Euler, \\(\varphi(40)=16\\) y \\(7^{15}\equiv23\\)). La congruencia \\(7x\equiv9\\) tiene la única solución \\(x\equiv23\cdot9=207\equiv7\pmod{40}\\).

Con \\(a=12\\), \\(g=\gcd(12,40)=4\\):

- \\(12x\equiv1\pmod{40}\\) no tiene solución, porque \\(4\nmid1\\): \\(12\\) no tiene inverso.
- \\(12x\equiv0\pmod{40}\\) equivale a \\(3x\equiv0\pmod{10}\\), es decir, \\(x\equiv0\pmod{10}\\): \\(x\equiv0,10,20,30\pmod{40}\\). Como \\(12\cdot10\equiv0\\) con \\(10\not\equiv0\\), \\(12\\) es divisor de cero.
- \\(12x\equiv28\pmod{40}\\): como \\(4\mid28\\), equivale a \\(3x\equiv7\pmod{10}\\); con \\(3^{-1}\equiv7\pmod{10}\\), \\(x\equiv49\equiv9\pmod{10}\\), es decir, \\(x\equiv9,19,29,39\pmod{40}\\).
- \\(12x\equiv7\pmod{40}\\) no tiene solución, porque \\(4\nmid7\\).
