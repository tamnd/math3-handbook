---
title: Exercises
---

::: exercise exr:momt-space-translations {level=1}
The group $\mathbb{R}^3$ acts on $T^*\mathbb{R}^3$ by $a \cdot (q, p) = (q + a, p)$. Find all its moment maps. Which of them are equivariant?
:::

::: exercise exr:momt-diagonal-circle {level=1}
Let $T^1$ act on $\mathbb{C}^2$ by $t \cdot z = e^{-2\pi it}z$. Find the moment map $\mu$ with $\mu(0) = 0$, its image and its level sets. At which points is $d\mu = 0$?
:::

::: exercise exr:momt-weights {level=1}
Let $T^1$ act on $\mathbb{C}^2$ by $t \cdot (z_1, z_2) = (e^{-2\pi it}z_1, e^{-4\pi it}z_2)$. Find the moment map $\mu$ with $\mu(0) = 0$, the stabilizer of each point, and the image of the unit sphere $S^3$ under $\mu$.
:::

::: exercise exr:momt-constant {level=1}
Let $\mu$ be an equivariant moment map on $M \ne \emptyset$, and let $\eta \in \mathfrak{g}^*$. Show that $\mu + \eta$ is equivariant exactly if $g \cdot \eta = \eta$ for all $g \in G$. Which $\eta$ are possible for $SO(3)$, and which for a torus?
:::

::: exercise exr:momt-subgroup {level=2}
Let $G$ act on $(M, \omega)$ with an equivariant moment map $\mu$, let $H$ be a Lie subgroup, and let $\rho \colon \mathfrak{g}^* \to \mathfrak{h}^*$ restrict a linear function to $\mathfrak{h}$.

1. Show that $\rho \circ \mu$ is an equivariant moment map for $H$.
2. The circle of the elements $(s, 2s)$ of $T^2$ acts on $\mathbb{C}P^2$ as in @ex:momt-cpn-simplex. Find its moment map and the image. Which fixed points does it have?
:::

::: exercise exr:momt-products {level=2}
Let $G$ act on $(M_1, \omega_1)$ and on $(M_2, \omega_2)$ with moment maps $\mu_1$ and $\mu_2$.

1. Find a moment map for the action $g \cdot (x_1, x_2) = (g \cdot x_1, g \cdot x_2)$ on $M_1 \times M_2$ with the form $\omega_1 \oplus \omega_2$.
2. Let $SO(3)$ act on $S^2 \times S^2$ in this way. Find the image of the moment map and the preimage of $0$. Show that the preimage is a Lagrangian submanifold.
:::

::: exercise exr:momt-sl2-plane {level=2}
The group $SL(2, \mathbb{R}) = \operatorname{Sp}(2)$ acts on $\mathbb{R}^2$. Let $\xi$ be the matrix with the rows $(a, b)$ and $(c, -a)$.

1. Compute $\mu_\xi(q, p)$. Which $\xi$ gives the harmonic oscillator $\frac12(q^2 + p^2)$?
2. Show that $\xi \mapsto \mu_\xi$ is a bijection from the Lie algebra to the quadratic forms on $\mathbb{R}^2$, and that it takes the bracket of matrices to the Poisson bracket.
3. Describe the image of $\mu$ in $\mathbb{R}^3$, with the values of $\mu$ on a basis as coordinates.
:::

::: exercise exr:momt-sl2-orbits {level=2}
For $G = SL(2, \mathbb{R})$ write $\eta \in \mathfrak{g}^*$ as $\eta(\xi) = \operatorname{tr}(A\xi)$ with a real $2 \times 2$ matrix $A$ of trace $0$.

1. Show that $g \cdot \eta$ belongs to $gAg^{-1}$.
2. Find all orbits, and draw them in the space of the matrices $A$ with the rows $(x, y + z)$ and $(y - z, -x)$. How many orbits have $\det A = 0$?
3. Which orbits are not closed?
:::

::: exercise exr:momt-spectrum-two-ones {level=2}
Let $\mathcal{O}$ be the set of the Hermitian $3 \times 3$ matrices with the eigenvalues $1$, $1$ and $0$. Show that $A \mapsto I - A$ is a diffeomorphism from $\mathcal{O}$ to $\mathbb{C}P^2$, and compare the forms $\omega_{\mathcal{O}}$ and $\omega_{\mathrm{FS}}$. What is the image of the map that takes $A$ to its diagonal?
:::

::: exercise exr:momt-one-map {level=2}
Let $G$ be a Lie group with $[\mathfrak{g}, \mathfrak{g}] = \mathfrak{g}$ that acts symplectically on a connected $M$. Show that there is at most one equivariant moment map, and exactly one if $G$ is compact. Is the word "equivariant" needed?
:::

::: exercise exr:momt-conjugation {level=2}
Let $g \in U(n)$ act on the complex $n \times n$ matrices by $g \cdot Z = gZg^{-1}$, with the form $\omega_0$ of $\mathbb{C}^{n^2}$. Find the moment map with the pairing @eq:momt-pairing. Write $Z = A + iB$ with Hermitian $A$ and $B$, so the group acts on pairs of Hermitian matrices, and express the moment map by $A$ and $B$. What does $\mu(Z) = 0$ mean?
:::

