---
title: The Weierstrass function
---

An elliptic function needs order at least $2$. The simplest choice is a double pole at each lattice point with principal part $1/(z - \omega)^2$ and no residue. The sum $\sum_\omega (z - \omega)^{-2}$ does not converge, but a small correction makes it converge. This section constructs the function, proves that it is elliptic, and finds its Laurent series. Throughout, $\Lambda$ is a lattice, $h$ is the number of @eq:ell-height, and $\sum'$ denotes a sum over $\omega \in \Lambda \setminus \{ 0 \}$.

## Lattice sums

::: proposition prop:ell-lattice-sum (Convergence of lattice sums)
The series $\sum'_{\omega \in \Lambda} |\omega|^{-s}$ converges for $s > 2$ and diverges for $s \le 2$. For $s > 2$ and $N \ge 1$,
$$ \sum_{\max(|m|, |n|) > N} |m \omega_1 + n \omega_2|^{-s} \le \frac{8}{(s - 2) \, h^s N^{s - 2}} . $$ {#eq:ell-tail}
:::

::: proof
Group the lattice points into rings: ring $k \ge 1$ holds the $8k$ points $m \omega_1 + n \omega_2$ with $\max(|m|, |n|) = k$. On ring $k$ we have $|\omega| \ge h k$ by @lem:ell-lattice-bound, and $|\omega| \le k (|\omega_1| + |\omega_2|) = C k$. So ring $k$ contributes between $8k (C k)^{-s}$ and $8k (h k)^{-s}$. The sum of $k^{1 - s}$ converges exactly when $s > 2$. For the tail, $\sum_{k > N} k^{1-s} \le \int_N^\infty x^{1 - s} \, dx = \frac{N^{2 - s}}{s - 2}$, which gives @eq:ell-tail.
:::

So $\sum' |\omega|^{-3}$ converges, and $\sum' |\omega|^{-2}$ diverges, like $\int \! \int (x^2 + y^2)^{-1} \, dx \, dy$ over the plane outside a disc.

## The definition

::: definition def:ell-wp (Weierstrass function)
The **Weierstrass ℘-function** of the lattice $\Lambda$ is
$$ \wp(z) = \frac{1}{z^2} + {\sum_{\omega \in \Lambda}}' \left( \frac{1}{(z - \omega)^2} - \frac{1}{\omega^2} \right) . $$ {#eq:ell-wp}
When the lattice matters we write $\wp(z; \Lambda)$.
:::

The subtracted constants $1/\omega^2$ make the terms small. For $|\omega| \ge 2|z|$,
$$ \left| \frac{1}{(z - \omega)^2} - \frac{1}{\omega^2} \right| = \frac{|z| \, |2\omega - z|}{|\omega|^2 \, |z - \omega|^2} \le \frac{|z| \cdot \frac52 |\omega|}{|\omega|^2 \cdot \frac14 |\omega|^2} = \frac{10 |z|}{|\omega|^3} . $$ {#eq:ell-wp-term}
Fix $R > 0$. Only finitely many $\omega$ have $|\omega| < 2R$. For the others, @eq:ell-wp-term bounds the terms on $\bar D(0, R)$ by $10R / |\omega|^3$, and these bounds have a finite sum by @prop:ell-lattice-sum. By the M-test (@prop:nsp-m-test) the series without the finitely many terms converges uniformly on $\bar D(0, R)$ to a holomorphic function (@thm:cif-weierstrass). The finitely many terms left out are rational with double poles at their lattice points.

So $\wp$ is meromorphic on $\mathbb{C}$. It has a double pole at each lattice point, with principal part $(z - \omega)^{-2}$, and no other poles. By the same theorem we may differentiate term by term:
$$ \wp'(z) = -2 \sum_{\omega \in \Lambda} \frac{1}{(z - \omega)^3} , $$ {#eq:ell-wp-prime}
where the sum now runs over all of $\Lambda$ and converges absolutely by @prop:ell-lattice-sum.

## Periodicity

::: theorem thm:ell-wp-elliptic (℘ is elliptic)
The function $\wp$ is even and elliptic for $\Lambda$, of order $2$. Its derivative $\wp'$ is odd and elliptic for $\Lambda$, of order $3$.
:::

::: proof
The map $\omega \mapsto -\omega$ is a bijection of $\Lambda \setminus \{ 0 \}$, and the series @eq:ell-wp converges absolutely, so its terms may be reordered. Replacing $z$ by $-z$ and $\omega$ by $-\omega$ turns each term into itself, since $(-z + \omega)^2 = (z - \omega)^2$. So $\wp(-z) = \wp(z)$, and differentiation gives $\wp'(-z) = -\wp'(z)$.

The map $\omega \mapsto \omega - \omega_1$ is a bijection of $\Lambda$, so @eq:ell-wp-prime gives $\wp'(z + \omega_1) = \wp'(z)$. In the same way $\wp'(z + \omega_2) = \wp'(z)$, so $\wp'$ is elliptic.

Then $\wp(z + \omega_1) - \wp(z)$ has derivative $0$ on the connected set $\mathbb{C} \setminus \Lambda$, so it is a constant $c$. At $z = -\omega_1/2$, which is not a lattice point, we get $c = \wp(\omega_1/2) - \wp(-\omega_1/2) = 0$, since $\wp$ is even. The same argument works for $\omega_2$. In each fundamental parallelogram $\wp$ has one double pole and $\wp'$ one triple pole, so their orders are $2$ and $3$.
:::

@fig:ell-wp-real shows $\wp$ for the square lattice $\mathbb{Z} + \mathbb{Z} i$ on two horizontal lines. On the real axis $\wp$ is real, since the lattice is symmetric under complex conjugation and so $\wp(\bar z) = \overline{\wp(z)}$. On the line $\operatorname{Im} z = \frac12$ it is real too, since $\overline{\wp(x + \frac{i}{2})} = \wp(x - \frac{i}{2}) = \wp(x + \frac{i}{2})$ by periodicity.

::: figure fig:ell-wp-real {fig=n5-ell-wp-real width=1}
The function $\wp$ of the lattice $\mathbb{Z} + \mathbb{Z} i$. Left: on $(0, 1)$ it falls from $+\infty$ to $e_1 = \wp(\frac12) \approx 6.8752$ and rises again. Right: on the line through $\frac{i}{2}$ it rises from $e_3 = \wp(\frac{i}{2}) = -e_1$ to $e_2 = \wp(\frac{1 + i}{2}) = 0$ and falls back.
:::

The values $e_1$, $e_2$, $e_3$ in the figure are the values of $\wp$ at the three half periods $\frac{\omega_1}{2}$, $\frac{\omega_1 + \omega_2}{2}$, $\frac{\omega_2}{2}$. They play a central part in @sec:ell-differential-equation. @fig:ell-wp-levels shows $|\wp|$ on a fundamental parallelogram of a slanted lattice. By @thm:ell-zeros-poles, $\wp$ has two zeros there, counted with multiplicity. Since $\wp$ is even, they are $z_0$ and $-z_0$ modulo $\Lambda$.

::: figure fig:ell-wp-levels {fig=n5-ell-wp-levels width=0.6}
Level curves of $\log |\wp|$ for the lattice with basis $1$ and $0.4 + 1.1i$, on the parallelogram of the points $s\omega_1 + t\omega_2$ with $|s|, |t| \le \frac12$. The double pole is at $0$ and the two zeros are at $\pm z_0$. At the three half periods (hollow) $\wp' = 0$.
:::

## Eisenstein series and the Laurent series

::: definition def:ell-eisenstein (Eisenstein series)
For an integer $k \ge 3$ the **Eisenstein series** of weight $k$ of the lattice $\Lambda$ is
$$ G_k(\Lambda) = {\sum_{\omega \in \Lambda}}' \frac{1}{\omega^k} . $$ {#eq:ell-eisenstein}
:::

The series converges absolutely by @prop:ell-lattice-sum. For odd $k$ the terms of $\omega$ and $-\omega$ cancel, so $G_k = 0$. A change of scale multiplies the series by a power: $G_k(c\Lambda) = c^{-k} G_k(\Lambda)$ for $c \ne 0$.

::: proposition prop:ell-wp-laurent (The Laurent series of ℘)
Let $r = \min \{ |\omega| : \omega \in \Lambda, \omega \ne 0 \}$. For $0 < |z| < r$,
$$ \wp(z) = \frac{1}{z^2} + \sum_{n = 1}^{\infty} (2n + 1) \, G_{2n + 2} \, z^{2n} = \frac{1}{z^2} + 3 G_4 z^2 + 5 G_6 z^4 + 7 G_8 z^6 + \cdots . $$ {#eq:ell-wp-laurent}
:::

::: proof
For $|z| < |\omega|$ the geometric series gives $\frac{1}{(1 - u)^2} = \sum_{k \ge 0} (k + 1) u^k$ with $u = z/\omega$, so
$$ \frac{1}{(z - \omega)^2} - \frac{1}{\omega^2} = \frac{1}{\omega^2} \left( \frac{1}{(1 - z/\omega)^2} - 1 \right) = \sum_{k = 1}^{\infty} (k + 1) \frac{z^k}{\omega^{k + 2}} . $$
Fix $z$ with $|z| = \rho < r$. The double series $\sum'_\omega \sum_k (k + 1) \rho^k |\omega|^{-k-2}$ converges. Indeed, $|\omega|^{-k-2} \le r^{-k+1} |\omega|^{-3}$ for $k \ge 1$, and $\sum_k (k + 1)(\rho/r)^k$ and $\sum'_\omega |\omega|^{-3}$ both converge. So we may sum over $\omega$ first, which gives the coefficient $(k + 1) G_{k + 2}$ of $z^k$. The odd $k$ drop out, since $G_{k + 2} = 0$ for them.
:::

The constant term of the series is $0$. This fixes the additive constant that @cor:ell-same-poles leaves open: $\wp$ is the only elliptic function with principal parts $(z - \omega)^{-2}$ and with $\wp(z) - z^{-2} \to 0$ as $z \to 0$.

::: check chk:ell-wp
(a) Write the Laurent series of $\wp'$ at $0$ up to the term with $z^3$. (b) Show that $\wp(iz; \Lambda) = -\wp(z; \Lambda)$ when $i\Lambda = \Lambda$, as for the square lattice. Deduce that $G_6(\mathbb{Z} + \mathbb{Z} i) = 0$ and $e_2 = 0$ in @fig:ell-wp-real.
:::
