---
title: Exercises
---

Unless an exercise says otherwise, $\Phi$ is a root system in the Euclidean space $E$, and $\Delta$ is a base of $\Phi$.

::: exercise exr:rsys-b2-axioms {level=1}
Let $\Phi = \{\pm\varepsilon_1, \pm\varepsilon_2, \pm\varepsilon_1 \pm \varepsilon_2\}$ in $\mathbb{R}^2$. Check the axioms (R1) to (R4) with coordinates: write down $s_\alpha(x, y)$ for one root of each pair $\pm\alpha$, and find all values of $\langle\beta, \alpha\rangle$.
:::

::: exercise exr:rsys-g2-positive {level=1}
Take $\alpha_1 = \varepsilon_1 - \varepsilon_2$ and $\alpha_2 = -2\varepsilon_1 + \varepsilon_2 + \varepsilon_3$ as in @ex:rsys-g2-coordinates.

1. Write the six positive roots of $G_2$ in coordinates and say which are short.
2. Find $\gamma$ with coordinate sum $0$ and $(\gamma, \alpha_1) = (\gamma, \alpha_2) = 1$. Compute the heights of the positive roots with $\gamma$.
:::

::: exercise exr:rsys-b2-dual {level=1}
Let $\Phi$ be the root system $B_2$ of @exr:rsys-b2-axioms. Write down $\Phi^\vee$. Find a linear map $f$ that is an isomorphism from $\Phi^\vee$ to $\Phi$, and find the images of the long and of the short elements of $\Phi^\vee$.
:::

::: exercise exr:rsys-regular {level=1}
Let $\gamma = (1, 3, 2)$, and let $\Phi$ be the root system $B_3$ in $\mathbb{R}^3$.

1. Show that $\gamma$ is regular, and find $\Phi^+(\gamma)$ and $\Delta(\gamma)$.
2. Describe the chamber of $\gamma$ by three inequalities. How many chambers does $B_3$ have?
:::

::: exercise exr:rsys-a3-d3 {level=2}
Show that $A_3$ and $D_3$ are isomorphic. Give a linear map on the base of $A_3$ and the images of all positive roots.
:::

::: exercise exr:rsys-pairs {level=2}
This is a second proof that $\langle\alpha, \beta\rangle\langle\beta, \alpha\rangle \in \{0, 1, 2, 3\}$. Let $\alpha, \beta \in \Phi$ with $\beta \neq \pm\alpha$. Put $a = \langle\alpha, \beta\rangle$ and $b = \langle\beta, \alpha\rangle$.

1. Find the matrix of $s_\alpha s_\beta$ on the plane of $\alpha$ and $\beta$ in the basis $\alpha, \beta$, and its trace.
2. Show that $s_\alpha s_\beta$ is a rotation of this plane and not the identity. Conclude that $0 \leq ab \leq 3$.
3. Find the order of the rotation for each value of $ab$.
:::

::: exercise exr:rsys-difference {level=2}
Prove part 1 of @cor:rsys-difference without @prop:rsys-pairs: use the inequality of Cauchy and Schwarz (@thm:orth-cauchy-schwarz) to show that $\langle\alpha, \beta\rangle < 2$ when $\alpha$ is not longer than $\beta$.
:::

::: exercise exr:rsys-obtuse {level=2}
1. Prove @lem:rsys-obtuse for two elements of a base without @cor:rsys-difference: look at the coefficients of $s_\alpha(\beta)$.
2. Which angles can two simple roots form?
:::

::: exercise exr:rsys-dual {level=2}
Let $\Delta^\vee = \{\alpha^\vee : \alpha \in \Delta\}$. Show that $\Delta^\vee$ is a base of $\Phi^\vee$. As a first step, show that a regular vector $\gamma$ of $\Phi$ is regular for $\Phi^\vee$, and find $(\Phi^\vee)^+(\gamma)$.
:::

::: exercise exr:rsys-rank-two-chambers {level=2}
Let $R_m$ with $m \in \{2, 3, 4, 6\}$ be the root system of @ex:rsys-four with the roots $\beta_0, \dots, \beta_{2m - 1}$. Read the indices modulo $2m$.

1. Show that the bases of $R_m$ are the sets $\{\beta_k, \beta_{k + m - 1}\}$ for $0 \leq k < 2m$. What is the angle between the two simple roots?
2. Conclude again that $A_2$, $B_2$ and $G_2$ have $6$, $8$ and $12$ chambers. In how many bases does one root lie?
:::

::: exercise exr:rsys-compute {level=2 compute=true}
Use the Go functions `Closure` and `Positive` to build $A_3$, $B_3$, $C_3$ and $D_4$ from their simple roots. Check that they have $12$, $18$, $18$ and $24$ roots, and count the positive roots of each height.
:::

::: exercise exr:rsys-lean {level=2 lean=true}
Prove in Lean that the square of each reflection of a root pairing is the identity. Use `RootPairing.reflection_sq`.

```lean
import Mathlib

example (ι R M N : Type*) [CommRing R] [AddCommGroup M] [Module R M]
    [AddCommGroup N] [Module R N] (P : RootPairing ι R M N) (i : ι) :
    P.reflection i ^ 2 = 1 := by
  sorry
```
:::

