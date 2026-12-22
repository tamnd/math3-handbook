---
title: Solutions
---

## Check yourself

::: answer chk:geon-opening
1. The norms in this ideal are multiples of $3$. The equation $a^2 + 5b^2 = 3$ has no solution, so $3$ does not occur. The element $1 + \sqrt{-5}$ has norm $6$, the smallest possible.
2. There is $\alpha \neq 0$ in $\mathfrak{a}$ with $\operatorname{N}(\alpha) \leq \frac4\pi\operatorname{N}\mathfrak{a} = 1.27\ldots \cdot \operatorname{N}\mathfrak{a}$. The quotient is a positive integer, so it is $1$, and $\alpha$ generates $\mathfrak{a}$. So every ideal of $\mathbb{Z}[i]$ is principal.
3. The overlap of two discs gives a difference of two points. This is a point of the set only when the set is closed under differences. The points $(a + \frac12, b + \frac12)$ with integers $a, b$ are one for each unit square, and their differences are in $\mathbb{Z}^2$.
:::

::: answer chk:geon-lattices
1. No. The determinant is $1 \cdot 4 - 2 \cdot 3 = -2$, so the lattice that they generate has covolume $2$ and index $2$ in $\mathbb{Z}^2$.
2. Since $(0, 1) = 2(\frac12, \frac12) - (1, 0)$, the vectors $(1, 0)$ and $(\frac12, \frac12)$ generate $\Gamma$. They are independent, so $\Gamma$ is a lattice, and its covolume is $\frac12$.
3. By @thm:geon-discrete with $n = 1$ they are $\{0\}$ and the groups $\mathbb{Z}a$ with $a > 0$.
:::

::: answer chk:geon-minkowski
1. The theorem needs $\pi r^2 > 4$, so $r > 2/\sqrt\pi = 1.12\ldots$. In truth a closed disc needs $r \geq 1$.
2. No. An integer point $(x, y) \neq 0$ on it would have $y = x\sqrt2$, and $\sqrt2$ is irrational. This is no contradiction, because the segment has the area $0$.
3. By @lem:geon-blichfeldt there are different $x, y \in S$ with $x - y \in \Lambda$. The translate $S - y$ contains $0$ and $x - y$.
:::

::: answer chk:geon-first-uses
1. We have $5^2 = 25 \equiv -1 \pmod{13}$. The point with $x = 2$ and $y = 10 - 13 = -3$ is in the lattice, and $4 + 9 = 13$.
2. Then $-1$ is not a square modulo $p$, so there is no $u$. The conclusion is false too, because a sum of two squares is never $3$ modulo $4$.
3. Possible answers are $q = 2$, $p_1 = 3$ with the error $\lvert 2\sqrt2 - 3 \rvert = 0.17\ldots$, and $q = 5$, $p_1 = 7$ with $\lvert 5\sqrt2 - 7 \rvert = 0.07\ldots$. Both are less than $\frac15$.
:::

::: answer chk:geon-embedding
1. $j_K(a + bi) = (a, b)$ with $r_1 = 0$ and $r_2 = 1$. The norm of $(2 + i)$ is $5$ and $d_K = -4$, so the covolume is $\frac12 \cdot 2 \cdot 5 = 5$.
2. They are $\frac12\sqrt3$ and $\sqrt5$.
3. No fifth root of $1$ except $1$ is real, so $r_1 = 0$ and $r_2 = 2$. The covolume is $\frac14\sqrt{125} = 2.79\ldots$.
:::

