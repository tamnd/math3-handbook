---
title: The number $R_0$
---

In the beetle of @eq:popm-beetle a newborn has on average $\frac12 \cdot \frac13 \cdot 6 = 1$ daughter in her life, and the growth factor is $\lambda = 1$. In the changed beetle a newborn has $\frac12 \cdot 1 + \frac16 \cdot 6 = 1.5$ daughters, and $\lambda = 1.165$. Is the number of daughters per newborn always on the same side of 1 as the growth factor? It is easier to compute, since it needs no root of a polynomial, and Chapter 4 uses the same number for epidemics.

## Daughters over a life

Split a projection matrix into two parts, $A = F + S$. The matrix $F \ge 0$ holds the births: $f_{ij}$ is the mean number of newborns of class $i$ in the next census from one member of class $j$. The matrix $S \ge 0$ holds the survival and the moves between classes. Assume $\rho(S) < 1$, so that every member dies in the end. By @prop:man-neumann,
$$ (I - S)^{-1} = \sum_{t=0}^\infty S^t \ge 0 . $$
The entry $(S^t)_{kj}$ is the probability that a member of class $j$ is in class $k$ after $t$ steps. So the entry $k j$ of $(I - S)^{-1}$ is the mean number of censuses that a member of class $j$ spends in class $k$, over its life. Then
$$ K = F (I - S)^{-1} , \qquad R_0 = \rho(K) . $$ {#eq:popm-r0}
The entry $K_{ij}$ is the mean number of newborns of class $i$ that a newborn of class $j$ has over her whole life. We call $K$ the next generation matrix and $R_0$ the net reproductive number. In the models of epidemics of Chapter 4 the same construction gives the [[basic-reproduction-number|basic reproduction number]].

::: example ex:popm-r0-leslie ($R_0$ of a Leslie matrix)
For a Leslie matrix @eq:popm-leslie, $F$ is the first row and $S$ is the part under the diagonal. Then $S^m = 0$, so $\rho(S) = 0$. Column 1 of $S^t$ is the unit vector of class $t + 1$ times $\ell_{t+1}$, so column 1 of $(I - S)^{-1}$ is $(\ell_1, \dots, \ell_m)$. The matrix $K$ has only its first row nonzero. Such a matrix has the eigenvalues $K_{11}$ and $0$, so
$$ R_0 = K_{11} = \sum_{i=1}^m \ell_i f_i . $$ {#eq:popm-r0-leslie}
This is the value of the sum in @eq:popm-euler-lotka at $\lambda = 1$. For the beetle $R_0 = 1$, for the changed beetle $R_0 = 1.5$, and for @ex:popm-three-classes $R_0 = 2.625$.
:::

For a Leslie matrix the theorem below has a short proof. The sum $\varphi(x) = \sum_i \ell_i f_i x^{-i}$ decreases, $\varphi(\lambda) = 1$ and $\varphi(1) = R_0$. So $R_0 > 1$ if and only if $\lambda > 1$. For a general matrix we need three tools.

## Three tools for matrices with entries at least 0

::: lemma lem:popm-spectral-tools (Comparison of spectral radii) {lean="none: the proofs use the theorem of Perron and Frobenius of A2, which has no Lean proof in this handbook"}
Let $M, B, C$ be real $m \times m$ matrices with entries $\ge 0$. Inequalities between matrices or vectors hold entry by entry.

1. If $u > 0$ is a vector and $u^{\mathsf T} M \le \mu u^{\mathsf T}$, then $\rho(M) \le \mu$. If $B \le C$, then $\rho(B) \le \rho(C)$.
2. The number $\rho(M)$ is an eigenvalue of $M$ with an eigenvector $x \ge 0$, $x \ne 0$.
3. If $C$ is irreducible, $B \le C$ and $B \ne C$, then $\rho(B) < \rho(C)$.
:::

::: proof
1\. On $\mathbb{C}^m$ take the norm $\lVert x \rVert_u = \sum_i u_i \lvert x_i \rvert$. Then
$$ \lVert M x \rVert_u = \sum_i u_i \Big\lvert \sum_j M_{ij} x_j \Big\rvert \le \sum_j \Big( \sum_i u_i M_{ij} \Big) \lvert x_j \rvert \le \mu \lVert x \rVert_u . $$
If $M x = \nu x$ with $x \ne 0$, this gives $\lvert \nu \rvert \le \mu$. For the second claim, $0 \le B^t \le C^t$ for all $t$, so $\lVert B^t \rVert_\infty \le \lVert C^t \rVert_\infty$ for the largest row sum $\lVert \cdot \rVert_\infty$. Gelfand's formula @thm:man-gelfand gives $\rho(B) \le \rho(C)$.

2\. Let $J$ be the matrix of ones, and let $\varepsilon > 0$. The matrix $M + \varepsilon J$ is positive, so it is irreducible. By @thm:man-perron-frobenius its spectral radius $\rho_\varepsilon$ is an eigenvalue with an eigenvector $x_\varepsilon > 0$, and we scale it to $\sum_i (x_\varepsilon)_i = 1$. By part 1, $\rho_\varepsilon$ does not increase as $\varepsilon$ decreases, and $\rho_\varepsilon \ge \rho(M)$. Let $\varepsilon = 1/k$ with $k \to \infty$. Then $\rho_{1/k}$ tends to a limit $\rho^* \ge \rho(M)$. The vectors $x_{1/k}$ lie in the compact set $\{ x \ge 0 : \sum_i x_i = 1 \}$, so a subsequence tends to some $x^*$ in this set. In the limit, $M x^* = \rho^* x^*$. So $\rho^*$ is an eigenvalue of $M$, and $\rho^* \le \rho(M)$. Hence $\rho^* = \rho(M)$, with the eigenvector $x^* \ge 0$, $x^* \ne 0$.

3\. By part 1, $\rho(B) \le \rho(C)$. Suppose that $\rho(B) = \rho(C) = \rho$. By part 2 there is $y \ge 0$, $y \ne 0$, with $B y = \rho y$. By @thm:man-perron-frobenius for $C^{\mathsf T}$ there is $u > 0$ with $u^{\mathsf T} C = \rho u^{\mathsf T}$. Then
$$ u^{\mathsf T} (C - B) y = \rho u^{\mathsf T} y - \rho u^{\mathsf T} y = 0 . $$
All terms $u_i (C - B)_{ij} y_j$ are $\ge 0$ and $u > 0$, so $(C - B) y = 0$. So $C y = B y = \rho y$. By part 3 of @thm:man-perron-frobenius, $y$ is a multiple of the Perron vector of $C$, so $y > 0$. Then $(C - B) y = 0$ with $C - B \ge 0$ gives $C = B$, a contradiction.
:::

## The theorem on $R_0$

::: theorem thm:popm-r0 (Growth factor and $R_0$) {lean="none: the proof uses the theorem of Perron and Frobenius of A2, which has no Lean proof in this handbook"}
Let $A = F + S$ with $F \ge 0$, $F \ne 0$, $S \ge 0$ and $\rho(S) < 1$, and let $A$ be irreducible. Let $\lambda = \rho(A)$ and let $R_0$ be as in @eq:popm-r0. Then exactly one of the three cases holds:
$$ 1 < \lambda \le R_0 , \qquad \lambda = R_0 = 1 , \qquad R_0 \le \lambda < 1 . $$
If $S \ne 0$, the inequalities between $\lambda$ and $R_0$ are strict. If $S = 0$, then $\lambda = R_0$.
:::

::: proof
For $\mu > \rho(S)$ the series $(\mu I - S)^{-1} = \sum_{t \ge 0} \mu^{-t-1} S^t$ converges by @prop:man-neumann, and it is $\ge 0$. Put $M_\mu = F (\mu I - S)^{-1} \ge 0$. Then $M_1 = K$ and $R_0 = \rho(M_1)$.

*Step 1: $\rho(S) < \lambda$.* We have $S \le A$ and $S \ne A$, since $F \ne 0$. Part 3 of @lem:popm-spectral-tools gives $\rho(S) < \lambda$. So $M_\lambda$ is defined.

*Step 2: $\rho(M_\lambda) = 1$.* Let $v > 0$ be the left Perron vector, $v^{\mathsf T} A = \lambda v^{\mathsf T}$. Then $v^{\mathsf T} F = v^{\mathsf T} (\lambda I - S)$, so $v^{\mathsf T} M_\lambda = v^{\mathsf T}$. So $1$ is an eigenvalue of $M_\lambda$, and $\rho(M_\lambda) \ge 1$. Part 1 of @lem:popm-spectral-tools gives $\rho(M_\lambda) \le 1$.

*Step 3: the three cases.* If $\lambda \ge 1$, then $\lambda (\lambda I - S)^{-1} = \sum_t \lambda^{-t} S^t \le \sum_t S^t = (I - S)^{-1}$. So $\lambda M_\lambda \le M_1$, and part 1 of @lem:popm-spectral-tools gives $\lambda = \rho(\lambda M_\lambda) \le R_0$. If $\lambda \le 1$, the same series give $M_1 \le \lambda M_\lambda$ and $R_0 \le \lambda$. So $\lambda > 1$ gives $R_0 \ge \lambda > 1$, $\lambda < 1$ gives $R_0 \le \lambda < 1$, and $\lambda = 1$ gives $M_1 = M_\lambda$ and $R_0 = 1$. These three cases exclude each other, and so do the three cases for $R_0$.

*Step 4: equality.* If $S = 0$, then $K = F = A$ and $R_0 = \lambda$. Let $S \ne 0$ and $R_0 \ne 1$. For every $\mu > \rho(S)$, an entry of $(\mu I - S)^{-1}$ is $0$ if and only if this entry is $0$ in all powers $S^t$. So $M_\lambda$ and $K$ have the same zero entries, and $K \ge \varepsilon M_\lambda$ for some $\varepsilon > 0$. Hence $R_0 \ge \varepsilon > 0$ by step 2 and part 1 of @lem:popm-spectral-tools. Put $C = S + F / R_0$. It has the same zero entries as $A$, so it is irreducible, and its next generation matrix $K / R_0$ has the spectral radius 1. By steps 1 to 3 for $C$, $\rho(C) = 1$. If $R_0 > 1$, then $R_0 C - A = (R_0 - 1) S \ge 0$ is not $0$, and part 3 of @lem:popm-spectral-tools for the irreducible matrix $R_0 C$ gives $\lambda < \rho(R_0 C) = R_0$. If $R_0 < 1$, then $A - R_0 C = (1 - R_0) S \ge 0$ is not $0$, and part 3 for the irreducible matrix $A$ gives $R_0 = \rho(R_0 C) < \lambda$.
:::

Li and Schneider prove the strict form for an irreducible matrix with $S \ne 0$, and a form with weak inequalities for reducible matrices [@lischneider2002, Theorems 3.1 and 3.3]. The test `TestR0Order` of the examples draws 1000 random irreducible matrices, with splits that give $F$ zero rows, and with some splits tuned to $R_0 = 1$. In all of them the three numbers $1$, $\lambda$ and $R_0$ come in one of the orders of @thm:popm-r0, with strict inequalities when $S \ne 0$.

::: example ex:popm-census-time (Births before or after survival)
An animal breeds once a year and has $b$ daughters. A daughter lives to the age of one year with probability $s_0$, and an adult lives one more year with probability $s$. Count the animals immediately before the breeding season. Then there is one class, the adults, and $\lambda = s_0 b + s$, with $F = s_0 b$ and $S = s$. So $R_0 = s_0 b / (1 - s)$.

Count instead immediately after the breeding season. Now there are two classes, newborns and adults. A newborn becomes an adult with probability $s_0$ and then has $b$ daughters, and an adult lives on with probability $s$ and then has $b$ daughters:
$$ A = \begin{pmatrix} s_0 b & s b \\ s_0 & s \end{pmatrix} = \underbrace{\begin{pmatrix} s_0 b & s b \\ 0 & 0 \end{pmatrix}}_{F} + \underbrace{\begin{pmatrix} 0 & 0 \\ s_0 & s \end{pmatrix}}_{S} . $$
The trace is $s_0 b + s$ and the determinant is $0$, so $\lambda = s_0 b + s$ again. Also $(I - S)^{-1}$ has the first column $(1, s_0 / (1 - s))$, and $K_{11} = s_0 b + s b s_0 / (1 - s) = s_0 b / (1 - s)$, while the second row of $K$ is $0$. So $R_0 = s_0 b / (1 - s)$ again. With $b = 2$, $s_0 = 0.3$ and $s = 0.5$, both censuses give $\lambda = 1.1$ and $R_0 = 1.2$, in the order $1 < \lambda < R_0$.
:::

::: pitfall pit:popm-r0-split ($R_0$ depends on the split)
The growth factor is a property of $A$, but $R_0$ is a property of the split $A = F + S$. In the first census of @ex:popm-census-time, call the survival of an adult a birth: $F = s_0 b + s$ and $S = 0$. Then $R_0 = 1.1 = \lambda$, not $1.2$. Both splits obey @thm:popm-r0. Only the split into real births and real survival gives $R_0$ its meaning, the number of daughters of one newborn.
:::

## Continuous time

In continuous time a structured population solves $n' = (F - V) n$. The matrix $F \ge 0$ holds the rates of births. The matrix $V$ holds the rates of death and of moves between classes: $V_{ii}$ is the rate of leaving class $i$. For $i \ne j$, the number $-V_{ij} \ge 0$ is the rate of moves from class $j$ to class $i$. The growth rate of the population is the spectral abscissa $s(F - V)$, the largest real part of an eigenvalue. The entry $(V^{-1})_{kj}$ is the mean time that a member of class $j$ spends in class $k$ over its life, so $F V^{-1}$ is the next generation matrix.

::: theorem thm:popm-metzler (The threshold in continuous time) {lean="none: the proof reduces to @thm:popm-r0, which has no Lean proof here"}
Let $F \ge 0$ with $F \ne 0$, and let $V$ be an invertible real matrix with $V_{ij} \le 0$ for $i \ne j$ and $V^{-1} \ge 0$. Assume that $F - V + cI$ is irreducible for some $c > 0$ that makes all its entries $\ge 0$. Then $s(F - V)$ and $\rho(F V^{-1}) - 1$ are both negative, both $0$ or both positive.
:::

::: proof
The pattern of the entries off the diagonal does not depend on $c$, and a larger $c$ only adds loops. So we can take $c$ so large that $c \ge V_{ii}$ for all $i$ and $F - V + cI$ is irreducible. Put $S = I - V/c$ and $B = I + (F - V)/c = F/c + S$. Then $S \ge 0$, $F/c \ge 0$, $F/c \ne 0$, and $B$ is irreducible.

First, $\rho(S) < 1$. Here $I - S = V/c$, so $(I - S)^{-1} = c V^{-1} \ge 0$. By part 2 of @lem:popm-spectral-tools, $S x = \rho(S) x$ for some $x \ge 0$, $x \ne 0$. Then $(I - S) x = (1 - \rho(S)) x$, and $1 - \rho(S) \ne 0$ since $I - S$ is invertible. So $x = (1 - \rho(S)) (I - S)^{-1} x$. The vector $(I - S)^{-1} x$ is $\ge 0$ and not $0$, so $1 - \rho(S) > 0$.

Second, the next generation matrix of $B = F/c + S$ is $(F/c)(c V^{-1}) = F V^{-1}$, so its $R_0$ is $\rho(F V^{-1})$.

Third, $\rho(B) = 1 + s(F - V)/c$. The eigenvalues of $B$ are the numbers $1 + \mu/c$ for the eigenvalues $\mu$ of $F - V$. By part 2 of @lem:popm-spectral-tools, $\rho(B)$ is one of them, $\rho(B) = 1 + \mu_0/c$ with a real $\mu_0$. For every eigenvalue $\mu$,
$$ 1 + \frac{\operatorname{Re} \mu}{c} = \operatorname{Re} \Big( 1 + \frac{\mu}{c} \Big) \le \Big\lvert 1 + \frac{\mu}{c} \Big\rvert \le \rho(B) = 1 + \frac{\mu_0}{c} , $$
so $\operatorname{Re} \mu \le \mu_0$, and $s(F - V) = \mu_0$. Now @thm:popm-r0 for $B$ says that $\rho(B) - 1$ and $\rho(F V^{-1}) - 1$ have the same sign.
:::

::: example ex:popm-two-stages (Juveniles and adults)
Juveniles mature at the rate $g$ and die at the rate $d_1$. Adults die at the rate $d_2$ and have young at the rate $b$. Then
$$ F = \begin{pmatrix} 0 & b \\ 0 & 0 \end{pmatrix} , \qquad V = \begin{pmatrix} g + d_1 & 0 \\ -g & d_2 \end{pmatrix} , \qquad F V^{-1} = \begin{pmatrix} \dfrac{b g}{(g + d_1) d_2} & \dfrac{b}{d_2} \\ 0 & 0 \end{pmatrix} . $$
So $R_0 = \frac{g}{g + d_1} \cdot \frac{b}{d_2}$: the probability to mature times the mean number of young of an adult. With $g = d_1 = 1$, $d_2 = 0.5$ and $b = 2$ we get $R_0 = 2$. The matrix $F - V$ has the trace $-2.5$ and the determinant $-1$, so $s(F - V) = (-2.5 + \sqrt{10.25})/2 = 0.3508 > 0$.
:::

::: check chk:popm-r0
1. Check @thm:popm-r0 for @ex:popm-three-classes, with $\lambda = 1.5$ and $R_0 = 2.625$.
2. In @ex:popm-two-stages, show that $s(F - V) > 0$ if and only if $b g > (g + d_1) d_2$, from the determinant of $F - V$.
3. Why does step 4 of the proof of @thm:popm-r0 need $C$ to be irreducible?
:::
