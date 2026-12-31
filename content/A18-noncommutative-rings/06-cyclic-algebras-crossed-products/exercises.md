---
title: Exercises
---

::: exercise exr:divr-cubic-product {level=1}
In the algebra $A = (K/\mathbb{Q}, \sigma, 2)$ of @sec:divr-degree-three, write $(1 + u)(1 + \theta)$ in the form $a_0 + a_1 u + a_2 u^2$ with $a_i \in K$.
:::

::: exercise exr:divr-center {level=1}
Let $A = (K/F, \sigma, b)$. Find the center of $A$ directly from the rules @eq:divr-cyclic-rules. Hint: an element of the center commutes with each $a \in K$ and with $u$.
:::

::: exercise exr:divr-three-squares {level=1}
Show that $3$ is not of the form $x^2 + y^2$ with $x, y \in \mathbb{Q}$. Hint: clear denominators and look at squares modulo $3$.
:::

::: exercise exr:divr-u-invertible {level=1}
Show that $u$ is a unit of $(K/F, \sigma, b)$, and write $u^{-1}$ in the basis $1, u, \dots, u^{n-1}$.
:::

::: exercise exr:divr-norm-change {level=2}
Let $a \in K^\times$, let $A = (K/F, \sigma, b)$ with generator $u$, and let $A' = (K/F, \sigma, b N(a))$ with generator $u'$. Show that $\sum_i x_i u'^i \mapsto \sum_i x_i (a u)^i$ is an isomorphism from $A'$ to $A$.
:::

::: exercise exr:divr-opposite {level=2}
Show that the opposite algebra of $(K/F, \sigma, b)$ is isomorphic to $(K/F, \sigma, b^{-1})$. Hint: in the opposite algebra, look at $u^{-1}$.
:::

::: exercise exr:divr-seventh-roots {level=2}
Let $\zeta = e^{2\pi i/7}$ and $\theta_j = \zeta^j + \zeta^{-j} = 2 \cos(2\pi j/7)$. Show that $\theta_1, \theta_2, \theta_3$ are the three roots of $X^3 + X^2 - 2X - 1$, and that $\theta_j^2 - 2 = \theta_{2j}$, where $\theta_{2j}$ means $\theta_{2j \bmod 7}$ and $\theta_{7 - j} = \theta_j$.
:::

::: exercise exr:divr-eight {level=2}
In $(K/\mathbb{Q}, \sigma, 8)$ with $K = \mathbb{Q}(\theta)$ of @sec:divr-degree-three, find two nonzero elements whose product is $0$. Explain from @thm:divr-norm-criterion why the algebra is isomorphic to $M_3(\mathbb{Q})$.
:::

::: exercise exr:divr-fixed-field {level=2}
Let $F \subseteq K$ be fields with $[K : F] = n$ finite, and let $G$ be a group of $n$ automorphisms of $K$ that fix every element of $F$. Show that $F = K^G$. So the results of this chapter apply to $K$, $G$ and $F$ as they are; no larger field that contains $K$, such as a normal closure, is needed.
:::

::: exercise exr:divr-no-quaternions {level=2}
Let $D = \mathbb{C}((t; \sigma))$ with complex conjugation $\sigma$, and let $Z = \mathbb{R}((s))$ with $s = t^2$ be its center. Show that $D$ contains no copy of $\mathbb{H}$: there are no $I, J \in D$ with $I^2 = J^2 = -1$ and $IJ = -JI$. Hint: use the Skolem-Noether theorem over $Z$ to take $I = i$, then show that $J = \beta t$ with $\beta \in \mathbb{C}((s))$, and compare the orders of the two sides of $J^2 = -1$.
:::

::: exercise exr:divr-square-element {level=2}
Let $F$ be a field of characteristic $\neq 2$, and let $D = (a, b)_F$ with the basis $1, i, j, ij$. Show that an element $y \in D$ with $y \notin F$ has $y^2 \in F$ exactly when $y$ is a nonzero element of $F i + F j + F ij$. Find $y^2$ for such $y$.
:::

::: exercise exr:divr-zero-divisor-search {level=2 compute=true}
Write a program for $(\mathbb{Q}(i)/\mathbb{Q}, \sigma, b)$ with complex conjugation $\sigma$, or use the functions `NewCyclic`, `Mul` and `IsZeroDivisor` in `examples/A18/cyclic`.

1. Find a zero divisor in the algebra with $b = 5$.
2. Show by search that no element $x_0 + x_1 i + (x_2 + x_3 i) u \neq 0$ with integer $x_k$ between $-2$ and $2$ is a zero divisor in the algebra with $b = 3$.
3. Explain why the search in part 2 cannot replace @ex:divr-gaussian.
:::

