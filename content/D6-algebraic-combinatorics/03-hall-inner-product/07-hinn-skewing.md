---
title: Skewing
---

In a space with an inner product, each linear map has an adjoint. We apply this to the multiplication by a fixed $f \in \Lambda$. From now on we use that the Hall inner product is symmetric, by @cor:hinn-isometry.

::: definition def:hinn-skewing (Skewing operator) {lean="none: Mathlib has no ring of symmetric functions in infinitely many variables"}
Let $f \in \Lambda$. The **skewing operator** $f^\perp \colon \Lambda \to \Lambda$ is the map with

$$ \langle f^\perp g, \, w \rangle = \langle g, \, f w \rangle \qquad \text{for all } g, w \in \Lambda . $$

For $f \in \Lambda_{\mathbb{Q}}$ the map $f^\perp \colon \Lambda_{\mathbb{Q}} \to \Lambda_{\mathbb{Q}}$ is defined by the same rule.
:::

We must show that exactly one such map exists. If $\langle u, w \rangle = 0$ for all $w$, then $u = 0$: pair $u = \sum_\lambda c_\lambda h_\lambda$ with $m_\mu$ to get $c_\mu = 0$. So $f^\perp g$ is unique. For existence, put

$$ f^\perp g = \sum_{\lambda} \langle g, f m_\lambda \rangle \, h_\lambda . $$

The sum is finite. If $g$ has degree at most $d$, then $\langle g, f m_\lambda \rangle = 0$ for $\lvert \lambda \rvert > d$, since every term of $f m_\lambda$ has a degree greater than $d$. The coefficients are integers, since the form is integral on $\Lambda$. By the definition of the form, $\langle f^\perp g, m_\mu \rangle = \langle g, f m_\mu \rangle$ for each $\mu$, and both sides are linear in $w$, so the rule holds for every $w$. The same formula shows that $f^\perp g$ is linear in $f$ and in $g$.

Here $f$ need not be homogeneous. If $f = f_0 + f_1 + \dots + f_e$ with $f_j \in \Lambda^j$, then $f^\perp = f_0^\perp + \dots + f_e^\perp$. If $f$ is homogeneous of degree $e$ and $g \in \Lambda^d$, then $f^\perp g \in \Lambda^{d - e}$. If $e > d$, then $f^\perp g = 0$: each $f w$ has only terms of degree at least $e > d$, so $\langle g, f w \rangle = 0$ for all $w$. For example, $1^\perp$ is the identity, and $h_\lambda^\perp$ maps $\Lambda^d$ to $\Lambda^{d - \lvert \lambda \rvert}$ for $d \ge \lvert \lambda \rvert$.

::: proposition prop:hinn-skewing (Rules for skewing) {lean="none: Mathlib has no ring of symmetric functions in infinitely many variables"}
Let $f, g \in \Lambda$ and $k \ge 1$.

1. $(f g)^\perp = f^\perp g^\perp = g^\perp f^\perp$.
2. On $\Lambda_{\mathbb{Q}} = \mathbb{Q}[p_1, p_2, \dots]$, $p_k^\perp = k \, \partial / \partial p_k$.
3. Let $y$ be one variable. Then $h_k^\perp g$ is the coefficient of $y^k$ in $g(x, y) = g(x_1, x_2, \dots, y)$.
4. $h_k^\perp (f g) = \sum_{i=0}^{k} (h_i^\perp f)(h_{k-i}^\perp g)$, and the same rule holds with $e$ in place of $h$.
:::

::: proof
1. For all $u$ and $w$, $\langle (fg)^\perp u, w \rangle = \langle u, f g w \rangle = \langle f^\perp u, g w \rangle = \langle g^\perp f^\perp u, w \rangle$. So $(fg)^\perp = g^\perp f^\perp$. Since $fg = gf$, also $(fg)^\perp = f^\perp g^\perp$.

2. By @prop:symf-power-expansions the $p_k$ are algebraically independent, so the derivative $\partial / \partial p_k$ is defined on $\mathbb{Q}[p_1, p_2, \dots]$. Both sides are linear. So it suffices to compare $\langle \cdot , p_\mu \rangle$ of both sides at each $p_\lambda$. On the left, $\langle p_k^\perp p_\lambda, p_\mu \rangle = \langle p_\lambda, p_k p_\mu \rangle$. This is $z_\lambda$ if $\lambda = \mu \cup (k)$, and $0$ otherwise. On the right, $k \, \partial p_\lambda / \partial p_k = k \, m_k(\lambda) \, p_{\lambda \setminus k}$, where $\lambda \setminus k$ removes one part $k$ from $\lambda$. Its product with $p_\mu$ is $k \, m_k(\lambda) \, z_\mu$ if $\mu = \lambda \setminus k$, and $0$ otherwise. If $\lambda = \mu \cup (k)$, then $\lambda$ has one more part $k$ than $\mu$. So $z_\lambda = z_\mu \cdot k \cdot m_k(\lambda)$, by the definition of $z_\lambda$, and the two sides agree.

