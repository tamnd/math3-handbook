---
title: The polynomial
---

## Volume of a sum

In this section $K_1, \dots, K_m$ are convex bodies in $\mathbb{R}^n$, $m \ge 1$, and for $\lambda = (\lambda_1, \dots, \lambda_m)$ with all $\lambda_i \ge 0$ we write $K(\lambda) = \lambda_1 K_1 + \dots + \lambda_m K_m$. For two rectangles we can compute everything.

::: example ex:mixv-rectangles (Two rectangles)
Let $R = [0, 1] \times [0, 4]$ and $S = [0, 4] \times [0, 1]$. Then $\lambda R + \mu S = [0, \lambda + 4\mu] \times [0, 4\lambda + \mu]$, so
$$ \operatorname{vol}(\lambda R + \mu S) = 4\lambda^2 + 17\lambda\mu + 4\mu^2 = 4\lambda^2 + 2 \cdot \frac{17}{2} \lambda\mu + 4\mu^2 . $$
The area is a homogeneous polynomial of degree $2$ in $\lambda$ and $\mu$. Its value at $\lambda = \mu = 1$ is $25$, the area of $[0, 5]^2$.
:::

We write a homogeneous polynomial $p$ of degree $n$ in $m$ variables in the form $p(\lambda) = \sum c(i_1, \dots, i_n) \lambda_{i_1} \cdots \lambda_{i_n}$, where the sum runs over all $i_1, \dots, i_n \in \{1, \dots, m\}$. The function $c$ is symmetric: its value does not change when we permute $i_1, \dots, i_n$. Such a form exists and is unique. Indeed, let $b_\alpha$ be the coefficient of the monomial $\lambda^\alpha = \lambda_1^{\alpha_1} \cdots \lambda_m^{\alpha_m}$. Let $\alpha(i)$ count how often each index occurs in $(i_1, \dots, i_n)$. Exactly $n!/\alpha!$ sequences have the count $\alpha$, so the form holds if and only if $c(i) = b_{\alpha(i)} \, \alpha(i)!/n!$. In @ex:mixv-rectangles, $c(1, 2) = c(2, 1) = 17/2$.

A polynomial that is $0$ on a nonempty open set $W$ is the zero polynomial. Indeed, all its partial derivatives vanish at a point $a \in W$, and these derivatives, divided by factorials, are its coefficients in powers of $\lambda - a$.

