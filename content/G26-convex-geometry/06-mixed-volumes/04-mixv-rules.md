---
title: Rules
---

## The derivative of the volume

By @eq:mixv-binomial, $\operatorname{vol}(K + tL) = \operatorname{vol}(K) + n V(K[n-1], L) \, t + O(t^2)$ as $t \downarrow 0$. So $nV(K[n-1], L)$ is the derivative of $t \mapsto \operatorname{vol}(K + tL)$ at $t = 0$ from the right. For polytopes we compute this derivative from the facets. For the square $Q = [0, 1]^2$ and the segment $S = [0, e_1]$, $Q + tS = [0, 1 + t] \times [0, 1]$ grows by $t$ times the right edge, and $2V(Q, S) = 1$.

::: lemma lem:mixv-first-variation (The first variation for polytopes) {lean="none: Mathlib has no mixed volumes"}
Let $P$ and $Q$ be polytopes in $\mathbb{R}^n$, $n \ge 2$, with $\dim P = n$. Then
$$ n V(P[n-1], Q) = \sum_{u \in U(P)} h_Q(u) \, |F(P, u)|_{n-1} . $$
:::

::: proof
A translation of $Q$ by $z$ moves $P + tQ$ by $tz$ and changes the right side by $\langle z, \sum_u |F(P, u)|_{n-1} u \rangle = 0$ (@prop:mixv-closed). So we may assume $0 \in Q$; then $h_Q \ge 0$. By Step 1 of the proof of @thm:mixv-polynomial, $U = U(P + tQ)$ does not depend on $t > 0$. Also $U(P) \subseteq U$, since $F(P + tQ, u) \supseteq F(P, u) + tq$ for $q \in F(Q, u)$. By @eq:mixv-facets for $P + tQ$ and for $P$,
$$ P + tQ = \{ x : \langle x, u \rangle \le h_P(u) + t h_Q(u), \ u \in U \}, \qquad P = \{ x : \langle x, u \rangle \le h_P(u), \ u \in U \} . $$
Let $U = \{u_1, \dots, u_N\}$, and let $P_k$ be the set given by the bounds $h_P(u_j) + t h_Q(u_j)$ for $j \le k$ and $h_P(u_j)$ for $j > k$. Then $P = P_0 \subseteq P_1 \subseteq \dots \subseteq P_N = P + tQ$. We show that $\operatorname{vol}(P_k \setminus P_{k-1})/t \to h_Q(u_k) |F(P, u_k)|_{n-1}$; the sum over $k$ then gives the claim.

Fix $k$, and put $u = u_k$, $h = h_P(u)$, $c = h_Q(u)$ and $F = F(P, u)$. If $c = 0$, the set $D = P_k \setminus P_{k-1}$ is empty; let $c > 0$. The set $D$ consists of the points of $P_k$ with $h < \langle x, u \rangle \le h + tc$. Let $D(s)$ be its section by the hyperplane $\langle x, u \rangle = s$, and let $\pi$ be the orthogonal projection onto $H = \{ \langle x, u \rangle = h \}$. By @prop:cvar-rotation and @thm:fub-tonelli, $\operatorname{vol}(D) = \int_h^{h + tc} |\pi(D(s))|_{n-1} \, ds$. It is enough to show that $|\pi(D(s))|_{n-1} \to |F|_{n-1}$ as $t \downarrow 0$, uniformly in $s$.

*Upper bound.* Let $R = \max_{q \in Q} |q|$ and $t \le 1$. A point $x \in D(s)$ is $p + tq$ with $p \in P$ and $q \in Q$, so $\langle p, u \rangle \ge s - tR > h - tR$ and $|\pi x - \pi p| \le tR$. So $\pi(D(s))$ lies in the compact set $G_t$ of points of $H$ at distance at most $tR$ from $\pi(P \cap \{ \langle x, u \rangle \ge h - tR \})$. The sets $G_t$ decrease as $t \downarrow 0$, and by compactness their intersection is $\pi(F) = F$. So $|G_t|_{n-1} \to |F|_{n-1}$ (@thm:salg-continuity).