::: answer chk:geon-bodies
1. The lemma gives $2 \cdot \frac\pi2 \cdot \frac{t^3}{6} = \frac{\pi t^3}{6}$. Each cone has the base area $\pi(t/2)^2$ and the height $t$, so the two cones have the volume $2 \cdot \frac13 \cdot \frac{\pi t^2}{4} \cdot t$, which is the same.
2. The volume is $2t^2$, and the covolume is $\sqrt{40}$. So $t^2 = 2\sqrt{40}$ and $t = 3.55\ldots$. For $\alpha = a + b\sqrt{10}$ the sum of the two absolute values is $2\max(\lvert a \rvert, \lvert b \rvert\sqrt{10})$. So $b = 0$ and $\lvert a \rvert \leq 1$, and the elements are $0, 1, -1$.
3. Here $r_2 = 0$, so we need $c_1c_2 \geq \sqrt8$, and $c_2 = 0.2829$ is enough. An example is $\alpha = 3 + 2\sqrt2 = 5.82\ldots$ with the conjugate $3 - 2\sqrt2 = 0.17\ldots$.
:::

::: answer chk:geon-bound
1. $M_K$ is $\frac4\pi = 1.27\ldots$, $\sqrt2 = 1.41\ldots$ and $\frac2\pi\sqrt7 = 1.68\ldots$. All are less than $2$. So each nonzero ideal $\mathfrak{a}$ contains an element of norm $\pm\operatorname{N}\mathfrak{a}$, and it is principal.
2. Let $v = 2$ and $w = 1 + \sqrt{-5}$, with the norms $4$ and $6$. The quotient is $\operatorname{Re}(v\bar w)/\operatorname{N}(v) = \frac24$, so $q = 1$, and $w$ becomes $-1 + \sqrt{-5}$ with the same norm. The quotient is now $-\frac12$, and $q = 0$. So $2$ is a shortest element, with the norm $4 = 2 \cdot 2$. The ideal is not principal.
3. By @eq:geon-lower with $n = 3$ the bound is $(\frac{27}{6})^2 = 20.25$ for $r_2 = 0$ and $\frac{\pi^2}{16} \cdot 20.25 = 12.49\ldots$ for $r_2 = 1$. The discriminant is an integer, and for $r_2 = 0$ it is positive.
:::

::: answer chk:geon-hermite
1. We need $\pi^n \leq 400$. Since $\pi^5 = 306.0\ldots$ and $\pi^6 = 961.3\ldots$, only $n \leq 5$ is possible.
2. An element outside $\mathbb{Q}$ can lie in a smaller field between $\mathbb{Q}$ and $K$. The proof needs that $\alpha$ has $n$ different conjugates.
3. For a complex $\sigma_1$ the value $\lvert\sigma_1(\alpha)\rvert > 1$ occurs also at $\bar\sigma_1$, so $\sigma_1(\alpha)$ could be real. The field $\mathbb{Q}(\zeta_5)$ contains $\mathbb{Q}(\sqrt5)$. The number $\alpha = \frac12(1 + \sqrt5)$ has the values $1.61\ldots$ and $-0.61\ldots$, each at one pair of embeddings.
:::

## Exercises

::: solution exr:geon-covolume
The determinant is $4 \cdot 3 - 1 \cdot 1 = 11$, so the covolume is $11$. We have $(5, 4) = (4, 1) + (1, 3)$ and $(-3, 2) = -(4, 1) + (1, 3)$. The change of basis has the determinant $1 \cdot 1 - 1 \cdot (-1) = 2$. So the two vectors are in the lattice, but they are not a basis. They generate a sublattice of index $2$. Its covolume is $5 \cdot 2 + 4 \cdot 3 = 22$.
:::

::: solution exr:geon-rotated-square
The rotated square is convex and symmetric, and its area is $9 > 4 = 2^2\operatorname{covol}(\mathbb{Z}^2)$. So @thm:geon-minkowski applies.
:::

::: solution exr:geon-163
$M_K = \frac4\pi \cdot \frac12 \cdot \sqrt{163} = 8.127\ldots$, so $k \leq 8$. The proof of @prop:idfn-class-bound gives $\operatorname{N}(\alpha) \leq \sqrt{163/3} \cdot \operatorname{N}\mathfrak{a} = 7.37\ldots \cdot \operatorname{N}\mathfrak{a}$, so $k \leq 7$.
:::

