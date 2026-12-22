---
title: Ergodic systems
---

The rotation by $\frac13$ moves the set $E = [0, \frac16) \cup [\frac13, \frac12) \cup [\frac23, \frac56)$ onto itself. So a point of $E$ stays in $E$ for ever, and its complement does the same. The system consists of two smaller systems, each with half of the measure. A system that cannot be split in this way is the main object of this book.

A set $A \in \mathcal{B}$ is [[invariant-set|invariant]] if $T^{-1}A = A$: a point is in $A$ exactly if its image is in $A$.

::: definition def:mps-ergodic (Ergodic system)
A system $(X, \mathcal{B}, \mu, T)$ is an **ergodic system** if $\mu(A) = 0$ or $\mu(A) = 1$ for each invariant set $A \in \mathcal{B}$. We also say that $T$ or $\mu$ is ergodic.
:::

::: theorem thm:mps-ergodic-forms (Five forms of ergodicity)
For each system, invertible or not and standard or not, the following are equivalent.

1. The system is ergodic.
2. If $\mu(A \mathbin{\triangle} T^{-1}A) = 0$, then $\mu(A)$ is $0$ or $1$.
3. If $\mu(A) > 0$, then $\mu \big( \bigcup_{n \ge 1} T^{-n}A \big) = 1$: almost every orbit visits $A$ at a time $n \ge 1$.
4. If $f : X \to \mathbb{C}$ is measurable and $f \circ T = f$ almost everywhere, then $f$ is constant almost everywhere.
5. If $\mu(A) > 0$ and $\mu(B) > 0$, then $\mu(T^{-n}A \cap B) > 0$ for some $n \ge 1$.
:::

::: proof
*From 1 to 2.* The sets $T^{-j}A \mathbin{\triangle} T^{-j-1}A = T^{-j}(A \mathbin{\triangle} T^{-1}A)$ are null sets, so $A \mathbin{\triangle} T^{-n}A$ is a null set for each $n$. Hence the set $A^* = \bigcap_{N} \bigcup_{n \ge N} T^{-n}A$ of the points that visit $A$ infinitely often differs from $A$ by a null set. But $T^{-1}A^* = A^*$, so $\mu(A) = \mu(A^*)$ is $0$ or $1$.

*From 2 to 3.* Let $B = \bigcup_{n \ge 1} T^{-n}A$. Then $T^{-1}B \subseteq B$ and $\mu(T^{-1}B) = \mu(B)$, so $\mu(B \mathbin{\triangle} T^{-1}B) = 0$. Since $\mu(B) \ge \mu(T^{-1}A) > 0$, we get $\mu(B) = 1$.

*From 3 to 5.* By 3 the sets $T^{-n}A \cap B$ with $n \ge 1$ cover $B$ up to a null set, so one of them has positive measure.

*From 5 to 1.* If $A$ is invariant, all sets $T^{-n}A \cap (X \setminus A)$ are empty. By 5, $\mu(A) = 0$ or $\mu(X \setminus A) = 0$.

*From 2 to 4.* Take the real and the imaginary part, so let $f$ be real. For $q \in \mathbb{Q}$ the set $\{ f > q \}$ and its preimage $\{ f \circ T > q \}$ differ by a null set, so $\mu \{ f > q \}$ is $0$ or $1$. It is $1$ for some $q$ and $0$ for some other $q$. Let $c$ be the supremum of the $q$ with the value $1$. Then $f = c$ almost everywhere.

*From 4 to 2.* Apply 4 to $f = 1_A$.
:::

By form 4, a system is ergodic exactly if the equation $U_T f = f$ has only the constant solutions in $L^2$: in the last step the function $1_A$ is in $L^2$. Fourier series can test this.

::: theorem thm:mps-rotation (Rotations)
The rotation $R_\alpha$ of the circle with Lebesgue measure is ergodic exactly if $\alpha$ is irrational.
:::

