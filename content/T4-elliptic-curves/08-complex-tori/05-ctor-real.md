---
title: Real points as a subgroup
---

On the torus the one or two real pieces of Chapter 2 come from complex conjugation.

## Lattices fixed by conjugation

::: lemma lem:ctor-real-lattice (Real lattices)
Let $\bar\Lambda = \Lambda$. Then $\Lambda \cap \mathbb{R} = \mathbb{Z}\omega_1$ with $\omega_1 > 0$, and $\Lambda$ has a basis $\omega_1, \omega_2$ that is *rectangular*, with $\omega_2 \in i\mathbb{R}$, or *rhombic*, with $\omega_2 = \omega_1/2 + iv$ and $v > 0$.
:::

::: proof
For $\lambda \in \Lambda$ both $\lambda + \bar\lambda = 2\operatorname{Re}\lambda$ and $\lambda - \bar\lambda = 2i\operatorname{Im}\lambda$ lie in $\Lambda$. So $\Lambda \cap \mathbb{R} = \mathbb{Z}\omega_1$ and $\Lambda \cap i\mathbb{R} = \mathbb{Z}iu$ with $\omega_1, u > 0$, and $\Lambda_0 = \mathbb{Z}\omega_1 + \mathbb{Z}iu$ satisfies $\Lambda_0 \subseteq \Lambda \subseteq \tfrac12\Lambda_0$. Of the classes $\omega_1/2$, $iu/2$ and $(\omega_1 + iu)/2$ of $\tfrac12\Lambda_0/\Lambda_0$, the first two are not in $\Lambda$. So $\Lambda = \Lambda_0$, or $\Lambda$ has the basis $\omega_1$, $(\omega_1 + iu)/2$.
:::

Let $E$ be a curve over $\mathbb{R}$. Conjugating the sums for $g_2$ and $g_3$ shows that $\bar\Lambda$ has the same real invariants as $\Lambda$, so $\bar\Lambda = \Lambda$ by the uniqueness in @thm:ctor-j-agree. Conjugating @eq:ell-wp gives $\wp(\bar z) = \overline{\wp(z)}$, so $\psi(\bar z) = \overline{\psi(z)}$.

## One or two circles

::: theorem thm:ctor-real-components (The real points)
Let $E$ be an elliptic curve over $\mathbb{R}$ with lattice $\Lambda$, and $\Lambda \cap \mathbb{R} = \mathbb{Z}\omega_1$.

1. If $\Delta > 0$, then $\Lambda$ is rectangular, $E(\mathbb{R}) = \psi(\mathbb{R}) \cup \psi(\omega_2/2 + \mathbb{R})$ is two circles, and $E(\mathbb{R}) \cong \mathbb{R}/\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$.
2. If $\Delta < 0$, then $\Lambda$ is rhombic, and $E(\mathbb{R}) = \psi(\mathbb{R}) \cong \mathbb{R}/\mathbb{Z}$.

In both cases $t \mapsto \psi(t\omega_1)$ is an isomorphism from $\mathbb{R}/\mathbb{Z}$ onto the piece $E^0(\mathbb{R})$ through $O$.
:::

::: proof
The point $\psi(z)$ is real exactly when $z - \bar z = 2i\operatorname{Im}z \in \Lambda \cap i\mathbb{R}$. For a rectangular lattice $\Lambda \cap i\mathbb{R} = \mathbb{Z}\omega_2$, so $z \in \mathbb{R} + \mathbb{Z}\omega_2/2$, which gives two cosets of $\mathbb{R}/\mathbb{Z}\omega_1$. For a rhombic lattice $m\omega_1 + n\omega_2$ is imaginary only for $n = 2k$, $m = -k$, so $\Lambda \cap i\mathbb{R} = \mathbb{Z}\,2iv$. Then $z \in \mathbb{R} + \mathbb{Z}iv = \mathbb{R} + \Lambda$, since $iv = \omega_2 - \omega_1/2$. In both cases $t \mapsto \psi(t\omega_1)$ is a continuous homomorphism with kernel $\mathbb{Z}$.

By @eq:ell-roots, $\Delta = g_2^3 - 27g_3^2 = 16\big((e_1 - e_2)(e_1 - e_3)(e_2 - e_3)\big)^2$. For a rectangular lattice each half period $h$ has $\bar h \equiv h$, so the $e_i$ are real and $\Delta > 0$. For a rhombic lattice $\bar\omega_2 = \omega_1 - \omega_2$, so $e_1$ is real and $e_3 = \bar e_2$. Then $(e_1 - e_2)(e_1 - e_3) = |e_1 - e_2|^2 > 0$ and $(e_2 - e_3)^2 < 0$, so $\Delta < 0$.
:::

This agrees with @prop:glaw-real-components, and the oval is the coset $\psi(\omega_2/2) + E^0(\mathbb{R})$ (@fig:ctor-real).

::: figure fig:ctor-real {fig=t4-ctor-real width=0.95}
Top: the rectangular lattice of $y^2 + y = x^3 - x$, with $\Delta = 37$. The lines $\operatorname{Im}z = 0$ and $\operatorname{Im}z = \operatorname{Im}\omega_2/2$ give the branch and the oval on the right. Bottom: the rhombic lattice of $y^2 = x^3 - 2$, with $\Delta = -1728$. Only the real axis gives real points, the one piece on the right.
:::

## The periods of a real curve

