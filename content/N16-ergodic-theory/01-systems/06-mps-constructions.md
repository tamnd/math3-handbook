---
title: New systems from old
---

Two systems $(X, \mathcal{B}, \mu, T)$ and $(Y, \mathcal{C}, \nu, S)$ have a product: the map $(x, y) \mapsto (Tx, Sy)$ on $X \times Y$ with the product measure $\mu \times \nu$, which N6 writes $\mu \otimes \nu$. It keeps the measure of each rectangle $A \times B$, and the rectangles form a π-system. In the next construction the map on $Y$ depends on the point $x$.

::: definition def:mps-skew (Skew product)
Let $(X, \mathcal{B}, \mu, T)$ be a system and $(Y, \mathcal{C}, \nu)$ a probability space. For each $x \in X$ let $S_x : Y \to Y$ be a map that keeps $\nu$, such that $(x, y) \mapsto S_x y$ is measurable. The **skew product** of $T$ with the maps $S_x$ is
$$ F(x, y) = (Tx, S_x y) \qquad \text{on } X \times Y . $$
:::

::: proposition prop:mps-skew (Skew products keep the product measure)
The skew product $F$ keeps $\mu \times \nu$.
:::

::: proof
Let $f \ge 0$ be measurable on $X \times Y$. By @thm:fub-tonelli we integrate over $y$ first. The map $S_x$ keeps $\nu$, so
$$ \int_X \int_Y f(Tx, S_x y) \, d\nu(y) \, d\mu(x) = \int_X \int_Y f(Tx, y) \, d\nu(y) \, d\mu(x) = \int_X \int_Y f(x, y) \, d\nu(y) \, d\mu(x) . $$
The last step uses that $T$ keeps $\mu$. Now apply @prop:mps-integral.
:::

::: example ex:mps-skew (Squares in an orbit)
The map $F(x, y) = (x + \alpha, y + x)$ on $\mathbb{T}^2$ is a skew product of a rotation with rotations, so it keeps $m$. Its orbit from $(x, y)$ is
$$ F^n(x, y) = \left( x + n \alpha , \ y + n x + \tfrac{n(n-1)}{2} \alpha \right) . $$
The second coordinate contains $n^2 \alpha$. Chapter 5 uses such maps to study the numbers $n^2 \alpha$ modulo $1$. @fig:mps-skew shows an orbit.
:::

::: figure fig:mps-skew {fig=n16-mps-skew width=0.95}
The skew product $(x, y) \mapsto (x + \alpha, y + x)$ with $\alpha = \sqrt 2 - 1$. Left: the first $12$ points of the orbit of $(0, 0)$ in their order. Right: the first $1500$ points.
:::