::: exercise exr:momt-line-area {level=2}
Let $T^1$ act on $(\mathbb{C}P^1, \omega_{\mathrm{FS}})$ by $t \cdot [z_0 : z_1] = [z_0 : e^{-2\pi it}z_1]$.

1. Find the image of the moment map $\mu$ of @ex:momt-cpn-simplex.
2. Use $\mu$ and $t$ as coordinates outside the fixed points, and show that the area is the length of the image.
3. What changes if $t$ acts by $[z_0 : e^{-4\pi it}z_1]$?
:::

::: exercise exr:momt-orbit-volume {level=3}
Let $\lambda_1 > \dots > \lambda_n$, let $\mathcal{O}_\lambda$ be the orbit of $\Lambda = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$ in $\mathfrak{u}(n)^*$ with its form $\omega$, and let $m = \frac12n(n - 1)$. The volume of $\mathcal{O}_\lambda$ is the integral of $\omega^m/m!$. Show that it is $C_n\prod_{j < k}(\lambda_j - \lambda_k)$ with a constant $C_n > 0$ that depends on $n$ only. Find $C_2$.
:::

::: exercise exr:momt-cotangent-group {level=3}
A Lie group $G$ acts on itself from the left by $h \cdot g = hg$ and by $h \cdot g = gh^{-1}$. Let $\mu_L$ and $\mu_R$ be the moment maps @eq:momt-lifted of the lifted actions on $T^*G$.

1. Find $\mu_L$ and $\mu_R$ at a covector $\alpha \in T_g^*G$, and show that $\mu_L(\alpha) = -g \cdot \mu_R(\alpha)$.
2. Show that $\alpha \mapsto (g, \mu_L(\alpha))$ is a diffeomorphism $T^*G \to G \times \mathfrak{g}^*$, and write both actions on $G \times \mathfrak{g}^*$.
3. The kinetic energy of a rigid body is a function of $\mu_R$. What does @thm:momt-noether say about $\mu_L$?
:::

::: exercise exr:momt-genus-two {level=3}
Let $\Sigma$ be a closed connected oriented surface of genus $2$ with an area form, and let $T^1$ act on it symplectically with a moment map $\mu$ and the field $X$. Show that the action is trivial, as follows.

1. Let $\beta$ be a closed $1$-form, and let $\bar\beta$ be its mean over $T^1$. Show that $\bar\beta - \beta$ is exact and that $\bar\beta(X) = 0$.
2. Suppose that the action is not trivial. Show that $\int_\Sigma\beta \wedge \gamma = 0$ for all closed $1$-forms $\beta$ and $\gamma$.
3. Find closed $1$-forms on $\Sigma$ for which this integral is not $0$. Where does the proof use $\mu$?
:::

::: exercise exr:momt-space-motions {level=4 source=arathoonmontaldi2018}
Let $G$ be the group of the motions $x \mapsto Rx + b$ of $\mathbb{R}^3$, $R \in SO(3)$. Write $(w, v)$ for the element of $\mathfrak{g}$ with the field $x \mapsto w \times x + v$, and $(L, p)$ for the element $(w, v) \mapsto L \cdot w + p \cdot v$ of $\mathfrak{g}^*$.

1. Show that $(R, b) \cdot (L, p) = (RL + b \times Rp, Rp)$. Find two functions that are constant on the orbits, and find all orbits.
2. Let $\rho > 0$ and $s \in \mathbb{R}$. Show that the orbit $\mathcal{O}_{\rho, s}$ of $(su, \rho u)$, $\lvert u\rvert = 1$, is the tangent bundle of $S^2$ as a manifold.
3. Identify it with $T^*S^2$ such that $\omega = \omega_{T^*S^2} + s\,\pi^*\sigma$. Here $\sigma$ is the area form of $S^2$, and $\pi$ is the projection.
4. For which $\rho$ and $s$ is $\omega$ exact? Does $\rho$ change the symplectic manifold?
:::

::: exercise exr:momt-hull {level=2 compute=true}
Write a program that takes a spectrum $(\lambda_1, \lambda_2, \lambda_3)$ and plots the points $(a_{11}, a_{22})$ of many random matrices $U\operatorname{diag}(\lambda_1, \lambda_2, \lambda_3)\,U^*$ together with their convex hull. Compute the area of the hull for $(3, 1, 0)$ and $(2, 2, 0)$ with $2000$ and with $20000$ matrices. Compare it with the area of the polygon whose corners are the permutations.
:::

::: exercise exr:momt-lean-linear {level=2 lean=true}
Let $\omega$ be a skew bilinear form, and let $\xi$ satisfy $\omega(\xi u, w) + \omega(u, \xi w) = 0$. Prove that $f(z) = \frac12\omega(\xi z, z)$ satisfies $f(z + tv) = f(z) + t\,\omega(\xi z, v) + t^2f(v)$. So its derivative at $z$ in the direction $v$ is $\omega(\xi z, v)$.

```lean
example (V : Type*) [AddCommGroup V] [Module ℝ V]
    (B : V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (X : V →ₗ[ℝ] V)
    (skew : ∀ u w, B u w = -B w u)
    (sp : ∀ u w, B (X u) w + B u (X w) = 0) (z v : V) :
    HasDerivAt (fun t : ℝ => B (X (z + t • v)) (z + t • v) / 2)
      (B (X z) v) 0 := by
  sorry
```
:::