::: solution exr:geon-congruence
The map $\mathbb{Z}^2 \to \mathbb{Z}/7\mathbb{Z}$, $(x, y) \mapsto x - 3y$, is a surjective homomorphism, and the points are its kernel. So the index is $7$. By @prop:geon-index they are a lattice of covolume $7$. The vectors $(7, 0)$ and $(3, 1)$ are in it. Their determinant is $7$, so they generate a sublattice of index $7/7 = 1$, and they are a basis.
:::

::: solution exr:geon-bases
Suppose that $B\mathbb{Z}^n = B'\mathbb{Z}^n$. Each column of $B'$ is in $B\mathbb{Z}^n$, so $B' = BU$ with a matrix $U$ of integers. In the same way $B = B'U'$ with integers in $U'$. Then $B = BUU'$, and $B$ is invertible, so $UU' = I$. The determinants of $U$ and $U'$ are integers with the product $1$, so $\det U = \pm1$.

Conversely let $B' = BU$ with integers in $U$ and $\det U = \pm1$. By the formula with the adjugate matrix, $U^{-1}$ has integer entries. So $U\mathbb{Z}^n \subseteq \mathbb{Z}^n$ and $U^{-1}\mathbb{Z}^n \subseteq \mathbb{Z}^n$, which gives $U\mathbb{Z}^n = \mathbb{Z}^n$ and $B'\mathbb{Z}^n = BU\mathbb{Z}^n = B\mathbb{Z}^n$.

If $B$ and $B'$ are bases of one lattice, then $\lvert\det B'\rvert = \lvert\det B\rvert\lvert\det U\rvert = \lvert\det B\rvert$.
:::

