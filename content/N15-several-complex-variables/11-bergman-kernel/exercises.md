---
title: Exercises
---

::: exercise exr:berg-radius {level=1}
Find the Bergman kernel of the disc $\{ z \in \mathbb{C} : \lvert z - a \rvert < R \}$.
:::

::: exercise exr:berg-center {level=1}
Let $a_1, \ldots, a_n > 0$ and $\Omega = \{ z \in \mathbb{C}^n : \sum_j \lvert z_j \rvert^2 / a_j^2 < 1 \}$. Find $K_\Omega(0, 0)$, and compare it with the volume of $\Omega$.
:::

::: exercise exr:berg-product {level=2}
Let $\Omega_1 \subseteq \mathbb{C}^n$ and $\Omega_2 \subseteq \mathbb{C}^m$ be open and not empty. Show that $K_{\Omega_1 \times \Omega_2}$ is the product of $K_{\Omega_1}$ and $K_{\Omega_2}$.
:::

::: exercise exr:berg-entire {level=1}
1. Show that $A^2(\mathbb{C}^n) = \{0\}$.
2. Find the kernel $K_\varphi$ on $\mathbb{C}^n$ for the weight $\varphi = \lvert z \rvert^2$.
:::

::: exercise exr:berg-punctured {level=2}
Show that each $f \in A^2(\Delta \setminus \{0\})$ extends to a function in $A^2(\Delta)$. What is the Bergman kernel of $\Delta \setminus \{0\}$?
:::

::: exercise exr:berg-triangle {level=2}
Let $T = \{ \lvert z \rvert < \lvert w \rvert < 1 \}$. Find all $(a, b) \in \mathbb{Z}^2$ with $z^a w^b \in A^2(T)$ and the norms of these functions. Compute the kernel @eq:berg-triangle again from its series.
:::

::: exercise exr:berg-increasing {level=2}
Let $\Omega_1 \subseteq \Omega_2 \subseteq \cdots$ be nonempty open sets in $\mathbb{C}^n$ with union $\Omega$, and let $w \in \Omega_1$. Show that $K_{\Omega_\nu}(w, w) \to K_\Omega(w, w)$, and that $K_{\Omega_\nu}(\cdot, w) \to K_\Omega(\cdot, w)$ locally uniformly on $\Omega$.
:::

::: exercise exr:berg-bidisc {level=2}
For $r, s \in [0, 1)$ find the distance from $(0, 0)$ to $(r, s)$ in the Bergman metric of the bidisc.
:::

::: exercise exr:berg-isometry {level=2}
Let $F \colon B_n \to B_n$ be holomorphic with $F(0) = 0$. Suppose that $\lvert F'(0) v \rvert_0 = \lvert v \rvert_0$ for all $v$, in the Bergman metric of the ball. Show that $F$ is a unitary map.
:::

::: exercise exr:berg-annulus-projection {level=2}
Find the Bergman projection of $\bar z$ on the annulus $\{ r < \lvert z \rvert < 1 \}$, and the solution of $\bar\partial u = d\bar z$ with the least norm.
:::

::: exercise exr:berg-one-variable {level=2}
Let $f$ be a CR function on $\operatorname{Im} w = \lvert z \rvert^2$, in the coordinates $z$ and $u = \operatorname{Re} w$. What can you say about $f$ if it depends only on $z$, and if it depends only on $u$?
:::

::: exercise exr:berg-flat-piece {level=2}
Let $M = \{ \operatorname{Im} w = 0 \} \subset \mathbb{C}^2$, and let $h \colon \mathbb{R} \to \mathbb{R}$ be of class $C^\infty$. Show that $f(z, w) = h(\operatorname{Re} w)$ is a CR function on $M$. Suppose that $f$ extends near $0$ to a continuous function on $\{ \operatorname{Im} w \ge 0 \}$ that is holomorphic for $\operatorname{Im} w > 0$. Show that $h$ is real analytic near $0$.
:::

::: exercise exr:berg-moments {level=2}
Let $S$ be the unit sphere in $\mathbb{C}^2$ with its surface measure $\sigma$, and let $f$ be a CR function of class $C^\infty$ on $S$.

1. Show that $\int_S f \, z^a w^b \, d\sigma = 0$ for all integers $a, b \ge 0$ with $(a, b) \ne (0, 0)$.
2. Show that this condition is not sufficient: find a smooth function on $S$ that satisfies the condition of part 1 and is not a CR function.
:::

::: exercise exr:berg-compute {level=2 compute=true}
Let $E = \{ \lvert z \rvert^2 + \lvert w \rvert^4 < 1 \}$, and let $p = (\frac{\sqrt3}{2}, \frac{1}{\sqrt2}) \in \partial E$.

