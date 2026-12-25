---
title: All dimensions and all places
---

The proof of @thm:dsub-three used one body and its dual. For $n \geq 4$ Schmidt uses the bodies that Mahler made from exterior products.

## Compound bodies

Let $1 \leq p \leq n - 1$ and $N = \binom np$. For a set $I = \{i_1 < \dots < i_p\}$ of indices the exterior product $L_I = L_{i_1}\wedge\dots\wedge L_{i_p}$ is a linear form on $\Lambda^p\mathbb{R}^n = \mathbb{R}^N$. Its coefficients are $p \times p$ minors of $M$, and the $N$ forms $L_I$ are independent. The *$p$-th compound* of $\Pi_c(Q)$ is the body $\lvert L_I(X)\rvert \leq Q^{c_I}$, with $c_I = \sum_{i\in I}c_i$. The sum of all $c_I$ is $\binom{n-1}{p-1}\sum c_i = 0$, so this is a body of the same type for the lattice $\Lambda^p\mathbb{Z}^n$.

Mahler's theorem on compound bodies [@schmidt1980] compares its minima $\nu_1 \leq \dots \leq \nu_N$ with those of $\Pi_c(Q)$. Arrange the $N$ products $\lambda_{i_1}\cdots\lambda_{i_p}$ in increasing order as $\pi_1 \leq \dots \leq \pi_N$. Then $c\,\pi_j \leq \nu_j \leq C\pi_j$ for all $j$, with $c, C > 0$ that depend only on $n$. If $v_1, \dots, v_n$ attain the minima of $\Pi_c(Q)$, the norm of $v_I = v_{i_1}\wedge\dots\wedge v_{i_p}$ is at most $p!\,\lambda_{i_1}\cdots\lambda_{i_p}$.

## The step that is new

Let $x \neq 0$ be an integer point with $\lvert x\rvert_{\Pi_c(Q)} \leq Q^{-\delta}$, and let $q_0 \geq 1$ be the number of minima that are at most $Q^{-\delta}$. By @eq:dsub-product, $\lambda_n/\lambda_{q_0}$ is at least a constant times $Q^{n\delta/(n-1)}$. It is a product of at most $n - 1$ ratios $\lambda_{j+1}/\lambda_j$ with $j \geq q_0$. So for some $q \geq q_0$ we have $\lambda_{q+1}/\lambda_q \geq c'Q^{\delta/(n-1)}$. Since $\lambda_{q+1} > Q^{-\delta}$, the point $x$ lies in the span $S_q$ of $v_1, \dots, v_q$.

Take $p = n - q$. The largest product $\pi_N$ is $\lambda_{q+1}\cdots\lambda_n$, and the next one is $\pi_{N-1} = \lambda_q\lambda_{q+2}\cdots\lambda_n$. So $\nu_{N-1}/\nu_N$ is at most a constant times $Q^{-\delta/(n-1)}$. So the gap is now between the last two minima, as in @thm:dsub-penultimate. For large $Q$ the $N - 1$ products $v_I$ with $I \neq \{q+1, \dots, n\}$ have norms less than $\nu_N$. So they span the hyperplane of the first $N - 1$ minima. It is the hyperplane $X\wedge v_1\wedge\dots\wedge v_q = 0$, which determines $S_q$.

Two points remain, and they are the work of the proof [@schmidt1980, Chapter VI; @bombierigubler2006, Chapter 7]. First, @thm:dsub-penultimate needs $\nu_{N-1} \leq Q^{-\delta'}$, not only a small ratio. A change of the exponents by Davenport's lemma, as in Case 2 of the proof of @thm:dsub-three, gives this. Second, our proof of @thm:dsub-penultimate assumed only independence, so it applies to the forms $L_I$, and the subspaces $S_q$ are finitely many. With these two points the sources prove @thm:dsub-parametric, and so @thm:dsub-subspace, for all $n$.

## Finitely many places

Let $K$ be a number field, with the absolute values $\lvert\cdot\rvert_v$ of @sec:drot-places, normalized so that the product formula holds. Let $S$ be a finite set of places of $K$ that contains the infinite places, and let $\mathcal{O}_S$ be the ring of the $x \in K$ with $\lvert x\rvert_v \leq 1$ for all $v \notin S$. The height of a point $x \in K^n$, $x \neq 0$, is $H(x) = \prod_v\max_i\lvert x_i\rvert_v$, the product over all places. For a primitive point of $\mathbb{Z}^n$ it is $\lvert x\rvert$.

::: theorem thm:dsub-p-adic (The subspace theorem with several places) {lean="none: rests on the subspace theorem, which is not in Mathlib"}
Let $n \geq 2$, and for each $v \in S$ let $L_{1v}, \dots, L_{nv}$ be linearly independent linear forms in $n$ variables, with coefficients in $K_v$ that are algebraic over $K$. Let $\delta > 0$. Then the points $x \in \mathcal{O}_S^n$, $x \neq 0$, with
$$ \prod_{v\in S}\prod_{i=1}^n\lvert L_{iv}(x)\rvert_v < H(x)^{-\delta} $$ {#eq:dsub-p-adic}
lie in the union of finitely many proper subspaces of $K^n$.
:::

This is the **[[p-adic-subspace-theorem|p-adic subspace theorem]]**, proved by Schlickewei in 1977 [@schlickewei1977]. We do not prove it [@bombierigubler2006, Chapter 7; @evertsegyory2015, Chapter 3]. For $K = \mathbb{Q}$ and $S = \{\infty\}$ we have $\mathcal{O}_S = \mathbb{Z}$, and since $H(x) \leq \lvert x\rvert$ the theorem contains @thm:dsub-subspace. @sec:dsub-uses uses the case $K = \mathbb{Q}$, and Chapter 10 uses the general case for unit equations.

For $n = 2$ the subspaces are lines through the solutions of Roth's inequality. On 2026-12-25, in the refereed literature that we know, for no algebraic number of degree at least $3$ is a computable bound known for every $\varepsilon > 0$ (@rem:drot-ineffective). So in general no known method computes a finite set of subspaces that holds all the solutions. A preprint of December 11, 2026 [@openai2026al], which is not refereed, claims an effective form of Vojta's truncated height conjecture over number fields. For hyperplanes in projective space Vojta's conjecture has the form of the subspace theorem; this remark is ours, not a statement of the abstract. No result of this book rests on it.

::: check chk:dsub-general
1. For $n = 4$ and $p = 2$, list the six sets $I$ and the exponents $c_I$, and check that their sum is $0$.
2. Why does the hyperplane $X\wedge v_1\wedge\dots\wedge v_q = 0$ contain $v_I$ for every $I \neq \{q+1, \dots, n\}$?
3. For $K = \mathbb{Q}$ and $S = \{\infty, 2\}$, compute $H(x)$ for $x = (4, 6) \in \mathbb{Z}[\frac12]^2$.
:::