::: exercise exr:rsys-rank-two {level=3}
This is a second proof of @thm:rsys-rank-two. Let $\Phi$ have rank $2$ and the base $\{\alpha, \beta\}$, with $\alpha$ not longer than $\beta$.

1. Show that $(\langle\alpha, \beta\rangle, \langle\beta, \alpha\rangle)$ is $(0, 0)$, $(-1, -1)$, $(-1, -2)$ or $(-1, -3)$.
2. Let $\Phi'$ be a second root system with a base $\{\alpha', \beta'\}$ and the same two integers. Show that $\Phi$ and $\Phi'$ are isomorphic.
3. Conclude that there are exactly four root systems of rank $2$ up to isomorphism.
:::

::: exercise exr:rsys-base-exists {level=3}
This is a second proof that bases exist. Fix a basis of $E$. Call $v \in E$ positive, and write $v > 0$, if $v \neq 0$ and its first nonzero coordinate is a positive number. Write $v > w$ if $v - w > 0$. Let $\Phi^+$ be the set of the positive elements of $\Phi$ in this sense, and let $\Delta$ be the set of the elements of $\Phi^+$ that are not a sum of two elements of $\Phi^+$.

1. Show that a sum of positive vectors and a positive multiple of a positive vector are positive, and that for $v \neq w$ exactly one of $v > w$ and $w > v$ holds.
2. Show that $\Delta$ is a base of $\Phi$ with the positive roots $\Phi^+$. Do not use a regular vector.
3. Find $\Delta$ for $B_n$ and the standard basis of $\mathbb{R}^n$.
:::

::: exercise exr:rsys-add-simple {level=3}
1. Give a second proof of the first claim of @prop:rsys-add-simple: if $\beta \in \Phi^+$ and $(\beta, \alpha) \leq 0$ for all $\alpha \in \Delta$, apply @lem:rsys-independent to $\Delta \cup \{\beta\}$.
2. Let $\alpha \in \Delta$. Show that $s_\alpha$ maps the set $\Phi^+ \setminus \{\alpha\}$ onto itself.
3. Let $\sigma$ be the sum of all positive roots. Show that $\langle\sigma, \alpha\rangle = 2$ for all $\alpha \in \Delta$, and check this for $G_2$.
:::

::: exercise exr:rsys-simple-irreducible {level=3}
Let $L$ be a semisimple Lie algebra over $\mathbb{C}$ with a maximal toral subalgebra $H$, and let $\Phi = \Phi_1 \cup \dots \cup \Phi_m$ be the decomposition of its root system into irreducible parts. Let $I_i$ be the span of all $t_\alpha$ and $L_\alpha$ with $\alpha \in \Phi_i$.

1. Show that $L = I_1 \oplus \dots \oplus I_m$, and that each $I_i$ is an ideal.
2. Show that $I_1, \dots, I_m$ are the simple ideals of $L$.
3. What are the simple ideals of a semisimple $L$ of dimension $11$ with $\dim H = 3$ whose root system has a part $A_2$?
:::

::: exercise exr:rsys-killing-g2 {level=4 source=killing1888b}
This exercise finds the root systems of rank $2$, and $G_2$ among them, from two integers and without an inner product. Let $a_{12}, a_{21} \leq 0$ be integers that are both $0$ or both not $0$. On a real vector space $V$ with the basis $\alpha_1, \alpha_2$ let $S_1$ and $S_2$ be the linear maps with
$$ \begin{aligned} S_1(\alpha_1) &= -\alpha_1, & S_1(\alpha_2) &= \alpha_2 - a_{21}\alpha_1, \\ S_2(\alpha_2) &= -\alpha_2, & S_2(\alpha_1) &= \alpha_1 - a_{12}\alpha_2 . \end{aligned} $$
Let $\Psi$ be the set of all images of $\alpha_1$ and $\alpha_2$ under products of $S_1$ and $S_2$.

1. Put $T = S_1S_2$. Show that $\det T = 1$ and $\operatorname{tr} T = a_{12}a_{21} - 2$.
2. Show that $a_{12}a_{21} \leq 3$ if $\Psi$ is finite.
3. Show that for $a_{12}a_{21} = 0, 1, 2, 3$ the map $T$ has the order $2, 3, 4, 6$, and that $\Psi$ is finite.
4. Find the twelve elements of $\Psi$ for $a_{12} = -1$ and $a_{21} = -3$.
:::

::: exercise exr:rsys-coxeter {level=4 source=coxeter1934}
Let $G$ be a finite group of orthogonal maps of the Euclidean plane that is generated by reflections in lines through $0$, with at least two different lines.

1. Show that there is an integer $m \geq 2$ such that $G$ consists of the $m$ rotations by multiples of $360^\circ/m$ and of $m$ reflections. For $m \geq 3$ show that $G$ is isomorphic to the dihedral group $D_m$ of @def:grp-dihedral.
2. Let $u, v$ be a basis of the plane, and suppose that $G$ maps $\mathbb{Z}u + \mathbb{Z}v$ to itself. Show that $m \in \{2, 3, 4, 6\}$. So the order of $G$ is $4$, $6$, $8$ or $12$.
3. Show that the reflections of $A_1 \times A_1$, $A_2$, $B_2$ and $G_2$ generate groups of these four orders, and that each of these groups maps the root lattice to itself.
:::
