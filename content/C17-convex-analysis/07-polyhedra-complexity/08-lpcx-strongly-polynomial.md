---
title: What is open and what is claimed
---

Take the system $2^k x \ge 1$, $2^k x \le 2$ in one unknown, with the solution set $[2^{-k}, 2^{1-k}]$. In dimension $1$ the ellipsoid method halves an interval at each step. Start it with $[-1, 1]$. The center $0$ violates the first row, so the method keeps $[0, 1]$. The centers $2^{-j}$ with $j < k - 1$ violate the second row, so the method keeps $[0, 2^{-j}]$. For $k \ge 2$ the first center in the solution set is $2^{1-k}$, after $k - 1$ cuts. The system has $m = 2$ rows and $n = 1$ unknown for each $k$, but the number of steps grows with $k$.

## Strongly polynomial methods

An algorithm is strongly polynomial under two conditions [@grotschellovaszschrijver1988, Section 1.3]. It needs polynomial space, and its count of arithmetic operations is bounded by a polynomial in the number of input numbers. The arithmetic operations are additions, subtractions, multiplications, divisions and comparisons. For a linear program with $A \in \mathbb{Q}^{m \times n}$ the input has $m n + m + n$ numbers, so the bound must be a polynomial in $m$ and $n$. Santos describes such algorithms as polynomial both in the bit model and in the model of computation with real numbers [@santos2012, Section 1].

The example above shows that the ellipsoid method is not strongly polynomial. The number of its steps in @thm:lpcx-khachiyan depends on the bit size $L$, and the example shows that this is not a weakness of the proof. The simplex method with Dantzig's rule is not polynomial at all: on the cube of Klee and Minty it makes $2^n - 1$ pivots (@prop:lpsx-klee-minty, [@klee1972]).

Problem 9 of Smale asks for an algorithm on a real number machine that decides whether $A x \ge b$ has a solution, in polynomially many arithmetic operations [@smale1998]. He names the search for a strongly polynomial algorithm over $\mathbb{Q}$ as a similar problem. Take a pivot rule for the simplex method that always needs a polynomial number of pivots. If each pivot is found in strongly polynomial time, the rule gives a strongly polynomial algorithm. Such a rule exists only if $\Delta(d, n)$ is at most a polynomial in $n$. The reason is this. By @prop:lpcx-simple there is a simple polyhedron $P$ with at most $n$ facets and vertices $u$ and $w$ with $\delta(u, w) = \Delta(d, n)$. Put $c = \sum_{i \in I(w)} a_i$, so $w$ is the only maximizer of $c^{\mathsf T} x$ on $P$ (proof of @lem:lpcx-connected). Each pivot from a vertex of a simple polyhedron moves along an edge. So each pivot rule that starts at $u$ makes at least $\delta(u, w)$ pivots. For polytopes, the claim that a polynomial in $n$ bounds the diameter is the polynomial Hirsch conjecture [@santos2012, Conjecture 1.3]. The best bound that this chapter proves is the quasi-polynomial bound of @thm:lpcx-diameter.

## Two theorems that are stated

For some matrices there is a strongly polynomial method.

::: theorem thm:lpcx-tardos (Tardos, stated) {lean="none: stated without proof"}
There is a polynomial time algorithm that, for each $A \in \mathbb{Q}^{m \times n}$, $b \in \mathbb{Q}^m$ and $c \in \mathbb{Q}^n$, solves the linear program $\max \{ c^{\mathsf T} x : A x \le b \}$. The number of its elementary arithmetic operations is bounded by a polynomial in $\operatorname{size}(A)$. The algorithm finds an optimal vertex if one exists.
:::

This is stated from [@grotschellovaszschrijver1988, Theorem 6.6.3], where the size of $A$ is its encoding length, and it is not proved here. It is due to Tardos [@tardos1986]. The size of $b$ and $c$ does not enter the count of operations.

::: example ex:lpcx-network (Matrices with entries 0 and ±1)
Let each entry of $A$ be $0$, $1$ or $-1$. By @def:lpcx-bit-size each entry has size at most $3$, so $\operatorname{size}(A) \le m n + 3 m n = 4 m n$. So @thm:lpcx-tardos bounds the count of operations by a polynomial in $m$ and $n$. A flow problem in a network has such a matrix. Its rows of conservation come from the incidence matrix of the directed graph and its negative, with $-1$ and $1$ at the tail and the head of each arc. Its rows of capacity are $\pm e_j^{\mathsf T}$. So these linear programs are solved in strongly polynomial time, whatever the costs and capacities are.
:::

For the matrix $\begin{pmatrix} 2^k & -2^k \end{pmatrix}^{\mathsf T}$ of the opening example, $\operatorname{size}(A)$ grows with $k$. So @thm:lpcx-tardos does not give a bound in $m$ and $n$ for it, and for general $A$ it does not give a strongly polynomial algorithm.

The next theorem shows that the bad cases of the simplex method are rare in a precise sense. In **smoothed analysis** one perturbs the data of a worst case by small random noise and bounds the expected cost.

::: theorem thm:lpcx-smoothed (Spielman and Teng, stated) {lean="none: stated without proof"}
There are a polynomial $p$ and a number $\sigma_0 > 0$ with the following property. Let $n > d \ge 3$, $\bar A \in \mathbb{R}^{n \times d}$, $\bar y \in \mathbb{R}^n$, $z \in \mathbb{R}^d$ and $\sigma > 0$. Let $A$ and $y$ arise from $\bar A$ and $\bar y$ when we add to each entry an independent Gaussian number with mean $0$ and standard deviation $\sigma \max_i \lVert (\bar y_i, \bar a_i) \rVert$. Let $C$ be the number of steps of the two-phase shadow-vertex simplex method on $\max \{ z^{\mathsf T} x : A x \le y \}$. Then
$$ \mathbb{E}[C] \le \min \Bigl( p\bigl(d, n, 1/\min(\sigma, \sigma_0)\bigr), \ \binom{n}{d} + \binom{n}{d + 1} + 2 \Bigr) . $$
:::

This is stated from Theorem 5.0.1 of the arXiv version of [@spielman2004], and it is not proved here. In this theorem $n$ counts rows and $d$ counts unknowns, as in the source.

The theorem does not bound the worst case. On the cube of Klee and Minty with Dantzig's rule the count is exponential, and @thm:lpcx-smoothed says nothing about this rule.

## Two preprints

On 24 November 2026 OpenAI posted a preprint that claims a strongly polynomial algorithm for linear programming [@openai2026stronglp]. It is a preprint that no referee has checked, and we do not judge its proof.

On the same date OpenAI posted a preprint that claims bounded simple polytopes with rational data whose diameter grows faster than each power of the number of facets [@openai2026diameter]. It is a preprint that no referee has checked, and we do not judge its proof. If the claim is correct, then the polynomial Hirsch conjecture fails, and by the argument above each pivot rule needs more than polynomially many pivots from some start.

::: check chk:lpcx-strongly-polynomial
1. In the opening example, how many cuts does the method make for $k = 10$?
2. Does @thm:lpcx-tardos give a strongly polynomial method for a transportation problem with integer supplies and costs?
3. Why does a superpolynomial diameter rule out a polynomial pivot rule, but not a strongly polynomial algorithm?
:::