We prove the formulas of @alg:ctor-periods. For a rectangular lattice $\wp$ is real on $\mathbb{R}$, on $i\mathbb{R}$ and on the lines through the half periods parallel to them. Let $Q$ be the closed rectangle with corners $0$, $\omega_1/2$, $(\omega_1 + \omega_2)/2$ and $\omega_2/2$. No two distinct points of $Q$ are congruent up to sign modulo $\Lambda$, and $\wp(z) = \wp(w)$ only for $z \equiv \pm w$. Walk along the boundary of $Q$ from $0$ through $\omega_1/2$, $(\omega_1 + \omega_2)/2$ and $\omega_2/2$ back to $0$. On this open path $\wp$ is real, continuous and injective, hence strictly monotone. It starts at $+\infty$, as $\wp(t) \approx t^{-2}$, so it falls, down to $-\infty$, as $\wp(it) \approx -t^{-2}$. Hence $\wp(\omega_1/2) > \wp((\omega_1 + \omega_2)/2) > \wp(\omega_2/2)$. By evenness and periodicity, $\wp$ maps the real axis onto $[e_1, \infty)$ and $\omega_2/2 + \mathbb{R}$ onto $[e_3, e_2]$. So the $e_i$ here are the roots $e_1 > e_2 > e_3$ of @sec:ctor-periods. Since $\omega = dz$, each circle of $E(\mathbb{R})$ has $\int|\omega| = \omega_1$, so $\Omega_E = 2\omega_1$ for $\Delta > 0$ and $\Omega_E = \omega_1$ for $\Delta < 0$.

For $\omega_2 = iu$, the same walk shows that $\wp(\omega_1/2 + is)$ falls from $e_1$ to $e_2$ as $s$ runs over $[0, u/2]$, one to one. So $u/2 = \int_{e_2}^{e_1} dX/\sqrt{-f(X)}$. The substitution $X = e_2 + (e_1 - e_2)\sin^2\theta$ and @eq:ell-agm-period give $u = \pi/M(\sqrt{e_1 - e_3}, \sqrt{e_2 - e_3})$. For a rhombic lattice, $\wp$ rises from $-\infty$ to $\wp(iv) = e_1$ on $i(0, v]$. So $v = \int_{-\infty}^{e_1} dX/\sqrt{-f(X)}$, and $X = e_1 - s$ turns this into $\tfrac12I(-3e_1)$ from the proof of @prop:ctor-agm-period.

## The elliptic logarithm

To compute $\psi(z)$ we need $\wp(z)$ and $\wp'(z)$. Write the Laurent series of @prop:ell-wp-laurent as $\wp(z) = z^{-2} + \sum_{k \geq 2} c_kz^{2k-2}$, with $c_2 = g_2/20$ and $c_3 = g_3/28$. Comparing coefficients in $\wp'' = 6\wp^2 - g_2/2$, the derivative of @eq:ell-differential-equation, gives for $k \geq 4$
$$ (2k + 1)(k - 3)\,c_k = 3\sum_{m = 2}^{k - 2} c_mc_{k - m} . $$ {#eq:ctor-laurent}
Far from $0$ we use @eq:ell-duplication. With $X = \wp(z)$, $Y = \wp'(z)$ and the tangent slope $m = (12X^2 - g_2)/(2Y)$, the point $\Phi(2z)$ is
$$ X' = \frac{m^2}{4} - 2X , \qquad Y' = -Y - m(X' - X) . $$ {#eq:ctor-double}

The way back is the Abel-Jacobi map on $E(\mathbb{R})$. Since $\wp$ is monotone on $(0, \omega_1/2]$ and on $\omega_2/2 + [0, \omega_1/2]$, bisection finds $t$ from $X$, and the sign of $Y$ chooses between $t$ and $\omega_1 - t$.

::: algorithm alg:ctor-wp-map (The map to the curve and back)
Input: a lattice and $z \in \mathbb{C}$; or a real curve and a point of $E(\mathbb{R})$.
1. To the curve: reduce $z$ modulo $\Lambda$ and scale the shortest period to 1
2. | halve $z$ $k$ times until $|z| \leq 1/3$, and sum 40 terms of the series by @eq:ctor-laurent
3. | double $k$ times by @eq:ctor-double and undo the scaling
4. Back: find $(X, Y)$ by @eq:ctor-to-lattice; if $X \geq e_1$, bisect for $t \in (0, \omega_1/2]$ with $\wp(t) = X$
5. | return $t$ if $Y \leq 0$, else $\omega_1 - t$
6. Else bisect for $t \in [0, \omega_1/2]$ with $\wp(\omega_2/2 + t) = X$
7. | return $\omega_2/2 + t$ if $Y \geq 0$, else $\omega_2/2 + \omega_1 - t$
:::

After the scaling, at $|z| \leq 1/3$ the terms fall by a factor of about 9. The functions `Wp` and `Log` in `examples/T4/torus/wp.go` carry out the two halves. For $P = (0, 0)$ on $y^2 + y = x^3 - x$, @eq:ctor-37a gives $(X, Y) = (0, 1)$ with $e_3 \leq 0 \leq e_2$, so $P$ is on the oval. `Log` gives
$$ z(P) = \frac{\omega_2}{2} + 0.9295927152853957\ldots , \qquad z(2P) = 1.8591854305707913\ldots , $$
with $2P = (1, 0)$ on the branch, and the test `TestLog` checks that $2z(P) \equiv z(2P)$. Cremona lists $P$ as a generator of $E(\mathbb{Q}) \cong \mathbb{Z}$ [@cremona1997]. The multiples $nP$ lie on the oval for odd $n$ and on the branch for even $n$.

::: check chk:ctor-real
1. Which of $y^2 = x^3 - x$, $y^2 = x^3 - 2$ and $y^2 + y = x^3 - x$ have a rectangular lattice?
2. For a rectangular lattice, name the $z$ of the three real points of order 2, and the piece of $E(\mathbb{R})$ each lies on.
3. Why does a curve over $\mathbb{R}$ with $\Delta < 0$ have exactly one real point of order 2?
:::