::: solution exr:geon-index
Let $\Lambda = B\mathbb{Z}^n$, and let $\Lambda'$ have the index $m$. For $\lambda \in \Lambda$ the element $m\lambda$ is $0$ in the group $\Lambda/\Lambda'$ of order $m$, so $m\Lambda \subseteq \Lambda'$. So $\Lambda'$ spans $\mathbb{R}^n$. As a subgroup of $\Lambda$ it is discrete. By @thm:geon-discrete it is a lattice. Let $B'$ be the matrix of a basis of $\Lambda'$. Since $\Lambda' \subseteq \Lambda$, we have $B' = BA$ with a matrix $A$ of integers and $\det A \neq 0$. The map $x \mapsto Bx$ is an isomorphism from $\mathbb{Z}^n$ to $\Lambda$ that sends $A\mathbb{Z}^n$ to $\Lambda'$. So $m$ is the index of $A\mathbb{Z}^n$ in $\mathbb{Z}^n$. This is the subgroup that the columns of $A$ generate, that is, the rows of the transposed matrix. By @prop:fab-index-det, $m = \lvert\det A\rvert$. So
$$ \operatorname{covol}(\Lambda') = \lvert\det B'\rvert = \lvert\det A\rvert\lvert\det B\rvert = m\operatorname{covol}(\Lambda) . $$
If $\Lambda' \subseteq \Lambda$ are two lattices, then again $B' = BA$ with $\det A \neq 0$, and the index $\lvert\det A\rvert$ is finite.
:::

::: solution exr:geon-compact
Let $C$ be compact, convex and symmetric with $v(C) \geq 2^n\operatorname{covol}(\Lambda)$. For $k \geq 1$ let $C_k = (1 + \frac1k)C$. This set is bounded, convex and symmetric, and $v(C_k) = (1 + \frac1k)^nv(C) > 2^n\operatorname{covol}(\Lambda)$. By the theorem there is $\lambda_k \neq 0$ in $C_k \cap \Lambda$. All $\lambda_k$ are in the bounded set $2C$, because $C$ contains $0$ and is convex. So they have finitely many values, and one value $\lambda$ occurs for infinitely many $k$. For these $k$ the point $\lambda/(1 + \frac1k)$ is in $C$. These points tend to $\lambda$, and $C$ is closed, so $\lambda \in C$.
:::

::: solution exr:geon-x2-2y2
By the rule for $-2$ (T1, @thm:qres-supplements) there is an integer $u$ with $u^2 \equiv -2 \pmod p$. The points $(x, y) \in \mathbb{Z}^2$ with $x \equiv uy \pmod p$ are a lattice of covolume $p$. For them $x^2 + 2y^2 \equiv (u^2 + 2)y^2 \equiv 0 \pmod p$. The set $x^2 + 2y^2 < 2p$ is the inside of an ellipse with the half axes $\sqrt{2p}$ and $\sqrt p$, so its area is $\pi\sqrt2\,p = 4.44\ldots p > 4p$. It is convex and symmetric. So it contains a point of the lattice other than $0$. There $x^2 + 2y^2$ is a multiple of $p$ between $0$ and $2p$, so it is $p$.
:::

::: solution exr:geon-real-quadratic
Here $n = 2$ and $r_2 = 0$, so @eq:geon-lower gives $\lvert d_K \rvert \geq (\frac{4}{2})^2 = 4$. The discriminant is positive, because its sign is $(-1)^{r_2}$. By @thm:nrmd-stickelberger it is $0$ or $1$ modulo $4$, so it is $4$ or at least $5$. By @eq:nrmd-quadratic the value $4$ would need $K = \mathbb{Q}(\sqrt1) = \mathbb{Q}$, and this field is not quadratic. So $d_K \geq 5$. The field $\mathbb{Q}(\sqrt5)$ has $d_K = 5$.
:::

::: solution exr:geon-short-plane
Let $r^2 = 4\operatorname{covol}(\Lambda)/\pi$. The closed disc $\lvert x \rvert \leq r$ is compact, convex and symmetric with the area $\pi r^2 = 4\operatorname{covol}(\Lambda)$. By @cor:geon-compact it contains a vector $v \neq 0$ of $\Lambda$. So $\lvert v \rvert^2 \leq \frac4\pi\operatorname{covol}(\Lambda)$, with $\frac4\pi = 1.27\ldots$. The lemma of A7 has $\frac2{\sqrt3} = 1.15\ldots$, which is better. By @exr:geon-dense this constant is the best possible.
:::

::: solution exr:geon-linear-forms
Let $A = (a_{ij})$, so that $L(x) = Ax$ has the entries $L_i(x)$. For $0 < \varepsilon \leq 1$ consider the set $C_\varepsilon$ of the $x \in \mathbb{R}^n$ with $\lvert L_1(x) \rvert < (1 + \varepsilon)c_1$ and $\lvert L_i(x) \rvert < c_i$ for $i \geq 2$. It is the image under $A^{-1}$ of an open box with center $0$, so it is bounded, convex and symmetric, and its volume is
$$ \frac{1}{\lvert D \rvert}\,2(1 + \varepsilon)c_1 \cdot 2c_2 \cdots 2c_n \geq 2^n(1 + \varepsilon) > 2^n = 2^n\operatorname{covol}(\mathbb{Z}^n) . $$
By @thm:geon-minkowski it contains some $x_\varepsilon \in \mathbb{Z}^n$ with $x_\varepsilon \neq 0$. All these points are in the bounded set $C_1$. So for $\varepsilon = 1, \frac12, \frac13, \dots$ one point $x$ occurs infinitely often. It satisfies $\lvert L_i(x) \rvert < c_i$ for $i \geq 2$, and $\lvert L_1(x) \rvert < (1 + \varepsilon)c_1$ for arbitrarily small $\varepsilon$. So $\lvert L_1(x) \rvert \leq c_1$.
:::

::: solution exr:geon-volume
Write $V_{r_1,r_2}(t)$ for the volume of $B_{r_1,r_2}(t)$. The body has a volume because it is bounded and convex. The induction starts with one coordinate. The body $B_{1,0}(t)$ is the interval $[-t, t]$ of length $2t$, and $2^1t^1/1! = 2t$. The body $B_{0,1}(t)$ is the disc $\lvert z \rvert \leq t/2$ of area $\frac{\pi t^2}{4}$, and $\frac\pi2 \cdot \frac{t^2}{2!}$ is the same.

Let the formula hold for $(r_1, r_2)$ with $n = r_1 + 2r_2$, and let $F = 2^{r_1}(\frac\pi2)^{r_2}$. For a new real coordinate $x$ we use iterated integrals (N2, @thm:fubini-box) for the function that is $1$ on the body and $0$ outside. For fixed $x$ with $\lvert x \rvert \leq t$ the other coordinates run through $B_{r_1,r_2}(t - \lvert x \rvert)$. For $\lvert x \rvert = t$ this is the point $0$, with the volume $0$. So
$$ V_{r_1+1,r_2}(t) = \int_{-t}^{t} F\,\frac{(t - \lvert x \rvert)^n}{n!}\,dx = 2F\int_0^t \frac{(t - x)^n}{n!}\,dx = 2F\,\frac{t^{n+1}}{(n+1)!} . $$
For a new complex coordinate $z = x + iy$ we integrate over the disc $\lvert z \rvert \leq t/2$. The function $F(t - 2\lvert z \rvert)^n/n!$ of $z$ is continuous there, and polar coordinates (N2, @thm:polar-integral) give
$$ V_{r_1,r_2+1}(t) = \int_0^{t/2} F\,\frac{(t - 2\rho)^n}{n!}\,2\pi\rho\,d\rho = \frac\pi2 F\int_0^t \frac{(t - s)^n}{n!}\,s\,ds , $$
where $s = 2\rho$, so $2\pi\rho\,d\rho = \frac\pi2s\,ds$. Integration by parts gives
$$ \int_0^t \frac{(t - s)^n}{n!}\,s\,ds = \Bigl[ -\frac{(t - s)^{n+1}}{(n+1)!}\,s \Bigr]_0^t + \int_0^t \frac{(t - s)^{n+1}}{(n+1)!}\,ds = \frac{t^{n+2}}{(n+2)!} . $$
So $V_{r_1,r_2+1}(t) = \frac\pi2F\,\frac{t^{n+2}}{(n+2)!}$. Every pair $(r_1, r_2) \neq (0, 0)$ is reached from $(1, 0)$ or $(0, 1)$ by such steps, and the formula holds for all.
:::

::: solution exr:geon-circle
Let $V = \operatorname{covol}(\Lambda)$, let $P$ be the cell of a basis, and let $\delta > 0$ be a number with $\lvert p \rvert \leq \delta$ for all $p \in P$. Let $U$ be the union of the cells $\lambda + P$ with $\lambda \in \Lambda$ and $\lvert\lambda\rvert \leq R$. These cells are disjoint, so the area of $U$ is $N(R)V$. Every point $\lambda + p$ of $U$ has a length of at most $R + \delta$. So $N(R)V \leq \pi(R + \delta)^2$.

Let $R \geq \delta$ and $\lvert x \rvert \leq R - \delta$. By @eq:geon-tiling, $x = \lambda + p$, and $\lvert\lambda\rvert \leq \lvert x \rvert + \lvert p \rvert \leq R$. So $U$ contains the disc of radius $R - \delta$, and $N(R)V \geq \pi(R - \delta)^2$. Together
$$ \lvert N(R)V - \pi R^2 \rvert \leq \pi(2R\delta + \delta^2) \leq \pi(2\delta + \delta^2)R \qquad (R \geq 1, \; R \geq \delta) . $$
For $1 \leq R < \delta$ the upper bound for $N(R)V$ still holds, and $\pi R^2 - N(R)V \leq \pi R^2 \leq \pi\delta R$. So $c = \pi(2\delta + \delta^2)/V$ is a possible constant.
:::

::: solution exr:geon-growth
In the proof of @thm:geon-ramified-prime we have $\lvert d_K \rvert \geq a_n$ and $a_{n+1}/a_n = \frac\pi4(1 + \frac1n)^{2n}$. Since $(1 + \frac1n)^n$ tends to $e$, the quotients tend to $\frac{\pi e^2}{4} = \bigl( \frac{e\sqrt\pi}{2} \bigr)^2$. Choose $c'$ with $c < c' < \frac{e\sqrt\pi}{2}$. There is $m$ with $a_{n+1}/a_n \geq c'^2$ for all $n \geq m$. So $a_n \geq a_mc'^{2(n-m)}$ for $n \geq m$, and
$$ \frac{\sqrt{\lvert d_K \rvert}}{c^n} \geq \frac{\sqrt{a_n}}{c^n} \geq \sqrt{a_m}\,c'^{-m}\Bigl( \frac{c'}{c} \Bigr)^n . $$
The right side tends to infinity, so it is larger than $1$ for all large $n$.

