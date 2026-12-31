---
title: The orthonormal basis
---

@sec:schf-bialternant proved an identity in $n$ variables of each kind. Now we pass to all variables. Then Chapter 3 tells us what the identity means for the Hall inner product.

::: theorem thm:schf-cauchy (The Cauchy identity) {lean="none: Mathlib has no ring of symmetric functions in infinitely many variables"}
In $\mathbb{Z}[\![x, y]\!]$,

$$ \sum_{\lambda} s_\lambda(x) \, s_\lambda(y) = \prod_{i, j \ge 1} \frac{1}{1 - x_i y_j} , $$ {#eq:schf-cauchy}

where $\lambda$ runs over all partitions. For each $n \ge 1$ the same holds in $x_1, \dots, x_n$ and $y_1, \dots, y_n$, with the sum over the $\lambda$ with $\ell(\lambda) \le n$.
:::

::: proof
The left side is a series: $s_\lambda(x) s_\lambda(y)$ has the bidegree $(\lvert \lambda \rvert, \lvert \lambda \rvert)$, and there are finitely many $\lambda$ of each size. Fix $n \ge 1$ and apply $\pi_n$. By @lem:schf-first-column, the terms with $\ell(\lambda) > n$ become $0$. The proof of @thm:schf-bialternant showed in steps 3 and 4 that

$$ \prod_{i, j \le n} \frac{1}{1 - x_i y_j} = \sum_{\ell(\lambda) \le n} \tilde{s}_\lambda(x) \, \tilde{s}_\lambda(y) = \sum_{\ell(\lambda) \le n} s_\lambda(x_1, \dots, x_n) \, s_\lambda(y_1, \dots, y_n) . $$

This is the second claim. So both sides of @eq:schf-cauchy have the same image under $\pi_n$. The coefficient of $x^\alpha y^\beta$ involves only the variables that occur in $x^\alpha y^\beta$, and these are among the first $n$ of each kind for $n$ large. So the two sides have the same coefficients, and they are equal (@sec:hinn-kernel).
:::

For one variable of each kind, only the one-row shapes $\lambda = (k)$ remain. Then $s_{(k)}(x_1) s_{(k)}(y_1) = x_1^k y_1^k$, and @eq:schf-cauchy becomes the geometric series of $1/(1 - x_1 y_1)$.

::: corollary cor:schf-orthonormal (The Schur functions are orthonormal) {lean="none: Mathlib has no ring of symmetric functions in infinitely many variables"}
For each $d \ge 0$:

1. the $s_\lambda$ with $\lambda \vdash d$ form an orthonormal $\mathbb{Z}$-basis of $\Lambda^d$, that is, $\langle s_\lambda, s_\mu \rangle = 1$ if $\lambda = \mu$ and $0$ otherwise;
2. each orthonormal $\mathbb{Z}$-basis of $\Lambda^d$ consists of the $\pm s_\lambda$ with $\lambda \vdash d$, each $\lambda$ once with one sign;
3. for every partition $\mu \vdash d$, $h_\mu = \sum_{\lambda \vdash d} K_{\lambda\mu} \, s_\lambda$;
4. for all $\mu, \nu \vdash d$, $\langle h_\mu, h_\nu \rangle = \sum_{\lambda \vdash d} K_{\lambda\mu} K_{\lambda\nu}$.
:::

::: proof
1. In @thm:hinn-dual-bases take both families equal to the family of the $s_\lambda$. These lie in $\Lambda^{\lvert \lambda \rvert}$ by @prop:schf-symmetric, and @eq:schf-cauchy is @eq:hinn-dual-kernel for them. So for each $d$ the families $(s_\lambda)_{\lambda \vdash d}$ and $(s_\lambda)_{\lambda \vdash d}$ are dual bases. This says $\langle s_\lambda, s_\mu \rangle = 1$ for $\lambda = \mu$ and $0$ otherwise. By part 2 of the same theorem they form a $\mathbb{Z}$-basis of $\Lambda^d$, as @prop:schf-basis also showed.
2. This is @prop:hinn-orthonormal-unique with $u$ the basis of part 1.
3. Write $h_\mu = \sum_\lambda c_\lambda s_\lambda$. By part 1, $c_\lambda = \langle h_\mu, s_\lambda \rangle$. By @eq:schf-kostka, $s_\lambda = \sum_\nu K_{\lambda\nu} m_\nu$, and $\langle h_\mu, m_\nu \rangle$ is $1$ for $\nu = \mu$ and $0$ otherwise (@def:hinn-hall-inner-product). So $c_\lambda = K_{\lambda\mu}$.
4. Expand both functions by part 3 and use part 1.
:::

Part 3 also follows from @eq:schf-h-in-tilde in $n \ge d$ variables, with @prop:symf-truncation. In degree $2$ the corollary gives back the basis of @sec:hinn-orthonormal. There $s_{(2)} = h_2$ and $s_{(1,1)} = e_2$, because the tableaux of one row are the multisets and those of one column are the sets. Part 3 says $h_{(1,1)} = s_{(2)} + s_{(1,1)}$, and indeed $h_1^2 = h_2 + e_2$.

By @eq:hinn-transition, $\langle h_\mu, h_\nu \rangle = N_{\mu\nu}$ is the number of contingency tables with row sums $\mu$ and column sums $\nu$. So part 4 says that these tables are as many as the pairs of tableaux of one shape, with the weights $\mu$ and $\nu$. For $\mu = \nu = (1^d)$ the tables are the permutation matrices, and the count is $d! = \sum_{\lambda \vdash d} (f^\lambda)^2$, where $f^\lambda = K_{\lambda, (1^d)}$ counts the standard tableaux. Chapter 6 gives a bijection behind this count.

::: check chk:schf-cauchy
1. Write $h_{(2,1)}$ in the Schur basis by part 3, with the Kostka numbers of size $3$.
2. Check part 4 for $\mu = \nu = (2, 1)$: count the contingency tables with row and column sums $(2, 1)$.
3. Why is the Cauchy identity in $n$ variables of each kind a sum over $\ell(\lambda) \le n$ only?
:::
