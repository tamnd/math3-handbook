---
title: Exercises
---

::: exercise exr:lvpb-five {level=1}
Which of these subsets of $\mathbb{C}^2$ are domains of holomorphy? Here $B$ is the unit ball.

1. $B \setminus \{ z = 0 \}$
2. $B \setminus \{ (0, 0) \}$
3. $\{ \lvert w \rvert < \lvert e^z \rvert \}$
4. $\{ 1 < \lvert z \rvert^2 + \lvert w \rvert^2 < 4 \}$
5. $\{ \lvert z \rvert < 1 \text{ or } \lvert w \rvert < 1 \}$
:::

::: exercise exr:lvpb-ball-point {level=1}
Let $K$ be the closed unit ball in $\mathbb{C}^n$ and $\lvert a \rvert > 1$. Find for each $\varepsilon > 0$ a polynomial $F$ with $F(a) = 1$ and $\lvert F \rvert \le \varepsilon$ on $K$. Which degree does your $F$ have for $\lvert a \rvert = 2$ and $\varepsilon = 0.001$?
:::

::: exercise exr:lvpb-integer-poles {level=1}
Write the task "find a function on $\mathbb{C}$ with the principal part $\frac{1}{z - n}$ at each $n \in \mathbb{Z}$" as a first Cousin problem, with an open cover. Give one solution and then all solutions.
:::

::: exercise exr:lvpb-plane-pairs {level=1}
Which of these are Runge pairs of domains in $\mathbb{C}$?

1. $\{ \lvert z \rvert < 1 \}$ and $\{ \lvert z \rvert < 2 \}$
2. $\{ 1 < \lvert z \rvert < 2 \}$ and $\mathbb{C} \setminus \{ 0 \}$
3. $\{ 1 < \lvert z \rvert < 2 \}$ and $\{ \lvert z \rvert < 2 \}$
:::

::: exercise exr:lvpb-convex-hull {level=2}
Let $\Omega \subseteq \mathbb{C}^n$ be convex and open, and let $K \subset \Omega$ be compact and not empty. Show that $\hat K_\Omega$ is the polynomial hull $\hat K$. So $\hat K_\Omega$ does not depend on $\Omega$.
:::

::: exercise exr:lvpb-two-functions {level=2}
Let $\Omega$ be pseudoconvex, and let $f_1, f_2 \in \mathcal{O}(\Omega)$ have no common zero. Find $a_1, a_2 \in \mathcal{O}(\Omega)$ with $a_1 f_1 + a_2 f_2 = 1$. Hint: put $\phi_j = \bar f_j / (\lvert f_1 \rvert^2 + \lvert f_2 \rvert^2)$ and look for $a_1 = \phi_1 - u f_2$ and $a_2 = \phi_2 + u f_1$.
:::

::: exercise exr:lvpb-two-sets {level=2}
Let $\Omega$ be pseudoconvex. Let $Z$ be the set of the common zeros of $f_1, \ldots, f_k \in \mathcal{O}(\Omega)$ and $Z'$ the set of the common zeros of $g_1, \ldots, g_l \in \mathcal{O}(\Omega)$, with $Z \cap Z' = \emptyset$. Find $F \in \mathcal{O}(\Omega)$ with $F = 0$ on $Z$ and $F = 1$ on $Z'$. You may use @exr:lvpb-more-functions.
:::

::: exercise exr:lvpb-two-balls {level=2}
Let $K_1, K_2 \subset \mathbb{C}^n$ be disjoint compact convex sets, for example two closed balls. Show that $K_1 \cup K_2$ is polynomially convex. Hint: find a complex linear function $\ell$ such that $\ell(K_1)$ and $\ell(K_2)$ are disjoint, and use @cor:lvpb-runge-plane in the plane of $\ell$.
:::

::: exercise exr:lvpb-cousin-ball {level=2}
Let $\Omega \subseteq \mathbb{C}^n$ be pseudoconvex and homeomorphic to $\mathbb{R}^{2n}$, for example a ball. Show that each second Cousin problem on $\Omega$ has a solution.

1. Work on $\mathbb{R}^{2n}$ with an open cover $(U_i)$ and continuous $g_{ij}$ without zeros, and let $g_{ij} \, g_{jk} = g_{ik}$ on $U_i \cap U_j \cap U_k$. Show that @eq:lvpb-two has continuous solutions on a closed box that lies in one $U_k$.
2. Let a box be cut into two boxes by a hyperplane, and let there be solutions on both parts. Change one of them so that they agree on the common face. Conclude that there is a solution on each cube $[-m, m]^{2n}$.
3. Go from the cubes to $\mathbb{R}^{2n}$.
:::

