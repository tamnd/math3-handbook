---
title: A factorial Noetherian ring
---

The preparation theorem turns questions on $\mathcal{O}_n$ into questions on polynomials over $\mathcal{O}_{n - 1}$. So we can prove theorems by induction on $n$. The ring $\mathcal{O}_0 = \mathbb{C}$ is a field, and each step adds one variable. @fig:wprp-induction shows the plan of this section. The next section uses the same steps.

::: figure fig:wprp-induction {fig=n15-wprp-induction width=1.0}
The induction on the number of variables. The two theorems on the left, for $n - 1$ variables, pass to polynomials in $z_n$, and division by a Weierstrass polynomial passes from the polynomials to $\mathcal{O}_n$.
:::

First we compare the factors of $W$ in the two rings $\mathcal{O}_{n - 1}[z_n]$ and $\mathcal{O}_n$. The second ring is larger. It has more units, and it could have more factorizations.

::: lemma lem:wprp-factors (Factors of a Weierstrass polynomial) {lean="none: rests on thm:wprp-preparation"}
Let $W$ be a Weierstrass polynomial in $z_n$ of degree $k \ge 1$.

1. If $W = gh$ with monic polynomials $g, h \in \mathcal{O}_{n - 1}[z_n]$, then $g$ and $h$ are Weierstrass polynomials.
2. If $W = gh$ with $g, h \in \mathcal{O}_n$, then $g = vW_1$ and $h = v^{-1}W_2$ with a unit $v$ and Weierstrass polynomials $W_1, W_2$, and $W = W_1W_2$.
3. $W$ is irreducible in $\mathcal{O}_n$ exactly if it is irreducible in $\mathcal{O}_{n - 1}[z_n]$.
4. If $W$ is a prime element of $\mathcal{O}_{n - 1}[z_n]$, then it is a prime element of $\mathcal{O}_n$.
:::

::: proof
1. For $z' = 0$ we get $z_n^k = g(0, z_n)h(0, z_n)$ with monic factors in $\mathbb{C}[z_n]$. So they are powers of $z_n$, and the lower coefficients of $g$ and $h$ are $0$ at $z' = 0$.
2. Since $W$ is regular in $z_n$, so are $g$ and $h$. By @thm:wprp-preparation $g = vW_1$ and $h = v_2W_2$ with units $v, v_2$. So $W = (vv_2)(W_1W_2)$, and $W_1W_2$ is a Weierstrass polynomial. The uniqueness in the preparation theorem gives $vv_2 = 1$ and $W = W_1W_2$.
3. Let $W = gh$ with two elements of $\mathcal{O}_n$ that are not units. Then the degrees of $W_1$ and $W_2$ in part 2 are at least 1. So $W = W_1W_2$ is a factorization in $\mathcal{O}_{n - 1}[z_n]$, and its factors are not units there. In the other direction, let $W = gh$ in $\mathcal{O}_{n - 1}[z_n]$ with factors that are not units. The product of the leading coefficients is 1, so we can make $g$ and $h$ monic. Neither of them is 1, so both have degree at least 1. By part 1 they are Weierstrass polynomials, and they are not units in $\mathcal{O}_n$.
4. Let $W$ divide $gh$ in $\mathcal{O}_n$. Divide by $W$: $g = q_1W + r_1$ and $h = q_2W + r_2$. Then $W$ divides $r_1r_2$ in $\mathcal{O}_n$, and by @cor:wprp-polynomial-quotient it does so in $\mathcal{O}_{n - 1}[z_n]$. So $W$ divides $r_1$ or $r_2$, and then it divides $g$ or $h$. It is no unit, since $W(0) = 0$.
:::

::: theorem thm:wprp-noetherian (The ring of germs is Noetherian and factorial) {lean="none: rests on thm:wprp-division"}
For each $n \ge 0$ the ring $\mathcal{O}_n$ is Noetherian, and it is a unique factorization domain.
:::

::: proof
We use induction on $n$. For $n = 0$ the ring is a field. Let $n \ge 1$, and let the theorem hold for $\mathcal{O}_{n - 1}$.

*Noetherian.* Let $I \ne 0$ be an ideal of $\mathcal{O}_n$. By @lem:wprp-regular we can choose linear coordinates such that $I$ contains a germ that is regular in $z_n$. By @thm:wprp-preparation $I$ contains its Weierstrass polynomial $W$, of some degree $k$. The polynomials in $z_n$ of degree less than $k$ form a module over $\mathcal{O}_{n - 1}$ that is isomorphic to $\mathcal{O}_{n - 1}^k$. It is Noetherian by @cor:noeth-direct-sum. So its submodule $M' = \{r \in I : r \text{ is a polynomial of degree less than } k\}$ has finitely many generators $R_1, \dots, R_s$ over $\mathcal{O}_{n - 1}$. Let $g \in I$, and divide: $g = qW + r$. Then $r = g - qW \in I$, so $r \in M'$. Hence $W, R_1, \dots, R_s$ generate $I$.

