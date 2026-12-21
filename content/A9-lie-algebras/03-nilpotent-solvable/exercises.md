---
title: Exercises
---

::: exercise exr:nsol-derived-b3 {level=1}
Find a basis of each term of the derived series of $\mathfrak{b}_3$. Check that the dimensions are $6, 3, 1, 0$, as in @ex:nsol-b3-derived. Which terms are abelian?
:::

::: exercise exr:nsol-lower-central-n4 {level=1}
Find a basis of each term of the lower central series of $\mathfrak{n}_4$, and check that the dimensions are $6, 3, 1, 0$. Then find the derived series of $\mathfrak{n}_4$ and compare.
:::

::: exercise exr:nsol-b2 {level=1}
Let $L = \mathfrak{b}_2$, with basis $E_{11}, E_{12}, E_{22}$.

1. Find the derived series and the lower central series of $L$. Conclude that $L$ is solvable and not nilpotent.
2. Find the matrix of $\operatorname{ad} E_{11}$ in this basis. Is $E_{11}$ ad-nilpotent? Explain how this agrees with @thm:nsol-engel.
:::

::: exercise exr:nsol-ad-h {level=1}
In $\mathfrak{sl}_2$ with the basis $e, h, f$, write the matrices of $\operatorname{ad} e$, $\operatorname{ad} h$ and $\operatorname{ad} f$. Which of $e$, $h$ and $f$ are ad-nilpotent? Use @thm:nsol-engel to show again that $\mathfrak{sl}_2$ is not nilpotent when $k$ has characteristic $0$.
:::

::: exercise exr:nsol-solvable-closed {level=2}
This exercise is the analogue of @prop:nsol-solvable-closed for nilpotent algebras. Let $L$ be a Lie algebra.

1. Show that $K^i \subseteq L^i$ for a subalgebra $K$, and that $\pi(L^i) = \pi(L)^i$ for a homomorphism $\pi$. Conclude that subalgebras and quotients of a nilpotent algebra are nilpotent.
2. Show that part 3 of @prop:nsol-solvable-closed fails for nilpotent algebras: in $\mathfrak{b}_2$, the ideal $J = kE_{12}$ and the quotient $\mathfrak{b}_2/J$ are nilpotent.
3. Let $L = \mathfrak{b}_2$. Find all ideals $J$ of $L$ with $J \subseteq Z(L)$. Check that $L/J$ is not nilpotent for each of them, as @prop:nsol-center requires.
:::

::: exercise exr:nsol-center {level=2}
1. Show that $Z(\mathfrak{n}_n) = kE_{1n}$ for $n \ge 2$.
2. Show that $Z(\mathfrak{b}_n) = kI$ for $n \ge 2$.
3. Show that the converse of part 1 of @prop:nsol-center fails: find a Lie algebra $L$ with $Z(L) \ne 0$ that is not nilpotent.
4. Show that the last nonzero term of the lower central series of $\mathfrak{n}_n$ is $Z(\mathfrak{n}_n)$. Show that this fails for $\mathfrak{n}_3 \oplus k$, the sum of $\mathfrak{n}_3$ and a central line.
:::

::: exercise exr:nsol-ad-of-nilpotent {level=2}
@lem:nsol-ad-of-nilpotent shows that $(\operatorname{ad} x)^{2n-1} = 0$ when $x$ is an $n \times n$ matrix with $x^n = 0$. This exercise shows that the exponent $2n - 1$ cannot be made smaller.

1. Let $x = E_{12} + E_{23}$ in $\mathfrak{gl}_3$ over $\mathbb{Q}$. Show that $(\operatorname{ad} x)^4 E_{31} = 6E_{13}$. Conclude that the least $k$ with $(\operatorname{ad} x)^k = 0$ is $5$.
2. Let $x$ be the $n \times n$ matrix with $1$ in the places $(i, i+1)$ and $0$ elsewhere. Show that $(\operatorname{ad} x)^{2n-2} E_{n1} = (-1)^{n-1} \binom{2n-2}{n-1} E_{1n}$.
:::

::: exercise exr:nsol-sl2-nilpotent-basis {level=2}
Let $k$ have characteristic $0$. Let $h_i = E_{ii} - E_{i+1,i+1}$ in $\mathfrak{sl}_n$, for $1 \le i \le n - 1$.

1. Show that the matrices $E_{ij}$ with $i \ne j$, together with the matrices $h_i + E_{i,i+1} - E_{i+1,i}$, form a basis of $\mathfrak{sl}_n$ that consists of nilpotent matrices. For $n = 2$ this is the basis $e, f, h + e - f$ of @ex:nsol-sl2-nilpotent-basis.
2. Show that $\mathfrak{sl}_n$ is not nilpotent for $n \ge 2$, and find an element of it that is not ad-nilpotent.
3. Show that $\mathfrak{gl}_n$ has no basis of nilpotent matrices.
:::

::: exercise exr:nsol-irreducible-one {level=2}
Let $k = \mathbb{C}$ and $L = \mathfrak{b}_2$.

1. Let $V$ be a module of dimension $1$ over $L$. Show that $E_{12}$ acts on $V$ as $0$. Show that each pair of numbers $(a, b)$ gives such a module, with $E_{11}$ acting as $a$ and $E_{22}$ acting as $b$.
2. Use @cor:nsol-irreducible-one to show that each irreducible module of finite dimension is one of these.
3. Show that the natural module $\mathbb{C}^2$ is not irreducible, and that it is not a direct sum of two submodules of dimension $1$.
:::

::: exercise exr:nsol-dim-three-series {level=2}
For each algebra in the list of @prop:nsol-dim-three, find the dimensions of the derived series, of the lower central series and of the center. Which of the algebras are solvable, and which are nilpotent?
:::