1. Find the outer normal and the eigenvalue $\lambda$ of @thm:berg-boundary at $p$, and the limit.
2. Write a program for the kernel of a Reinhardt domain from the norms of its monomials. Compute $d^3 K_E(p - d\nu, p - d\nu)$ for $d = 0.1$ and $d = 0.01$, and compare it with @eq:berg-ellipsoid and with the limit.
:::

::: exercise exr:berg-annulus-zeros {level=3}
Let $0 < r \le \frac{1}{10}$ and $A = \{ r < \lvert z \rvert < 1 \}$. Let $g(t)$ be the right side of @eq:berg-annulus.

1. Show that $g(-r) > 0$. Use that $r \log \frac1r < \frac14 (1 - r^2)$.
2. Show that the limit of $g(-x)$ for $x \to 1$ is negative.
3. Conclude that $K_A(z, -z) = 0$ for some $z \in A$. Show that $A$ is not biholomorphic to a domain whose kernel has no zeros.
:::

::: exercise exr:berg-proper {level=3}
Let $F \colon \Omega \to \Omega'$ be holomorphic between nonempty open sets of $\mathbb{C}^n$. Suppose that each point of $\Omega'$ has at most $m$ preimages $z$ with $\det F'(z) \ne 0$.

1. Show that $\lvert \det F'(z) \rvert^2 \, K_{\Omega'}(F(z), F(z)) \le m \, K_\Omega(z, z)$ for all $z \in \Omega$.
2. Let $F(z, w) = (z, w^2)$ from the ellipsoid $E = \{ \lvert z \rvert^2 + \lvert w \rvert^4 < 1 \}$ to $B_2$. Show that the part of $K_E$ that is odd in $w$ is
$$ \frac12 \bigl( K_E((z, w), (z', w')) - K_E((z, w), (z', -w')) \bigr) = 2 w \overline{w'} \, K_{B_2}\bigl( F(z, w), F(z', w') \bigr) , $$
and check this with @eq:berg-ellipsoid.
:::

::: exercise exr:berg-wong {level=4 source=sukhov2019}
*The theorem of Wong and Rosay.* Let $\Omega \subset \mathbb{C}^n$ be a connected strongly pseudoconvex domain. Suppose that there are $a \in \Omega$ and automorphisms $F_\nu$ of $\Omega$ such that $F_\nu(a)$ tends to a point $p \in \partial\Omega$. Show that $\Omega$ is biholomorphic to $B_n$, in these steps.

1. Let $\Psi \colon B_n \to B_n$ be holomorphic with $\Psi(0) = 0$. Show that $\lvert \det \Psi'(0) \rvert \le 1$, with equality only if $\Psi$ is unitary.
2. Let $D$ be a domain, and let $G \colon D \to \mathbb{C}^n$ be holomorphic with $G(D) \subseteq \overline\Omega$. Show that $G(D) \subseteq \Omega$ or $G$ is constant. Conclude that $F_\nu \to p$ locally uniformly.
3. In the proof of @thm:berg-boundary the numbers $\varepsilon$, $M$, $C$ and the size of $U$ and $V$ can be chosen the same for all boundary points $q$ near $p$. Explain this. For $q$ the nearest boundary point to $F_\nu(a)$, use the inner and the outer model to construct $g_\nu \colon B_n \to \Omega$ with $g_\nu(0) = a$, and maps $H_\nu$ from large parts of $\Omega$ into $B_n$ with $H_\nu(a) = 0$. Choose them such that $\lvert \det (H_\nu \circ g_\nu)'(0) \rvert \to 1$ if $\varepsilon \to 0$ slowly.
4. Pass to limits $g$ and $H$, and show that $H$ is biholomorphic from $\Omega$ onto $B_n$.
:::

::: exercise exr:berg-lean {level=2 lean=true}
Let $H$ be a complex Hilbert space with a finite orthonormal basis $(b_i)$, and let $\mathrm{ev}$ be a linear map from $H$ to the functions $X \to \mathbb{C}$. Put $k_w = \sum_i \overline{\mathrm{ev}(b_i)(w)} \, b_i$. Prove in Lean:

1. $\langle k_w, f \rangle = \mathrm{ev}(f)(w)$ for all $f \in H$;
2. $\mathrm{ev}(k_w)(z) = \sum_i \mathrm{ev}(b_i)(z) \, \overline{\mathrm{ev}(b_i)(w)}$;
3. $k_w$ is the only vector with the property in part 1.
:::

## Talk about it

- The Bergman kernel is defined with integrals over the whole domain. Why does its growth at a boundary point depend only on the boundary near this point? Which tool makes this work?
- A friend says: "A CR function lives on a set of odd real dimension. So it has nothing to do with holomorphic functions." Which theorems of this chapter answer this, and what do they need?
- Lewy's equation has polynomial coefficients and still has no solution for some smooth right sides. What would you say to a physicist who believes that each linear equation has local solutions?
