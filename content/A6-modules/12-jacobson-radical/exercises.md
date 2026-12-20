---
title: Exercises
---

::: exercise exr:jrad-z360 {level=1}
Let $R = \mathbb{Z}/360$.

1. Find $J(R)$, its number of elements, and the least $m$ with $J(R)^m = 0$.
2. Write $R/J(R)$ as a product of fields.
:::

::: exercise exr:jrad-kx3 {level=1}
1. Find the radical of $k[x]/(x^3)$ and its powers.
2. Find the radical of $k[x]/(x^3 - x)$. The answer depends on the characteristic of $k$.
:::

::: exercise exr:jrad-one-minus {level=1}
1. Let $x = \begin{bmatrix} 0 & 1 & 2 \\ 0 & 0 & 3 \\ 0 & 0 & 0 \end{bmatrix}$ over $\mathbb{Q}$. Find $(1 - x)^{-1}$ with the geometric series, and check the product.
2. Let $u$ be a unit and $x$ a nilpotent element with $ux = xu$. Show that $u + x$ is a unit.
3. Show that part 2 fails without $ux = xu$: take $u = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ and $x = -E_{12}$ in $M_2(\mathbb{Q})$.
:::

::: exercise exr:jrad-which {level=1}
Find the Jacobson radical of $\mathbb{Q}[x]$, of $\mathbb{Z}[x]$, of $k[[x]] \times k$ and of $M_2(\mathbb{F}_2)$.
:::

::: exercise exr:jrad-product {level=2}
1. Show that $J(R \times S) = J(R) \times J(S)$.
2. Use part 1 and $\mathbb{Z}/72 \cong \mathbb{Z}/8 \times \mathbb{Z}/9$ to find $J(\mathbb{Z}/72)$ once more.
:::

::: exercise exr:jrad-matrix {level=2}
1. Show that $J(M_n(R)) = M_n(J(R))$. (Hint: for $A \in M_n(J(R))$, clear the first row and column of $1 - A$ by row and column operations. For the other inclusion, look at $E_{1i} X E_{j1}$.)
2. Find $J(M_2(\mathbb{Z}/4))$ and $J(M_2(k[[x]]))$.
:::

::: exercise exr:jrad-odd-denominators {level=2}
Let $R$ be the ring of fractions $a/b$ with $\gcd(b, 6) = 1$.

1. Find the units and the maximal ideals of $R$, and show that $J(R) = 6R$ and $R/J(R) \cong \mathbb{Z}/6$.
2. Show that $R$ is not local. Compare $J(R)$ with $J(\mathbb{Z})$, for the subring $\mathbb{Z} \subset R$.
:::

::: exercise exr:jrad-kxy {level=2}
Let $R = k[[x, y]]$ and $\mathfrak{m} = (x, y)$.

1. Show that every minimal generating set of $\mathfrak{m}$ has two elements, so $\mathfrak{m}$ is not principal.
2. Show that $x + y^2$ and $y + x^3$ generate $\mathfrak{m}$.
3. Is $\{x, y, x + y\}$ a minimal generating set? Which of its subsets with two elements generate $\mathfrak{m}$?
:::

::: exercise exr:jrad-nakayama-fails {level=2}
1. Make $M = \mathbb{Z}(p^\infty)$ a module over $R = \mathbb{Z}_{(p)}$, and show that $J(R)M = M$ with $M \neq 0$. Which condition of @thm:jrad-nakayama fails?
2. Let $I$ be a left ideal of a ring $R$ such that $IM = M$ implies $M = 0$ for each finitely generated left module $M$. Show that $I \subseteq J(R)$.
:::

::: exercise exr:jrad-lift-z {level=2}
1. In $\mathbb{Z}/100$ with $N = (10)$, lift the idempotents $5$ and $6$ of $\mathbb{Z}/10$ with @alg:jrad-lift. Show that the two lifts are orthogonal and add up to $1$, and match them with $\mathbb{Z}/100 \cong \mathbb{Z}/4 \times \mathbb{Z}/25$.
2. In $\mathbb{Z}/1000$, lift the idempotent $5$ of $\mathbb{Z}/10$. Before you compute, bound the number of steps with the powers of $5^2 - 5$.
:::

::: exercise exr:jrad-klein {level=3}
Let $R = \mathbb{F}_2[C_4]$ and $R' = \mathbb{F}_2[C_2 \times C_2]$, where $C_2 \times C_2 = \{1, g, h, gh\}$.

1. Let $a = 1 + g$ and $b = 1 + h$. Show that $R'$ is local, with $J(R')$ spanned by $a$, $b$ and $ab$, that $J(R')^2 = \mathbb{F}_2 ab$ and that $J(R')^3 = 0$.
2. Count the ideals of $R$ and of $R'$, counting $0$ and the whole ring. Deduce that $R \not\cong R'$, although both have dimension $4$ and one simple module.
:::

