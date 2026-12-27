---
title: The Hardy space
---

The matrix $T_n(a)$ acts on polynomials of degree less than $n$. The space in which all polynomials lie, and which is complete, is a subspace of $L^2(\mathbb{T})$. This section defines it and proves the one property that the first limit theorem needs: a function of this space cannot be small on a large set.

The inner product of $L^2(\mathbb{T})$ is $\langle f, g \rangle = \int \overline{f} g \, dm$, linear in the second place. The functions $z^k$, $k \in \mathbb{Z}$, are an orthonormal basis, and $f_k = \langle z^k, f \rangle$ (@thm:ltwo-riesz-fischer, @thm:ltwo-parseval-fejer).

::: definition def:tplz-hardy (Hardy space of the circle)
The **Hardy space of the circle** is
$$ H^2 = \{ f \in L^2(\mathbb{T}) : f_k = 0 \text{ for all } k < 0 \} . $$
The letter $P$ stands for the orthogonal projection of $L^2(\mathbb{T})$ onto $H^2$. We write $H^\infty = H^2 \cap L^\infty(\mathbb{T})$ for the bounded functions in $H^2$.
:::

The space $H^2$ is closed, because it is the set of the functions that are orthogonal to all $z^k$ with $k < 0$. The powers $1, z, z^2, \dots$ are an orthonormal basis of it. So $H^2$ is the closure of the polynomials in $L^2(\mathbb{T})$, and
$$ P f = \sum_{k \ge 0} f_k z^k , \qquad \lVert f \rVert_2^2 = \sum_{k \ge 0} |f_k|^2 \quad (f \in H^2) . $$ {#eq:tplz-projection}

## Functions in the disc

A function $f \in H^2$ has only powers with $k \ge 0$. So its series also makes sense inside the circle:
$$ f(z) = \sum_{k=0}^{\infty} f_k z^k , \qquad |z| < 1 . $$ {#eq:tplz-disc}
The coefficients are bounded, so the series converges, and $f$ is holomorphic on the open disc $\mathbb{D}$. We use the same letter for the function on the circle and the one in the disc. For $0 < r < 1$ let $f_r(z) = f(rz)$ on the circle.

::: proposition prop:tplz-boundary (Boundary values) {lean="none: the library has no Hardy space of the circle"}
1. If $f \in H^2$, then $\lVert f_r - f \rVert_2 \to 0$ as $r \to 1$.
2. Let $F$ be holomorphic on $\mathbb{D}$, and let $\int |F_r|^2 \, dm \le C$ for all $r < 1$. Then there is exactly one $f \in H^2$ whose series @eq:tplz-disc is $F$.
:::

::: proof
1. The function $f_r$ has the coefficients $r^k f_k$. So $\lVert f_r - f \rVert_2^2 = \sum_{k \ge 0} (1 - r^k)^2 |f_k|^2$. Each term tends to 0 and is at most $|f_k|^2$, and $\sum_k |f_k|^2 < \infty$. By @thm:mct-dominated for sums, the sum tends to 0.

2. Let $F(z) = \sum_{k \ge 0} c_k z^k$. The series converges uniformly on $|z| = r$, so $F_r$ has the coefficients $r^k c_k$, and $\sum_{k \le K} r^{2k} |c_k|^2 \le C$ for each $K$. Let $r \to 1$ and then $K \to \infty$. This gives $\sum_k |c_k|^2 \le C$, so $f = \sum_k c_k z^k$ is in $H^2$. The coefficients determine $f$.
:::

So the function on the circle is the limit of the functions $f_r$ in the sense of $L^2$. This is the only sense of "boundary value" that we use. For almost every point the limit along the radius exists too, but we do not need this.

::: lemma lem:tplz-products (Products) {lean="none: the library has no Hardy space of the circle"}
Let $f, g \in H^2$. Then $h = fg \in L^1(\mathbb{T})$ has the coefficients
$$ h_n = \sum_{i=0}^{n} f_i g_{n-i} \quad (n \ge 0) , \qquad h_n = 0 \quad (n < 0) . $$
In particular $h_0 = f_0 g_0$. If $g \in H^\infty$, then $fg \in H^2$.
:::

::: proof
The function $\overline{f}$ has the coefficient $\overline{f_{-i}}$ at $i$, and $z^{-n} g$ has the coefficient $g_{i+n}$ at $i$. By Parseval's identity
$$ h_n = \int f \cdot z^{-n} g \, dm = \big\langle \overline{f}, z^{-n} g \big\rangle = \sum_{i \in \mathbb{Z}} f_{-i} \, g_{i+n} = \sum_{i \in \mathbb{Z}} f_i \, g_{n-i} . $$
Only the terms with $i \ge 0$ and $n - i \ge 0$ are different from 0. If $g$ is bounded, then $fg \in L^2(\mathbb{T})$, and its coefficients with $n < 0$ are 0.
:::

By the rule for the product of two power series, the function in the disc that belongs to $fg$ is the product of the functions that belong to $f$ and $g$.

## The logarithm is integrable

A function in $L^2(\mathbb{T})$ can be 0 on an arc. In $H^2$ this is not possible, except for the function 0.

::: theorem thm:tplz-log-integrable (The logarithm of a function in the Hardy space) {lean="none: the library has no Hardy space of the circle and does not have this theorem"}
Let $f \in H^2$ and $f \ne 0$. Then $\log |f| \in L^1(\mathbb{T})$. In particular $f \ne 0$ almost everywhere. If $f(0) \ne 0$, then
$$ \log |f(0)| \le \int \log |f| \, dm . $$ {#eq:tplz-jensen-hardy}
:::

::: proof
We first divide by a power of $z$, so that $f(0) \ne 0$. Jensen's formula then holds on circles with radius $r < 1$. Fatou's lemma brings the bound to the circle itself. It needs functions of one sign, so we treat the positive and the negative part of the logarithm in different ways.

*Reduction.* Let $f_m$ be the first coefficient that is not 0. The function $z^{-m} f$ is in $H^2$, has the same modulus as $f$ on the circle, and has the value $f_m \ne 0$ at 0. So we assume $f(0) \ne 0$ from now on.

*Circles inside the disc.* The zeros of $f$ in $\mathbb{D}$ are countable. So there are radii $r_1 < r_2 < \dots$ with the limit 1 such that $f$ has no zeros on $|z| = r_n$. By @prop:tplz-boundary, $f_{r_n} \to f$ in $L^2(\mathbb{T})$, and by @prop:lsp-riesz-subsequence we may assume that $f_{r_n} \to f$ almost everywhere. In Jensen's formula (@thm:ent-jensen) the terms of the zeros are not negative. So
$$ \log |f(0)| \le \int \log |f_{r_n}| \, dm . $$ {#eq:tplz-jensen-inside}

*The positive part.* Let $\log^+ x = \max(\log x, 0)$ and $\log^- x = \max(-\log x, 0)$ for $x \ge 0$, with $\log^- 0 = \infty$. For $x, y \ge 0$ we have $\log^+ x \le x$ and $|\log^+ x - \log^+ y| \le |x - y|$, because the derivative of $\log$ is at most 1 on $[1, \infty)$. So $\log^+ |f|$ is integrable, and
$$ \int \log^+ |f_{r_n}| \, dm \longrightarrow \int \log^+ |f| \, dm , $$
since the difference is at most $\int |f_{r_n} - f| \, dm \le \lVert f_{r_n} - f \rVert_2$.

*The negative part.* Put $\log = \log^+ - \log^-$ into @eq:tplz-jensen-inside. This gives
$$ \int \log^- |f_{r_n}| \, dm \le \int \log^+ |f_{r_n}| \, dm - \log |f(0)| . $$
Almost everywhere $\log^- |f_{r_n}| \to \log^- |f|$, also at the points with $f = 0$. By Fatou's lemma (@thm:mct-fatou)
$$ \int \log^- |f| \, dm \le \int \log^+ |f| \, dm - \log |f(0)| < \infty . $$
So $\log |f|$ is integrable. The last line is also @eq:tplz-jensen-hardy.
:::

::: example ex:tplz-one-minus-z (The function 1 - z)
Let $f(z) = 1 - z$. It is 0 at the point 1 of the circle, and $\log |f|$ is not bounded there. The theorem says that $\log |f|$ is integrable, with a mean of at least $\log |f(0)| = 0$. We show that the mean is exactly 0.

Let $0 < r < 1$ and $|z| = 1$. Then $|1 - rz|^2 = (1 - r)^2 + r |1 - z|^2$, as we see by multiplying out. Since $|1 - z|^2 \le 4$, the first term is at least $\frac{(1-r)^2}{4} |1 - z|^2$. This gives
$$ |1 - rz| \ge \tfrac{1+r}{2} \, |1 - z| . $$
The mean of $\log |1 - rz| = - \operatorname{Re} \sum_{k \ge 1} \frac{r^k z^k}{k}$ is 0. So the mean of $\log |1 - z|$ is at most $\log \frac{2}{1+r}$, and this tends to 0 for $r \to 1$.

For $c \in \mathbb{C}$ with $|c| < 1$ the mean of $\log |1 - cz|$ is 0 too, by the same series. For $|c| > 1$ we have $|1 - cz| = |c| \, |1 - z^{-1} c^{-1}|$ on the circle, and the mean is $\log |c|$. So $\int \log |1 - cz| \, dm = \log \max(1, |c|)$ for each $c \in \mathbb{C}$. The case $|c| = 1$ follows from $c = 1$ by a rotation.
:::

## Outer functions

In @eq:tplz-jensen-hardy equality is possible, as the example shows for $1 - z$. For $1 - 2z$ the left side is 0, and the right side is $\log 2$. The function $1 - 2z$ has the zero $\frac12$ in the disc, and $1 - z$ has no zero there.

::: definition def:tplz-outer (Outer function)
A function $f \in H^2$ with $f(0) \ne 0$ is an **outer function** if $\log |f(0)| = \int \log |f| \, dm$.
:::

An outer function has no zeros in the disc. Suppose that $f(w) = 0$, where $0 < |w| < 1$. Let $\beta(z) = \frac{z - w}{1 - \overline{w} z}$. It has modulus 1 on the circle. The function $\frac{f}{\beta}$ is holomorphic on $\mathbb{D}$, and near the circle $|\beta| \ge \frac12$. So $\frac f\beta \in H^2$ by @prop:tplz-boundary, and it has the same modulus as $f$ on the circle. Its value at 0 has the modulus $\frac{|f(0)|}{|w|}$. Now @eq:tplz-jensen-hardy for $\frac f\beta$ gives $\log |f(0)| < \int \log |f| \, dm$, and $f$ is not outer.

The next result constructs an outer function with a given modulus. The first limit theorem uses it.

::: proposition prop:tplz-outer (Outer functions with a given modulus) {lean="none: the library has no outer functions"}
Let $u \in L^1(\mathbb{T})$ be a real function with $e^u \in L^2(\mathbb{T})$. For $z \in \mathbb{D}$ let
$$ F(z) = \exp \Big( \int \frac{w + z}{w - z} \, u(w) \, dm(w) \Big) . $$ {#eq:tplz-outer}
Then $F$ belongs to an outer function in $H^2$ with $|F| = e^u$ almost everywhere on the circle and $F(0) = e^{\int u \, dm} > 0$. If $u \le C$, then $|F| \le e^C$, and $F \in H^\infty$.
:::

::: proof
For $|w| = 1$ we have $\frac{w + z}{w - z} = 1 + 2 \sum_{k \ge 1} w^{-k} z^k$, and the series converges uniformly in $w$. So the integral is a power series in $z$, and $F$ is holomorphic on $\mathbb{D}$. The real part of $\frac{w+z}{w-z}$ is $\frac{1 - |z|^2}{|w - z|^2}$. For $z = r\zeta$ with $|\zeta| = 1$ this is the Poisson kernel $P_r$ of @prop:fejr-poisson-good at the angle between $\zeta$ and $w$. So
$$ \log |F_r| = P_r * u . $$ {#eq:tplz-outer-poisson}
The kernel $P_r$ is positive with the mean 1. By Jensen's inequality (@prop:lsp-jensen) for the convex function $e^{2x}$,
$$ |F_r|^2 = e^{2 P_r * u} \le P_r * e^{2u} , \qquad \int |F_r|^2 \, dm \le \int e^{2u} \, dm . $$
By @prop:tplz-boundary the function $F$ comes from an element of $H^2$, and $F_r \to F$ in $L^2(\mathbb{T})$. By @thm:fejr-good-kernel, $P_r * u \to u$ in $L^1(\mathbb{T})$. We take a sequence of radii with the limit 1 for which both converge almost everywhere. Then @eq:tplz-outer-poisson gives $|F| = e^u$ almost everywhere. For $z = 0$ the integral in @eq:tplz-outer is $\int u \, dm = \int \log |F| \, dm$, so $F$ is outer. If $u \le C$, then $P_r * u \le C$, so $|F_r| \le e^C$, and the limit has the same bound.
:::

With $u = \frac12 \log a$ the proposition and the theorem together say which functions are squares of moduli. A function $a \ge 0$ in $L^1(\mathbb{T})$ is equal to $|f|^2$ with some $f \in H^2$, $f \ne 0$, exactly when $\log a \in L^1(\mathbb{T})$. If we take $f$ outer, then $|f(0)|^2 = \exp \int \log a \, dm = G(a)$. This is the constant of the first limit theorem.

An inner function is a function $u \in H^\infty$ with $|u| = 1$ almost everywhere. We state a theorem without proof. It is in [@douglas1998, Chapter 6].

::: theorem thm:tplz-inner-outer (Inner and outer factor) {lean="none: the library has no Hardy space, and the book states the theorem without a proof"}
Each $f \in H^2$ with $f \ne 0$ is a product $f = uF$ of an inner function $u$ and an outer function $F$. Both factors are unique up to a constant of modulus 1.
:::

For $f(z) = 1 - 2z$ the factors are $u(z) = \frac{1 - 2z}{2 - z}$ and $F(z) = 2 - z$. The outer factor has the same modulus as $f$ on the circle, and it has the largest possible value at 0. The inner functions already appeared in N7 with the subspaces that the shift maps into themselves (@thm:sptr-beurling).

::: check chk:tplz-hardy
1. Which of the functions $z^2$, $\overline{z}$, $2\cos\theta$ and $\frac{1}{1 - z/2}$ are in $H^2$?
2. Why is the indicator function of an arc not in $H^2$? Is there a function in $H^2$ whose modulus is 1 on one half of the circle and $\frac12$ on the other half?
3. Is $f(z) = z + 3$ outer? Is $z + \frac13$?
:::
