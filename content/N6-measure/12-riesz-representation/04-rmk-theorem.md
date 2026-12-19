---
title: The Riesz representation theorem
---

::: theorem thm:rmk-riesz (Riesz representation theorem for positive functionals)
Let $\Lambda$ be a positive linear functional on $C_c(X)$. There is exactly one Radon measure $\mu$ on $X$ with
$$ \Lambda f = \int f \, d\mu \qquad \text{for every } f \in C_c(X) . $$
It satisfies, for $U$ open and $K$ compact,
$$ \mu(U) = \sup \{ \Lambda f : f \prec U \} , \qquad \mu(K) = \inf \{ \Lambda f : K \prec f \} . $$ {#eq:rmk-formulas}
:::

The **Riesz representation theorem for positive functionals** is also named after Riesz, Markov and Kakutani. The formulas say how to find $\mu$. In @fig:rmk-opening, the tents $t_h \prec (1, 2)$ give values $\Lambda t_h$ that increase to $\mu((1, 2))$, and the tents $T_h$ with $[1, 2] \prec T_h$ give values that decrease to $\mu([1, 2])$.

::: proof
Uniqueness. Let $\mu$ be a Radon measure with $\Lambda f = \int f \, d\mu$ on $C_c(X)$. If $f \prec U$, then $f \le \mathbf{1}_U$, so $\Lambda f \le \mu(U)$. If $K \subseteq U$ is compact, @thm:rmk-urysohn-lch gives $f$ with $K \prec f \prec U$, and $\Lambda f \ge \mu(K)$. Inner regularity on $U$ now gives the first formula of @eq:rmk-formulas. So $\Lambda$ fixes $\mu$ on the open sets, and by outer regularity on all Borel sets.

Existence. Define $\mu(U)$ for open $U$ by @eq:rmk-formulas. If $U \subseteq V$, then $f \prec U$ gives $f \prec V$, so $\mu(U) \le \mu(V)$. For every set $E \subseteq X$ let
$$ \mu^*(E) = \inf \{ \mu(U) : U \supseteq E, \ U \text{ open} \} . $$
Then $\mu^* = \mu$ on open sets. We prove five claims.

(1) $\mu^*$ is an outer measure. Only $f = 0$ has $f \prec \varnothing$, so $\mu^*(\varnothing) = 0$, and $\mu^*$ is monotone. Let $U = \bigcup_j U_j$ with open $U_j$, and $f \prec U$. Finitely many $U_j$ cover the compact set $\operatorname{supp} f$, say $U_1, \dots, U_n$. @prop:rmk-partition-unity gives $h_j \prec U_j$ with $\sum_j h_j = 1$ on $\operatorname{supp} f$. Then $f = \sum_j f h_j$ and $f h_j \prec U_j$, so $\Lambda f = \sum_j \Lambda(f h_j) \le \sum_j \mu(U_j)$. Hence $\mu(U) \le \sum_j \mu(U_j)$. For any sets $E_j$, choose open $U_j \supseteq E_j$ with $\mu(U_j) \le \mu^*(E_j) + \varepsilon 2^{-j}$. Then $\mu^*(\bigcup_j E_j) \le \sum_j \mu^*(E_j) + \varepsilon$.

(2) Open sets are measurable in the sense of Carathéodory. Let $V$ be open. We show $\mu^*(E) \ge \mu^*(E \cap V) + \mu^*(E \setminus V)$ when $\mu^*(E) < \infty$. First let $E = U$ be open. Take $f \prec U \cap V$ with $\Lambda f > \mu(U \cap V) - \varepsilon$, and then $g \prec U \setminus \operatorname{supp} f$ with $\Lambda g > \mu(U \setminus \operatorname{supp} f) - \varepsilon$. The supports of $f$ and $g$ are disjoint, so $f + g \prec U$, and
$$ \mu(U) \ge \Lambda f + \Lambda g > \mu(U \cap V) + \mu^*(U \setminus V) - 2 \varepsilon , $$
since $U \setminus V \subseteq U \setminus \operatorname{supp} f$. For a general $E$, take an open $U \supseteq E$ with $\mu(U) < \mu^*(E) + \varepsilon$, and apply the case of $U$. By @thm:omeas-caratheodory, $\mu^*$ is a measure on a $\sigma$-algebra that holds the open sets, and so the Borel sets. Let $\mu$ be its restriction to $\mathcal{B}(X)$. It is outer regular by its definition.

(3) The second formula of @eq:rmk-formulas holds, so $\mu(K) < \infty$. Let $K \prec f$ and $0 < \varepsilon < 1$. The open set $U_\varepsilon = \{f > 1 - \varepsilon\}$ contains $K$. If $g \prec U_\varepsilon$, then $g \le f/(1 - \varepsilon)$, so $\mu(K) \le \mu(U_\varepsilon) \le \Lambda f/(1 - \varepsilon)$. Let $\varepsilon \to 0$. Conversely, for an open $U \supseteq K$, take $f$ with $K \prec f \prec U$. Then $\Lambda f \le \mu(U)$, and outer regularity gives the infimum.

(4) $\mu$ is inner regular on open sets. Let $c < \mu(U)$, and take $f \prec U$ with $\Lambda f > c$. Let $K = \operatorname{supp} f$. For every open $V \supseteq K$ we have $f \prec V$, so $\Lambda f \le \mu(V)$. By outer regularity, $\mu(K) \ge \Lambda f > c$. So $\mu$ is a Radon measure.

(5) $\Lambda f = \int f \, d\mu$. Both sides are linear, and $f = f^+ - f^-$ with $f^\pm \in C_c(X)$. So we may take $0 \le f \le 1$. Fix $N \ge 1$. Let $K_0 = \operatorname{supp} f$, $K_j = \{f \ge j/N\}$ for $j = 1, \dots, N$, and
$$ f_j = \min\Big( \max\Big( f - \frac{j - 1}{N}, 0 \Big), \frac1N \Big) , \qquad j = 1, \dots, N . $$
Then $f = f_1 + \dots + f_N$, the function $N f_j$ is $1$ on $K_j$, and its support lies in $K_{j-1}$. So $K_j \prec N f_j$, and $N f_j \prec U$ for every open $U \supseteq K_{j-1}$. By (3) and outer regularity, $\mu(K_j) \le N \Lambda f_j \le \mu(K_{j-1})$. The same bounds hold for $N \int f_j \, d\mu$, since $\mathbf{1}_{K_j} \le N f_j \le \mathbf{1}_{K_{j-1}}$. Add over $j$: both $\Lambda f$ and $\int f \, d\mu$ lie between $\frac1N \sum_{j=1}^{N} \mu(K_j)$ and $\frac1N \sum_{j=0}^{N-1} \mu(K_j)$. So $|\Lambda f - \int f \, d\mu| \le (\mu(K_0) - \mu(K_N))/N \le \mu(\operatorname{supp} f)/N$. Let $N \to \infty$.
:::

The measure of an open set is approached from inside by functions $f \prec U$, as in @fig:rmk-construction. Claim (4) uses that the support of such an $f$ is a compact set inside $U$.

::: figure fig:rmk-construction {fig=n6-rmk-construction width=0.95}
The open set $U = (0, 1) \cup (1.5, 3)$ (shaded) and $\Lambda f = \int f \, dx$. The function $f_r$ is $0$ outside $[a + r, b - r]$, $1$ on $[a + 2r, b - 2r]$ and linear between, on each interval $(a, b)$ of $U$, so $f_r \prec U$. It is drawn for $r = 0.1, 0.05, 0.02$, with $\Lambda f_r = 2.5 - 6r = 1.9, 2.2, 2.38$. These values increase to $\mu(U) = 2.5$.
:::

For a functional on $C_c(\mathbb{R})$ given as a program, the formulas give bounds for the measure of an interval. The tents of @fig:rmk-opening are the functions of the algorithm.

::: algorithm alg:rmk-measure (Bounds for the measure of an interval)
1. given a positive functional $\Lambda$ on $C_c(\mathbb{R})$, an interval $[a, b]$ and widths $h$ with $4h < b - a$
2. for each width $h$
3. | let $t_h$ be $0$ outside $[a + h, b - h]$, $1$ on $[a + 2h, b - 2h]$ and linear between
4. | let $T_h$ be $1$ on $[a, b]$, $0$ outside $(a - h, b + h)$ and linear between
5. | record $\Lambda t_h \le \mu((a, b))$ and $\mu([a, b]) \le \Lambda T_h$
6. return the recorded bounds
:::

```go file=examples/N6/riesz/riesz.go region=bounds
for _, h := range hs {
    lower = append(lower, L(InnerTent(a, b, h)))
    upper = append(upper, L(OuterTent(a, b, h)))
}
return lower, upper
```

Since $t_h \prec (a, b)$ and $[a, b] \prec T_h$, the bounds hold by @eq:rmk-formulas. As $h$ decreases, $t_h$ increases to $\mathbf{1}_{(a, b)}$ and $T_h$ decreases to $\mathbf{1}_{[a, b]}$. So the bounds tend to $\mu((a, b))$ and $\mu([a, b])$, by the monotone and the dominated convergence theorems. The Go tests check the values of @fig:rmk-opening, $1 - 3h$ and $\frac32 + h$, to $10^{-9}$.

::: check chk:rmk-theorem
1. Let $\Lambda f = f(0)$ on $C_c(\mathbb{R})$. Find $\mu((-1, 1))$ and $\mu((0, 1))$ from @eq:rmk-formulas.
2. In claim (2), why is $f + g \le 1$?
3. Take $\Lambda f = \int f \, dx$ on $C_c(\mathbb{R})$, $f(x) = \max(0, 1 - |x|)$ and $N = 2$ in claim (5). Find $K_0$, $K_1$, $K_2$ and the two bounds for $\Lambda f$.
:::
