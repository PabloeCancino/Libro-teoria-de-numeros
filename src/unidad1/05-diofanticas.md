# 1.5 Ecuaciones diofánticas lineales y cuadráticas

Se llama **ecuación diofántica** a cualquier ecuación polinomial de la que se buscan únicamente soluciones enteras (en honor a Diofanto de Alejandría, s. III d.C.). En esta sección resolvemos completamente el caso lineal en dos variables, apoyándonos en la Proposición 1.32, y pasamos después a las ecuaciones de segundo grado, de las que estudiamos a fondo un caso particular, las ternas pitagóricas, y luego el triángulo de Brahmagupta, que conduce a la ecuación de Pell.

## Ecuaciones diofánticas lineales

**Teorema 1.33.** *Sean \\(a,b,c \in \mathbb{Z}\\), con \\(a,b\\) no ambos cero, y sea \\(d=\gcd(a,b)\\). La ecuación*
\\[ ax+by=c \\]
*tiene solución \\((x,y)\in\mathbb{Z}^2\\) si y solo si \\(d \mid c\\). En caso de tener solución, si \\((x_0,y_0)\\) es una solución particular, entonces **todas** las soluciones están dadas por*
\\[ x = x_0 + \frac{b}{d}t, \qquad y = y_0 - \frac{a}{d}t, \qquad t \in \mathbb{Z}. \\]

*Demostración.* La existencia de solución si y solo si \\(d\mid c\\) es exactamente la Proposición 1.32.

Supongamos ahora que \\((x_0,y_0)\\) es una solución particular, esto es, \\(ax_0+by_0=c\\). Sea \\((x,y)\\) cualquier otra solución, \\(ax+by=c\\). Restando,
\\[ a(x-x_0)+b(y-y_0)=0, \quad\text{es decir,}\quad a(x-x_0)=-b(y-y_0). \\]
Escribamos \\(a=da'\\), \\(b=db'\\) con \\(\gcd(a',b')=1\\) (Proposición 1.19(iv)). Dividiendo entre \\(d\\):
\\[ a'(x-x_0) = -b'(y-y_0). \\]
Como \\(b' \mid a'(x-x_0)\\) y \\(\gcd(a',b')=1\\), el Lema de Euclides (Proposición 1.19(vi)) da \\(b' \mid (x-x_0)\\), digamos \\(x-x_0=b't\\) para algún \\(t\in\mathbb{Z}\\), es decir, \\(x=x_0+b't=x_0+\frac{b}{d}t\\). Sustituyendo de vuelta: \\(a'b't=-b'(y-y_0)\\), y como \\(b'\neq 0\\) (pues \\(b\ne 0\\) o, si \\(b=0\\), el argumento se ajusta trivialmente), se cancela para dar \\(y-y_0=-a't=-\frac{a}{d}t\\).

Recíprocamente, se verifica directamente que para cualquier \\(t\in\mathbb{Z}\\), \\(x=x_0+\frac{b}{d}t,\ y=y_0-\frac{a}{d}t\\) es solución:
\\[ ax+by = ax_0+by_0 + t\left(\frac{ab}{d}-\frac{ab}{d}\right) = c+0=c. \qquad\blacksquare \\]

El Teorema 1.27 (Bézout, vía el algoritmo de Euclides extendido) proporciona el método práctico para hallar la solución particular \\((x_0,y_0)\\): se calcula \\(\gcd(a,b)=d=ax_0'+by_0'\\), y si \\(d\mid c\\), digamos \\(c=dm\\), entonces \\((x_0,y_0)=(mx_0',my_0')\\) es una solución particular.

**Ejemplo 1.34.** Resolvamos \\(72x+28y=8\\) (este es precisamente el sistema que retomaremos en el Ejemplo 5.26 de la Unidad 5, al estudiar congruencias lineales). Primero, \\(\gcd(72,28)\\): usando Euclides,
\\[ 72=28\cdot2+16,\quad 28=16\cdot1+12,\quad 16=12\cdot1+4,\quad 12=4\cdot3+0, \\]
así que \\(d=\gcd(72,28)=4\\). Como \\(4 \mid 8\\), la ecuación tiene solución. Con Euclides extendido (subiendo desde el penúltimo paso):
\\[ 4=16-12, \quad 12=28-16, \implies 4=16-(28-16)=2\cdot16-28, \\]
\\[ 16=72-28\cdot2 \implies 4=2(72-28\cdot2)-28=2\cdot72-5\cdot28. \\]
Verificación: \\(2\cdot72-5\cdot28=144-140=4\\). ✓. Multiplicando por \\(m=8/4=2\\): \\(72\cdot4+28\cdot(-10)=8\\), es decir, una solución particular es \\(x_0=4,y_0=-10\\). Por el Teorema 1.33, con \\(b/d=28/4=7\\) y \\(a/d=72/4=18\\), la solución general es
\\[ x=4+7t, \qquad y=-10-18t, \qquad t\in\mathbb{Z}. \\]

**Ejemplo 1.35 (un problema clásico).** Un granjero compra vacas y cerdos por un total de \\(\$1050\\); cada vaca cuesta \\(\$70\\) y cada cerdo \\(\$30\\). ¿Cuántos animales de cada tipo pudo comprar?

