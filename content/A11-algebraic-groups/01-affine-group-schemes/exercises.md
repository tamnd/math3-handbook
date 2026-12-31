---
title: Exercises
---

In all exercises $k$ is a field of characteristic exponent $p$, and $R$ is a commutative $k$-algebra.

::: exercise exr:agsc-gl2-antipode {level=1}
Write the antipode of $\mathcal{O}(\mathrm{GL}_2)$ on the five generators $x_{11}, x_{12}, x_{21}, x_{22}, t$. Check the antipode law $\sum_l S(x_{1l})x_{l1} = x_{11}(e)$ with your formulas.
:::

::: exercise exr:agsc-ga-gm-points {level=1}
Show from the Hopf algebras of @prop:agsc-examples that $\mathbb{G}_a(R) = R$ with addition and $\mathbb{G}_m(R) = R^\times$ with multiplication. Use the product $gh = [g, h] \circ \Delta$ of @eq:tnag-group-law.
:::

::: exercise exr:agsc-ker-det {level=1}
Use @prop:agsc-kernel to show that the kernel of $\det \colon \mathrm{GL}_n \to \mathbb{G}_m$ has the algebra $k[x_{ij}]/(\det(x) - 1)$, so it is $\mathrm{SL}_n$.
:::

::: exercise exr:agsc-lie-sp2 {level=1}
Show that $\operatorname{Lie}(\mathrm{Sp}_2) = \mathfrak{sl}_2$: a matrix $X \in \mathfrak{gl}_2$ satisfies $X^{\mathsf T}J_1 + J_1X = 0$ exactly when $\operatorname{tr} X = 0$.
:::

::: exercise exr:agsc-mu-n-kernel {level=2}
1. Show that the kernel of the homomorphism $\mathbb{G}_m \to \mathbb{G}_m$, $r \mapsto r^n$, is $\mu_n$.
2. Let $k$ be algebraically closed and $p \nmid n$. Show that $\mu_n$ is isomorphic to the constant group $\mathbb{Z}/n$.
:::

::: exercise exr:agsc-sln-reduced {level=2}
Show that $\mathrm{SL}_n$ is smooth. Show that $\det(x) - 1$ and its partial derivatives have no common zero in $\overline{k}^{n^2}$, and deduce that $\det(x) - 1$ has no square factor in $\overline{k}[x_{ij}]$.
:::

::: exercise exr:agsc-frobenius-gln {level=2}
Let $G = \mathrm{GL}_n$ over a field of characteristic $p$. Compute $F_G(1 + \varepsilon X)$ for $X \in \mathfrak{gl}_n$, and show again that $\operatorname{Lie}(G_{(1)}) = \operatorname{Lie}(G)$.
:::

::: exercise exr:agsc-ga-invariant {level=2}
Show that the left invariant derivations of $\mathcal{O}(\mathbb{G}_a) = k[x]$ are the maps $c \, d/dx$ with $c \in k$.
:::

::: exercise exr:agsc-alpha-p-squared {level=2}
Let $\operatorname{char} k = p$, and let $\mathbb{G}_a^2$ be the group scheme $R \mapsto R^2$ with the algebra $k[x, y]$, where $x$ and $y$ are primitive. Let $G \subseteq \mathbb{G}_a^2$ be given by $x^p = 0$ and $y^p = 0$. Show that $G$ is a closed subgroup scheme, that $\dim \mathcal{O}(G) = p^2$, that $G(K) = \{0\}$ for every field $K \supseteq k$, and that $\dim \operatorname{Lie}(G) = 2$.
:::

::: exercise exr:agsc-mu-p2 {level=2}
Let $\operatorname{char} k = p$. The groups $\mu_{p^2} = \mathbb{G}_{m,(2)}$ and $\mathbb{G}_{a,(2)}$ both have order $p^2$, one point and a Lie algebra of dimension $1$. Show that they are not isomorphic, by a count of the group-like elements of their algebras.
:::

::: exercise exr:agsc-sl2-comodule {level=2}
Let $\mathrm{SL}_2$ act on $V = k^2$ by matrices. Show that the comodule map is $\rho(e_j) = \sum_i e_i \otimes x_{ij}$, and check the two comodule axioms with the formula for $\Delta(x_{ij})$.
:::

::: exercise exr:agsc-sl2-kernel-f3 {level=2 compute=true}
Use the package `examples/A11/hopf` to compute $\dim \mathcal{O}(\mathrm{SL}_{2,(1)})$ over $\mathbb{F}_3$. Then explain the answer $27$ by hand: with $y_{ij} = x_{ij} - \delta_{ij}$, find a basis of monomials in $y_{11}, y_{12}, y_{21}$, and find their largest degree.
:::

::: exercise exr:agsc-perfect-smooth {level=3}
Let $k$ be perfect and $G$ an algebraic group scheme with $\mathcal{O}(G)$ reduced. Show that $G$ is smooth.
:::

::: exercise exr:agsc-end-alpha-p {level=3}
Let $\operatorname{char} k = p$. Show that the endomorphisms of $\alpha_p$ are the maps $r \mapsto cr$ with $c \in k$. Use the primitive elements of $\mathcal{O}(\alpha_p)$.
:::

::: exercise exr:agsc-p-power {level=3}
Let $\operatorname{char} k = p$ and let $X$ be a left invariant derivation of $A = \mathcal{O}(G)$.

1. Show that $X^p$ is again a left invariant derivation.
2. For $G = \mathbb{G}_m$ and $X = c \, x \, d/dx$, show that $X^p = c^p \, x \, d/dx$. So on $\operatorname{Lie}(\mathbb{G}_m) = k$ the map $X \mapsto X^p$ is $c \mapsto c^p$.
:::

::: exercise exr:agsc-laurent-lean {level=2 lean=true}
In Mathlib the algebra $\mathcal{O}(\mathbb{G}_m) = \mathbb{Q}[x, x^{-1}]$ is `LaurentPolynomial ℚ`, and $x^n$ is `LaurentPolynomial.T n`. Find the Hopf algebra structure and the antipode of $x^n$.

```lean
import Mathlib

example : HopfAlgebra ℚ (LaurentPolynomial ℚ) := by
  sorry

example (n : ℤ) :
    HopfAlgebra.antipode ℚ (LaurentPolynomial.T n : LaurentPolynomial ℚ) = LaurentPolynomial.T (-n) := by
  sorry
```
:::
