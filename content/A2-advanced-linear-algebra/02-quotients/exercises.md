---
title: Exercises
---

::: exercise exr:quo-cosets-r3 {level=1}
In $\mathbb{R}^3$ let $W$ be the span of $(1, 0, -1)$.

1. Is $(1, 2, 3) + W = (3, 2, 1) + W$?
2. Is $(1, 1, 1) + W = (0, 1, 0) + W$?
3. Describe the coset $(0, 1, 0) + W$ as a set of points, and say whether it is a subspace.
:::

::: exercise exr:quo-equal-cosets {level=1}
Let $W$ be a subspace of $V$, and let $u$, $v$ be vectors of $V$.

1. Show that $u + W = v + W$ exactly when $u \in v + W$.
2. Show that if the cosets $u + W$ and $v + W$ have a common vector, then they are equal.
3. Show that $v + W$ is a subspace of $V$ only when $v$ lies in $W$.
:::

::: exercise exr:quo-basis-r3 {level=1}
In $\mathbb{R}^3$ let $W$ be the span of $(1, 1, 0)$ and $(0, 1, 1)$.

1. Bring the two vectors to reduced row echelon form, and find the pivot columns.
2. Use @alg:quo-normal-form to find the normal form of $(1, 2, 3)$.
3. Give a basis of $\mathbb{R}^3/W$, and the coordinates of $(1, 2, 3) + W$ in it.
:::

::: exercise exr:quo-affine {level=1}
1. Show that the solutions of $x + 2y + z = 4$ in $\mathbb{R}^3$ form a coset $v + W$. Give $W$ and one $v$.
2. Let $A$ be an $m$ by $n$ matrix and $b$ a vector with $Ax = b$ solvable. Show that the solution set is a coset of $\ker A$, and that two right sides $b$ give the same coset only when they are equal.
:::

::: exercise exr:quo-polynomials-mod-p {level=2}
1. In $\mathbb{Q}[x]/(x^3 - 2)$, write $x^4 + x^3 + 1 + (x^3 - 2)$ in the basis of @prop:quo-polys-mod-p.
2. Over $\mathbb{F}_5$ let $p = x^2 + 2x + 3$. Find the remainder of $x^3$ modulo $p$.
3. How many elements does $\mathbb{F}_5[x]/(p)$ have?
:::

::: exercise exr:quo-induced-maps {level=2}
Let $T \colon V \to V$ be linear, and let $W$ be a subspace with $T(W) \subseteq W$.

1. Show that $\bar{T}(v + W) = T(v) + W$ is a well defined linear map on $V/W$. (Apply @thm:quo-universal to $q \circ T$.)
2. Let $T(x, y, z) = (x + y, y, 2z)$ on $\mathbb{R}^3$, and let $W$ be the span of $e_1$. Check $T(W) \subseteq W$, and find the matrix of $\bar{T}$ in the basis $e_2 + W$, $e_3 + W$.
3. Show that the condition $T(W) \subseteq W$ is needed, with $T(x, y) = (y, x)$ on $\mathbb{R}^2$ and $W$ the span of $e_1$.
:::

::: exercise exr:quo-hamming {level=2}
Let $H$ be the 3 by 7 matrix over $\mathbb{F}_2$ whose column $j$ holds the binary digits of $j$, and let $C = \ker H$ be the Hamming code.

1. Show that $H$ has rank 3, and find $\dim C$ and the number of codewords.
2. Explain with @thm:quo-first-isomorphism why two vectors lie in one coset of $C$ exactly when $H$ gives them the same value, the syndrome.
3. Show that each of the 8 cosets of $C$ contains exactly one vector with at most one entry 1.
4. A codeword is sent and one entry is flipped. Explain how the syndrome finds the flipped entry.
:::

::: exercise exr:quo-second-iso-example {level=2}
In $\mathbb{R}^4$ let $U$ be the span of $e_1, e_2, e_3$ and $W$ the span of $e_3, e_4$.

1. Find $U \cap W$ and $U + W$.
2. Give bases of $U/(U \cap W)$ and $(U + W)/W$, and the isomorphism of @thm:quo-second-isomorphism on them.
:::