*Factorial.* Now $\mathcal{O}_n$ is a Noetherian domain. By @prop:noeth-factorization-exists each element other than $0$ and the units is a product of irreducible elements. By @prop:ufd-prime-criterion we have to show that an irreducible element $f$ is prime. In suitable linear coordinates $f = uW$ with a unit $u$, and $W$ is irreducible too. By @lem:wprp-factors it is irreducible in $\mathcal{O}_{n - 1}[z_n]$. This ring is a unique factorization domain by @thm:pring-ufd, so $W$ is prime in it. By @lem:wprp-factors $W$ is prime in $\mathcal{O}_n$, and so is $f$.
:::

::: corollary cor:wprp-dimension (Dimension and regularity) {lean="none: rests on thm:wprp-noetherian"}
The ring $\mathcal{O}_n$ is a [[regular-local-ring|regular local ring]] of dimension $n$ with the regular system of parameters $z_1, \dots, z_n$. It is integrally closed in its field of fractions.
:::

::: proof
Let $0 \le j \le n$. The map $f \mapsto f(0, \dots, 0, z_{j + 1}, \dots, z_n)$ from $\mathcal{O}_n$ onto the ring of germs in the last $n - j$ variables has the kernel $(z_1, \dots, z_j)$. Indeed, each term of a series in the kernel contains one of the first $j$ variables, and we collect the terms as in the proof of @prop:wprp-ring. So $(z_1, \dots, z_j)$ is a prime ideal, and
$$ 0 \subset (z_1) \subset (z_1, z_2) \subset \dots \subset (z_1, \dots, z_n) = \mathfrak{m}_n $$
is a chain of $n + 1$ different prime ideals. So $\dim \mathcal{O}_n \ge n$. The ideal $\mathfrak{m}_n$ has $n$ generators, so $\dim \mathcal{O}_n \le n$ by @thm:kpit-height. This is the condition of @def:rlr-regular-local and @def:rlr-regular-parameters. A unique factorization domain is integrally closed by @prop:intx-ufd-normal.
:::

## Irreducible polynomials and irreducible germs

A Weierstrass polynomial with coefficients in $\mathbb{C}[z]$ can be irreducible in $\mathbb{C}[z, w]$ and still split in $\mathcal{O}_2$.

::: example ex:wprp-split (The curve $w^2 = z^2 + z^3$)
The number of factors of $W = w^2 - z^2 - z^3$ depends on the ring. In $\mathbb{C}[z, w]$ it is irreducible: a factorization would be $(w - a)(w + a)$ with a polynomial $a(z)$ and $a^2 = z^2(1 + z)$, but $1 + z$ is not a square. In $\mathcal{O}_2$ the germ $1 + z$ has the square root $\sqrt{1 + z} = 1 + \frac{z}{2} - \cdots$, and
$$ w^2 - z^2 - z^3 = \left( w - z\sqrt{1 + z} \right) \left( w + z\sqrt{1 + z} \right) . $$
Near $0$ the curve in @fig:wprp-split has two branches, $w = \pm(z + \frac{z^2}{2} - \cdots)$. For $z < 0$ they meet again at the point $(-1, 0)$ and form a loop. A germ sees only the crossing.
:::

::: figure fig:wprp-split {fig=n15-wprp-split width=0.9}
The real points of $w^2 = z^2 + z^3$. Left: the whole curve is one curve that crosses itself at $0$. Right: in a small square around $0$ there are two smooth branches with the tangents $w = z$ and $w = -z$.
:::

The germ $w^2 - z^3$ is irreducible. A factorization would give $a \in \mathcal{O}_1$ with $a^2 = z^3$, but the order of a square is even.

## Common factors at nearby points

A function $f$ that is holomorphic near $0$ has a germ $f_c$ at each point $c$ near $0$. Which properties of $f_0$ pass to $f_c$? To have no common factor is such a property.

::: proposition prop:wprp-coprime (Coprime germs stay coprime) {lean="none: rests on thm:wprp-noetherian"}
Let $f$ and $g$ be holomorphic near $0 \in \mathbb{C}^n$, and let the germs $f_0$ and $g_0$ have no common factor in $\mathcal{O}_n$ except units. Then there is a neighborhood $V$ of $0$ such that for each $c \in V$ the germs $f_c$ and $g_c$ have no common factor in $\mathcal{O}_{n, c}$ except units.
:::