Buscamos soluciones enteras **no negativas** de \\(70x+30y=1050\\), es decir, \\(7x+3y=105\\) (dividiendo entre \\(10\\)). Como \\(\gcd(7,3)=1\\), hay solución. Por inspección, \\(x_0=0,y_0=35\\) es una solución particular. Como \\(\gcd(7,3)=1\\), la solución general es
\\[ x=0+3t=3t, \qquad y=35-7t, \qquad t\in\mathbb{Z}. \\]
Para que \\(x\ge0\\) y \\(y\ge0\\) simultáneamente, necesitamos \\(t\ge0\\) y \\(t \le 5\\), es decir \\(t\in\\{0,1,2,3,4,5\\}\\), dando seis soluciones posibles: \\((x,y)\in\\{(0,35),(3,28),(6,21),(9,14),(12,7),(15,0)\\}\\). Este ejemplo ilustra que, aunque la ecuación diofántica tenga infinitas soluciones enteras, al imponer restricciones adicionales (aquí, no negatividad) el conjunto de soluciones admisibles se vuelve finito.

## Ecuaciones diofánticas de segundo grado

Una **ecuación diofántica de segundo grado** (o cuadrática) es una ecuación polinomial de grado \\(2\\) con coeficientes enteros de la que se buscan las soluciones enteras. En dos variables, su forma general es
\\[ ax^2+bxy+cy^2+dx+ey+f=0, \qquad a,b,c,d,e,f\in\mathbb{Z}, \\]
con \\(a,b,c\\) no todos nulos. A diferencia del caso lineal, no existe un único procedimiento que las resuelva todas: cada familia exige un argumento aritmético propio, que combina divisibilidad, coprimalidad y factorización. Tres familias clásicas, que aparecen en este libro, son:

- \\(x^2+y^2=z^2\\), las **ternas pitagóricas**, que se estudian en lo que sigue;
- \\(x^2-dy^2=1\\), con \\(d>0\\) que no es cuadrado perfecto, la **ecuación de Pell**, a la que se llega al final de esta sección con el triángulo de Brahmagupta (y que se retoma en la Sección 6.2);
- \\(x^2+y^2=n\\), la representación de un entero como **suma de dos cuadrados**, que no se desarrolla en este libro, aunque su estudio clásico (Fermat, Euler) descansa en los residuos cuadráticos de la Sección 6.1.

La ecuación pitagórica tiene tres variables, pero es homogénea: si \\((x,y,z)\\) es solución, también lo es \\((kx,ky,kz)\\), y al dividir entre \\(z^2\\) se convierte en \\(X^2+Y^2=1\\) con \\(X=x/z\\), \\(Y=y/z\\) racionales. En ese sentido es esencialmente una ecuación en dos variables, y resolverla equivale a hallar los puntos racionales del círculo unitario (Figura 1.3).

### Un caso particular: las ternas pitagóricas

**Definición.** Una **terna pitagórica** es una terna \\((x,y,z)\\) de enteros positivos tal que \\(x^2+y^2=z^2\\). Se dice **primitiva** si \\(\gcd(x,y,z)=1\\).

En una terna pitagórica, la condición \\(\gcd(x,y,z)=1\\) equivale a que los tres números sean coprimos dos a dos. Una dirección es inmediata. Para la otra, supongamos \\(\gcd(x,y,z)=1\\) y que un primo \\(p\\) divide a dos de ellos (usamos aquí, por adelantado, la noción de primo de la Unidad 2). Si \\(p\mid x\\) y \\(p\mid y\\), entonces \\(p\mid x^2+y^2=z^2\\) y por tanto \\(p\mid z\\); si \\(p\mid x\\) y \\(p\mid z\\), entonces \\(p\mid z^2-x^2=y^2\\) y \\(p\mid y\\); el caso \\(p\mid y,\ p\mid z\\) es igual. En los tres casos \\(p\\) divide a los tres números, lo que contradice \\(\gcd(x,y,z)=1\\).

**Lema 1.36.** *En toda terna pitagórica primitiva \\((x,y,z)\\), exactamente uno de \\(x,y\\) es par y el otro impar (y por tanto \\(z\\) es impar).*

*Demostración.* Como \\(\gcd(x,y,z)=1\\), no pueden ser los tres pares. Si \\(x,y\\) fueran ambos impares, entonces \\(x^2,y^2 \equiv 1\\) y \\(z^2=x^2+y^2\\) sería de la forma \\(4k+2\\) (usando el Ejemplo 1.15: un cuadrado es \\(4k\\) o \\(4k+1\\), luego una suma de dos cuadrados impares —cada uno \\(4k+1\\)— es \\(4k+2\\)), pero ningún cuadrado es de la forma \\(4k+2\\), contradicción. Por tanto no pueden ser ambos impares; y si fueran ambos pares, \\(2\\) dividiría a \\(x,y\\) y también a \\(z\\) (pues \\(z^2=x^2+y^2\\) sería par, luego \\(z\\) par por el criterio de paridad de cuadrados), contradiciendo \\(\gcd(x,y,z)=1\\). Luego uno es par y el otro impar, y en consecuencia \\(z^2=x^2+y^2\\) es impar (par\\({}^2\\)+impar\\({}^2\\) = par + impar = impar), así que \\(z\\) es impar. \\(\blacksquare\\)

**Teorema 1.37 (Clasificación de las ternas pitagóricas).**

*(a) Para cualesquiera enteros \\(m>n>0\\), la terna*
\\[ x=m^2-n^2, \qquad y=2mn, \qquad z=m^2+n^2 \\]
*es pitagórica; si además \\(m\\) y \\(n\\) son coprimos y de distinta paridad, la terna es primitiva.*

*(b) Recíprocamente, toda terna pitagórica primitiva \\((x,y,z)\\) con \\(y\\) par se obtiene de esta manera, a partir de un único par \\(m>n>0\\) de enteros coprimos y de distinta paridad.*

