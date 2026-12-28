---
title: Exercises
---

::: exercise exr:exsq-z3-exact {level=1}
Show that $0 \to \mathbb{Z} \xrightarrow{f} \mathbb{Z} \xrightarrow{g} \mathbb{Z}/3 \to 0$, with $f(n) = 3n$ and $g(n) = n \bmod 3$, is exact at each of its three places. Is it split?
:::

::: exercise exr:exsq-ker-coker {level=1}
Let $A = \begin{pmatrix} 2 & 4 \\ 6 & 8 \end{pmatrix}$ act on $\mathbb{Z}^2$.

1. Find $\ker A$.
2. Find the Smith normal form of $A$ and the cokernel $\mathbb{Z}^2 / A\mathbb{Z}^2$.
3. Compare the order of the cokernel with $\det A$.
:::

::: exercise exr:exsq-alternating {level=1}
Let $0 \to V_1 \to V_2 \to \cdots \to V_n \to 0$ be an exact sequence of vector spaces of finite dimension. Cut it into short exact sequences as in @sec:exsq-diagrams, and show that $\sum_i (-1)^i \dim V_i = 0$.
:::

::: exercise exr:exsq-commute {level=1}
Let both rows of a diagram be $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2 \to 0$, and let the vertical maps be $a(x) = \alpha x$ and $b(x) = \beta x$ on $\mathbb{Z}$, and some $c: \mathbb{Z}/2 \to \mathbb{Z}/2$. For which $\alpha$, $\beta$ and $c$ does the diagram commute?
:::

::: exercise exr:exsq-homology-small {level=1}
Find the homology of the complex $0 \to \mathbb{Z}^2 \xrightarrow{d_1} \mathbb{Z}^2 \to 0$ with $d_1 = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$, with $C_1 = C_0 = \mathbb{Z}^2$.
:::

::: exercise exr:exsq-not-split {level=2}
Let $k$ be a field, and let $x$ act on $k$ by $0$. Show that $0 \to k \xrightarrow{f} k[x]/(x^2) \xrightarrow{g} k \to 0$, with $f(a) = ax$ and $g(p) = p(0)$, is a short exact sequence of $k[x]$-modules that does not split. Does it split as a sequence of $k$-modules?
:::

::: exercise exr:exsq-extension-pq {level=2}
Let $p \neq q$ be primes. Show that every extension of $\mathbb{Z}/q$ by $\mathbb{Z}/p$ splits. (Hint: choose $e$ over $1$, write $qe = f(c)$, and correct $e$ by $f(a)$ with $qa = -c$ in $\mathbb{Z}/p$.) Compare with @prop:exsq-zp-extensions.
:::

::: exercise exr:exsq-snake-three {level=2}
Apply the snake lemma to multiplication by $3$ on $0 \to \mathbb{Z} \xrightarrow{6} \mathbb{Z} \to \mathbb{Z}/6 \to 0$. Find the six terms, the kernel of $c$ on $\mathbb{Z}/6$, and $\delta(2)$ by the four steps of @sec:exsq-snake.
:::

::: exercise exr:exsq-index-matrix {level=2}
Find the kernel, the cokernel and the index of $A = \begin{pmatrix} 2 & 1 \\ 0 & 3 \end{pmatrix}$ on $\mathbb{Z}^2$.
:::

::: exercise exr:exsq-four-lemma {level=2}
Take the diagram of @thm:exsq-five.

1. Show that part 1 holds with $A_5$, $B_5$ and $\varepsilon$ removed: if the rows of four are exact, $\alpha$ is onto and $\beta$ and $\delta$ are one to one, then $\gamma$ is one to one.
2. State the twin result for part 2, with the first column removed.
3. Take the top row $0 \to \mathbb{Z} \xrightarrow{1} \mathbb{Z} \to 0$ and the bottom row $\mathbb{Z} \xrightarrow{1} \mathbb{Z} \xrightarrow{0} \mathbb{Z} \xrightarrow{1} \mathbb{Z}$, with $\beta = 1$. Show that the commutative diagram forces $\gamma = 0$. Which condition of part 1 fails?
:::