3. Let $u \in \Lambda$. By @thm:hinn-coproduct, $\langle h_k^\perp g, u \rangle = \langle g, u h_k \rangle = \langle g(x, y), u(x) h_k(y) \rangle$, now with infinitely many variables $y_j$. By @eq:hinn-m-coproduct we can write $g(x, y) = \sum_\nu a_\nu(x) m_\nu(y)$, a finite sum with $a_\nu \in \Lambda$. Then $\langle g(x, y), u(x) h_k(y) \rangle = \sum_\nu \langle a_\nu, u \rangle \langle m_\nu, h_k \rangle = \langle a_{(k)}, u \rangle$. This holds for every $u$, so $h_k^\perp g = a_{(k)}$. Now put $y_1 = y$ and $y_j = 0$ for $j \ge 2$. Then $m_\nu(y)$ becomes $y^j$ for $\nu = (j)$, and $0$ for $\ell(\nu) \ge 2$. So $g(x, y) = \sum_{j \ge 0} a_{(j)}(x) \, y^j$ with one variable $y$.

4. Let $u$ be $h$ or $e$. By the end of @sec:hinn-coproduct, $u_k(x, y) = \sum_i u_i(x) u_{k-i}(y)$. Let $w \in \Lambda$, and write $w(x, y) = \sum_j c_j(x) d_j(y)$. The map $F \mapsto F(x, y)$ is a ring homomorphism. With @thm:hinn-coproduct and the symmetry of both forms,
$$ \begin{aligned} \langle u_k^\perp (fg), w \rangle &= \langle u_k w, f g \rangle = \langle u_k(x, y) \, w(x, y), \, f(x) g(y) \rangle \\ &= \sum_{i, j} \langle u_i c_j, f \rangle \, \langle u_{k-i} d_j, g \rangle \\ &= \sum_{i, j} \langle c_j, u_i^\perp f \rangle \, \langle d_j, u_{k-i}^\perp g \rangle \\ &= \sum_i \langle w(x, y), \, (u_i^\perp f)(x) \, (u_{k-i}^\perp g)(y) \rangle = \sum_i \langle w, \, (u_i^\perp f)(u_{k-i}^\perp g) \rangle . \end{aligned} $$
This holds for every $w$, and the rule follows.
:::

@fig:hinn-skewing shows part 3 for $g = m_{21}$. The terms of $m_{21}(x, y)$ without $y$ form $m_{21}(x)$. The terms $y x_i^2$ form $y \, m_2(x)$, and the terms $y^2 x_i$ form $y^2 m_1(x)$.

::: figure fig:hinn-skewing {fig=d6-hinn-skewing width=0.8}
The terms of $m_{21}(y, x_1, x_2, \dots)$, sorted by the power of $y$. The coefficient of $y^k$ is $h_k^\perp m_{21}$: it is $m_{21}$, $m_2$ and $m_1$ for $k = 0, 1, 2$.
:::

For $k = 1$ part 4 says that $h_1^\perp = p_1^\perp = \partial / \partial p_1$ is a derivation. Part 2 shows the same: $p_k^\perp$ is a derivation of $\mathbb{Q}[p_1, p_2, \dots]$ for each $k$. In general $h_k^\perp$ is not a derivation, but part 4 is a product rule of the same kind.

::: example ex:hinn-skew-h4 (The operator $p_2^\perp$ on $h_4$) {lean="none: a worked example"}
By @eq:symf-power-expansions, $h_4 = \frac{p_4}{4} + \frac{p_{31}}{3} + \frac{p_{22}}{8} + \frac{p_{211}}{4} + \frac{p_{1111}}{24}$. Only two terms contain $p_2$. With $p_2^\perp = 2 \, \partial / \partial p_2$,

$$ p_2^\perp h_4 = 2 \Bigl( \frac{2 p_2}{8} + \frac{p_1^2}{4} \Bigr) = \frac{p_2 + p_{11}}{2} = h_2 . $$

This is no accident. For any $\mu$, $\langle p_k^\perp h_n, m_\mu \rangle = \langle h_n, p_k m_\mu \rangle$ is the coefficient of $x_1^n$ in $p_k m_\mu$. It is $1$ if $\mu = (n - k)$ and $0$ otherwise. So $p_k^\perp h_n = h_{n-k}$ for $k \le n$.
:::

::: check chk:hinn-skewing
1. Compute $h_1^\perp m_{211}$ and $h_2^\perp m_{211}$ with part 3.
2. Use part 4 to compute $h_2^\perp (h_1^3)$. Then test the result with part 2.
3. Use parts 1 and 2 to compute $p_{21}^\perp p_{321}$.
:::