*(c) Toda terna pitagórica es de la forma \\((kx,ky,kz)\\), donde \\(k=\gcd(x,y,z)\ge1\\) y \\((x,y,z)\\) es primitiva. En consecuencia, salvo el orden de los catetos, las ternas pitagóricas son exactamente*
\\[ \big(k(m^2-n^2),\ 2kmn,\ k(m^2+n^2)\big), \qquad k\ge1,\quad m>n>0,\quad \gcd(m,n)=1,\quad m\not\equiv n \pmod 2. \\]

*Demostración de (a).* Desarrollando,
\\[ x^2+y^2=(m^4-2m^2n^2+n^4)+4m^2n^2=m^4+2m^2n^2+n^4=(m^2+n^2)^2=z^2, \\]
y \\(x,y,z>0\\) porque \\(m>n>0\\). Supongamos ahora \\(\gcd(m,n)=1\\) y \\(m,n\\) de distinta paridad, y que un primo \\(p\\) divide a \\(x,y,z\\) (usaremos aquí la noción de primo de la Unidad 2, anticipada). Como \\(m,n\\) tienen distinta paridad, \\(z=m^2+n^2\\) es impar, así que \\(p\ne2\\). Además \\(p\\) divide a \\(z+x=2m^2\\) y a \\(z-x=2n^2\\); como \\(p\\) es impar, \\(p\mid m^2\\) y \\(p\mid n^2\\), luego \\(p\mid m\\) y \\(p\mid n\\) (Unidad 2), lo que contradice \\(\gcd(m,n)=1\\). Por tanto \\(\gcd(x,y,z)=1\\). \\(\blacksquare\\)

*Demostración de (b).* Sea \\((x,y,z)\\) primitiva con \\(y\\) par. Por el Lema 1.36, \\(x\\) y \\(z\\) son impares, y por la observación que sigue a la definición, \\(\gcd(x,z)=1\\). Procedemos en cuatro pasos.

1. *Factorización.* Como \\(z^2=x^2+y^2>x^2\\), se tiene \\(z>x\\). Los números \\(z-x\\) y \\(z+x\\) son pares (diferencia y suma de impares) y positivos, así que
\\[ u=\frac{z-x}{2}, \qquad v=\frac{z+x}{2}, \qquad r=\frac y2 \\]
son enteros positivos con \\(v>u\\), \\(u+v=z\\) y \\(v-u=x\\). De \\(y^2=z^2-x^2=(z-x)(z+x)\\) se obtiene \\(4r^2=4uv\\), es decir, \\(r^2=uv\\).
2. *Coprimalidad de \\(u\\) y \\(v\\).* Si \\(d\mid u\\) y \\(d\mid v\\), entonces \\(d\mid u+v=z\\) y \\(d\mid v-u=x\\); como \\(\gcd(x,z)=1\\), resulta \\(d=\pm1\\). Luego \\(\gcd(u,v)=1\\).
3. *Cada factor es un cuadrado.* El producto \\(uv=r^2\\) es un cuadrado y sus factores son coprimos; por el Corolario 2.16 de la Unidad 2 (si un producto de dos enteros positivos coprimos es una potencia \\(k\\)-ésima, cada factor lo es; aquí \\(k=2\\)), existen enteros positivos \\(m,n\\) con \\(v=m^2\\) y \\(u=n^2\\). Como \\(v>u\\), se tiene \\(m>n\\).
4. *Las fórmulas y las condiciones sobre \\(m,n\\).* Ahora \\(z=v+u=m^2+n^2\\), \\(x=v-u=m^2-n^2\\) y \\(r^2=m^2n^2\\), de donde \\(r=mn\\) y \\(y=2r=2mn\\). Un divisor común de \\(m\\) y \\(n\\) divide a \\(u=n^2\\) y a \\(v=m^2\\), luego es \\(\pm1\\): \\(\gcd(m,n)=1\\). Por último, \\(z=m^2+n^2\\) es impar, lo cual obliga a que \\(m\\) y \\(n\\) tengan distinta paridad.

El par \\((m,n)\\) es único, porque la terna lo determina: \\(m^2=\frac{z+x}{2}\\) y \\(n^2=\frac{z-x}{2}\\). \\(\blacksquare\\)

*Demostración de (c).* Sea \\((X,Y,Z)\\) una terna pitagórica cualquiera, \\(k=\gcd(X,Y,Z)\\), y escribamos \\(X=kx\\), \\(Y=ky\\), \\(Z=kz\\). Entonces \\(k^2(x^2+y^2)=k^2z^2\\), y como \\(k\ne0\\), \\(x^2+y^2=z^2\\). Si un entero \\(e\ge1\\) divide a \\(x,y,z\\), entonces \\(ke\\) divide a \\(X,Y,Z\\), luego \\(ke\le k\\) y \\(e=1\\); así, \\((x,y,z)\\) es primitiva. Por el Lema 1.36, uno de sus catetos es par; intercambiándolos si hace falta, el inciso (b) da \\(x=m^2-n^2\\), \\(y=2mn\\), \\(z=m^2+n^2\\), y multiplicando por \\(k\\) se obtiene la forma enunciada. El inciso (a) garantiza que toda terna de esa forma es, en efecto, pitagórica. \\(\blacksquare\\)

**Ejemplo 1.38 (diez ternas primitivas).** Recorriendo los pares \\(m>n>0\\) con \\(\gcd(m,n)=1\\) y \\(m-n\\) impar, en orden creciente de \\(m\\), el Teorema 1.37 produce las siguientes ternas primitivas:

| \\(m\\) | \\(n\\) | \\(x=m^2-n^2\\) | \\(y=2mn\\) | \\(z=m^2+n^2\\) |
|:-:|:-:|:-:|:-:|:-:|
| 2 | 1 | 3 | 4 | 5 |
| 3 | 2 | 5 | 12 | 13 |
| 4 | 1 | 15 | 8 | 17 |
| 4 | 3 | 7 | 24 | 25 |
| 5 | 2 | 21 | 20 | 29 |
| 5 | 4 | 9 | 40 | 41 |
| 6 | 1 | 35 | 12 | 37 |
| 6 | 5 | 11 | 60 | 61 |
| 7 | 2 | 45 | 28 | 53 |
| 7 | 4 | 33 | 56 | 65 |

Los pares que se omiten fallan en alguna de las dos condiciones, y con ellos la terna deja de ser primitiva: \\((m,n)=(3,1)\\) tiene la misma paridad y da \\((8,6,10)=2\cdot(4,3,5)\\); \\((m,n)=(6,3)\\) no es coprimo y da \\((27,36,45)=9\cdot(3,4,5)\\). Por el inciso (c), las ternas no primitivas son múltiplos de las de la tabla, por ejemplo \\((6,8,10)=2\cdot(3,4,5)\\) o \\((20,48,52)=4\cdot(5,12,13)\\). Obsérvese también que dos pares distintos pueden dar la misma hipotenusa: \\((7,4)\\) y \\((8,1)\\) producen \\((33,56,65)\\) y \\((63,16,65)\\).

<figure class="figura">
<img src="../img/unidad1/diofanticas.svg" alt="Izquierda: puntos enteros sobre la recta 72x+28y=8. Derecha: tres puntos racionales del círculo unitario unidos con (−1, 0)" width="760">
<figcaption><strong>Figura 1.3.</strong> A la izquierda, las soluciones enteras de \(72x+28y=8\) (Ejemplo 1.34) son puntos de la recta igualmente espaciados; pasar de \(t\) a \(t+1\) avanza \(7\) en \(x\) y retrocede \(18\) en \(y\). A la derecha, las tres primeras ternas del Ejemplo 1.38 divididas entre \(z\) son puntos racionales de \(x^2+y^2=1\), y cada uno se alcanza con una recta desde \((-1,0)\) de pendiente \(n/m\).</figcaption>
</figure>

**Corolario 1.39 (caso particular del Último Teorema de Fermat).** *No existen enteros positivos \\(x,y,z\\) tales que \\(x^4+y^4=z^4\\).*

La demostración, debida esencialmente al propio Fermat mediante su método de "descenso infinito" (una aplicación refinada del Principio del Buen Orden discutido en la Sección 1.1), se propone como problema guiado en los ejercicios de esta unidad. El caso general del Último Teorema de Fermat —que \\(x^n+y^n=z^n\\) no tiene soluciones positivas para ningún \\(n\ge3\\)— permaneció como uno de los problemas abiertos más célebres de las matemáticas durante más de 350 años, hasta su demostración por Andrew Wiles en 1994; en la Unidad 6 se ofrece una breve panorámica de las ideas (curvas elípticas y formas modulares) detrás de esta demostración.

### Un segundo caso: el triángulo de Brahmagupta, puerta de entrada a la ecuación de Pell

Las ternas pitagóricas responden a una pregunta geométrica: ¿qué triángulos rectángulos tienen lados enteros? Una pregunta vecina conduce a otra ecuación de segundo grado. El triángulo de lados \\(3,4,5\\) tiene área \\(6\\), y el de lados \\(13,14,15\\) tiene área \\(84\\): en los dos los lados son enteros consecutivos y el área también es entera. ¿Cuáles son **todos** los triángulos con esa propiedad?

La respuesta recorre tres pasos. La fórmula de Herón convierte la condición geométrica en una ecuación diofántica de segundo grado; esa ecuación resulta ser la **ecuación de Pell** \\(x^2-3y^2=1\\), que aquí resolvemos por completo; y la fracción continua de \\(\sqrt3\\), en la línea del teorema de Lagrange, muestra de dónde salen sus soluciones. Al final se verá que cada uno de estos triángulos se parte en dos triángulos rectángulos cuyos lados son ternas pitagóricas, con lo que las dos ecuaciones cuadráticas, \\(x^2+y^2=z^2\\) y \\(x^2-3y^2=1\\), quedan enlazadas. La teoría general de la ecuación de Pell y de las fracciones continuas se retoma en la Sección 6.2.

El nombre recuerda a Brahmagupta (India, siglo VII), quien estudió los triángulos de lados y área racionales y dio también un método para la ecuación de Pell.

**Definición.** Un **triángulo de Brahmagupta** es un triángulo cuyos lados son tres enteros consecutivos \\(b-1,\ b,\ b+1\\) y cuya área es un entero positivo.

Para que esos tres segmentos formen un triángulo no degenerado se necesita la desigualdad triangular \\((b-1)+b>b+1\\), es decir, \\(b\ge3\\). Con \\(b=2\\) se obtienen los "lados" \\(1,2,3\\), que se alinean en un segmento de área cero.

#### La fórmula de Herón

**Proposición 1.40 (fórmula de Herón).** *Si un triángulo tiene lados \\(a,b,c\\), semiperímetro \\(s=\frac{a+b+c}{2}\\) y área \\(A\\), entonces*
\\[ A^2=s(s-a)(s-b)(s-c), \qquad\text{o bien}\qquad 16A^2=(a+b+c)(-a+b+c)(a-b+c)(a+b-c). \\]