For a totally real field $r_2 = 0$, and $\sqrt{\lvert d_K \rvert} \geq n^n/n!$. Here the quotient of two consecutive terms is $(1 + \frac1n)^n$ and tends to $e$. The same argument allows every $c$ with $1 < c < e = 2.71\ldots$.
:::

::: solution exr:geon-good-basis
Let $v$ be a shortest nonzero vector of $\Lambda$. It exists because $\Lambda$ is discrete. The group $\Lambda \cap \mathbb{R}v$ is discrete, so it is $\mathbb{Z}v'$ for some $v'$. We have $v = kv'$, and $v$ is shortest, so $k = \pm1$ and $\Lambda \cap \mathbb{R}v = \mathbb{Z}v$. The proof of @thm:geon-discrete, with $v$ as the basis of $\Lambda \cap \mathbb{R}v$, gives a vector $w$ such that $v, w$ is a basis of $\Lambda$.

Let $q$ be an integer nearest to $v \cdot w/\lvert v \rvert^2$, and replace $w$ by $w - qv$. Then $v, w$ is still a basis, and $\lvert v \cdot w \rvert \leq \frac12\lvert v \rvert^2$. Also $\lvert v \rvert \leq \lvert w \rvert$, because $v$ is shortest. So $\lvert v \cdot w \rvert \leq \frac12\lvert v \rvert\lvert w \rvert$. The square of the covolume is
$$ \lvert v \rvert^2\lvert w \rvert^2 - (v \cdot w)^2 \geq \tfrac34\lvert v \rvert^2\lvert w \rvert^2 . $$
The square root of this is the claim.
:::