*Lower bound.* If $\dim F < n - 1$ there is nothing to prove, so let $F$ be a facet. For $\delta > 0$ let $F_\delta$ be the set of $y \in F$ with $\langle y, u_j \rangle \le h_P(u_j) - \delta$ for all $j \ne k$. For $t \le \delta/c$ and $y \in F_\delta$ the point $y + (s - h)u$ satisfies all the bounds of $P_k$ and lies in $D(s)$, so $F_\delta \subseteq \pi(D(s))$. As $\delta \downarrow 0$, $F_\delta$ increases to the set of $y \in F$ with $\langle y, u_j \rangle < h_P(u_j)$ for all $j \ne k$. The rest of $F$ lies in the sets $F \cap F(P, u_j)$. Such a set is $F$ itself only if $u_j = u$ (@thm:pltp-facets, part 2); otherwise it is a proper face of $F$ and has dimension at most $n - 2$ (@prop:pltp-faces). So $|F_\delta|_{n-1} \to |F|_{n-1}$.
:::

## The facet formula

For polytopes $F_1, \dots, F_{n-1}$ in hyperplanes orthogonal to a unit vector $u$, let $v(F_1, \dots, F_{n-1})$ be the mixed volume in the space $u^\perp$ of the translates $F_i - x_i$ with $x_i \in F_i$. It does not depend on the points $x_i$, since $|\sum \lambda_i (F_i - x_i)|_{n-1} = |\sum \lambda_i F_i|_{n-1}$. For $n = 2$, $v(F_1)$ is the length of $F_1$.

::: proposition prop:mixv-facet-formula (The facet formula) {lean="none: Mathlib has no mixed volumes"}
Let $P_1, \dots, P_{n-1}, Q$ be polytopes in $\mathbb{R}^n$, $n \ge 2$. Then
$$ n V(P_1, \dots, P_{n-1}, Q) = \sum_{u \in U(P_1 + \dots + P_{n-1})} h_Q(u) \, v(F(P_1, u), \dots, F(P_{n-1}, u)) . $$ {#eq:mixv-facet-formula}
:::

::: proof
Let $P_0 = [-1, 1]^n$, and for $\lambda \in (0, \infty)^n$ let $P = \sum_{i=0}^{n-1} \lambda_i P_i$. Then $\dim P = n$, and $U(P) = U^*$ does not depend on $\lambda$. The polynomial $\operatorname{vol}(sP + tQ)$ in $s, t$ is also $\operatorname{vol}(\sum s\lambda_i P_i + tQ)$. Its coefficient of $s^{n-1} t$ is $nV(P[n-1], Q)$ by @eq:mixv-binomial, and $n \sum \lambda_{i_1} \cdots \lambda_{i_{n-1}} V(P_{i_1}, \dots, P_{i_{n-1}}, Q)$ by @eq:mixv-polynomial. In the same way @eq:mixv-polynomial in $u^\perp$ expands $|F(P, u)|_{n-1} = |\sum \lambda_i F(P_i, u)|_{n-1}$. So @lem:mixv-first-variation is an identity of two polynomials in $\lambda$:
$$ n \sum_{i_1, \dots, i_{n-1}} \lambda_{i_1} \cdots \lambda_{i_{n-1}} V(P_{i_1}, \dots, P_{i_{n-1}}, Q) = \sum_{u \in U^*} h_Q(u) \sum_{i_1, \dots, i_{n-1}} \lambda_{i_1} \cdots \lambda_{i_{n-1}} v(F(P_{i_1}, u), \dots, F(P_{i_{n-1}}, u)) . $$
The coefficients of $\lambda_1 \cdots \lambda_{n-1}$ are $(n-1)!$ times the two sides of @eq:mixv-facet-formula, but with the sum over $U^*$. If $u \in U^*$ is not in $U(P_1 + \dots + P_{n-1})$, then $\sum_{i \ge 1} \mu_i F(P_i, u)$ has dimension less than $n - 1$ for all $\mu \in (0, \infty)^{n-1}$ (Step 1 of the proof of @thm:mixv-polynomial). Its volume polynomial is then $0$, so $v(F(P_1, u), \dots) = 0$. Conversely $U(P_1 + \dots + P_{n-1}) \subseteq U^*$, as in the proof of @lem:mixv-first-variation.
:::

## The rules

::: theorem thm:mixv-rules (Rules for mixed volumes) {lean="none: Mathlib has no mixed volumes"}
Let $K_1, \dots, K_n, K_1', L$ be convex bodies in $\mathbb{R}^n$.

1. $V(K_1, \dots, K_n)$ does not change under a permutation of the bodies.
2. $V(\alpha K_1 + \beta K_1', K_2, \dots, K_n) = \alpha V(K_1, K_2, \dots, K_n) + \beta V(K_1', K_2, \dots, K_n)$ for $\alpha, \beta \ge 0$.
3. $V(K_1 + x_1, \dots, K_n + x_n) = V(K_1, \dots, K_n)$ for $x_i \in \mathbb{R}^n$.
4. $V(AK_1, \dots, AK_n) = |\det A| \, V(K_1, \dots, K_n)$ for each linear map $A$ of $\mathbb{R}^n$.
5. If $K_i^{(k)} \to K_i$ for each $i$, then $V(K_1^{(k)}, \dots, K_n^{(k)}) \to V(K_1, \dots, K_n)$.
6. $V(K_1, \dots, K_n) \ge 0$, and $K_1 \subseteq L$ implies $V(K_1, K_2, \dots, K_n) \le V(L, K_2, \dots, K_n)$.
:::

::: proof
Part 1 is part 2 of @prop:mixv-alternating for the list $K_1, \dots, K_n$ and a permutation of the indices, since $c$ is symmetric.

Part 2. Take the list $K_1, K_1', K_2, \dots, K_n$ with the variables $a, b, \lambda_2, \dots, \lambda_n$, and put $a = \alpha\mu$, $b = \beta\mu$. Then $\operatorname{vol}(\mu(\alpha K_1 + \beta K_1') + \sum \lambda_i K_i)$ has two expansions by @eq:mixv-polynomial. The coefficients of $\mu\lambda_2 \cdots \lambda_n$ are $n!$ times the two sides of part 2.