*Demostración.* Sea \\(\gamma\\) el ángulo opuesto al lado \\(c\\). Entonces \\(A=\frac12ab\,\mathrm{sen}\,\gamma\\), y la ley de los cosenos da \\(2ab\cos\gamma=a^2+b^2-c^2\\). Por lo tanto
\\[ 16A^2=4a^2b^2\,\mathrm{sen}^2\gamma=4a^2b^2-(2ab\cos\gamma)^2=(2ab)^2-(a^2+b^2-c^2)^2. \\]
Factorizando la diferencia de cuadrados dos veces,
\\[ 16A^2=\big(c^2-(a-b)^2\big)\big((a+b)^2-c^2\big)=(c-a+b)(c+a-b)(a+b-c)(a+b+c). \\]
La primera forma se obtiene dividiendo entre \\(16\\), pues \\(a+b+c=2s\\), \\(-a+b+c=2(s-a)\\), \\(a-b+c=2(s-b)\\) y \\(a+b-c=2(s-c)\\). \\(\blacksquare\\)

#### Reducción a una ecuación de Pell

**Proposición 1.41.** *Sea \\(b\ge3\\). El triángulo de lados \\(b-1,b,b+1\\) tiene área entera si y solo si \\(b=2x\\) para algún entero \\(x\ge2\\) y existe un entero \\(y\ge1\\) tal que*
\\[ x^2-3y^2=1. \\]
*En ese caso, el área es \\(A=3xy\\).*

*Demostración.* Con \\(a=b-1\\) y \\(c=b+1\\), los cuatro factores de la fórmula de Herón son \\(a+b+c=3b\\), \\(-a+b+c=b+2\\), \\(a-b+c=b\\) y \\(a+b-c=b-2\\). Así,
\\[ 16A^2=3b^2(b^2-4). \qquad (\ast) \\]

\\((\Rightarrow)\\) Supongamos que \\(A\\) es entero.

1. *\\(b\\) es par.* Si \\(b\\) fuera impar, \\(b^2\\) y \\(b^2-4\\) serían impares y el lado derecho de \\((\ast)\\) sería impar, mientras que \\(16A^2\\) es par. Luego \\(b=2x\\), y \\(x\ge2\\) porque \\(b\ge3\\).
2. *Una condición de cuadrado.* Sustituyendo \\(b=2x\\) en \\((\ast)\\): \\(16A^2=3\cdot4x^2\cdot4(x^2-1)\\), es decir, \\(A^2=3x^2(x^2-1)\\), o bien
\\[ 3(x^2-1)=\left(\frac Ax\right)^2. \\]
Escribamos \\(\frac Ax=\frac pq\\) en forma reducida, con \\(q\ge1\\) y \\(\gcd(p,q)=1\\). Entonces \\(p^2=3(x^2-1)q^2\\), así que \\(q\mid p^2\\); como \\(\gcd(q,p^2)=1\\), se sigue \\(q=1\\). Por lo tanto \\(w=\frac Ax\\) es un entero positivo con \\(w^2=3(x^2-1)\\).
3. *Aparece la ecuación de Pell.* Como \\(3\mid w^2\\) y \\(3\\) es primo, \\(3\mid w\\) (Lema de Euclides, Proposición 2.2); sea \\(w=3y\\) con \\(y\ge1\\). Entonces \\(9y^2=3(x^2-1)\\), esto es, \\(x^2-3y^2=1\\), y el área es \\(A=xw=3xy\\).

\\((\Leftarrow)\\) Si \\(b=2x\\) con \\(x^2-3y^2=1\\) y \\(y\ge1\\), entonces \\(x^2-1=3y^2\\) y, por \\((\ast)\\),
\\[ 16A^2=48x^2(x^2-1)=144x^2y^2, \\]
de donde \\(A=3xy\\), un entero positivo. \\(\blacksquare\\)

La solución trivial \\((x,y)=(1,0)\\) de la ecuación corresponde a \\(b=2\\), el caso degenerado \\(1,2,3\\) de área cero; por eso se exige \\(y\ge1\\).

Los números \\(x\\) y \\(y\\) tienen un significado geométrico sencillo. La altura \\(h\\) sobre el lado \\(2x\\) cumple \\(A=\frac12(2x)h\\), así que \\(h=3y\\). El radio \\(\rho\\) del círculo inscrito cumple \\(A=\rho s\\) con \\(s=3x\\), así que \\(\rho=y\\). En un triángulo de Brahmagupta, entonces, la altura sobre el lado central y el inradio son enteros.

#### Solución completa de \\(x^2-3y^2=1\\)

En la Sección 6.2 (Teorema 6.18) se enuncia, sin demostración completa, que toda ecuación \\(x^2-dy^2=1\\) tiene soluciones no triviales y que todas se obtienen de los convergentes de \\(\sqrt d\\). Para \\(d=3\\) podemos dar aquí una demostración elemental de que todas las soluciones provienen de una sola.

Trabajaremos con los números de la forma \\(a+b\sqrt3\\), con \\(a,b\in\mathbb{Z}\\). Como \\(\sqrt3\\) es irracional (Proposición 2.17), la escritura es única: si \\(a+b\sqrt3=a'+b'\sqrt3\\), entonces \\(a=a'\\) y \\(b=b'\\). Para \\(\alpha=a+b\sqrt3\\) definimos su **conjugado** \\(\bar\alpha=a-b\sqrt3\\) y su **norma** \\(N(\alpha)=\alpha\bar\alpha=a^2-3b^2\\). Un cálculo directo muestra que \\(\overline{\alpha\beta}=\bar\alpha\,\bar\beta\\), de donde
\\[ N(\alpha\beta)=N(\alpha)N(\beta). \\]
Así, \\((a,b)\\) es solución de \\(x^2-3y^2=1\\) exactamente cuando \\(N(a+b\sqrt3)=1\\), y el producto de dos números de norma \\(1\\) tiene norma \\(1\\). El número \\(\varepsilon=2+\sqrt3\\) tiene norma \\(4-3=1\\), y su inverso \\(\varepsilon^{-1}=2-\sqrt3=\bar\varepsilon\\) también es de la forma \\(a+b\sqrt3\\).