::: exercise exr:nsol-compute-series {level=2 compute=true}
Use the Go functions `DerivedSeries`, `LowerCentralSeries`, `Borel` and `StrictUpper` of @alg:nsol-derived-series and @alg:nsol-lower-central. Find the dimensions of the two series of $\mathfrak{b}_n$ and of $\mathfrak{n}_n$ for $n = 3, 4, 5, 6$. Check the table of @fig:nsol-series-table. Here the derived length of $L$ is the least $d$ with $L^{(d)} = 0$, and the lower central length is the least $c$ with $L^c = 0$. For which $n$ is the derived length of $\mathfrak{n}_n$ smaller than its lower central length?
:::

::: exercise exr:nsol-lean {level=2 lean=true}
In Mathlib, `LieAlgebra.ad K L x` is the map $\operatorname{ad} x$, and `LieRing.IsNilpotent L` says that $L$ is nilpotent. Prove the hard direction of @thm:nsol-engel in this form with `LieAlgebra.isNilpotent_iff_forall`.

```lean
import Mathlib

example (K L : Type*) [Field K] [LieRing L] [LieAlgebra K L] [FiniteDimensional K L]
    (h : ∀ x : L, IsNilpotent (LieAlgebra.ad K L x)) : LieRing.IsNilpotent L := by
  sorry
```
:::

::: exercise exr:nsol-engel-common {level=3}
This exercise gives a second proof of @thm:nsol-engel-common, by a chain of subalgebras. Let $L \subseteq \mathfrak{gl}(V)$ be a Lie algebra of nilpotent maps, with $V \ne 0$, and use induction on $\dim L$.

1. Let $K$ be a subalgebra with $K \ne L$. Show that some $y \in L$ with $y \notin K$ has $[y, K] \subseteq K$. Hint: apply the theorem to the image of $K$ in $\mathfrak{gl}(L/K)$.
2. Build subalgebras $0 = K_0 \subset K_1 \subset \dots \subset K_m = L$ with $\dim K_i = i$ and each $K_i$ an ideal of $K_{i+1}$.
3. Let $W_i$ be the set of $v \in V$ with $av = 0$ for all $a \in K_i$. Show that $W_i \ne 0$ for every $i$.
:::

::: exercise exr:nsol-invariance {level=3}
Let $k$ be algebraically closed of characteristic $p > 0$, and let $V$ have dimension $n < p$.

1. Show that @lem:nsol-invariance holds for every subalgebra $L$ of $\mathfrak{gl}(V)$.
2. Show that every solvable subalgebra of $\mathfrak{gl}(V)$ has a common eigenvector, as in @thm:nsol-lie.
3. Use @prop:nsol-char-p to show that the hypothesis $n < p$ cannot be replaced by $n \le p$.
:::

::: exercise exr:nsol-char-p {level=3}
Let $k$ have characteristic $p > 0$, and let $x$ and $y$ be the maps of $k^p$ in @prop:nsol-char-p.

1. For $p = 5$, find all eigenvectors of $x$ and all eigenvectors of $y$ over $\mathbb{F}_5$. Check that none is common.
2. Show that $k^p$ is an irreducible module over the span $L$ of $x$ and $y$. So the conclusion of @cor:nsol-irreducible-one fails in characteristic $p$.
3. Now let $x, y \in \mathfrak{gl}_n(\mathbb{C})$ with $[y, x] = x$. Show that $[y, x^j] = jx^j$ and that $\operatorname{tr}(x^j) = 0$ for all $j \ge 1$. Deduce that $x$ is nilpotent. Why does this argument fail for the map $x$ of part 2?
:::

::: exercise exr:nsol-no-abelian {level=3}
Let $L \ne 0$ be a Lie algebra of finite dimension.

1. Show that $L$ is semisimple if and only if it has no nonzero nilpotent ideal.
2. In $\mathfrak{b}_2$, show that $N = kE_{12} + kI$ is a nilpotent ideal, and that every nilpotent ideal of $\mathfrak{b}_2$ lies in $N$. Compare $N$ with $\operatorname{Rad} \mathfrak{b}_2$.
:::

::: exercise exr:nsol-weakly-closed {level=4 source=jacobson1962}
Let $V$ be a vector space of finite dimension over $k$. A set $W$ of linear maps of $V$ is weakly closed when for all $a, b \in W$ there is $\gamma \in k$ with $ab + \gamma ba \in W$. For a set $S$ of maps, let $S^*$ be the set of all sums of products $s_1 s_2 \cdots s_r$ with $r \ge 1$ and each $s_i \in S$. Prove Jacobson's theorem: if $W$ is weakly closed and every element of $W$ is nilpotent, then $(W^*)^N = 0$ for some $N$. That is, every product of $N$ elements of $W^*$ is $0$. Deduce @thm:nsol-engel-common and @thm:nsol-engel.
:::

::: exercise exr:nsol-vector-fields {level=4 source=hawkins2000}
A polynomial vector field on the line is $p\,\partial$, with $p \in \mathbb{C}[x]$ and $\partial = d/dx$. The bracket is $[p\,\partial, q\,\partial] = (pq' - p'q)\,\partial$.

1. Show that this bracket makes the vector fields a Lie algebra of infinite dimension.
2. Show that $e = \partial$, $h = -2x\,\partial$ and $f = -x^2\,\partial$ span a copy of $\mathfrak{sl}_2$.
3. Prove Lie's result: every subalgebra of finite dimension has dimension at most $3$. Hint: look at the degrees of the polynomials $p$ in a subalgebra.
:::
