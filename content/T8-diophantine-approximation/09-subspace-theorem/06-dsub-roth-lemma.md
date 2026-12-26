---
title: Roth's lemma for hyperplanes
---

Chapter 8 bounds the index at a point of rationals with large denominators (@thm:drot-roth-lemma). Here a product of hyperplanes of large heights replaces the point. In each block we keep two coordinates, and the hyperplane becomes a fraction.

## Two coordinates

Let $S$ be a rational hyperplane in $\mathbb{Q}^n$ with the primitive normal $N$, and let $H = \lvert N\rvert$ be the largest $\lvert N_k\rvert$. Choose $a$ with $\lvert N_a\rvert = H$. For $b \neq a$ let $g_b = \gcd(N_a, N_b)$.

::: lemma lem:dsub-two-coordinates (A good pair of coordinates) {lean="none: Mathlib has no heights of subspaces"}
There is $b \neq a$ with $\lvert N_a\rvert/g_b \geq H^{1/(n-1)}$.
:::

::: proof
We show $\prod_{b\neq a}g_b \leq \lvert N_a\rvert^{n-2}$; then the smallest $g_b$ is at most $\lvert N_a\rvert^{(n-2)/(n-1)}$. Let $\ell$ be a prime, and $\ell^e$ the power of $\ell$ in $N_a$. Since $N$ is primitive, some $N_b$ is not divisible by $\ell$, and then $\ell \nmid g_b$. The other $n - 2$ numbers $g_b$ have at most the factor $\ell^e$ each. So the power of $\ell$ in the product is at most $\ell^{(n-2)e}$, for every $\ell$.
:::

Then $-N_b/N_a = p/q$ in lowest terms, with $q = \lvert N_a\rvert/g_b \geq H^{1/(n-1)}$. For $n = 2$ the product has only one factor, $g_b = 1$, and $q = H$.

::: example ex:dsub-two-coordinates (Not every pair is good)
Let $N = (6, 10, 15)$, so $H = 15$, $a = 3$ and $H^{1/2} = 3.87\ldots$. Here $g_1 = 3$ and $g_2 = 5$, and their product $15$ is at most $15^{n-2} = 15$. The pair $(3, 1)$ gives $-\frac6{15} = -\frac25$ with $q = 5$, and it is good. The pair $(3, 2)$ gives $-\frac{10}{15} = -\frac23$ with $q = 3 < 3.87$.
:::

@fig:dsub-two-coordinates shows the two traces of this plane.

::: figure fig:dsub-two-coordinates {fig=t8-dsub-two-coordinates width=0.9}
The plane $6x_1 + 10x_2 + 15x_3 = 0$ meets the coordinate plane $x_2 = 0$ in a line through $(5, 0, -2)$, left, and the plane $x_1 = 0$ in a line through $(0, 3, -2)$, right. The first line gives the fraction $-\frac25$ with the denominator $5 \geq \sqrt{15}$.
:::

## The lemma