**Teorema 1.42.** *Las soluciones de \\(x^2-3y^2=1\\) con \\(x,y\ge1\\) son exactamente los pares \\((x_n,y_n)\\), \\(n\ge1\\), definidos por*
\\[ x_n+y_n\sqrt3=(2+\sqrt3)^n, \\]
*o, de manera equivalente, por \\(x_1=2,\ y_1=1\\) y la recurrencia*
\\[ x_{n+1}=2x_n+3y_n, \qquad y_{n+1}=x_n+2y_n. \\]
*La solución \\((2,1)\\) se llama **solución fundamental**.*

*Demostración.* *Son soluciones.* Como \\(N(\varepsilon)=1\\), la multiplicatividad de la norma da \\(N(\varepsilon^n)=1\\), es decir, \\(x_n^2-3y_n^2=1\\). La recurrencia se obtiene al multiplicar:
\\[ \varepsilon^{n+1}=(x_n+y_n\sqrt3)(2+\sqrt3)=(2x_n+3y_n)+(x_n+2y_n)\sqrt3, \\]
y por inducción \\(x_n,y_n\ge1\\) para todo \\(n\ge1\\). Además, ambas sucesiones son estrictamente crecientes.

*No hay otras.* Sea \\((u,v)\\) una solución con \\(u,v\ge1\\), y sea \\(\alpha=u+v\sqrt3\\). Entonces \\(\alpha\ge1+\sqrt3>1\\). Como \\(\varepsilon>1\\), las potencias \\(\varepsilon^n\\) crecen sin cota, de modo que existe un entero \\(n\ge0\\) con
\\[ \varepsilon^n\le\alpha<\varepsilon^{n+1}. \\]
Si \\(\alpha=\varepsilon^n\\), entonces \\(n\ge1\\) (porque \\(\alpha>1\\)) y, por la unicidad de la escritura, \\((u,v)=(x_n,y_n)\\). Supongamos, para llegar a una contradicción, que \\(\varepsilon^n<\alpha<\varepsilon^{n+1}\\), y sea
\\[ \beta=\alpha\,\varepsilon^{-n}=\alpha\,(2-\sqrt3)^n. \\]
Entonces \\(\beta=r+s\sqrt3\\) con \\(r,s\in\mathbb{Z}\\) (es producto de números de esa forma), \\(N(\beta)=N(\alpha)N(\bar\varepsilon)^n=1\\), y al dividir la desigualdad entre \\(\varepsilon^n\\) se obtiene \\(1<\beta<\varepsilon\\). De \\(\beta\bar\beta=1\\) resulta \\(\bar\beta=\beta^{-1}\\), así que \\(0<\bar\beta<1\\). En consecuencia
\\[ r=\frac{\beta+\bar\beta}{2}>0, \qquad s\sqrt3=\frac{\beta-\bar\beta}{2}>0, \\]
es decir, \\(r\ge1\\) y \\(s\ge1\\). Pero entonces \\(r^2=1+3s^2\ge4\\), luego \\(r\ge2\\) y \\(\beta=r+s\sqrt3\ge2+\sqrt3=\varepsilon\\), lo que contradice \\(\beta<\varepsilon\\). \\(\blacksquare\\)

El argumento muestra la razón de fondo: \\(\varepsilon=2+\sqrt3\\) es el menor número mayor que \\(1\\) de la forma \\(r+s\sqrt3\\) con norma \\(1\\), y cualquier otra solución, al "dividirse" por la potencia adecuada de \\(\varepsilon\\), tendría que caer por debajo de él.

#### La fracción continua de \\(\sqrt3\\)

Veamos ahora cómo la fracción continua de \\(\sqrt3\\) produce estas mismas soluciones. La idea es aplicar a un número irracional \\(\alpha\\) el mismo esquema del algoritmo de Euclides (Sección 1.4): se separa la parte entera \\(a_0=\lfloor\alpha\rfloor\\), se invierte lo que sobra y se repite,
\\[ \alpha_0=\alpha, \qquad a_n=\lfloor\alpha_n\rfloor, \qquad \alpha_{n+1}=\frac1{\alpha_n-a_n}, \\]
con lo que \\(\alpha=[a_0;a_1,a_2,\dots]=a_0+\cfrac1{a_1+\cfrac1{a_2+\cdots}}\\). Las fracciones \\(h_j/k_j=[a_0;a_1,\dots,a_j]\\), llamadas **convergentes**, se calculan con las recurrencias
\\[ h_j=a_jh_{j-1}+h_{j-2},\quad k_j=a_jk_{j-1}+k_{j-2}, \qquad h_{-1}=1,\ h_{-2}=0,\ k_{-1}=0,\ k_{-2}=1. \\]
La teoría general (convergencia, periodicidad de las raíces cuadradas según el teorema de Lagrange y su relación con la ecuación de Pell) está en la Sección 6.2; aquí basta el cálculo para \\(\sqrt3\\).