::: theorem thm:mixv-polynomial (The volume of a sum is a polynomial) {lean="none: Mathlib has no mixed volumes"}
There is exactly one homogeneous polynomial $p$ of degree $n$ in $m$ variables with $\operatorname{vol}(K(\lambda)) = p(\lambda)$ for all $\lambda \in [0, \infty)^m$. So there are unique symmetric coefficients $c(i_1, \dots, i_n)$ with
$$ \operatorname{vol}(\lambda_1 K_1 + \dots + \lambda_m K_m) = \sum_{i_1 = 1}^m \cdots \sum_{i_n = 1}^m c(i_1, \dots, i_n) \, \lambda_{i_1} \cdots \lambda_{i_n} . $$ {#eq:mixv-polynomial}
:::

The plan of the proof has four steps.

1. For polytopes and $\lambda_i > 0$, the facet normals of $K(\lambda)$ do not depend on $\lambda$.
2. Then @prop:mixv-cone-formula and induction on $n$ give a polynomial on the open orthant.
3. Continuity of the volume extends it to the closed orthant.
4. For bodies, polynomials that converge at finitely many well chosen points have converging coefficients.

::: proof
Uniqueness: two such polynomials agree on the open set $(0, \infty)^m$, so they are equal.

*Step 1.* Let $P_1, \dots, P_m$ be polytopes and $P(\lambda) = \sum \lambda_i P_i$. For sets $A, A'$ we have $\operatorname{aff}(A + A') = \operatorname{aff} A + \operatorname{aff} A'$: an affine combination $\sum_j \alpha_j a_j + \sum_k \beta_k a'_k$ is $\sum_{j, k} \alpha_j \beta_k (a_j + a'_k)$. For $\lambda_i > 0$, @cor:cbod-face-sum gives $F(P(\lambda), u) = \sum \lambda_i F(P_i, u)$. So the linear space parallel to $\operatorname{aff} F(P(\lambda), u)$ is the sum of the spaces parallel to $\operatorname{aff} F(P_i, u)$, and it does not depend on $\lambda \in (0, \infty)^m$. The same holds for $P(\lambda)$ itself. So $U = U(P(\lambda))$ and $\dim P(\lambda)$ do not depend on $\lambda$.

*Step 2.* We show by induction on $n$ that $\operatorname{vol}(P(\lambda))$ is a homogeneous polynomial of degree $n$ on $(0, \infty)^m$. For $n = 1$, $P_i = [a_i, b_i]$ and $P(\lambda) = [\sum \lambda_i a_i, \sum \lambda_i b_i]$ has the length $\sum \lambda_i (b_i - a_i)$. Let $n \ge 2$. If $\dim P(\lambda) < n$, the volume is $0$. Otherwise @prop:mixv-cone-formula and @prop:cbod-support-rules give
$$ n \operatorname{vol}(P(\lambda)) = \sum_{u \in U} \Big( \sum_{i=1}^m \lambda_i h_{P_i}(u) \Big) \Big| \sum_{i=1}^m \lambda_i F(P_i, u) \Big|_{n-1} . $$
For $u \in U$ choose $x_i \in F(P_i, u)$ and put $G_i = F(P_i, u) - x_i$, a polytope in $u^\perp$. The set $\sum \lambda_i F(P_i, u)$ is the translate of $\sum \lambda_i G_i$ by $\sum \lambda_i x_i$. By the induction hypothesis in the space $u^\perp$ of dimension $n - 1$, its $(n-1)$-volume is a homogeneous polynomial of degree $n - 1$. So the right side is a homogeneous polynomial of degree $n$.

*Step 3.* By @prop:cbod-support-rules, $h_{P(\lambda)} = \sum \lambda_i h_{P_i}$, so $\lambda \mapsto P(\lambda)$ is continuous for the distance of @prop:cbod-metric. The volume is continuous (@prop:cbod-volume), and so is the polynomial. So they agree on $[0, \infty)^m$.

*Step 4.* Let $H$ be the space of homogeneous polynomials of degree $n$ in $m$ variables; it has finite dimension. For a finite set $A \subseteq (0, \infty)^m$ let $Z_A \subseteq H$ be the space of polynomials that vanish on $A$. A larger set gives a smaller space, so some $A$ gives the least dimension. Then $Z_{A \cup \{a\}} \subseteq Z_A$ has the same dimension, so $Z_{A \cup \{a\}} = Z_A$ for all $a$, and each $p \in Z_A$ vanishes on $(0, \infty)^m$. Hence $Z_A = \{0\}$, and the linear map $E(p) = (p(a))_{a \in A}$ is injective on $H$.

By @thm:cbod-polytopes choose polytopes $P_i^{(k)} \to K_i$. As in Step 3, $\sum \lambda_i P_i^{(k)} \to K(\lambda)$, so the polynomials $p_k$ of the polytopes satisfy $p_k(\lambda) \to \operatorname{vol}(K(\lambda))$ for each $\lambda$. The vectors $E(p_k)$ converge, their limit lies in the closed space $E(H)$, and the inverse of $E$ on $E(H)$ is linear. So the coefficients of $p_k$ converge to those of some $p \in H$, and $p(\lambda) = \lim p_k(\lambda) = \operatorname{vol}(K(\lambda))$.
:::

## Mixed volumes

The coefficient $c(i_1, \dots, i_n)$ is defined with the help of all $m$ bodies. It depends only on the $n$ bodies $K_{i_1}, \dots, K_{i_n}$.

::: proposition prop:mixv-alternating (Alternating sums) {lean="none: Mathlib has no mixed volumes"}
Let $c$ be the coefficients of @thm:mixv-polynomial for $K_1, \dots, K_m$.

1. For bodies $L_1, \dots, L_n$ and their coefficients $c_L$,
   $$ n! \, c_L(1, 2, \dots, n) = \sum_{\varnothing \ne J \subseteq \{1, \dots, n\}} (-1)^{n - |J|} \operatorname{vol}\Big( \sum_{j \in J} L_j \Big) . $$ {#eq:mixv-alternating}
2. For all indices, $c(i_1, \dots, i_n) = c_L(1, \dots, n)$ with $L_k = K_{i_k}$. So $c(i_1, \dots, i_n)$ depends only on $K_{i_1}, \dots, K_{i_n}$.
3. $c(i, i, \dots, i) = \operatorname{vol}(K_i)$.
:::

::: proof
Part 3 is @eq:mixv-polynomial at $\lambda = e_i$.

Part 1. Let $q(\mu) = \operatorname{vol}(\sum \mu_j L_j) = \sum_\alpha b_\alpha \mu^\alpha$, and let $1_J$ be the vector with the entries $1$ on $J$ and $0$ elsewhere. Then $q(1_J) = \sum_{\operatorname{supp} \alpha \subseteq J} b_\alpha$, and
$$ \sum_{J \ne \varnothing} (-1)^{n - |J|} q(1_J) = \sum_\alpha b_\alpha \sum_{J \supseteq \operatorname{supp} \alpha} (-1)^{n - |J|} . $$
The inner sum is $(1 - 1)^{n - |\operatorname{supp} \alpha|}$, which is $0$ unless $\operatorname{supp} \alpha = \{1, \dots, n\}$. With $|\alpha| = n$ this leaves $\alpha = (1, \dots, 1)$, and $b_{(1, \dots, 1)} = n! \, c_L(1, \dots, n)$.

Part 2. For $\mu \in [0, \infty)^n$ we have $\sum_k \mu_k L_k = K(\lambda)$ with $\lambda_j = \sum_{k : i_k = j} \mu_k$. So $q(\mu) = \sum_j c(j_1, \dots, j_n) \lambda_{j_1} \cdots \lambda_{j_n}$, and both sides are polynomials in $\mu$. In the product $\lambda_{j_1} \cdots \lambda_{j_n}$ the monomial $\mu_1 \cdots \mu_n$ comes once for each permutation $\sigma$ with $j_r = i_{\sigma(r)}$ for all $r$. So its coefficient on the right is $\sum_\sigma c(i_{\sigma(1)}, \dots, i_{\sigma(n)}) = n! \, c(i_1, \dots, i_n)$, and on the left it is $n! \, c_L(1, \dots, n)$.
:::

::: definition def:mixv-mixed-volume (Mixed volume) {lean="none: Mathlib has no mixed volumes"}
For convex bodies $K_1, \dots, K_n$ in $\mathbb{R}^n$, the **mixed volume** $V(K_1, \dots, K_n)$ is the coefficient $c(1, \dots, n)$ of @thm:mixv-polynomial for the list $K_1, \dots, K_n$. By @eq:mixv-alternating it is $1/n!$ times the alternating sum of the volumes of the sums $\sum_{j \in J} K_j$.
:::

By @prop:mixv-alternating, the coefficients of @eq:mixv-polynomial for any list are $c(i_1, \dots, i_n) = V(K_{i_1}, \dots, K_{i_n})$, and $V(K, \dots, K) = \operatorname{vol}(K)$. We write $V(K[j], L[n - j])$ for the mixed volume with $j$ copies of $K$ and $n - j$ copies of $L$. For two bodies and $s, t \ge 0$, @eq:mixv-polynomial reads
$$ \operatorname{vol}(sK + tL) = \sum_{j=0}^n \binom{n}{j} s^j t^{n-j} \, V(K[j], L[n - j]) . $$ {#eq:mixv-binomial}

In @ex:mixv-rectangles, @eq:mixv-alternating gives $2 V(R, S) = 25 - 4 - 4 = 17$, so $V(R, S) = 17/2$. For the cube of @ex:mixv-cube in $\mathbb{R}^3$, @eq:mixv-binomial with $s = 1$ gives $3V(Q, Q, B) = 6$ and $3V(Q, B, B) = 3\pi$.

::: check chk:mixv-polynomial

1. For $R$ and $S$ of @ex:mixv-rectangles, find $V(R, R)$, $V(S, S)$ and $V(R, S)$, and the area of $2R + 3S$.
2. Write out @eq:mixv-alternating for $n = 2$ and for $n = 3$.
3. Why does Step 1 of the proof of @thm:mixv-polynomial need $\lambda_i > 0$?
:::