::: proof
Let $f \in L^2$ have the Fourier series $\sum_n c_n e_n$. The series of $U_T f$ is $\sum_n c_n e^{2 \pi i n \alpha} e_n$. So $U_T f = f$ says $c_n (e^{2 \pi i n \alpha} - 1) = 0$ for each $n$. If $\alpha$ is irrational, the bracket is not $0$ for $n \ne 0$, so $f = c_0$. If $\alpha = \frac pq$, then $e_q$ is invariant and not constant.
:::

::: figure fig:mps-ergodic {fig=n16-mps-ergodic width=0.95}
The set $A = [0, \frac16)$ and its preimages $R_\alpha^{-n}A$, one row for each $n$ from $0$ to $11$. Left, $\alpha = \frac13$: the rows repeat, and their union is $E$, which has the measure $\frac12$. Right, $\alpha = \sqrt2 - 1$: these $12$ rows cover the circle.
:::

::: proposition prop:mps-doubling (Doubling map)
The doubling map with Lebesgue measure is ergodic.
:::

::: proof
Let $f \in L^2$ with $f \circ T = f$ and the coefficients $c_n$. The series of $f \circ T$ is $\sum_n c_n e_{2n}$. We compare the coefficients of $e_{2n}$ and get $c_{2n} = c_n$. So $c_n = c_{2n} = c_{4n} = \cdots$ for $n \ne 0$. By @thm:hilb-parseval the coefficients tend to $0$, so $c_n = 0$ for $n \ne 0$.
:::

::: proposition prop:mps-bernoulli-ergodic (Bernoulli shifts)
Each Bernoulli shift, one-sided or two-sided, is ergodic.
:::

::: proof
Let $\sigma^{-1}A = A$. In the one-sided shift, $A = \sigma^{-n}A$ depends on $x_n, x_{n+1}, \dots$ only, for each $n$. So $A$ is a tail event of independent variables, and $\mu(A)$ is $0$ or $1$ by @thm:indep-kolmogorov-01.

In the two-sided shift let $\varepsilon > 0$. By @lem:indep-approximation there is a set $C$ that depends on finitely many coordinates $x_{-N}, \dots, x_N$ with $\mu(A \mathbin{\triangle} C) < \varepsilon$. Let $n = 2N + 1$. The sets $C$ and $\sigma^{-n}C$ depend on disjoint blocks of coordinates, so $\mu(C \cap \sigma^{-n}C) = \mu(C)^2$. Now $A = A \cap \sigma^{-n}A$ differs from $C \cap \sigma^{-n}C$ by a set of measure less than $2 \varepsilon$, and $\lvert \mu(A)^2 - \mu(C)^2 \rvert < 2 \varepsilon$. So $\lvert \mu(A) - \mu(A)^2 \rvert < 4 \varepsilon$ for each $\varepsilon > 0$, and $\mu(A) = \mu(A)^2$.
:::

::: pitfall pit:mps-product (Products of ergodic systems)
A product of two ergodic systems need not be ergodic. Let $\alpha$ be irrational. On $\mathbb{T}^2$ the map $R_\alpha \times R_\alpha$ keeps the difference $x - y$, so the function $e^{2 \pi i (x - y)}$ is invariant and not constant. Chapter 4 studies the systems whose product with each ergodic system is ergodic.
:::

These four systems come back in every part of the book.

| System | Measure | Invertible | Ergodic |
| --- | --- | --- | --- |
| rotation by an irrational $\alpha$ | $m$ on $\mathbb{T}$ | yes | yes, @thm:mps-rotation |
| doubling map | $m$ on $[0, 1)$ | no | yes, @prop:mps-doubling |
| Bernoulli shift, $p_j < 1$ for all $j$ | $\mu_p$ | two-sided: yes; one-sided: no | yes, @prop:mps-bernoulli-ergodic |
| cat map | $m$ on $\mathbb{T}^2$ | yes | yes, proof in Chapter 4 |

::: check chk:mps-ergodic
1. Which maps of $\{1, \dots, n\}$ with the measure $\frac1n$ for each point are ergodic?
2. Is the tent map ergodic? Use the function $c_n$ of its even extension, or its form on digits.
3. A Markov shift has the matrix $P = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$ and $\pi = (\frac12, \frac12)$. Find an invariant set of measure $\frac12$.
:::