**Ejemplo 1.43 (fracción continua de \\(\sqrt3\\)).** Aplicamos el algoritmo a \\(\alpha_0=\sqrt3\approx1.732\\):
\\[ a_0=1,\qquad \alpha_1=\frac1{\sqrt3-1}=\frac{\sqrt3+1}2\approx1.366,\qquad a_1=1, \\]
\\[ \alpha_2=\frac1{\alpha_1-1}=\frac2{\sqrt3-1}=\sqrt3+1\approx2.732,\qquad a_2=2, \\]
\\[ \alpha_3=\frac1{\alpha_2-2}=\frac1{\sqrt3-1}=\alpha_1. \\]
Como \\(\alpha_3=\alpha_1\\), el proceso se repite desde aquí:
\\[ \sqrt3=[1;1,2,1,2,\dots]=[1;\overline{1,2}], \\]
una fracción continua periódica de periodo \\(2\\) (el teorema de Lagrange, Teorema 6.17, asegura que la fracción continua de la raíz cuadrada de un entero que no es cuadrado perfecto es siempre eventualmente periódica). Con las recurrencias se obtienen los convergentes:

| \\(j\\) | \\(a_j\\) | \\(h_j/k_j\\) | \\(h_j^2-3k_j^2\\) |
|:-:|:-:|:-:|:-:|
| 0 | 1 | 1/1 | −2 |
| 1 | 1 | 2/1 | 1 |
| 2 | 2 | 5/3 | −2 |
| 3 | 1 | 7/4 | 1 |
| 4 | 2 | 19/11 | −2 |
| 5 | 1 | 26/15 | 1 |
| 6 | 2 | 71/41 | −2 |
| 7 | 1 | 97/56 | 1 |
| 8 | 2 | 265/153 | −2 |
| 9 | 1 | 362/209 | 1 |
| 10 | 2 | 989/571 | −2 |
| 11 | 1 | 1351/780 | 1 |

Los convergentes de índice impar, \\(2/1,\ 7/4,\ 26/15,\ 97/56,\dots\\), dan exactamente las soluciones del Teorema 1.42; los de índice par dan el valor \\(-2\\). En general se sabe que si el periodo \\(L\\) de \\(\sqrt d\\) es par, las soluciones de \\(x^2-dy^2=1\\) son los convergentes de índices \\(L-1,\ 2L-1,\ 3L-1,\dots\\) (Sección 6.2 y bibliografía). Aquí \\(L=2\\), y los índices son \\(1,3,5,\dots\\). Para \\(d=3\\) ese patrón puede demostrarse directamente:

**Proposición 1.44.** *Para todo \\(n\ge1\\),*
\\[ h_{2n-1}=x_n,\quad k_{2n-1}=y_n, \qquad h_{2n}=x_n+3y_n,\quad k_{2n}=x_n+y_n. \\]
*En particular, \\(h_{2n-1}^2-3k_{2n-1}^2=1\\) y \\(h_{2n}^2-3k_{2n}^2=-2\\).*

*Demostración.* Por inducción sobre \\(n\\). Para \\(n=1\\): \\(h_1=2=x_1\\), \\(k_1=1=y_1\\), \\(h_2=5=2+3\\), \\(k_2=3=2+1\\). Supongamos la afirmación cierta para \\(n\\), y escribamos \\(x=x_n\\), \\(y=y_n\\). Como \\(a_{2n+1}=1\\) y \\(a_{2n+2}=2\\),
\\[ h_{2n+1}=h_{2n}+h_{2n-1}=(x+3y)+x=2x+3y=x_{n+1}, \qquad k_{2n+1}=k_{2n}+k_{2n-1}=(x+y)+y=x+2y=y_{n+1}, \\]
\\[ h_{2n+2}=2h_{2n+1}+h_{2n}=5x+9y=x_{n+1}+3y_{n+1}, \qquad k_{2n+2}=2k_{2n+1}+k_{2n}=3x+5y=x_{n+1}+y_{n+1}. \\]
La primera igualdad final es el Teorema 1.42; para la segunda,
\\[ (x+3y)^2-3(x+y)^2=-2x^2+6y^2=-2(x^2-3y^2)=-2. \qquad\blacksquare \\]

#### Todos los triángulos de Brahmagupta

**Teorema 1.45.** *Los triángulos de Brahmagupta son exactamente los de lados*
\\[ 2x_n-1,\qquad 2x_n,\qquad 2x_n+1, \qquad n\ge1, \\]
*donde \\((x_n,y_n)\\) son las soluciones del Teorema 1.42. El \\(n\\)-ésimo tiene área \\(A_n=3x_ny_n\\), inradio \\(y_n\\) y altura \\(3y_n\\) sobre el lado central. Los lados centrales \\(b_n=2x_n\\) cumplen*
\\[ b_1=4,\qquad b_2=14,\qquad b_{n+1}=4b_n-b_{n-1}. \\]

*Demostración.* Por la Proposición 1.41, los triángulos de Brahmagupta corresponden a las soluciones de \\(x^2-3y^2=1\\) con \\(x\ge2\\), \\(y\ge1\\), y por el Teorema 1.42 estas son las \\((x_n,y_n)\\). Como \\(x_n\\) es estrictamente creciente, el \\(n\\)-ésimo triángulo en orden de tamaño es el que corresponde a \\((x_n,y_n)\\). Para la recurrencia, observemos que \\(\varepsilon^2=7+4\sqrt3=4\varepsilon-1\\); multiplicando por \\(\varepsilon^{n-1}\\),
\\[ \varepsilon^{n+1}=4\varepsilon^n-\varepsilon^{n-1}, \qquad n\ge1, \\]
y comparando los coeficientes sin \\(\sqrt3\\) (con \\(\varepsilon^0=1\\), es decir, \\(x_0=1\\)) se obtiene \\(x_{n+1}=4x_n-x_{n-1}\\). Multiplicando por \\(2\\) resulta la recurrencia para \\(b_n\\); en particular \\(b_2=4\cdot4-2=14\\). \\(\blacksquare\\)