::: solution exr:geon-dense
*The plane.* By @exr:geon-good-basis there is a basis $v, w$ with $\operatorname{covol}(\Lambda) \geq \frac{\sqrt3}{2}\lvert v \rvert\lvert w \rvert \geq \frac{\sqrt3}{2}$. The lattice with the basis $(1, 0)$, $(\frac12, \frac{\sqrt3}{2})$ has this covolume. The square of the length of $x(1, 0) + y(\frac12, \frac{\sqrt3}{2})$ is $x^2 + xy + y^2$, a positive integer for $(x, y) \neq 0$. So the smallest covolume is $\frac{\sqrt3}{2} = 0.86\ldots$.

*Space, the basis.* Let $a$ be a shortest nonzero vector of $\Lambda$. Let $b$ be a shortest vector such that $a, b$ are part of a basis, and let $c$ be a shortest vector such that $a, b, c$ is a basis. As in the solution before, $a$ generates $\Lambda \cap \mathbb{R}a$. The proof of @thm:geon-discrete extends it to a basis, so $b$ and $c$ exist. Let
$$ A = \lvert a \rvert^2, \quad B = \lvert b \rvert^2, \quad C = \lvert c \rvert^2, \quad f = b \cdot c, \quad g = a \cdot c, \quad h = a \cdot b . $$
Since $b$ and $c$ were also possible at the step before, $A \leq B \leq C$. The vectors $b \pm a$ were possible in place of $b$, so $\lvert b \pm a \rvert^2 \geq B$, and this is $2\lvert h \rvert \leq A$. In the same way $c \pm a$ and $c \pm b$ give $2\lvert g \rvert \leq A$ and $2\lvert f \rvert \leq B$. Also $\lvert c + a + b \rvert^2 \geq C$, so
$$ A + B + 2(f + g + h) \geq 0 . $$
We may change the sign of $a$, $b$ or $c$, and each such change turns the signs of two of the numbers $f, g, h$. So we can reach one of two cases. Either all three are positive, or all three are at most $0$. The vectors keep their minimal property, so all inequalities still hold.