::: exercise exr:exsq-compute-homology {level=2 compute=true}
A torus can be built from one vertex, three edges and two triangles, and a projective plane from two vertices, three edges and two faces. Their boundary matrices are
$$ \begin{aligned} \text{torus: } d_1 &= \begin{pmatrix} 0 & 0 & 0 \end{pmatrix}, \; d_2 = \begin{pmatrix} 1 & 1 \\ 1 & 1 \\ -1 & -1 \end{pmatrix}; \\ \text{plane: } d_1 &= \begin{pmatrix} -1 & 1 & 0 \\ 1 & -1 & 0 \end{pmatrix}, \; d_2 = \begin{pmatrix} 1 & 1 \\ 1 & 1 \\ -1 & 1 \end{pmatrix}. \end{aligned} $$
Check that $d_1 d_2 = 0$, and find $H_0$, $H_1$ and $H_2$ of each complex by @prop:exsq-homology-smith. Then write a program, or use `examples/A6/exact`, that computes the homology of any such complex, and check your answers.
:::

::: exercise exr:exsq-lean-exact {level=2 lean=true}
In Mathlib, `Function.Exact f g` says that the range of `f` is the set of elements that `g` sends to $0$. Prove that multiplication by $3$ followed by the reduction $\mathbb{Z} \to \mathbb{Z}/3$ is exact at the middle.

```lean
example : Function.Exact (fun n : ℤ => 3 * n) (fun n : ℤ => (n : ZMod 3)) := by
  sorry
```

(Hint: `ZMod.intCast_zmod_eq_zero_iff_dvd` turns `(n : ZMod 3) = 0` into `(3 : ℤ) ∣ n`.)
:::

::: exercise exr:exsq-five-onto {level=3}
Prove part 2 of @thm:exsq-five: if $\beta$ and $\delta$ are onto and $\varepsilon$ is one to one, then $\gamma$ is onto. Start from $u \in B_3$ and $g_3(u) = \delta(v)$, and draw each step of your chase on a copy of @fig:exsq-five-chase.
:::

::: exercise exr:exsq-snake-ends {level=3}
Finish the proof of @thm:exsq-snake. Show that @eq:exsq-snake is exact at $\ker b$ and at $\operatorname{coker} b$, that $\ker a \to \ker b$ is one to one when $f$ is, and that $\operatorname{coker} b \to \operatorname{coker} c$ is onto when $g'$ is.
:::

::: exercise exr:exsq-extensions-z4 {level=3}
Classify the extensions $0 \to \mathbb{Z}/2 \to E \to \mathbb{Z}/4 \to 0$ up to equivalence. (Hint: choose $e$ over $1$ and write $4e = f(c)$, as in the proof of @prop:exsq-zp-extensions.) How many classes are there, and which modules $E$ occur?
:::

::: exercise exr:exsq-index-det {level=3}
Let $A$ be an $n \times n$ integer matrix with $\det A \neq 0$.

1. Show that $A$ is one to one on $\mathbb{Z}^n$ and that $|\mathbb{Z}^n / A\mathbb{Z}^n| = |\det A|$. (Hint: use the Smith normal form $PAQ = D$.)
2. Deduce that $i(A) = |\det A|$.
3. Use @thm:exsq-index-product to prove $|\det AB| = |\det A| \, |\det B|$ for such matrices.
:::

::: exercise exr:exsq-three-by-three {level=4 source=maclane1963}
Take a commutative diagram of nine modules $A_j$, $B_j$, $C_j$ for $j = 1, 2, 3$, in three rows $A$, $B$ and $C$, where each column $0 \to A_j \to B_j \to C_j \to 0$ is short exact.

1. Suppose that the rows $B$ and $C$ are short exact. Apply the snake lemma to the map from row $B$ to row $C$ given by the columns, and show that the row $0 \to A_1 \to A_2 \to A_3 \to 0$ is exact. Check that the maps of the snake sequence are the maps of row $A$.
2. Suppose that the rows $A$ and $B$ are short exact. Show by a chase that row $C$ is short exact.
:::

::: exercise exr:exsq-mod-two {level=4 source=cartaneilenberg1956}
Let $C$ be a complex of free $\mathbb{Z}$-modules, and for an abelian group $M$ let $M[2]$ be the set of $m \in M$ with $2m = 0$.

1. Show that $0 \to C \xrightarrow{2} C \to C / 2C \to 0$ is a short exact sequence of complexes.
2. Use @thm:exsq-long-exact to get the exact sequences $0 \to H_k(C) / 2H_k(C) \to H_k(C/2C) \to H_{k-1}(C)[2] \to 0$.
3. For the projective plane of @exr:exsq-compute-homology, deduce that $H_0$, $H_1$ and $H_2$ of $C/2C$ each have dimension $1$ over $\mathbb{F}_2$. Check this from the ranks of $d_1$ and $d_2$ modulo $2$.
:::