**Ejemplo 1.46 (los seis primeros triángulos de Brahmagupta).** Aplicando la recurrencia del Teorema 1.42 a partir de \\((2,1)\\):

| \\(n\\) | \\(x_n\\) | \\(y_n\\) | lados | área \\(3x_ny_n\\) |
|:-:|:-:|:-:|:-:|:-:|
| 1 | 2 | 1 | 3, 4, 5 | 6 |
| 2 | 7 | 4 | 13, 14, 15 | 84 |
| 3 | 26 | 15 | 51, 52, 53 | 1170 |
| 4 | 97 | 56 | 193, 194, 195 | 16296 |
| 5 | 362 | 209 | 723, 724, 725 | 226974 |
| 6 | 1351 | 780 | 2701, 2702, 2703 | 3161340 |

Comprobación con la fórmula de Herón para \\(n=2\\): \\(s=21\\) y \\(A^2=21\cdot8\cdot7\cdot6=7056=84^2\\). ✓ Los lados centrales \\(4,14,52,194,724,2702\\) cumplen \\(b_{n+1}=4b_n-b_{n-1}\\): por ejemplo, \\(4\cdot52-14=194\\). Los valores \\((x_n,y_n)\\) coinciden con los convergentes de índice impar del Ejemplo 1.43.

#### El puente con las ternas pitagóricas

**Proposición 1.47.** *En el triángulo de Brahmagupta de lados \\(2x-1,\ 2x,\ 2x+1\\) (con \\(x^2-3y^2=1\\)), el pie de la altura sobre el lado \\(2x\\) divide a ese lado en segmentos de longitudes \\(x-2\\) y \\(x+2\\). Por lo tanto, si \\(x>2\\), el triángulo es la unión de dos triángulos rectángulos de lados enteros*
\\[ (x-2,\ 3y,\ 2x-1) \qquad\text{y}\qquad (x+2,\ 3y,\ 2x+1), \\]
*es decir, de dos ternas pitagóricas con un cateto común \\(3y\\). Para \\(x=2\\), el triángulo \\(3,4,5\\) es él mismo rectángulo.*

*Demostración.* Coloquemos el lado \\(2x\\) sobre el eje horizontal, de \\((0,0)\\) a \\((2x,0)\\), con el tercer vértice en \\((p,h)\\), \\(h>0\\), a distancia \\(2x-1\\) del origen y \\(2x+1\\) del otro extremo:
\\[ p^2+h^2=(2x-1)^2, \qquad (2x-p)^2+h^2=(2x+1)^2. \\]
Restando la primera ecuación de la segunda, \\(4x^2-4xp=8x\\), de donde \\(p=x-2\\). Así, \\(0\le p<2x\\): el pie de la altura cae sobre el lado, a distancias \\(x-2\\) y \\(2x-p=x+2\\) de sus extremos. Además
\\[ h^2=(2x-1)^2-(x-2)^2=3x^2-3=9y^2, \\]
así que \\(h=3y\\), en acuerdo con lo visto tras la Proposición 1.41. Las dos igualdades \\((x-2)^2+(3y)^2=(2x-1)^2\\) y \\((x+2)^2+(3y)^2=(2x+1)^2\\) son entonces las relaciones de Pitágoras de los dos triángulos rectángulos. Si \\(x=2\\), entonces \\(p=0\\): la altura coincide con el lado \\(3\\) y el ángulo en el origen es recto. \\(\blacksquare\\)

**Ejemplo 1.48.** Para \\(13,14,15\\) (\\(x=7,\ y=4\\)), la altura mide \\(12\\) y divide el lado \\(14\\) en \\(5\\) y \\(9\\): el triángulo se arma con \\((5,12,13)\\), terna primitiva con \\((m,n)=(3,2)\\), y \\((9,12,15)=3\cdot(3,4,5)\\). Para \\(51,52,53\\) (\\(x=26,\ y=15\\)), la altura mide \\(45\\) y los segmentos \\(24\\) y \\(28\\): las piezas son \\((24,45,51)=3\cdot(8,15,17)\\) y \\((28,45,53)\\), primitiva con \\((m,n)=(7,2)\\). Las ternas primitivas que aparecen están, salvo el orden de los catetos, en la tabla del Ejemplo 1.38, como predice el Teorema 1.37(c).

<figure class="figura">
<img src="../img/unidad1/brahmagupta.svg" alt="Izquierda: el triángulo 13, 14, 15 partido por su altura 12 en dos triángulos rectángulos con bases 5 y 9. Derecha: las soluciones de x² − 3y² = 1 sobre la hipérbola" width="760">
<figcaption><strong>Figura 1.4.</strong> A la izquierda, el triángulo de Brahmagupta \(13,14,15\) del Ejemplo 1.48: la altura \(12=3y\) divide el lado \(14\) en \(x-2=5\) y \(x+2=9\), y lo parte en los triángulos rectángulos \((5,12,13)\) y \((9,12,15)\). A la derecha, la hipérbola \(x^2-3y^2=1\) cerca de su vértice: el punto trivial \((1,0)\) corresponde al caso degenerado \(1,2,3\), y las soluciones \((2,1)\) y \((7,4)\) del Teorema 1.42 dan los triángulos \(3,4,5\) y \(13,14,15\). Las siguientes, \((26,15)\), \((97,56)\), etc., quedan cada vez más pegadas a la asíntota \(y=x/\sqrt3\).</figcaption>
</figure>
