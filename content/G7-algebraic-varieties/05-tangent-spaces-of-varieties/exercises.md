---
title: Exercises
---

As always in this book, $k$ is an algebraically closed field.

::: exercise exr:tspc-cone {level=1}
Let $X = V(xy - z^3) \subseteq \mathbb{A}^3$. Find $T_pX$ at the origin and at $(1, 1, 1)$, in every characteristic. At which points of $X$ is the tangent space the same subspace of $k^3$ as at $(1, 1, 1)$?
:::

::: exercise exr:tspc-singular-cubic {level=1}
Find the singular points of the curve $y^2 = x^3 - 3x + 2$ in $\mathbb{A}^2$ in every characteristic. Move the singular point to the origin and decide whether you see a node or a cusp.
:::

::: exercise exr:tspc-umbrella {level=1}
Find the singular locus of the surface $x^2w = y^2z$ in $\mathbb{P}^3$ in every characteristic.
:::

::: exercise exr:tspc-cusp-map {level=1}
Let $C = V(y^2 - x^3) \subseteq \mathbb{A}^2$ and $\varphi : \mathbb{A}^1 \to C$, $t \mapsto (t^2, t^3)$. Find $d_t\varphi$ for every $t$. For which $t$ is it injective, and for which $t$ is it surjective onto $T_{\varphi(t)}C$? Look at the characteristics $2$ and $3$ too.
:::

::: exercise exr:tspc-product {level=2}
Prove @prop:tspc-product. *Hint:* use the maps $x \mapsto (x, q)$ and $y \mapsto (p, y)$.
:::

::: exercise exr:tspc-chain {level=2}
Prove @prop:tspc-chain.
:::

::: exercise exr:tspc-orthogonal {level=2}
Let $\mathrm{O}_n(k) = \{ A : A^{\mathsf{T}}A = E \} \subseteq \mathbb{A}^{n^2}$.

1. Let $\operatorname{char} k \ne 2$. Show that the tangent space at $E$ is the space of the matrices with $A^{\mathsf{T}} = -A$, and find $\dim_E \mathrm{O}_n(k)$. *Hint:* count equations for a lower bound.
2. Let $\operatorname{char} k = 2$ and $n = 1$. What goes wrong?
:::

::: exercise exr:tspc-linear-space {level=2}
Let $F$ be a form of degree $d \ge 2$ in $x_0, \dots, x_n$ that vanishes on a linear subspace of $\mathbb{P}^n$ of dimension $m \ge n/2$. Prove that $F$ is a singular form. Which smooth surfaces in $\mathbb{P}^3$, with all components of dimension $2$, contain a plane?
:::

::: exercise exr:tspc-euler {level=2}
Let $\operatorname{char} k = p > 0$, and let $F$ be a form of degree $d \ge 2$ in $n + 1$ variables.

1. Suppose $p \nmid d$. Show that $F$ is singular exactly at the common zeros of its partial derivatives.
2. Suppose $p \mid d$ and $d \ge 3$. Show that $x^d + y^{d - 1}z + z^{d - 1}x$ is a smooth form, although its partial derivatives have a common zero in $\mathbb{P}^2$.
3. Suppose $p \mid d$, and let $q$ be a common zero of the partial derivatives of $F$. Find a form $G$ of degree $d/p$ such that $F + G^p$ and all its derivatives vanish at $q$.
:::

::: exercise exr:tspc-one-equation {level=3}
Let $X \subseteq \mathbb{A}^n$ be an affine variety and $p \in X$. Prove that two statements are equivalent.

1. $p$ is a smooth point of $X$ and $\dim_p X = n - 1$.
2. There is a polynomial $f \in I(X)$ with $d_pf \ne 0$ that generates the ideal of $X$ in the local ring $\mathcal{O}_{\mathbb{A}^n,p}$.
:::

::: exercise exr:tspc-determinantal {level=3}
Let $1 \le r < \min(m, n)$, and let $M_r \subseteq \mathbb{A}^{mn}$ be the variety of the $m \times n$ matrices of rank at most $r$. Prove that $\operatorname{Sing} M_r = M_{r - 1}$. *Hint:* for a matrix $A$ of smaller rank look at the lines $A + tE_{ij}$. For rank $r$ use invertible matrices on both sides.
:::

::: exercise exr:tspc-finite-iso {level=3}
Let $\varphi : X \to Y$ be a bijective finite morphism such that $d_p\varphi$ is injective for every $p \in X$. Prove that $\varphi$ is an isomorphism. Which hypothesis fails for $t \mapsto (t^2, t^3)$ onto the cusp?
:::