::: theorem thm:dsub-roth-lemma (Roth's lemma for hyperplanes) {lean="none: Mathlib has no generalized Wronskians"}
Let $n \geq 2$, $m \geq 1$, $\omega$ real, and $r_1, \dots, r_m$ positive integers. Let $S_1, \dots, S_m$ be rational hyperplanes in $\mathbb{Q}^n$ with primitive normals $N_h$, and $H_h = \lvert N_h\rvert$. Let $P \neq 0$ have integer coefficients and be multihomogeneous of degree $r$. Suppose that

1. $0 < \omega \leq 10^{-2^{m-1}}$;
2. $r_{h+1} \leq \omega r_h$ for $1 \leq h < m$;
3. $H_h^{r_h} \geq H_1^{(n-1)r_1}$ for $2 \leq h \leq m$, and $H_1^{\omega/(n-1)} \geq 64$;
4. $H(P) \leq H_1^{\omega r_1/(n-1)}$.

Then the index of $P$ along $S_1 \times \dots \times S_m$ is at most $10\,\omega^{2^{1-m}}$.
:::

The hypotheses are those of @thm:drot-roth-lemma with $d_h = r_h$ and $H_h$ in place of $q_h$, with the factor $n - 1$ in 3 and 4. This factor pays for the loss in @lem:dsub-two-coordinates.

::: proof
Let $\theta_0$ be the index of $P$ along $S = S_1 \times \dots \times S_m$. For each $h$ choose $a = a_h$ and $b = b_h$ by @lem:dsub-two-coordinates, and let $p_h/q_h = -N_{hb}/N_{ha}$ in lowest terms. Let $X_D$ be the other $n - 2$ coordinates of each block.

*Step 1: the coordinates of the hyperplanes.* In block $h$ use the coordinates $y_h = N_h \cdot X_h$, $X_{hb}$ and $X_D$, which is possible since $N_{ha} \neq 0$. Then $S_h$ is $y_h = 0$. Take $w_h = e_a$ in @eq:dsub-expansion. It adds $t_hN_{ha}$ to $y_h$ and changes no other coordinate. So $\theta_0$ is the least weight of a $j$ such that the coefficient of $y^j$ in $P$, a polynomial in the $X_{hb}$ and $X_D$, is not $0$.

*Step 2: one pair of coordinates.* Write $P = \sum_\mu X_D^\mu P_\mu$, where the $P_\mu$ are polynomials in the $X_{ha}$ and $X_{hb}$. They have integer coefficients, $H(P_\mu) \leq H(P)$, and $P_\mu$ has degree at most $r_h$ in the pair of block $h$. Choose $\mu$ with $P_\mu \neq 0$ such that $P_\nu = 0$ for every $\nu \neq \mu$ with $\nu \leq \mu$ in each entry. In the new coordinates $X_{ha} = (y_h - N_{hb}X_{hb} - \dots)/N_{ha}$, where the dots stand for terms in $X_D$. So $X_D^\nu P_\nu$ contributes only to the powers $X_D^{\nu'}$ with $\nu' \geq \nu$. By the choice of $\mu$, the coefficient of $X_D^\mu$ is $R = P_\mu$ at $X_{ha} = (y_h - N_{hb}X_{hb})/N_{ha}$. The coefficient of $y^j$ in $R$ is the coefficient of $X_D^\mu$ in the coefficient of $y^j$ in $P$. So it is $0$ for the weights below $\theta_0$.

*Step 3: a fraction.* Let $G(x_1, \dots, x_m) = P_\mu$ at $X_{ha} = x_h$ and $X_{hb} = 1$. Then $G \neq 0$, since $P_\mu$ is homogeneous in each pair. It has integer coefficients, degree at most $r_h$ in $x_h$, and $H(G) \leq H(P)$. With $X_{hb} = 1$ we get $y_h = N_{ha}(x_h - p_h/q_h)$. So the Taylor coefficient of $G$ at $(p_1/q_1, \dots, p_m/q_m)$ for $j$ is $\prod_hN_{ha}^{j_h}$ times the coefficient of $y^j$ in $R$ at $X_{hb} = 1$. It is $0$ for weights below $\theta_0$, and $\operatorname{ind}G \geq \theta_0$ with the weights $1/r_h$.

*Step 4: the hypotheses.* Hypotheses 1 and 2 of @thm:drot-roth-lemma with $d_h = r_h$ are 1 and 2 here. Since $H_h^{1/(n-1)} \leq q_h \leq H_h$, hypothesis 3 gives $q_h^{r_h} \geq H_h^{r_h/(n-1)} \geq H_1^{r_1} \geq q_1^{r_1}$ and $q_1^\omega \geq H_1^{\omega/(n-1)} \geq 64$. Hypothesis 4 gives $H(G) \leq H_1^{\omega r_1/(n-1)} \leq q_1^{\omega r_1}$. So $\theta_0 \leq \operatorname{ind}G \leq 10\,\omega^{2^{1-m}}$.
:::

In @sec:dsub-three the $S_h$ are the planes $S(Q_h)$ of @prop:dsub-dichotomy, with $H_h$ at least $Q_h^\gamma/\sqrt n$.

::: check chk:dsub-roth-lemma
1. For $N = (4, 6, 9)$, find $a$, the numbers $g_b$, and a good $b$.
2. Why can the proof not take $X_D = 0$, that is $\mu = 0$, in Step 2?
3. Which hypothesis of @thm:dsub-roth-lemma fails for $P = (N_1 \cdot X_1)^{r_1}$ and $m = 1$, and what is the index of this $P$?
:::