::: definition def:mps-factor (Factor)
Let $(X, \mathcal{B}, \mu, T)$ and $(Y, \mathcal{C}, \nu, S)$ be systems. A factor map from the first to the second is a measurable map $\varphi : X' \to Y$ on a set $X' \in \mathcal{B}$ with $\mu(X') = 1$ and $TX' \subseteq X'$, such that $\varphi_* \mu = \nu$ and
$$ \varphi(Tx) = S \varphi(x) \qquad \text{for } x \in X' . $$ {#eq:mps-factor}
The target of a factor map is a **factor of a system**: we say that $Y$ is a factor of $X$, and that $X$ is an extension of $Y$.
:::

If $Y$ is standard and $\varphi$ is measurable on $X$ with $\varphi_*\mu = \nu$, it is enough that @eq:mps-factor holds almost everywhere. The set $D = \{ x : \varphi(Tx) = S\varphi(x) \}$ is then measurable, and we take $X' = \bigcap_{n \ge 0} T^{-n} D$. The first coordinate is a factor map of each product and of each skew product. The digit map of @prop:mps-digits is a factor map from the coin shift to the doubling map.

## Making a system invertible

A map that is not invertible forgets. After one step of the doubling map we no longer know the first digit of $x$. We can keep the past: replace the point $x$ by a whole history of points.

::: theorem thm:mps-natural-extension (Natural extension)
Let $(X, \mathcal{B}, \mu, T)$ be a standard system. Let $\widehat{X}$ be the set of the histories
$$ \widehat{x} = (x_0, x_1, x_2, \dots) \in X^{\mathbb{N}} \qquad \text{with } T x_{i+1} = x_i \text{ for each } i \ge 0 , $$
and let $\widehat{T}(x_0, x_1, \dots) = (T x_0, x_0, x_1, \dots)$ and $\varphi(\widehat{x}) = x_0$.

1. There is exactly one probability $\widehat{\mu}$ on the Borel sets of $\widehat{X}$ with $\widehat{\mu} \{ \widehat{x} : x_n \in B \} = \mu(B)$ for each $n \ge 0$ and each $B \in \mathcal{B}$.
2. The system $(\widehat{X}, \widehat{\mu}, \widehat{T})$ is standard and invertible, and $\varphi$ is a factor map to $X$.
3. The sets $\widehat{T}^n \varphi^{-1}(B)$ with $n \ge 0$ and $B \in \mathcal{B}$ form a π-system that generates the Borel sets of $\widehat{X}$.
4. Let $\psi$ be a factor map from an invertible system $(Z, \lambda, S)$ to $X$. Then there is a factor map $\Psi$ from $Z$ to $\widehat{X}$ with $\varphi \circ \Psi = \psi$ almost everywhere.
:::

The system $\widehat{X}$ is the **natural extension** of $X$. By part 4 it is the smallest invertible system above $X$.

::: proof
Let $X$ be a Borel set of the compact metric space $K$. The product $K^{\mathbb{N}}$ is compact and metric.

*Uniqueness and part 3.* For $n \le m$ we have $x_n = T^{m-n} x_m$ on $\widehat{X}$. So
$$ \{ x_n \in B \} \cap \{ x_m \in C \} = \{ x_m \in T^{-(m-n)}B \cap C \} , $$
and the sets $\{ x_n \in B \}$ form a π-system. It generates the Borel sets of $\widehat{X}$, since these come from the coordinates. By @thm:salg-uniqueness there is at most one $\widehat{\mu}$. The inverse of $\widehat{T}$ deletes the first coordinate, so $\widehat{T}^n \varphi^{-1}(B) = \{ x_n \in B \}$.

*Existence.* Let $F$ be a continuous function on $K^{\mathbb{N}}$ that depends on the coordinates $x_0, \dots, x_n$ only. Put
$$ \Lambda F = \int_X F(T^n x, T^{n-1} x, \dots, Tx, x) \, d\mu(x) . $$ {#eq:mps-lambda}
If we regard $F$ as a function of $x_0, \dots, x_{n+1}$, the integrand is composed with $T$, and the integral is the same since $T$ keeps $\mu$. So $\Lambda F$ is well defined. The functions $F$ of this kind, for all $n$, form an algebra that contains the constants and separates points. By @thm:sw-stone-weierstrass it is dense in $C(K^{\mathbb{N}})$. The functional $\Lambda$ is linear and positive with $\Lambda 1 = 1$ and $\lvert \Lambda F \rvert \le \lVert F \rVert_\infty$, so it extends to a positive functional on $C(K^{\mathbb{N}})$. By @thm:rmk-riesz it is the integral of a probability $\widehat{\mu}$ on $K^{\mathbb{N}}$.

For each $n$ the coordinates $(x_0, \dots, x_n)$ have under $\widehat{\mu}$ the same law as $(T^n x, \dots, Tx, x)$ under $\mu$, since both laws on $K^{n+1}$ give the same integrals of continuous functions. So almost surely $x_i \in X$ for all $i$. The set $\{ (u, v) \in X \times X : u = Tv \}$ is a Borel set, because the distance of $u$ and $Tv$ is a Borel function. So almost surely $x_i = T x_{i+1}$ for all $i$. This means that $\widehat{X}$ is a Borel set of measure $1$. The law of $x_n$ is $\mu$, and part 1 is proved.

*Part 2.* The map $\widehat{T}$ and its inverse are measurable. For $n \ge 1$ the preimage of $\{ x_n \in B \}$ under $\widehat{T}$ is $\{ x_{n-1} \in B \}$, and for $n = 0$ it is $\{ x_0 \in T^{-1}B \}$. Both have the measure $\mu(B)$. By @prop:mps-pi-system $\widehat{T}$ keeps $\widehat{\mu}$. The relations $\varphi \circ \widehat{T} = T \circ \varphi$ and $\varphi_*\widehat{\mu} = \mu$ hold by definition.

*Part 4.* Let $\psi$ be defined on $Z'$, and let $S$ be a bijection of the set $Z_1$ of measure $1$. The set $Z'' = \bigcap_{n \in \mathbb{Z}} S^n(Z' \cap Z_1)$ has the measure $1$ and $SZ'' = Z''$. For $z \in Z''$ put
$$ \Psi(z) = \left( \psi(z), \psi(S^{-1}z), \psi(S^{-2}z), \dots \right) . $$
From $T \psi(S^{-i-1}z) = \psi(S^{-i}z)$ we see that $\Psi(z) \in \widehat{X}$ and $\Psi(Sz) = \widehat{T}\Psi(z)$. The measure $\Psi_*\lambda$ gives $\{ x_n \in B \}$ the value $\lambda \{ \psi(S^{-n}z) \in B \} = \mu(B)$. By part 1 it is $\widehat{\mu}$.
:::

A point $\widehat{x}$ of the natural extension of the doubling map is a point $x_0$ with one binary digit for each step into the past, since $x_{i+1}$ is $\frac{x_i}{2}$ or $\frac{x_i + 1}{2}$. Put these digits into a second coordinate $y$. This gives the *baker's map* of $[0, 1)^2$,
$$ B(x, y) = \left( 2x \bmod 1 , \ \frac{y + \lfloor 2x \rfloor}{2} \right) . $$ {#eq:mps-baker}
It stretches the square to twice its width and half its height, cuts it, and puts the right half on the left half, as a baker does with dough (@fig:mps-baker).

::: figure fig:mps-baker {fig=n16-mps-baker width=0.95}
Two steps of the baker's map. The left half of the square is shaded. After one step it is the lower half, and after two steps it is two strips of height $\frac14$. Its area stays $\frac12$.
:::

::: proposition prop:mps-baker (Baker's map)
The baker's map is a bijection of $[0, 1)^2$ that keeps $m$. For $z \in [0, 1)^2$ let $\Phi(z)_n$ be the first coordinate of $B^{-n}z$. Then $\Phi$ is a one-to-one map from $[0, 1)^2$ to the natural extension of the doubling map, it is a factor map, and its image has full measure. So the baker's map is this natural extension, up to null sets.
:::

@exr:mps-baker asks for the proof.

::: check chk:mps-constructions
1. Show that a factor of a factor of a system is a factor of the system.
2. Describe the natural extension of a system that is already invertible.
3. Which system is the natural extension of the one-sided Bernoulli shift of $p$?
:::