::: proof
If $f_0 = 0$, then $g_0$ is a unit, and $g_c$ is a unit for $c$ near $0$. The same holds if one of the germs is a unit. So let both be nonzero nonunits. In suitable linear coordinates both are regular in $z_n$, and up to units they are Weierstrass polynomials $W_1$ and $W_2$. Let $K$ be the field of fractions of $R = \mathcal{O}_{n - 1}$.

*An equation without $z_n$.* Factor $W_1$ and $W_2$ into irreducible elements of $R[z_n]$. The product of the leading coefficients is 1, so we can take all factors monic. By @lem:wprp-factors they are Weierstrass polynomials, and by @prop:pring-irreducible-over-fraction-field they are irreducible in $K[z_n]$. Suppose that $W_1$ and $W_2$ have a common irreducible factor in $K[z_n]$. Then a factor of $W_1$ and a factor of $W_2$ in $R[z_n]$ agree up to an element of $K$, and since both are monic, they are equal. So this Weierstrass polynomial of degree at least 1 is a common factor in $\mathcal{O}_n$. This contradicts the hypothesis. So $W_1$ and $W_2$ are coprime in $K[z_n]$, and $AW_1 + BW_2 = 1$ with $A, B \in K[z_n]$. We multiply by a common denominator:
$$ A_1W_1 + B_1W_2 = h , \qquad A_1, B_1 \in R[z_n], \quad 0 \ne h \in \mathcal{O}_{n - 1} . $$ {#eq:wprp-bezout}

*Near points.* Choose a polydisc $V = V' \times D$ on which all functions are holomorphic and @eq:wprp-bezout holds, and on which $f$ and $g$ are $W_1$ and $W_2$ times functions without zeros. Let $c = (c', c_n) \in V$, and let $p \in \mathcal{O}_{n, c}$ be a common factor of $f_c$ and $g_c$ with $p(c) = 0$. By @eq:wprp-bezout $p$ divides $h$ in $\mathcal{O}_{n, c}$. It also divides $W_1$. The polynomial $W_1(c', \cdot)$ is monic, so it is not identically $0$, and $p$ is regular in $z_n$ at $c$ of an order $\ge 1$. By @lem:wprp-good $p(z', \cdot)$ has a zero near $c_n$ for each $z'$ near $c'$. So $h(z') = 0$ for each $z'$ near $c'$. By @thm:hsev-identity $h = 0$ on $V'$, a contradiction.
:::

The function $h$ can be the [[resultant]] of $W_1$ and $W_2$. For $w^2 - z$ and $w - z$ it is $h = z^2 - z$. It is $0$ at $z = 0$ and $z = 1$, where the two functions have a common zero.

Irreducible germs do not have this property.

::: example ex:wprp-umbrella (An irreducible germ that splits at near points)
Let $f = z^2 - wv^2$ with the coordinates $(w, v, z)$ of $\mathbb{C}^3$. It is a Weierstrass polynomial in $z$. A factorization at $0$ would be $(z - a)(z + a)$ with $a^2 = wv^2$, but $wv^2$ has the odd order 3. So $f_0$ is irreducible. At the point $c = (w_0, 0, 0)$ with $w_0 \ne 0$ there is a holomorphic square root $\sqrt{w}$, and $f_c = (z - v\sqrt{w})(z + v\sqrt{w})$ has two factors that are no units. Such points lie in each neighborhood of $0$. The two factors at $c$ are coprime.
:::

## The ring of smooth germs

The theorem uses that the functions are holomorphic. Let $\mathcal{E}$ be the ring of germs at $0$ of functions of class $C^\infty$ on $\mathbb{R}$, with complex values. From $f(x) - f(0) = x \int_0^1 f'(tx) \, dt$ we see that $\mathcal{E}$ is a local ring with the maximal ideal $(x)$. Let $J$ be the ideal of the germs whose derivatives of all orders are $0$ at $0$. It contains the germ of $e^{-1/x^2}$, with the value $0$ at $x = 0$, so $J \ne 0$. If $f \in J$, then $f = xg$ with $g \in \mathcal{E}$, and the Taylor series of $g$ is $0$ too. So $J = xJ$. If $J$ had finitely many generators, then $J = 0$ by @thm:jrad-nakayama. So $\mathcal{E}$ is not Noetherian.

::: check chk:wprp-noetherian
1. Is $w^2 - z^5$ irreducible in $\mathcal{O}_2$? Is $w^2 - z^4$?
2. Why can a germ in $\mathcal{O}_1$ have only one irreducible factor, up to units?
:::
