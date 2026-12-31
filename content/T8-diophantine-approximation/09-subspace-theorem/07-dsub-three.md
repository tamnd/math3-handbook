---
title: The proof for three variables
---

First we show that the hyperplane $S(Q)$ of the first $n - 1$ minima takes only finitely many values. Then two more tools treat the cases in which only $\lambda_1(Q)$ is small.

## The penultimate minimum

::: theorem thm:dsub-penultimate (Schmidt's theorem on the penultimate minimum) {lean="none: rests on Roth's lemma, which is not in Mathlib"}
Let $n \geq 2$, let $L_1, \dots, L_n$ be independent forms with real algebraic coefficients, $c \in \mathbb{R}^n$ with $\sum c_i = 0$, and $\delta > 0$. There are $Q_0$ and finitely many hyperplanes such that for every $Q \geq Q_0$ with $\lambda_{n-1}(Q) \leq Q^{-\delta}$ we have $\lambda_{n-1}(Q) < \lambda_n(Q)$, and $S(Q)$ is one of these hyperplanes.
:::

If $\lambda_{n-1} < \lambda_n$, then $S(Q)$ does not depend on the choice of the $v_j$: by @prop:dgeo-minima-attained it is the span of all integer points $x$ with $\lvert x\rvert_{\Pi_c(Q)} < \lambda_n(Q)$.

::: proof
By the rescaling at the end of @sec:dsub-parametric we may assume $\lvert c_i\rvert \leq 1$ and $\delta \leq 1$. Since $\lambda_1 \cdots \lambda_{n-1} \leq Q^{-(n-1)\delta}$, @eq:dsub-product gives $\lambda_n(Q) \geq (\lvert D\rvert/n!)\,Q^{(n-1)\delta} > 1 > \lambda_{n-1}(Q)$ for large $Q$.

If $V(I) \neq 0$, part 1 of @prop:dsub-dichotomy gives one hyperplane for all large $Q$. Let $V(I) = 0$, and suppose that the set $\mathcal{Q}$ of all $Q$ with $\lambda_{n-1}(Q) \leq Q^{-\delta}$ is unbounded. We derive a contradiction, so $\mathcal{Q}$ is bounded and the theorem holds with $Q_0$ above it. Let $C$ and $C'$ be the constants of @prop:dsub-polynomial and @lem:dsub-vanishing, which depend only on the forms and $\delta$. Write $H_h = \lvert N(Q_h)\rvert$. By @prop:dsub-dichotomy, $Q^{\gamma/2} \leq \lvert N(Q)\rvert \leq Q^n$ for large $Q \in \mathcal{Q}$, with $\gamma = (n - 1)\delta/(2d)$.

The numbers are chosen in this order. Each choice depends only on the earlier ones.

1. $\varepsilon = \delta/(4n)$ and $\rho = 2n^2/\gamma$.
2. An integer $m \geq nd\rho/(2\varepsilon^2)$.
3. $\theta = \delta m/(8\rho)$ and $\omega = \min(10^{-2^{m-1}}, (\theta/20)^{2^{m-1}})$. Then $10\,\omega^{2^{1-m}} \leq \theta/2$.
4. $Q_1 \in \mathcal{Q}$ so large that $Q_1 > C'$, $H_1^{\omega/(n-1)} \geq \max(64, C^2)$, and $Q^{\gamma/2} \leq \lvert N(Q)\rvert \leq Q^n$ for all $Q \in \mathcal{Q}$ with $Q \geq Q_1$.
5. For $h = 1, \dots, m - 1$, a number $Q_{h+1} \in \mathcal{Q}$ with $Q_{h+1} \geq Q_h$ and $H_{h+1} \geq H_h^{2(n-1)/\omega}$. It exists, since $H(S(Q)) \geq Q^\gamma$ is unbounded on $\mathcal{Q}$.
6. An integer $r_1$ with $\omega r_1\log H_1 \geq 2\log H_m$, and $r_h = \lceil(n - 1)r_1\log H_1/\log H_h\rceil$ for $h \geq 2$.
7. The polynomial $P$ of @prop:dsub-polynomial for these $m$, $r$, $\varepsilon$, $\rho$ and $Q_1, \dots, Q_m$.

We check the hypotheses in numbered steps.

*Step 1: the degrees.* By step 6, $\log H_h \leq \log H_m \leq \frac\omega2r_1\log H_1$. So for $h \geq 2$ the number $r_h\log H_h$ lies between $(n - 1)r_1\log H_1$ and $nr_1\log H_1$, and $r_h \geq (n - 1)r_1\log H_1/\log H_m \geq 2/\omega$. With step 5,
$$ r_{h+1} \leq \frac{(n-1)r_1\log H_1}{\log H_{h+1}} + 1 \leq \frac\omega{2(n-1)}\cdot\frac{(n-1)r_1\log H_1}{\log H_h} + 1 \leq \frac\omega2r_h + 1 \leq \omega r_h . $$
For $h \geq 2$ the fraction in the middle is at most $r_h$, and for $h = 1$ it is $(n - 1)r_1$. The last step uses $r_h \geq 2/\omega$, and $r_1 \geq 2/\omega$ holds by step 6. This is hypothesis 2 of @thm:dsub-roth-lemma, and $\sum r_h \leq 2r_1$.

*Step 2: the ratio $\rho$.* Since $\frac\gamma2\log Q_h \leq \log H_h \leq n\log Q_h$, step 1 (and for $h = 1$ the definition) gives $E_h = r_h\log Q_h$ between $r_1\log H_1/n$ and $(2n/\gamma)r_1\log H_1$ for all $h$. So $\beta_h \leq 2n^2/\gamma = \rho$, as @sec:dsub-index assumes, and @prop:dsub-polynomial applies by step 2 of the list.

*Step 3: vanishing.* All $Q_h$ lie in $\mathcal{Q}$, $Q_h \geq Q_1 > C'$, and $\varepsilon = \delta/(4n)$. So by @lem:dsub-vanishing, $P$ has an index of at least $\theta$ along $S(Q_1) \times \dots \times S(Q_m)$.

*Step 4: Roth's lemma.* Hypothesis 1 of @thm:dsub-roth-lemma holds by step 3 of the list, and 2 by Step 1. Hypothesis 3 holds by step 6 and step 4 of the list. Hypothesis 4 holds since $H(P) \leq C^{\sum r_h} \leq C^{2r_1} \leq H_1^{\omega r_1/(n-1)}$. So the index is at most $10\,\omega^{2^{1-m}} \leq \theta/2$.

Steps 3 and 4 contradict each other.
:::

The theorem holds for every $n$. It does not give @thm:dsub-parametric for $n \geq 3$, since a solution makes only $\lambda_1(Q)$ small.

## Davenport's lemma

The next lemma raises a small first minimum by shrinking the body in one direction. @fig:dsub-davenport shows it for two forms.

::: figure fig:dsub-davenport {fig=t8-dsub-davenport width=0.95}
The lattice $\{(q, q\sqrt2 - p)\}$ in the coordinates $u_1 = L_1$, $u_2 = L_2$, with the box $\lvert u_1\rvert \leq A_1$, $\lvert u_2\rvert \leq A_2$ (left) and with $A_2$ divided by $R = 3$ (right). The norm of $v_1$ grows by the factor $R$, and the second minimum by a bounded factor.
:::

::: lemma lem:dsub-davenport (Davenport's lemma) {lean="none: Mathlib has no successive minima of a lattice"}
Let $K$ be the body $\lvert L_k(x)\rvert \leq A_k$ for $k = 1, \dots, n$, with minima $\lambda_1, \dots, \lambda_n$ for $\mathbb{Z}^n$, and let $v_1$ attain $\lambda_1$. Choose $k$ with $\lvert L_k(v_1)\rvert = \lambda_1A_k$. Let $R \geq 1$ with $R\lambda_1 \leq \lambda_2$, and let $K'$ be the body with $A_k$ replaced by $A_k/R$, with minima $\nu_j$. Then
$$ \nu_1 = R\lambda_1 , \qquad \lambda_j \leq \nu_j \leq \frac{C_n\,n!}{2^n}\,\lambda_j \quad (j = 2, \dots, n) . $$
For $n = 3$ the constant is $\frac34C_3 = 59.54\ldots$.
:::

::: proof
The norm of $K'$ is $\lvert x\rvert_{K'} = \max(R\lvert L_k(x)\rvert/A_k, \max_{l\neq k}\lvert L_l(x)\rvert/A_l)$. So $\lvert x\rvert_K \leq \lvert x\rvert_{K'} \leq R\lvert x\rvert_K$, and $\lambda_j \leq \nu_j$ for all $j$.

*The first minimum.* We have $\lvert v_1\rvert_{K'} = \max(R\lambda_1, \text{terms} \leq \lambda_1) = R\lambda_1$. The vector $v_1$ is primitive, since $v_1/t$ with an integer $t \geq 2$ would be shorter. So an integer point $x \neq 0$ on the line of $v_1$ is $tv_1$ with $\lvert t\rvert \geq 1$, and $\lvert x\rvert_{K'} \geq R\lambda_1$. A point $x$ off this line has $\lvert x\rvert_{K'} \geq \lvert x\rvert_K \geq \lambda_2 \geq R\lambda_1$, by @prop:dgeo-minima-attained. So $\nu_1 = R\lambda_1$.

*The other minima.* $\operatorname{vol}K' = \operatorname{vol}K/R$. @cor:dgeo-second-general for $K'$ and part 1 of @thm:dgeo-second-theorem for $K$ give
$$ \nu_1\cdots\nu_n \leq \frac{C_nR}{\operatorname{vol}K} \leq \frac{C_n\,n!}{2^n}\,R\,\lambda_1\cdots\lambda_n . $$
Divide by $\nu_1 = R\lambda_1$. Each factor $\nu_j/\lambda_j$ with $j \geq 2$ is at least $1$, so each one is at most the product $\prod_{j\geq2}\nu_j/\lambda_j \leq C_nn!/2^n$.
:::

A program tested the lemma on $1000$ random lattices for $n = 3$, each with three values of $R$ between $1$ and $\lambda_2/\lambda_1$. The largest ratio $\nu_j/\lambda_j$ was $1.68\ldots$, and $\nu_1 = R\lambda_1$ held every time.

## Three variables

::: theorem thm:dsub-three (The parametric theorem for three variables) {lean="none: rests on Roth's lemma, which is not in Mathlib"}
@thm:dsub-parametric holds for $n = 3$. So @thm:dsub-subspace holds for $n = 3$.
:::

::: proof
The second sentence follows from the first by @prop:dsub-reduction. Let $\lvert c_i\rvert \leq 1$ and $\delta \leq 1$, and let $x \neq 0$ be an integer point with $\lvert x\rvert_{\Pi_c(Q)} \leq Q^{-\delta}$, so that $\lambda_1(Q) \leq Q^{-\delta}$. There are three cases for $\lambda_2(Q)$. Each case uses @thm:dsub-penultimate for one of finitely many systems, and $Q_0$ is the largest of their bounds.

*Case 1: $\lambda_2 \leq Q^{-\delta/2}$.* @thm:dsub-penultimate with $\frac\delta2$ puts $S(Q)$ in a finite set. Since $\lvert x\rvert_{\Pi_c(Q)} \leq Q^{-\delta} < \lambda_3(Q)$, the point $x$ lies in $S(Q)$.

*Case 2: $Q^{-\delta/2} < \lambda_2 \leq Q^{\delta/12}$.* Here only $\lambda_1$ is small, and Davenport's lemma makes $\lambda_2$ small too. Take $R = Q^{\delta/2}$, so $R\lambda_1 \leq Q^{-\delta/2} < \lambda_2$. Let $k$ be as in @lem:dsub-davenport, and $c'' = c + \frac\delta6(1, 1, 1) - \frac\delta2e_k$. Then $\sum c''_i = 0$, and $\Pi_{c''}(Q) = Q^{\delta/6}K'$. Its minima are $\nu''_j = Q^{-\delta/6}\nu_j$, so $\nu''_1 \leq Q^{-2\delta/3}$ and $\nu''_2 \leq 59.6\,Q^{-\delta/12} \leq Q^{-\delta/24}$ for large $Q$. So @thm:dsub-penultimate for $c''$ and $\frac\delta{24}$ puts the plane $S''(Q)$ of $\Pi_{c''}(Q)$ in a finite set. There are three vectors $c''$, one for each $k$. Finally $\lvert x\rvert_{\Pi_{c''}(Q)} \leq Q^{-2\delta/3}$, which is less than $\nu''_3$ by @eq:dsub-product. So $x \in S''(Q)$.

*Case 3: $\lambda_2 > Q^{\delta/12}$.* Here duality is used, and only here. By @eq:dsub-dual-minima with $i = 2$, the second minimum of the body $\Pi^\dagger$ of the dual forms $L^*_i$ with the exponents $-c$ is $\mu_2 \leq c(3)/\lambda_2 \leq Q^{-\delta/24}$ for large $Q$. The forms $L^*_i$ have real algebraic coefficients, the entries of $M^{-\mathsf T}$. So @thm:dsub-penultimate for them and $\frac\delta{24}$ puts the plane $T(Q)$ of $w_1, w_2$ in a finite set, where $w_j$ attain $\mu_1$ and $\mu_2$. Now
$$ \lvert w_j \cdot x\rvert = \Bigl\lvert\sum_iL^*_i(w_j)L_i(x)\Bigr\rvert \leq \sum_i\mu_jQ^{-c_i}\,Q^{c_i-\delta} \leq 3\mu_jQ^{-\delta} < 1 , $$
so $w_j \cdot x = 0$ for $j = 1, 2$. So $x$ lies on the line $T(Q)^\perp$. A plane of the dual body gives a line for the first body, and finitely many planes give finitely many lines.

*Small $Q$.* For $Q < Q_0$ we have $\lvert L_i(x)\rvert \leq Q_0$, so $x$ is in a bounded set, and these points are finitely many.
:::

::: check chk:dsub-three
1. In Case 2, check that $\sum c''_i = 0$ and that $\Pi_{c''}(Q) = Q^{\delta/6}K'$.
2. Why does Case 3 give a line and not a plane?
3. In step 5 of the list, why must $Q_{h+1}$ be at least $Q_h$?
:::
