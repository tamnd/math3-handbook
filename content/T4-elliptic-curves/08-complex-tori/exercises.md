---
title: Exercises
---

::: exercise exr:ctor-square-two-torsion {level=1}
List the four points of order dividing 2 on the torus $\mathbb{C}/(\mathbb{Z} + \mathbb{Z}i)$. Which of them are fixed by $z \mapsto iz$?
:::

::: exercise exr:ctor-j-1728 {level=1}
Find $j$ of $y^2 = x^3 - x$ from $c_4$ and $c_6$. Then show $g_3(\mathbb{Z} + \mathbb{Z}i) = 0$ from $i\Lambda = \Lambda$ and @eq:ell-scaling, and find $j$ of the square lattice.
:::

::: exercise exr:ctor-order-four {level=1}
How many points of order exactly 4 does an elliptic curve over $\mathbb{C}$ have? How many of them lie in $E(\mathbb{R})$ for $y^2 = x^3 - x$?
:::

::: exercise exr:ctor-rhombic-example {level=1}
Let $\Lambda = \mathbb{Z} + \mathbb{Z}(\tfrac12 + i)$. Find $\Lambda \cap \mathbb{R}$ and $\Lambda \cap i\mathbb{R}$. Is $\Lambda$ rectangular or rhombic, and what is the sign of $\Delta$ for its curve?
:::

::: exercise exr:ctor-lean-1728 {level=1 lean=true}
In Lean, show that a lattice with $g_2 \neq 0$ and $g_3 = 0$ has $j = 1728g_2^3/(g_2^3 - 27g_3^2) = 1728$. State it for a complex number $g_2 \neq 0$ and prove it with `norm_num`.
:::

::: exercise exr:ctor-square-lattice {level=2}
Show that the lattice of $Y^2 = 4X^3 - 4X$ is $\varpi(\mathbb{Z} + \mathbb{Z}i)$ with $\varpi^4 = g_2(\mathbb{Z} + \mathbb{Z}i)/4$. Use $g_2(\mathbb{Z} + \mathbb{Z}i) \approx 189.0727$ to find $\varpi$ to four decimals.
:::

::: exercise exr:ctor-agm-x3-x {level=2}
Compute the real period of $y^2 = x^3 - x$ by @alg:ctor-periods, with three steps of the AGM by hand. How many digits are right after each step?
:::

::: exercise exr:ctor-three-torsion-grid {level=2}
Draw $\tfrac13\Lambda/\Lambda$ for $\Lambda = \mathbb{Z} + \mathbb{Z}i$ as a 3 by 3 grid. Group its 8 points of order 3 into the subgroups of order 3. How many are there, and how many of these points are real for a real curve with a rectangular lattice?
:::

::: exercise exr:ctor-x3-minus-2 {level=2}
For $y^2 = x^3 - 2$, find the sign of $\Delta$, the number of pieces of $E(\mathbb{R})$ and the kind of lattice. Which $z$ gives the real point of order 2, and what is it?
:::

::: exercise exr:ctor-r2 {level=2}
Find $R_2$ of @prop:ctor-multiplication-n for $y^2 = x^3 - x$, and check that it has degree 4. Which points $P$ have $2P = (0, 0)$?
:::

::: exercise exr:ctor-37a-compute {level=2 compute=true}
Use the package `examples/T4/torus` to compute $\omega_1$, $\omega_2$ and $\Omega_E$ of $y^2 + y = x^3 - x$ to 20 digits. Check that $e_1 = \wp(\omega_1/2)$ is a root of $4x^3 - 4x + 1$, and say why that cubic appears.
:::

::: exercise exr:ctor-torsion-galois {level=3}
Complete the proof of @thm:ctor-torsion with the group structure. Show that the map $(a, b) \mapsto aP_1 + bP_2$ is an isomorphism, and that a point $\psi(z)$ has order exactly $n$ if and only if $z = (a\omega_1 + b\omega_2)/n$ with $\gcd(a, b, n) = 1$. Count these points for $n = p$ prime and for $n = p^2$.
:::