*Space, the inequality.* The square of the covolume is the determinant of the inner products,
$$ D = ABC + 2fgh - Af^2 - Bg^2 - Ch^2 . $$
We claim that $2D \geq ABC$. Let $E = 2D - ABC = ABC + 4fgh - 2Af^2 - 2Bg^2 - 2Ch^2$.

First case. The point $(f, g, h)$ is in the box $0 \leq f \leq \frac B2$, $0 \leq g \leq \frac A2$, $0 \leq h \leq \frac A2$. In each single variable $E$ is a concave function. So we can move one coordinate after the other to an end of its interval without making $E$ larger, and it is enough to look at the corners. At the corners with $h = 0$ we have $E \geq ABC - \frac12AB^2 - \frac12A^2B = \frac12AB(2C - A - B) \geq 0$. At the corners with $f = 0$ we have $E \geq ABC - \frac12A^2B - \frac12A^2C = \frac12A\bigl( B(C - A) + C(B - A) \bigr) \geq 0$. For $f = \frac B2$, $g = 0$, $h = \frac A2$,
$$ E = ABC - \tfrac12AB^2 - \tfrac12A^2C = \tfrac12A\bigl( B(C - B) + C(B - A) \bigr) \geq 0 . $$
For $f = \frac B2$, $g = h = \frac A2$ the term $4fgh = \frac12A^2B$ cancels $2Bg^2$, and $E$ has the same value again. Call this value $E_0$.

Second case. Put $f = -f'$, $g = -g'$, $h = -h'$. Then $(f', g', h')$ is in the same box, with $f' + g' + h' \leq \frac12(A + B)$ by the inequality for $c + a + b$, and $E = ABC - 4f'g'h' - 2Af'^2 - 2Bg'^2 - 2Ch'^2$. The function $E$ is concave in each single variable. It is also concave along each line on which one coordinate is fixed and the sum of the other two is constant. For a line with fixed $h'$ the coefficient of the square of the parameter is $4h' - 2A - 2B \leq -2B < 0$. For fixed $g'$ it is $4g' - 2A - 2C < 0$, and for fixed $f'$ it is $4f' - 2B - 2C \leq -2C < 0$. Every face of our polytope of dimension at least $1$ contains a segment in one of these directions through each of its inner points. At one end of the segment $E$ is not larger, and the end is in a face of smaller dimension. So again it is enough to look at the corners.

If $f' + g' + h' < \frac12(A + B)$ at a corner, then it is a corner of the box. The corner $(\frac B2, \frac A2, \frac A2)$ is not in the polytope, and at the others $E \geq 0$ by the first case. If the sum is $\frac12(A + B)$, then two coordinates are at ends of their intervals, and the third is determined. If one coordinate is $0$, then the others are at most their upper ends. The sum $\frac12(A + B)$ then gives $(\frac B2, \frac A2, 0)$, $(\frac B2, 0, \frac A2)$, or $(0, \frac A2, \frac A2)$ with $A = B$, which are corners of the box. Otherwise no coordinate is $0$, and two of them are at their upper ends. If one of these is $f' = \frac B2$, then the third coordinate is $0$. So $g' = h' = \frac A2$ and $f' = \frac12(B - A)$. There
$$ E = A\Bigl( BC - \tfrac12A(B - A) - \tfrac12(B - A)^2 - \tfrac12AB - \tfrac12AC \Bigr) = A\bigl( BC - \tfrac12B^2 - \tfrac12AC \bigr) , $$
and this is $E_0 \geq 0$ from the first case. So $E \geq 0$ in all cases.