Parts 3 and 4. A translation and the map $A$ change $\operatorname{vol}(\sum \lambda_i K_i)$ by the factor $1$ and $|\det A|$ (@thm:cvar-linear). Compare the coefficients.

Part 5. By @eq:mixv-alternating, $V$ is a finite sum of volumes of sums. Sums of converging bodies converge, by @prop:cbod-support-rules and @prop:cbod-metric, and the volume is continuous (@prop:cbod-volume).

Part 6. First let all bodies be polytopes, and use induction on $n$. For $n = 1$, $V(K_1) = \operatorname{vol}(K_1)$. Let $n \ge 2$. By part 3 we may assume $0 \in K_n$, so $h_{K_n} \ge 0$, and the numbers $v$ in @eq:mixv-facet-formula are $\ge 0$ by induction. So $V \ge 0$. If $K_n \subseteq L$, then $h_{K_n} \le h_L$ (@prop:cbod-support-rules), and @eq:mixv-facet-formula gives monotony in the last body, so in each body by part 1. For bodies, choose polytopes $P_i \to K_i$ and $Q \to L$ (@thm:cbod-polytopes). Then $P_1 \subseteq \operatorname{conv}(P_1 \cup Q)$, and $\operatorname{conv}(P_1 \cup Q) \to \operatorname{conv}(K_1 \cup L) = L$, since its support function is $\max(h_{P_1}, h_Q)$. Part 5 gives the claims in the limit.
:::

## Positive mixed volumes

::: proposition prop:mixv-positive (Positive mixed volumes) {lean="none: Mathlib has no mixed volumes"}
Let $K_1, \dots, K_n$ be convex bodies in $\mathbb{R}^n$. Then $V(K_1, \dots, K_n) > 0$ if and only if there are segments $[a_i, a_i + w_i] \subseteq K_i$ with linearly independent $w_1, \dots, w_n$.
:::