::: exercise exr:ctor-automorphisms {level=3}
Use @thm:ctor-maps to show that the holomorphic bijections of $\mathbb{C}/\Lambda$ fixing 0 are $z \mapsto \alpha z$ with $|\alpha| = 1$ and $\alpha\Lambda = \Lambda$. Show that they form a cyclic group of order 2, 4 or 6, and say which lattices give 4 and 6.
:::

::: exercise exr:ctor-j-short-form {level=3}
Give a second proof of $j(\Lambda) = j(E)$ in @thm:ctor-j-agree. Move $E$ to a short Weierstrass equation by an admissible change, use that $j$ does not change, and compare $y^2 = x^3 + ax + b$ with its lattice form.
:::

::: exercise exr:ctor-real-count {level=3}
Give a second proof that a real lattice is rectangular exactly when $\Delta > 0$, in @thm:ctor-real-components. Count the real points of order 2 on the torus for each kind of lattice, and compare with the real roots of the cubic.
:::

::: exercise exr:ctor-halving {level=3}
Let $E$ be a curve over $\mathbb{R}$. Show that a point of $E(\mathbb{R})$ is twice a point of $E(\mathbb{R})$ if and only if it lies on $E^0(\mathbb{R})$. Deduce that $(0, 0)$ is not twice a rational point of $y^2 + y = x^3 - x$.
:::

::: exercise exr:ctor-abel1827b {level=4 source=abel1827b}
Abel inverted the elliptic integral and found doubly periodic functions [@abel1827b]. Let $u(s) = \int_0^s dt/\sqrt{1 - t^4}$ for $0 \leq s \leq 1$, and let $s(u)$ be the inverse function on $[0, u(1)]$. (a) Show $s'^2 = 1 - s^4$. (b) With $X = 1/t^2$, show that $u(s) = \int_{1/s^2}^\infty dX/\sqrt{4X^3 - 4X}$. (c) Deduce $\wp(u) = 1/s(u)^2$ for the lattice of $Y^2 = 4X^3 - 4X$, and $u(1) = \varpi/2$. (d) Conclude that $s^2$ extends to an elliptic function for $\varpi(\mathbb{Z} + \mathbb{Z}i)$.
:::

::: exercise exr:ctor-eisenstein1847 {level=4 source=eisenstein1847}
Eisenstein built elliptic functions from the sums $E_k(z) = \sum_{\omega \in \Lambda}(z - \omega)^{-k}$ [@eisenstein1847]. (a) Show that $E_k$ converges for $k \geq 3$ and is elliptic, and that $\wp' = -2E_3$. (b) Show that $G_k(\Lambda) = 0$ for odd $k$. (c) Take Lipschitz's formula $\sum_{n \in \mathbb{Z}}(\tau + n)^{-4} = \tfrac{(2\pi i)^4}{6}\sum_{r \geq 1} r^3q^r$ for $\operatorname{Im}\tau > 0$. Deduce $G_4(\Lambda_\tau) = \tfrac{\pi^4}{45}\big(1 + 240\sum\sigma_3(n)q^n\big)$ and the formula for $g_2$ in @eq:ctor-q-series.
:::

## Talk about it

1. The torus makes the group law plain, yet the book proves it with chords. What does each proof give that the other does not?
2. Over $\mathbb{R}$ the group $E(\mathbb{R})[n]$ has at most $2n$ points. What does this say about $E(\mathbb{Q})$, and what does it leave open?
3. The AGM gives 20 digits of $\Omega_E$ in five steps. Where in the book does a number computed to many digits serve as evidence?
4. Teach it: explain to a classmate, with @fig:ctor-real, why a cubic with $\Delta < 0$ has one real piece. Use no formulas beyond the lattice.
5. Project: use `Log` to compute $z(P)$ for $P = (3, 5)$ on $y^2 = x^3 - 2$, and plot $nz(P)$ modulo $\omega_1$ on a circle for $n \leq 50$. Describe how the points fill the circle.