::: exercise exr:lvpb-logarithm {level=2}
Let $\Omega \subseteq \mathbb{C}^n$ be connected and open, and let each closed curve in $\Omega$ be homotopic to a constant curve, with fixed end points. Let $f \in \mathcal{O}(\Omega)$ have no zeros. Show that $f = e^h$ with $h \in \mathcal{O}(\Omega)$. Do you need that $\Omega$ is pseudoconvex?
:::

::: exercise exr:lvpb-arc {level=2 compute=true}
Write a program for the numbers $E_m(\alpha)$ of @ex:lvpb-arc.

1. Show that $E_m(\alpha)$ is the least value of $\max_{K_\alpha} \lvert 1 - z P(z) \rvert$ over all $P$ of degree at most $m$. Let $w \ge 0$ be a weight on $K_\alpha$ with integral 1. Show that $E_m(\alpha)^2$ is at least the least value of $\int_{K_\alpha} \lvert 1 - z P(z) \rvert^2 w$.
2. Start with $w$ constant on a grid. In each step solve the least squares problem, multiply $w$ by the size of the error and divide by the sum. Compare the largest error with the lower bound of part 1.
:::

::: exercise exr:lvpb-more-functions {level=3}
Let $\Omega \subseteq \mathbb{C}^n$ be pseudoconvex, and let $f_1, \ldots, f_m \in \mathcal{O}(\Omega)$ have no common zero. Show that each $f \in \mathcal{O}(\Omega)$ is $\sum_j h_j f_j$ with $h_j \in \mathcal{O}(\Omega)$.

Let $L_{p,q}$ be the set of all sums $g = \sum_J e_J \, g_J$ over $J \subseteq \{ 1, \ldots, m \}$ with $p$ elements. Here $e_1, \ldots, e_m$ is the standard basis of $\mathbb{C}^m$, $e_J \in \Lambda^p \mathbb{C}^m$ is the product of the $e_j$ with $j \in J$, and the $g_J$ are $(0, q)$-forms with coefficients in $L^2_{\mathrm{loc}}(\Omega)$. The map $\iota \colon L_{p+1,q} \to L_{p,q}$ is linear over the forms and has $\iota(e_{j_0} \wedge \cdots \wedge e_{j_p}) = \sum_s (-1)^s f_{j_s} \, e_{j_0} \wedge \cdots \wedge e_{j_{s-1}} \wedge e_{j_{s+1}} \wedge \cdots \wedge e_{j_p}$. The operator $\bar\partial$ acts on the $g_J$.

1. Let $\phi = \sum_j \phi_j e_j$ with $\phi_j = \bar f_j / \sum_k \lvert f_k \rvert^2$. Show that $\iota(\phi \wedge g) = g$ if $\iota g = 0$.
2. Show by induction from $q = n + 1$ down to $q = 0$: if $g \in L_{p,q}$, $\bar\partial g = 0$ and $\iota g = 0$, there is $h \in L_{p+1,q}$ with $\bar\partial h = 0$ and $\iota h = g$.
3. Take $p = q = 0$.
:::

::: exercise exr:lvpb-peak {level=3}
Let $\Omega \subset \mathbb{C}^n$ be a strongly pseudoconvex domain and $p \in \partial\Omega$. Show that there is a function $F$, holomorphic on a neighborhood of $\overline\Omega$, with $F(p) = 1$ and $\lvert F \rvert < 1$ on $\overline\Omega \setminus \{ p \}$.

1. Find a neighborhood $U$ of $p$ and $h \in \mathcal{O}(U)$ with $h(p) = 0$ and $\operatorname{Re} h < 0$ on $\overline\Omega \cap U \setminus \{ p \}$.
2. Show that each neighborhood of $\overline\Omega$ contains a pseudoconvex neighborhood of $\overline\Omega$.
3. Correct $\chi / h$ to a function $G$ that is holomorphic near $\overline\Omega \setminus \{ p \}$, with $\operatorname{Re} G \le M$. Then use $\exp \frac{1}{G - M - 1}$.
:::

::: exercise exr:lvpb-converse-n {level=3}
Let $\Omega \subseteq \mathbb{C}^n$ be open, $n \ge 2$. For $1 \le q \le n - 1$ let each smooth $(0, q)$-form $f$ on $\Omega$ with $\bar\partial f = 0$ be $\bar\partial u$ with a smooth $u$. Show that $\Omega$ is a domain of holomorphy.