*Space, the result.* If all nonzero vectors have length at least $1$, then $D \geq \frac12ABC \geq \frac12$, and the covolume is at least $\frac{1}{\sqrt2} = 0.70\ldots$. The value occurs. Let $\Lambda$ be the set of the vectors $\frac{1}{\sqrt2}(x, y, z)$ with integers $x, y, z$ whose sum is even. The integer points with even sum have index $2$ in $\mathbb{Z}^3$, so $\operatorname{covol}(\Lambda) = 2 \cdot 2^{-3/2} = \frac1{\sqrt2}$. For $(x, y, z) \neq 0$ the number $x^2 + y^2 + z^2$ is even and positive, so it is at least $2$, and the length is at least $1$.
:::

::: solution exr:geon-thousand
Both $1$ and $2$ occur $500$ times. The quotient is a positive integer and at most $M_K = 2.847$, so no other value is possible. It is $1$ exactly for the principal ideals. The class group has order $2$ (A7, @prop:dede-class-z-sqrt-5), so the ideals with the quotient $2$ are the ideals in the other class. The test `TestThousand` in `examples/T2/lattice` does the computation.
:::

::: solution exr:geon-lean
In Mathlib a lattice is a subgroup, here the $\mathbb{Z}$-span of the standard basis, and the cell is `ZSpan.fundamentalDomain`. Its volume is $1$. The theorem gives a point of the span, and `Module.Basis.mem_span_iff_repr_mem` turns it into two integers.

```lean
import Mathlib.MeasureTheory.Group.GeometryOfNumbers
import Mathlib.MeasureTheory.Measure.Lebesgue.EqHaar
import Mathlib.Algebra.Module.ZLattice.Basic

open MeasureTheory in
example (C : Set (Fin 2 → ℝ))
    (hsym : ∀ x ∈ C, -x ∈ C) (hconv : Convex ℝ C)
    (hvol : 4 < volume C) :
    ∃ a : Fin 2 → ℤ, a ≠ 0 ∧ (fun i => (a i : ℝ)) ∈ C := by
  let b := Pi.basisFun ℝ (Fin 2)
  have hfund := ZSpan.isAddFundamentalDomain b volume
  have hcell : volume (ZSpan.fundamentalDomain b) = 1 := by
    rw [ZSpan.fundamentalDomain_pi_basisFun, volume_pi_pi]
    simp
  have hC : volume (ZSpan.fundamentalDomain b) *
      2 ^ Module.finrank ℝ (Fin 2 → ℝ) < volume C := by
    rw [hcell]
    norm_num
    exact hvol
  have : Countable (Submodule.span ℤ (Set.range b)).toAddSubgroup :=
    inferInstanceAs (Countable (Submodule.span ℤ (Set.range b)))
  obtain ⟨x, hx0, hxC⟩ :=
    exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure
      (L := (Submodule.span ℤ (Set.range b)).toAddSubgroup) hfund hsym hconv hC
  have hx := (b.mem_span_iff_repr_mem ℤ (x : Fin 2 → ℝ)).mp x.2
  choose a ha using hx
  have hax : (fun i => (a i : ℝ)) = (x : Fin 2 → ℝ) := by
    ext i
    simpa [b] using ha i
  refine ⟨a, ?_, hax ▸ hxC⟩
  rintro rfl
  apply hx0
  ext i
  simpa using (congrFun hax i).symm
```
:::