::: exercise exr:tspc-group {level=3}
An *algebraic group* is a quasi-projective variety $G$ with a group structure such that the multiplication $G \times G \to G$ and the inverse $G \to G$ are morphisms. Prove that $G$ is smooth, that its components are disjoint, and that they all have the same dimension.
:::

::: exercise exr:tspc-pencil {level=3}
Let $\operatorname{char} k \ne 2$, $n \ge 2$ and $a_0, \dots, a_n \in k$. Prove that, for different $a_i$, the variety
$$ X = V\Big( \sum_{i = 0}^n x_i^2 , \ \sum_{i = 0}^n a_ix_i^2 \Big) \subseteq \mathbb{P}^n $$
is smooth of pure dimension $n - 2$. Show that $X$ is singular if $n = 3$, $a_0 = a_1$ and $a_0, a_2, a_3$ are different.
:::

::: exercise exr:tspc-biduality {level=4 source=harris1992}
Let $\operatorname{char} k = 0$, and let $X \subsetneq \mathbb{P}^n$ be a nonempty irreducible projective variety. Let $C_X \subseteq \mathbb{P}^n \times \check{\mathbb{P}}^n$ be the closure of the set of the pairs $(p, H)$ with a smooth point $p$ of $X$ and $\mathbb{T}_pX \subseteq H$.

1. Show that $C_X$ is irreducible of dimension $n - 1$, and that its image in $\check{\mathbb{P}}^n$ is $X^*$.
2. Let $(p, H)$ be a general point of $C_X$. Show that $\mathbb{T}_HX^*$ is contained in the hyperplane of all $H'$ with $p \in H'$. *Hint:* differentiate $\sum_i h_ip_i = 0$, and use @lem:tspc-generic-surjective.
3. Deduce that $C_X$ and $C_{X^*}$ are equal after an exchange of the two factors, and that $X^{**} = X$.
:::

::: exercise exr:tspc-kleiman {level=4 source=kleiman1974}
Let $\operatorname{char} k = 0$, let $X, Y \subseteq \mathbb{P}^n$ be smooth irreducible projective varieties, and $G = \mathrm{GL}_{n + 1}(k)$. Prove that there is a nonempty open set $V \subseteq G$ such that for each $g \in V$ the varieties $gX$ and $Y$ meet transversally or not at all. *Hint:* let $W = \{ (g, x) \in G \times X : gx \in Y \}$. Show that $W$ is smooth, and study the projection $W \to G$.
:::

::: exercise exr:tspc-cubic-count {level=2 compute=true}
A cubic form in $x, y, z$ over $\mathbb{F}_q$ has $10$ coefficients. Up to a constant factor there are $(q^{10} - 1)/(q - 1)$ such forms.

1. Let $F$ be a form that is singular over the algebraic closure of $\mathbb{F}_q$. Show that it has a singular point with coordinates in $\mathbb{F}_q$, $\mathbb{F}_{q^2}$ or $\mathbb{F}_{q^3}$.
2. Count the smooth and the singular cubic forms for $q = 2$ and $q = 3$ with a program. What is the share of the singular ones? Compare it with $1/q$.
:::

::: exercise exr:tspc-fermat-lean {level=2 lean=true}
Prove in Lean that the partial derivatives of $x^3 + y^3 + z^3$ have only the common zero $0$ if $3 \ne 0$ in the field.

```lean
import Mathlib.Algebra.MvPolynomial.PDeriv

open MvPolynomial in
example {K : Type*} [Field K] (h3 : (3 : K) ≠ 0) (v : Fin 3 → K) :
    (∀ i, eval v (pderiv i (∑ j, X j ^ 3 : MvPolynomial (Fin 3) K)) = 0) ↔ v = 0 := by
  sorry
```
:::

## Talk about it

- Explain to a friend why the cone has a tangent plane at every point except one, without the word "limit".
- Discuss with your group: a real picture of a curve shows no corner, but the curve is singular there. How can this happen, and which test do you trust?
- Teach the main idea in your own words: why does a count of pairs (point, hyperplane) prove that most plane sections of a smooth surface are smooth?
- Project: choose a family of plane curves with one parameter $t$, such as $y^2 = x^3 + tx + 1$. Find the values of $t$ with a singular curve over $\mathbb{C}$ and over $\overline{\mathbb{F}}_p$ for small $p$. Look for a prime for which every curve of your family is singular.