1. Let $n \ge 3$ and let $\omega$ be the slice of $\Omega$. Extend a closed form of type $(0, q)$, $0 \le q \le n - 2$, from $\omega$ to a closed form on $\Omega$, as in @thm:lvpb-hyperplane. Conclude that $\omega \subseteq \mathbb{C}^{n-1}$ satisfies the hypothesis with $n - 1$ in the place of $n$.
2. Show that for each complex line $L$ each holomorphic function on $\Omega \cap L$ extends to $\Omega$.
3. Finish as for @prop:lvpb-converse.
:::

::: exercise exr:lvpb-cousin-domain {level=3}
Let $\Omega \subseteq \mathbb{C}^2$ be an open set on which each first Cousin problem has a solution. Show that $\Omega$ is a domain of holomorphy. Hint: for $f$ on the slice $w = 0$ look at the data $f(z)/w$ and 0.
:::

::: exercise exr:lvpb-division {level=3}
Let $\Omega \subseteq \mathbb{C}^n$ be pseudoconvex, let $g_1, g_2 \in \mathcal{O}(\Omega)$ have no common zero, and put $\lvert g \rvert^2 = \lvert g_1 \rvert^2 + \lvert g_2 \rvert^2$. Let $\alpha > 1$, and let $\psi \in C^\infty(\Omega)$ be plurisubharmonic. Show that for each $f \in \mathcal{O}(\Omega)$ with a finite right side there are $h_1, h_2 \in \mathcal{O}(\Omega)$ with $f = h_1 g_1 + h_2 g_2$ and the bound @eq:lvpb-skoda, where $q = 1$.

1. Let $\eta = g_2 \, \partial g_1 - g_1 \, \partial g_2$. Show that the Levi form of $\log \lvert g \rvert^2$ is $\lvert \eta(w) \rvert^2 / \lvert g \rvert^4$, and that $\theta = \bar\eta / \lvert g \rvert^4$ is the form of @exr:lvpb-two-functions.
2. Solve $\bar\partial u = f \theta$ with @cor:dbar-degenerate and the weight $\psi + (\alpha - 1) \log \lvert g \rvert^2$.
3. Show that $h = f \bar g / \lvert g \rvert^2 + u \, (-g_2, g_1)$ satisfies $\lvert h \rvert^2 = \lvert f \rvert^2 \lvert g \rvert^{-2} + \lvert u \rvert^2 \lvert g \rvert^2$, and add the integrals.
:::

::: exercise exr:lvpb-three {level=4}
Let $\Omega = \mathbb{C}^3 \setminus \{ (0, 0, 0) \}$ and $U_j = \{ z \in \mathbb{C}^3 : z_j \ne 0 \}$ for $j = 1, 2, 3$. Show that $\Omega$ is not a domain of holomorphy, although each first Cousin problem on $\Omega$ has a solution and $\Omega$ satisfies condition (D).

1. For $i \ne j$ let $g_{ij} \in \mathcal{O}(U_i \cap U_j)$ with $g_{ij} = - g_{ji}$ and $g_{12} + g_{23} + g_{31} = 0$ on $U_1 \cap U_2 \cap U_3$. Which exponents $\nu \in \mathbb{Z}^3$ can occur in the Laurent series of $g_{12}$? Show that at most one $\nu_j$ is negative.
2. Find $a_j \in \mathcal{O}(U_j)$ with $a_i - a_j = g_{ij}$. Show that your series converge.
3. Solve a given first Cousin problem on each $U_j$ and use part 2. Do the same for $\bar\partial u = f$.
:::

::: exercise exr:lvpb-lean {level=2 lean=true}
Prove in Lean that a function with a pole in a hole cannot be approximated by polynomials. The set $U$ is a hole of $K$: it is open and bounded, and its boundary lies in $K$. The theorem `Complex.norm_le_of_forall_mem_frontier_norm_le` is the maximum principle. Apply it to $1 - (z - a) P(z)$.

```lean
import Mathlib.Analysis.Complex.AbsMax
import Mathlib.Analysis.Calculus.Deriv.Polynomial

open Polynomial

theorem pole_in_hole {K U : Set ℂ} (hK : IsCompact K) (hU : IsOpen U)
    (hb : Bornology.IsBounded U) (hUK : frontier U ⊆ K) {a : ℂ} (ha : a ∈ U) :
    ∃ ε > 0, ∀ P : ℂ[X], ∃ z ∈ K, ε ≤ ‖(z - a)⁻¹ - P.eval z‖ := by
  sorry
```
:::

## Talk about it

- In which proofs of this chapter is the weight free, and in which is it the main tool? What does the weight do in each case?
- A friend says: "The second Cousin problem is the first one for logarithms, so it has a solution on each pseudoconvex domain." Where is the mistake?
- The solution $u$ of $\bar\partial u = f$ is not unique. Where does this help us, and where does it make a difficulty?