::: exercise exr:quo-universal-unique {level=3}
Let $W$ be a subspace of $V$. Let $Q$ be a space with a linear map $p \colon V \to Q$ that is zero on $W$. Suppose that each linear map $T$ that is zero on $W$ is $S \circ p$ for exactly one linear $S$ on $Q$. Show that there is exactly one isomorphism $\varphi \colon V/W \to Q$ with $\varphi \circ q = p$. So the universal property fixes $V/W$ up to isomorphism.
:::

::: exercise exr:quo-alternating-proof {level=3}
Let $0 \to V_1 \xrightarrow{f_1} V_2 \xrightarrow{f_2} \cdots \xrightarrow{f_{n-1}} V_n \to 0$ be exact, with all $V_i$ finite-dimensional. Prove $\sum_{i=1}^n (-1)^i \dim V_i = 0$. (Split the sequence into short exact sequences $0 \to \ker f_i \to V_i \to \operatorname{im} f_i \to 0$.)
:::

::: exercise exr:quo-continuous-mod-zero {level=3}
Let $V$ be the space of continuous real functions on $[0, 1]$.

1. Let $W_1$ be the set of $f$ with $f(0) = f(1) = 0$. Find $\operatorname{codim} W_1$.
2. Let $W_2$ be the set of $f$ that are zero on $[0, \tfrac12]$. Show that $V/W_2$ is isomorphic to the space of continuous functions on $[0, \tfrac12]$, and so is infinite-dimensional.
:::

::: exercise exr:quo-sequences-mod-finite {level=3}
Let $V = F^{\mathbb{N}}$ be the space of all sequences over $F$, and let $W$ be the subspace of the sequences with finitely many nonzero terms. For each prime $\ell$, let $a_\ell$ be the sequence with $1$ at the multiples of $\ell$ and $0$ elsewhere. Show that the cosets $a_\ell + W$ are independent in $V/W$, so that $V/W$ is infinite-dimensional.
:::

::: exercise exr:quo-correspondence-count {level=3}
Let $U$ be a subspace of dimension $k$ of $\mathbb{F}_q^n$. Use @thm:quo-correspondence to show that the number of subspaces of dimension $m$ that contain $U$ is the number of subspaces of dimension $m - k$ in $\mathbb{F}_q^{n-k}$. Find the number for $q = 2$, $n = 4$, $k = 1$ and $m = 2$, with @prop:fld-count-subspaces.
:::

::: exercise exr:quo-cardinal-dimension {level=4 source=roman2008}
Let $W$ be a subspace of any vector space $V$.

1. Show $\dim V = \dim W + \dim V/W$ as cardinals.
2. Deduce that a subspace of finite codimension in an infinite-dimensional space has the same dimension as the space.
3. Give a subspace $W$ of $\mathbb{R}[x]$ with $\dim W = \dim V/W$.
:::

::: exercise exr:quo-modules {level=4 source=noether1927}
A module over a commutative ring $R$ satisfies the rules of a vector space, with scalars from $R$, which may have no inverses. An example is an abelian group, with $R = \mathbb{Z}$. Go through the proofs of this chapter for modules. Show that the cosets, the quotient, @thm:quo-universal and the three isomorphism theorems carry over. Show that @thm:quo-dimension and @prop:quo-split do not, with the module $\mathbb{Z}$ and its submodule $2\mathbb{Z}$.
:::

::: exercise exr:quo-normal-form-compute {level=2 compute=true}
In $\mathbb{F}_5^4$ let $W$ be the span of $(1, 2, 3, 4)$ and $(0, 1, 1, 1)$. Use `examples/A2/quotient` or your own program to sort the 625 vectors of $\mathbb{F}_5^4$ by their normal forms. Count the cosets and their sizes, and check that the count agrees with @thm:quo-dimension.
:::

::: exercise exr:quo-lean-first-iso {level=2 lean=true}
In Lean with Mathlib, `f.quotKerEquivRange` is the isomorphism of @thm:quo-first-isomorphism for a linear map `f`, and `Submodule.finrank_quotient_add_finrank` is the formula @eq:quo-dimension. Use them to state and prove the following, for a field `K` and spaces `V`, `W` over it.

1. `V ⧸ LinearMap.ker f` is isomorphic to `LinearMap.range f`.
2. The isomorphism sends the class of `v` to `f v`.
3. If `V` is finite-dimensional and `U` is a subspace, then `finrank K (V ⧸ U) + finrank K U = finrank K V`.
:::

::: lean exr:quo-lean-first-iso
:::