::: exercise exr:divr-tensor {level=3}
Let $A = (K/F, \sigma, b)$ and $A' = (K/F, \sigma, b')$ with generators $u$ and $u'$, let $G = \{1, \sigma, \dots, \sigma^{n-1}\}$, and let $R = A \otimes_F A'$. Show that $R$ is Brauer equivalent to $C = (K/F, \sigma, b b')$, in these steps.

1. Show that $\varphi : K \otimes_F K \to \prod_{\tau \in G} K$, $x \otimes y \mapsto (x \, \tau(y))_\tau$, is an isomorphism of $F$-algebras.
2. Let $e = \varphi^{-1}(1, 0, \dots, 0)$, with the $1$ at $\tau = 1$. Show that $e^2 = e$ and $(x \otimes 1) e = (1 \otimes x) e$ for $x \in K$.
3. Let $w = u \otimes u'$. Show that $w e = e w$, and that $e \, (u^i \otimes u'^j) \, e = 0$ for $i \neq j$ in $\{0, \dots, n-1\}$.
4. Show that $e R e$ is spanned over $(K \otimes 1) e$ by $e, e w, \dots, e w^{n-1}$, and that $C \to e R e$, $x \mapsto (x \otimes 1) e$, $v \mapsto e w$ is an isomorphism, where $v$ is the generator of $C$.
5. Show that $e R e \cong M_k(D)$ if $R \cong M_r(D)$, for some $k \geq 1$, and conclude.
:::

::: exercise exr:divr-finite-field {level=3}
Let $K$ be a finite field, $G$ a group of automorphisms of $K$ with $n = \lvert G \rvert$, $F = K^G$, and $c$ a factor set. Show that $(K, G, c) \cong M_n(F)$. Hint: use Wedderburn's little theorem (A6, @thm:csa-little-wedderburn).
:::

::: exercise exr:divr-reduced-norm {level=3}
Let $A = (K/F, \sigma, b)$ with $n = 3$. For $x \in A$ the map $R_x : y \mapsto y x$ is linear over $K$ for the left $K$-structure of $A$. We define the reduced norm $\operatorname{Nrd}(x)$ as the determinant of $R_x$ in the basis $1, u, u^2$ over $K$.

1. Let $x = a + p u + q u^2$ with $a, p, q \in K$. Find the matrix of $R_x$.
2. Show that $\operatorname{Nrd}(x) = N(a) + b N(p) + b^2 N(q) - b \operatorname{Tr}\bigl( a \, \sigma(p) \, \sigma^2(q) \bigr)$, so that $\operatorname{Nrd}(x) \in F$.
3. Show that $x$ is a unit exactly when $\operatorname{Nrd}(x) \neq 0$.
4. For $K = \mathbb{Q}(\theta)$ and $b = 2$, conclude that $N(a) + 2N(p) + 4N(q) = 2 \operatorname{Tr}(a \, \sigma(p) \, \sigma^2(q))$ holds only for $a = p = q = 0$.
:::

::: exercise exr:divr-lean {level=2 lean=true}
In Lean 4 with Mathlib, fill in the proof without the division ring instance of `Quaternion ℝ`. Use the norm `Quaternion.normSq`, which is multiplicative, and the fact `Quaternion.normSq_eq_zero`.

```lean
example (x y : Quaternion ℝ) (h : x * y = 0) : x = 0 ∨ y = 0 := by
  sorry
```
:::

## Talk about it

- In @thm:divr-crossed-product we never needed to know that $F$ is the fixed field of a Galois group in the sense of A5. Which step of the proof would break if $G$ were only a set of automorphisms, not a group?
- @thm:divr-norm-criterion turns a question about a noncommutative ring into a question about one field. Why is it easier to show that $2$ is not a norm than to show that every nonzero element of $A$ has an inverse?
- The algebra $\mathbb{C}((t; \sigma))$ has degree $2$ over $\mathbb{R}((t^2))$, like $\mathbb{H}$ over $\mathbb{R}$, but it does not contain $\mathbb{H}$ (@exr:divr-no-quaternions). What does this tell you about the center?
- *Teach it.* Explain to a friend why $(c u)^n = N(c) \, b$ in a cyclic algebra, and why this shows that a cyclic algebra with $b$ a norm has zero divisors.
- Project: extend `examples/A18/cyclic` to the field $\mathbb{Q}(\zeta_9 + \zeta_9^{-1})$ of degree $3$, find its automorphism, and test which of the numbers $2, 3, 5, 7$ are norms by the method of @prop:divr-degree-three.
