---
title: Several unknowns
---

Newton's method works for a system of equations too. The derivative becomes a matrix, and its determinant takes the place of $f'(a)$. A vector $z = (z_1, \dots, z_n) \in K^n$ has the norm $\lVert z \rVert = \max \lvert z_i \rvert$.

::: theorem thm:lhen-several (Hensel's lemma in several unknowns) {lean="none: Mathlib has Hensel's lemma only for one unknown"}
Let $K$ be complete, and let $F = (f_1, \dots, f_n)$ be polynomials in $\mathcal{O}[x_1, \dots, x_n]$. Let $M(x)$ be the matrix of the derivatives $\partial f_i/\partial x_j$ and $J(x) = \det M(x)$. Let $a \in \mathcal{O}^n$ with
$$ \lVert F(a) \rVert < \lvert J(a) \rvert^2 . $$ {#eq:lhen-several}
Then there is exactly one $\xi \in \mathcal{O}^n$ with $F(\xi) = 0$ and $\lVert \xi - a \rVert < \lvert J(a) \rvert$. It satisfies
$$ \lVert \xi - a \rVert \leq \frac{\lVert F(a) \rVert}{\lvert J(a) \rvert} , \qquad \lvert J(\xi) \rvert = \lvert J(a) \rvert . $$ {#eq:lhen-several-distance}
:::

::: proof
*Plan.* We make the Newton step $h = -M(a)^{-1}F(a)$ and show that $\lVert F \rVert$ becomes much smaller, while $\lvert J \rvert$ does not change. Then we take the limit.

*Two estimates.* Put $\delta = \lvert J(a) \rvert$, so $0 < \delta \leq 1$. For $x, h \in \mathcal{O}^n$ we expand in powers of $h$ and get
$$ F(x + h) = F(x) + M(x)h + R , \qquad \lVert R \rVert \leq \lVert h \rVert^2 , $$ {#eq:lhen-several-taylor}
because $R$ has coefficients in $\mathcal{O}$ and each term has degree at least $2$ in $h$. In the same way $\lvert J(x + h) - J(x) \rvert \leq \lVert h \rVert$. Let $M^*(x)$ be the adjugate matrix, so $M^*(x)M(x) = J(x)I$. Its entries lie in $\mathcal{O}$. If $J(x) \neq 0$, then for every $z \in K^n$
$$ \lVert M(x)^{-1}z \rVert = \lVert J(x)^{-1}M^*(x)z \rVert \leq \lvert J(x) \rvert^{-1}\lVert z \rVert . $$ {#eq:lhen-several-inverse}

*One step.* Put $t = \lVert F(a) \rVert/\delta^2 < 1$ and $h = -M(a)^{-1}F(a)$. By @eq:lhen-several-inverse, $\lVert h \rVert \leq t\delta < \delta$. So $a' = a + h$ lies in $\mathcal{O}^n$ and $\lvert J(a') \rvert = \delta$. By @eq:lhen-several-taylor, $F(a') = R$, so $\lVert F(a') \rVert \leq t^2\delta^2$. So $a'$ satisfies @eq:lhen-several with the same $\delta$ and with $t^2$ or less in place of $t$.

*Limit.* We repeat the step and get a sequence $a_0 = a, a_1, a_2, \dots$ with $\lVert a_{i + 1} - a_i \rVert \leq \delta t^{2^i}$ and $\lVert F(a_i) \rVert \leq \delta^2t^{2^i}$. It is a Cauchy sequence in each coordinate. Its limit $\xi \in \mathcal{O}^n$ satisfies $F(\xi) = 0$ and $\lVert \xi - a \rVert \leq \delta t = \lVert F(a) \rVert/\delta$. Since this is less than $\delta$, we have $\lvert J(\xi) \rvert = \delta$.

*Only one zero.* Let $\xi$ and $\xi + h$ be zeros at distance less than $\delta$ from $a$. Then $\lVert h \rVert < \delta$ and $\lvert J(\xi) \rvert = \delta$. By @eq:lhen-several-taylor at $\xi$ we have $M(\xi)h = -R$, and by @eq:lhen-several-inverse
$$ \lVert h \rVert \leq \delta^{-1}\lVert R \rVert \leq \delta^{-1}\lVert h \rVert^2 . $$
If $h \neq 0$, this gives $\delta \leq \lVert h \rVert$, a contradiction.
:::

For $n = 1$ this is @prop:lhen-newton, except that there the distance is known exactly. With several unknowns we have only an upper bound for the distance. If $J(a)$ is a unit, the hypothesis says that $a$ is a zero modulo $\mathfrak{m}$ with an invertible matrix, and this zero lifts in exactly one way.

## Factors that are not coprime modulo the maximal ideal

A factorization $f = gh$ is a system of equations in the coefficients of $g$ and $h$. Which determinant belongs to it?

::: corollary cor:lhen-resultant (Lifting with a resultant) {lean="none: the proof needs Hensel's lemma in several unknowns, which Mathlib does not have"}
Let $K$ be complete, and let $f, g_0, h_0 \in \mathcal{O}[x]$, with $g_0$ monic and $\deg(f - g_0h_0) < \deg f$. Suppose that
$$ \lVert f - g_0h_0 \rVert < \lvert \operatorname{Res}(g_0, h_0) \rvert^2 . $$ {#eq:lhen-resultant-condition}
Then there are $g, h \in \mathcal{O}[x]$ with $f = gh$, with $g$ monic of the degree of $g_0$, $\deg h = \deg h_0$, and
$$ \lVert g - g_0 \rVert , \ \lVert h - h_0 \rVert \ \leq \ \frac{\lVert f - g_0h_0 \rVert}{\lvert \operatorname{Res}(g_0, h_0) \rvert} . $$ {#eq:lhen-resultant-distance}
:::

::: proof
Let $d = \deg f$ and $m = \deg g_0$. The hypothesis on the degree says that $\deg h_0 = d - m$ and that $h_0$ has the leading coefficient of $f$. We look for $g = g_0 + u$ and $h = h_0 + w$ with $\deg u < m$ and $\deg w < d - m$. Then the $d$ coefficients of $u$ and $w$ are the unknowns. The coefficient of $x^d$ in $f - gh$ is $0$ in every case, and the $d$ others are the equations.

The linear part of $gh$ in $u$ and $w$ at the point $u = w = 0$ is $(u, w) \mapsto g_0w + h_0u$. We compute its determinant on the polynomials of degree less than $d$. Since $g_0$ is monic, the polynomials $g_0x^j$ with $j < d - m$ and $x^i$ with $i < m$ are a basis over $\mathcal{O}$. The change from the usual basis $1, x, \dots, x^{d - 1}$ has determinant $\pm1$. In this basis the part $w \mapsto g_0w$ is the identity. The part $u \mapsto h_0u$, modulo the multiples of $g_0$, is the multiplication by $h_0$ on $\mathcal{O}[x]/(g_0)$. So the determinant is $\pm\operatorname{Res}(g_0, h_0)$ by @eq:lhen-resultant. Now @thm:lhen-several gives the claim.
:::

If $\operatorname{Res}(g_0, h_0)$ is a unit, we are back at coprime reductions. For $g_0 = x - a$ let $h_0$ be the quotient in $f(x) = (x - a)h_0(x) + f(a)$. Then $\operatorname{Res}(g_0, h_0) = h_0(a) = f'(a)$, and @eq:lhen-resultant-condition is the condition of Newton. So for $m = 1$ the corollary gives the existence of the root in @prop:lhen-newton.

::: example ex:lhen-cubic-second (The two hidden roots)
We finish @ex:lhen-cubic-first. The factor $Q(x)$ satisfies $Q(x) \equiv x(x + 2) \pmod 8$. Take $g_0 = x$ and $h_0 = x + 2$. Then $\operatorname{Res}(x, x + 2) = 2$, and
$$ \lVert Q(x) - x(x + 2) \rVert \leq \tfrac18 < \tfrac14 = \lvert 2 \rvert_2^2 . $$
So $Q(x) = (x - \alpha)(x - \beta)$ with $\alpha, \beta \in \mathbb{Z}_2$. The distance of the factors to $x$ and $x + 2$ is at most $\frac18 : \frac12 = \frac14$, so $\alpha \equiv 0$ and $\beta \equiv 2 \pmod 4$. These are the roots $44$ and $42$ modulo $256$.

We can also start from @eq:lhen-cubic-split directly. For $g_0 = x$ and $h_0 = (x - 1)(x + 2)$ the resultant is $h_0(0) = -2$ and the error is $8$. For $g_0 = x + 2$ and $h_0 = x(x - 1)$ it is $h_0(-2) = 6$. For $g_0 = x - 1$ and $h_0 = x(x + 2)$ it is $h_0(1) = 3$. In all three cases the error is small enough.
:::

::: example ex:lhen-double-factor (What the condition excludes)
Let $f(x) = x^2 - 5$ over $\mathbb{Z}_5$ and $g_0 = h_0 = x$. The error is $5$ and the resultant is $0$, so the corollary is silent. It must be, since $f(x)$ is irreducible. For $f(x) = x^2 - 12$ over $\mathbb{Z}_2$ take $g_0 = x - 2$ and $h_0 = x + 2$. The error is $8$ and the resultant is $4$, and $\frac18$ is not less than $\frac1{16}$. Indeed $12 = 4 \cdot 3$ is not a square in $\mathbb{Q}_2$. For $x^2 - 68$ the error is $64$, and $\frac1{64} < \frac1{16}$. So $68 = 4 \cdot 17$ is a square.
:::

::: pitfall pit:lhen-more-unknowns (More unknowns than equations)
@thm:lhen-several needs as many equations as unknowns. If there are fewer equations, choose values in $\mathcal{O}$ for the other unknowns first. Then use a square part of the matrix of derivatives whose determinant is large enough. If there are more equations than unknowns, no choice helps. The two equations $x = 0$ and $x = p^m$ have a common zero modulo $p^m$ and none in $\mathbb{Z}_p$.
:::

::: check chk:lhen-several
1. Show that $x^2 + y^2 = 5$, $xy = 7$ has exactly one solution in $\mathbb{Z}_5^2$ with $x \equiv 1$ and $y \equiv 2 \pmod 5$.
2. Compute $\operatorname{Res}(x^2 + 2, x^2 + 3)$. What does it say about @ex:lhen-quartic?
3. For which $c \in \mathbb{Z}_2$ does @cor:lhen-resultant with $g_0 = x - 1$ and $h_0 = x + 1$ show that $x^2 - 1 - c$ splits over $\mathbb{Q}_2$?
:::
