---
title: Random rules and their worst cases
---

@sec:mcin-dimension compared a worst case over $f$ with a mean over random points. Now we give random rules a worst case of their own. Then we can ask the question of @sec:mcin-opening in a sharp form: can a random rule beat the rate $n^{-1/2}$ on all functions of bounded variance?

::: definition def:mcin-randomized-rule (Randomized linear rule) {lean="none: a definition of this chapter with no counterpart in Mathlib"}
A **randomized quadrature rule** with $n$ nodes on $[0, 1]^d$ is a family of random nodes $X_1, \dots, X_n$ in $[0, 1]^d$ and random real weights $W_1, \dots, W_n$ on a probability space. It gives $Q(f) = \sum_{i=1}^{n} W_i f(X_i)$ for each Borel function $f$. The nodes and weights do not depend on $f$. Its *worst-case error* on a class $F$ is

$$ e_{\mathrm{ran}}(Q, F) = \sup_{f \in F} \Big( \mathbb{E} \Big\lvert \int_{[0,1]^d} f(x) \, dx - Q(f) \Big\rvert^2 \Big)^{1/2} . $$
:::

The crude estimator is the rule with independent uniform nodes and $W_i = 1/n$. A deterministic rule is the case of constant nodes and weights. Let $G_d$ be the class of Borel functions $f$ on $[0, 1]^d$ with $\int f^2 < \infty$ and $\operatorname{Var} f = \int f^2 - (\int f)^2 \le 1$. It contains every constant function.

::: proposition prop:mcin-randomized-error (Monte Carlo is optimal on functions of variance 1) {lean="none: not in Mathlib"}
Let $d, n \ge 1$.

1. The crude estimator has $e_{\mathrm{ran}}(Q, G_d) = 1/\sqrt{n}$.
2. Let $Q$ be a randomized rule with $n$ nodes and $e_{\mathrm{ran}}(Q, G_d) < \infty$. Then $\sum_i W_i = 1$ almost surely, and $e_{\mathrm{ran}}(Q, G_d) \ge 1/\sqrt{n}$.
:::

::: proof
1. By @prop:mcin-consistency the mean square error at $f$ is $\operatorname{Var} f/n \le 1/n$. Equality holds for $f = 1_A - 1_{A^c}$ with $A = [0, 1/2) \times [0, 1]^{d-1}$, which has $\int f = 0$ and $\int f^2 = 1$.
2. Let $e = e_{\mathrm{ran}}(Q, G_d)$ and $S = \sum_i W_i$. *The weights sum to 1.* Each constant $c$ lies in $G_d$, and the error at $c$ is $c(1 - S)$. So $c^2 \, \mathbb{E}(1 - S)^2 \le e^2$ for every $c$. Let $c \to \infty$: then $\mathbb{E}(1 - S)^2 = 0$, so $S = 1$ almost surely.

   *Random signs on cells.* Fix an integer $N \ge n$. Cut the cube into the slabs $C_j = [(j - 1)/N, j/N) \times [0, 1]^{d-1}$ for $j < N$ and $C_N = [(N - 1)/N, 1] \times [0, 1]^{d-1}$. They are disjoint, cover the cube, and each has the volume $1/N$. For a sign vector $\epsilon \in \{-1, 1\}^N$ let $f_\epsilon = \sum_j \epsilon_j 1_{C_j}$. Then $\int f_\epsilon^2 = 1$ and $\int f_\epsilon = \frac{1}{N} \sum_j \epsilon_j$, so $\operatorname{Var} f_\epsilon \le 1$ and $f_\epsilon \in G_d$. Let $V_j$ be the sum of the $W_i$ with $X_i \in C_j$, and $A_j = 1/N - V_j$. The error at $f_\epsilon$ is $\sum_j \epsilon_j A_j$.

   *Average over the signs.* The worst case is at least the mean over all $2^N$ sign vectors. For distinct $j$ and $l$, the mean of $\epsilon_j \epsilon_l$ over the sign vectors is 0, and the mean of $\epsilon_j^2$ is 1. Exchange the finite mean with $\mathbb{E}$:

   $$ e^2 \ge \frac{1}{2^N} \sum_{\epsilon} \mathbb{E} \Big( \sum_j \epsilon_j A_j \Big)^2 = \mathbb{E} \sum_{j=1}^{N} A_j^2 . $$

   *Count the cells with nodes.* Fix an outcome with $S = 1$. Let $J$ be the set of cells that contain a node, and $m = \lvert J \rvert$, so $1 \le m \le n$. Outside $J$, $V_j = 0$. Inside $J$, $\sum_{j \in J} V_j = S = 1$, so $\sum_{j \in J} A_j = m/N - 1$. By the Cauchy-Schwarz inequality,

   $$ \sum_{j=1}^{N} A_j^2 \ge \sum_{j \in J} A_j^2 \ge \frac{1}{m} \Big( \sum_{j \in J} A_j \Big)^2 = \frac{(1 - m/N)^2}{m} \ge \frac{(1 - n/N)^2}{n} . $$

   The last step holds because $g(m) = 1/m - 2/N + m/N^2$ has $g'(m) = 1/N^2 - 1/m^2 \le 0$ for $m \le N$, so $g$ decreases on $[1, N]$. So $e^2 \ge (1 - n/N)^2/n$ for every $N \ge n$. Let $N \to \infty$ to get $e^2 \ge 1/n$.
:::

The class $G_d$ is large: it holds all constants and functions with steep jumps. On it, Monte Carlo is the best linear rule, and part 2 shows why the class needs the constants. On the unit ball $\{f : \int f^2 \le 1\}$, which holds only the constants with $\lvert c \rvert \le 1$, the shrunken rule $\frac{1}{n + \sqrt{n}} \sum_i f(X_i)$ does slightly better, with the error $1/(1 + \sqrt{n})$ [@novak2016, Section 2].

The proposition covers only linear rules. This proof does not cover a rule that treats the values in a nonlinear way, as the median of means does. Nor does it cover a rule that picks its nodes after it sees earlier values.

## Smoother classes

On a smaller class, a random rule can beat $n^{-1/2}$. For the class $F_d$ of @sec:mcin-dimension, the best order of a randomized rule is $n^{-1/2 - 1/d}$. Chapter 3 proves the upper bound with stratified sampling: one random point in each cell of a grid. @exr:mcin-stratified-one does the case $d = 1$. The lower bound goes back to Bakhvalov in 1959 [@bakhvalov2015]. [@novak2016, Theorem 3] states it for the functions with bounded derivatives up to order $r$, with the order $n^{-r/d - 1/2}$; the case $r = 1$ gives $n^{-1/2 - 1/d}$. [@novak1988] treats such bounds for many classes. We do not prove the lower bound in general; @exr:mcin-randomized-lower proves it for rules that choose their nodes in advance, with the tents of @sec:mcin-dimension and random signs.

So the answer to the question of @sec:mcin-opening has two parts. On the functions of bounded variance, no linear random rule beats $n^{-1/2}$, and the only lever is the constant. With more structure, such as smoothness or the shape of $f$, the later chapters reduce the constant or even improve the rate.

::: check chk:mcin-randomized

1. Why does a constant function belong to $G_d$?
2. A rule uses the weights $W_i = 1/(n + 1)$. What is its error on the constant function $c$, and on $G_d$?
3. In the proof, which step needs $N \ge n$?
:::