::: proof
*If.* For the segments $S_i = [0, w_i]$ and the matrix $A$ with the columns $w_i$, $\sum \lambda_i S_i = A([0, \lambda_1] \times \dots \times [0, \lambda_n])$ has the volume $|\det A| \lambda_1 \cdots \lambda_n$. So $V(S_1, \dots, S_n) = |\det A|/n! > 0$, and parts 3 and 6 of @thm:mixv-rules give $V(K_1, \dots, K_n) \ge V(S_1, \dots, S_n)$.

*Only if, for polytopes.* We use induction on $n$; for $n = 1$, $V(K_1)$ is the length of $K_1$. Let $n \ge 2$ and $V > 0$. By part 3 we may assume $0 \in K_n$. Some term of @eq:mixv-facet-formula is positive: some $u$ has $h_{K_n}(u) > 0$ and $v(F(K_1, u), \dots, F(K_{n-1}, u)) > 0$. By induction in $u^\perp$ the faces $F(K_i, u)$, $i < n$, contain segments with independent directions $w_1, \dots, w_{n-1} \in u^\perp$. A point $x \in K_n$ has $\langle x, u \rangle > 0$, and $w_n = x \notin u^\perp$ is the direction of $[0, x] \subseteq K_n$.

*Only if, for bodies.* Let $E_i = \operatorname{aff} K_i$. The compact set $K_i$ lies in a cube $P_i$ of the space $E_i$. By part 6, $V(P_1, \dots, P_n) > 0$, so the $P_i$ contain segments with independent directions $w_i$, and $w_i$ is parallel to $E_i$. Choose $z_i \in \operatorname{relint} K_i$ (@prop:cvxh-relative-interior). Then $[z_i, z_i + \varepsilon w_i] \subseteq K_i$ for small $\varepsilon > 0$.
:::

So $V(K_1, \dots, K_n) > 0$ when all the bodies have interior points, and $V(K, \dots, K, L) = 0$ when $L$ is a point.

## Minkowski's first inequality

::: theorem thm:mixv-first (Minkowski's first inequality) {lean="none: Mathlib has no mixed volumes"}
Let $K$ and $L$ be convex bodies in $\mathbb{R}^n$, $n \ge 2$. Then
$$ V(K[n-1], L)^n \ge \operatorname{vol}(K)^{n-1} \operatorname{vol}(L) . $$ {#eq:mixv-first}
If $K$ and $L$ have interior points, equality holds if and only if $L = \lambda K + x$ with $\lambda > 0$. If $K$ has interior points and $L$ has none, equality holds if and only if $L$ is a point.
:::

::: proof
If $\operatorname{vol}(K) = 0$, the right side is $0$, and $V \ge 0$. Let $K$ have interior points. By @eq:mixv-binomial the limit $D(K, L)$ of @thm:brmk-first is $nV(K[n-1], L)$, and @eq:brmk-first gives $V(K[n-1], L) \ge \operatorname{vol}(K)^{(n-1)/n} \operatorname{vol}(L)^{1/n}$. Take the $n$-th power. Part 2 of @thm:brmk-first gives the case of equality when $L$ has interior points. If $L$ has none, equality means $V(K[n-1], L) = 0$. A segment in $L$ and $n - 1$ segments in $K$ in suitable directions would give $V > 0$ by @prop:mixv-positive, so $L$ contains no segment and is a point. Conversely $V(K[n-1], \{x\}) = 0$ by @prop:mixv-positive.
:::

**Minkowski's first inequality** is the Brunn-Minkowski inequality at the first order. With $L = B$ it compares the surface area of $K$ with that of a ball of the same volume; this is the isoperimetric inequality of @sec:mixv-steiner.

::: check chk:mixv-rules

1. Compute $2V(Q, S)$ for $Q = [0, 1]^2$ and $S = [0, e_1]$ by @eq:mixv-facet-formula and by @eq:mixv-alternating.
2. Find $V([0, e_1], [0, e_1 + e_2])$ and $V([0, e_1], [0, 2e_1])$ in the plane.
3. Why does part 6 of @thm:mixv-rules need the induction to start with $0 \in K_n$?
:::