::: exercise exr:jrad-commutative-artinian {level=3}
1. Show that a commutative Artinian ring is a finite product of local rings. (Hint: lift the idempotents of $R/J(R)$.)
2. Write $R = k[x]/(x^2(x - 1))$ as a product of local rings. Start from the idempotent $x$ of $R/J(R)$, and lift it with one step of @alg:jrad-lift.
:::

::: exercise exr:jrad-lift-conjugate {level=3}
1. Let $R$ be commutative, $N$ a nil ideal, and $e$, $f$ idempotents with $e - f \in N$. Show that $e = f$. (Hint: compute $(e - f)^3$.)
2. Show that the idempotents $E_{11} + bE_{12}$ of $T_2(k)$ are conjugate to $E_{11}$.
3. Let $e$, $f$ be idempotents of any ring $R$ with $e - f \in J(R)$. Show that $u = ef + (1 - e)(1 - f)$ is a unit with $eu = uf$, and deduce $Re \cong Rf$.
:::

::: exercise exr:jrad-triangular-ring {level=3}
1. Let $R$ be any ring. Show that $J(T_2(R))$ is the set of matrices $\begin{bmatrix} a & b \\ 0 & c \end{bmatrix}$ with $a, c \in J(R)$.
2. Find $J(T_2(\mathbb{Z}))$ and $J(T_2(\mathbb{Z}/4))$, and the least $m$ with $J(T_2(\mathbb{Z}/4))^m = 0$.
:::

::: exercise exr:jrad-jacobson1945 {level=4 source=jacobson1945}
The radical of [@jacobson1945] is defined in rings that need not have a $1$. It uses the operation $x \circ y = x + y - xy$.

1. Show that $\circ$ is associative with neutral element $0$, and that $1 - x \circ y = (1 - x)(1 - y)$ in a ring with $1$.
2. Call $x$ left quasi-regular when $y \circ x = 0$ for some $y$. In a ring with $1$, show that this holds exactly when $1 - x$ has a left inverse. Deduce that $J(R)$ is the largest left ideal whose elements are all left quasi-regular.
3. In the ring $2\mathbb{Z}$, which has no $1$, find the elements $x$ with $y \circ x = 0$ for some $y \in 2\mathbb{Z}$. Show that the largest ideal of such elements is $0$.
:::

::: exercise exr:jrad-hopkins1939 {level=4 source=hopkins1939}
Hopkins also studied rings that need not have a $1$. This exercise shows that @thm:jrad-hopkins-levitzki needs the $1$.

1. Give $\mathbb{Z}(p^\infty)$ the product $ab = 0$. Show that this is a ring without $1$ that is left Artinian and not left Noetherian.
2. On $R' = \mathbb{Z} \times \mathbb{Z}(p^\infty)$ define $(m, a)(n, b) = (mn, mb + na)$. Show that $R'$ is a ring with $1$, and that $0 \times \mathbb{Z}(p^\infty)$ is an ideal with square $0$. Show that $R'$ is neither left Artinian nor left Noetherian.
3. Let $R$ be a left Artinian ring with $1$. Show that $R$ has no left ideal $I \cong \mathbb{Z}(p^\infty)$ of which each subgroup is a left ideal.
:::

::: exercise exr:jrad-compute {level=2 compute=true}
Use `CyclicFp`, `GroupFp`, `RadicalFp` and `LayersFp` of `examples/A6/radical`, or a program of your own that follows @alg:jrad-radical.

1. List the dimensions of the layers $J^i/J^{i+1}$ of $\mathbb{F}_p[C_n]$ for $p = 2$ and $n \leq 12$, for $p = 3$ and $n \leq 7$, and for $p = 5$ and $n \leq 5$. Compare them with @prop:jrad-group-algebra.
2. For which $n \leq 12$ has the radical series of $\mathbb{F}_2[C_n]$ exactly two layers?
3. Find the layers of $\mathbb{F}_2[C_2 \times C_2]$, $\mathbb{F}_3[C_2 \times C_2]$, $\mathbb{F}_2[S_3]$ and $\mathbb{F}_3[S_3]$.
:::

::: exercise exr:jrad-lean {level=2 lean=true}
In Mathlib, `IsNilpotent x` says that $x^m = 0$ for some $m$. Show that $1 - x$ is a unit when $x$ is nilpotent, as in part 1 of @prop:jrad-unit-criterion.

```lean
example {R : Type*} [Ring R] {x : R} (hx : IsNilpotent x) : IsUnit (1 - x) := by
  sorry
```
:::
