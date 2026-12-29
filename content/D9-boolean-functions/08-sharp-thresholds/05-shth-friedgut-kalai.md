---
title: The theorem of Friedgut and Kalai
---

A lower bound on the slope of $\operatorname{logit}(\mu_p(A))$ gives an upper bound on the window, by the mean value theorem. If the slope is at least $c$, the window is at most $2 \ln((1 - \varepsilon)/\varepsilon)/c$.

Part 2 of @thm:shth-kkl gives a rate $\ln n/(40 \, p \ln(1/p))$ that depends on $p$. Near $p_c$ it stays close to its value at $p_c$, and this bounds the window below $p_c$. Above $p_c$ one more step brings $\mu_p$ close to $1$. The result is the **theorem of Friedgut and Kalai**.

::: lemma lem:shth-union (Copies of an up-set) {lean="none: planned for Math3/D9/Ch08Threshold.lean, which is not written yet"}
Let $A \subseteq \{0, 1\}^n$ be an up-set, $k \ge 1$ an integer and $0 \le q \le 1$. Then
$$ 1 - \mu_{\min(1, kq)}(A) \le (1 - \mu_q(A))^k . $$
:::

::: proof
Take $k$ independent points $x^{(1)}, \dots, x^{(k)}$ with the law $\mu_q$, and let $y$ be their OR, coordinate by coordinate. The coordinates of $y$ are independent, and each is $1$ with probability $r = 1 - (1 - q)^k$, so $y \sim \mu_r$. Since $x^{(j)} \le y$ and $A$ is an up-set, $y \notin A$ forces $x^{(j)} \notin A$ for all $j$. So $1 - \mu_r(A) \le (1 - \mu_q(A))^k$. By Bernoulli's inequality, $(1 - q)^k \ge 1 - kq$, so $r \le \min(1, kq)$. Since $\mu_p(A)$ does not decrease in $p$, $1 - \mu_{\min(1, kq)}(A) \le 1 - \mu_r(A)$.
:::

D4 proves the same fact for graph properties and $p \le 1/k$ (@lem:gnp-union). The form above allows $kq > 1$.

::: theorem thm:shth-friedgut-kalai (Friedgut and Kalai) {lean="none: planned for Math3/D9/Ch08Threshold.lean, which is not written yet"}
Let $n \ge 2$, let $A \subseteq \{0, 1\}^n$ be a nontrivial transitive up-set, and let $\lambda_c = \min(p_c, 1 - p_c)$. Then for $0 < \varepsilon < \frac{1}{2}$,
$$ W_A(\varepsilon) \le 320 \ln(1/\varepsilon) \, \frac{\lambda_c \ln(1/\lambda_c)}{\ln n} . $$ {#eq:shth-fk}
:::

::: proof
*Plan.* For $p_c \le \frac{1}{2}$ we bound the slope of $\operatorname{logit}(\mu_p)$ from below on an interval $(0, q]$ that reaches past $p_c$, and apply the mean value theorem. If $p_{1 - \varepsilon}$ lies beyond $q$, @lem:shth-union finishes the work. For $p_c > \frac{1}{2}$ we pass to a dual up-set.

*Case $p_c \le \frac{1}{2}$.* Then $\lambda_c = p_c$. Let $h(p) = p \ln(1/p)$, $B = h(p_c) > 0$ and $q = \min(2 p_c, \frac{3}{4})$. Let $w(p) = p(1 - p) \ln(1/\min(p, 1 - p))$, the factor of part 1 of @thm:shth-kkl.

Step 1: $w \le 2B$ on $(0, q]$. The function $h$ increases on $(0, 1/e]$ and decreases on $[1/e, 1]$, with largest value $1/e$. @fig:shth-factor shows $h$ and $w$.

1. Let $p \le p_c$. Then $w(p) \le h(p)$. If $p_c \le 1/e$, then $h(p) \le h(p_c) = B$. If $1/e < p_c \le \frac{1}{2}$, then $B \ge h(\frac{1}{2}) = \frac{1}{2} \ln 2$, and $h(p) \le 1/e \le 1.062 B$.
2. Let $p_c \le p \le \min(2p_c, \frac{1}{2})$. Then $w(p) \le p \ln(1/p) \le 2 p_c \ln(1/p_c) = 2B$.
3. Let $\frac{1}{2} < p \le q$. Then $q > \frac{1}{2}$ forces $p_c > \frac{1}{4}$. Here $w(p) \le \frac{1}{4} \ln 4 = \frac{1}{2} \ln 2$, since $p(1 - p) \le \frac{1}{4}$ and $1 - p \ge \frac{1}{4}$. The function $h$ is concave and equals $\frac{1}{2} \ln 2$ at $\frac{1}{4}$ and at $\frac{1}{2}$, so $B \ge \frac{1}{2} \ln 2$.

::: figure fig:shth-factor {fig=d9-shth-factor width=0.75}
The function $h(p) = p \ln(1/p)$, solid, and the factor $w(p) = p(1 - p) \ln(1/\min(p, 1 - p))$, dashed. The dots mark the largest value $h(1/e) = 1/e = 0.36788$ and the value $h(\frac{1}{2}) = \frac{1}{2} \ln 2 = 0.34657$. Their quotient is $1.06148$.
:::

Step 2: the slope. Let $g(p) = \operatorname{logit}(\mu_p(A))$ and $\delta = 80 B/\ln n$. By @thm:shth-margulis-russo and part 1 of @thm:shth-kkl, for $0 < p \le q$,

$$ g'(p) = \frac{\mathbf{I}^{(p)}[A]}{\mu_p (1 - \mu_p)} \ge \frac{\ln n}{40 \, w(p)} \ge \frac{\ln n}{80 B} = \frac{1}{\delta} . $$

Step 3: below $p_c$. Put $\Lambda = \ln((1 - \varepsilon)/\varepsilon)$, so $0 < \Lambda < \ln(1/\varepsilon)$. Then $g(p_c) - g(p_\varepsilon) = 0 - \operatorname{logit}(\varepsilon) = \Lambda$. By the mean value theorem this is at least $(p_c - p_\varepsilon)/\delta$, so $p_c - p_\varepsilon \le \delta \Lambda$.

Step 4: above $p_c$. If $p_{1 - \varepsilon} \le q$, the same argument gives $p_{1 - \varepsilon} - p_c \le \delta \Lambda$, so $W(\varepsilon) \le 2\delta\Lambda$. Otherwise $\mu_q < 1 - \varepsilon$, so $g(q) < \Lambda$, and the mean value theorem gives $q - p_c < \delta \Lambda$.

- If $q = \frac{3}{4}$, then $q - p_c \ge \frac{1}{4}$, so $\delta \Lambda > \frac{1}{4}$ and $W(\varepsilon) < 1 < 4 \delta \Lambda$.
- If $q = 2p_c$, then $p_c < \delta\Lambda$. Also $g(q) \ge p_c/\delta$, so $1 - \mu_q = 1/(1 + e^{g(q)}) < e^{-p_c/\delta}$. Let $k = \lceil \delta \ln(1/\varepsilon)/p_c \rceil$. By @lem:shth-union, $1 - \mu_{\min(1, kq)} < e^{-k p_c/\delta} \le \varepsilon$. So $p_{1 - \varepsilon} < \min(1, kq) \le kq < 2\delta \ln(1/\varepsilon) + 2p_c$. With Step 3, $W(\varepsilon) < 2\delta \ln(1/\varepsilon) + p_c + \delta\Lambda < 2\delta \ln(1/\varepsilon) + 2\delta\Lambda$.

In each case $W(\varepsilon) < 4 \delta \ln(1/\varepsilon) = 320 \ln(1/\varepsilon) \, B/\ln n$, which is @eq:shth-fk.

*Case $p_c > \frac{1}{2}$.* Let $\bar{x} = 1 - x$, the point with all bits changed, and $A^* = \{ x : \bar{x} \notin A \}$. If $x \le y$ and $x \in A^*$, then $\bar{y} \le \bar{x}$ and $\bar{x} \notin A$, so $\bar{y} \notin A$ and $y \in A^*$. So $A^*$ is an up-set. It is empty exactly when $A$ is full, and full exactly when $A$ is empty. A permutation that keeps $A$ keeps $A^*$, since $\overline{x \circ \pi} = \bar{x} \circ \pi$. If $x \sim \mu_p$, then $\bar{x} \sim \mu_{1 - p}$, so $\mu_p(A^*) = 1 - \mu_{1 - p}(A)$. Hence $p_t(A^*) = 1 - p_{1 - t}(A)$, so $p_c(A^*) = 1 - p_c(A) < \frac{1}{2}$ and $W_{A^*}(\varepsilon) = W_A(\varepsilon)$. The first case for $A^*$ gives @eq:shth-fk for $A$, with the same $\lambda_c$.
:::

## Sharp and coarse thresholds

The theorem is a statement for one $n$. Thresholds are a statement about sequences. For sequences of positive numbers, $a_m = o(b_m)$ means $a_m/b_m \to 0$ as $m \to \infty$.

::: definition def:shth-sharp (Sharp and coarse thresholds of a sequence) {lean="none: planned for Math3/D9/Ch08Threshold.lean, which is not written yet"}
Let $A_m \subseteq \{0, 1\}^{n_m}$ be nontrivial up-sets for $m = 1, 2, \dots$, with $n_m \to \infty$, and let $\lambda_c(m) = \lambda_c(A_m)$. The sequence has a [[sharp-threshold|sharp threshold]] if $W_{A_m}(\varepsilon) = o(\lambda_c(m))$ for each $\varepsilon \in (0, \frac{1}{2})$. Otherwise it has a **coarse threshold**: for some $\varepsilon$, $W_{A_m}(\varepsilon)/\lambda_c(m)$ does not tend to $0$.
:::

The book of O'Donnell uses a definition close to this one, with $4 p_c (1 - p_c)$ in place of $\lambda_c$ and with one fixed $\varepsilon$ [@odonnell2014, Exercise 8.28]. Since $\lambda_c/2 \le p_c(1 - p_c) \le \lambda_c$, the first change does not matter.

::: corollary cor:shth-sharp (Symmetry gives a sharp threshold) {lean="none: planned for Math3/D9/Ch08Threshold.lean, which is not written yet"}
Let $A_m$ be as in @def:shth-sharp, and let each $A_m$ be transitive. If $\ln(1/\lambda_c(m)) = o(\ln n_m)$, then the sequence has a sharp threshold.
:::

::: proof
By @thm:shth-friedgut-kalai, $W_{A_m}(\varepsilon)/\lambda_c(m) \le 320 \ln(1/\varepsilon) \ln(1/\lambda_c(m))/\ln n_m$, and this tends to $0$ for each $\varepsilon$.
:::

The condition holds when $\lambda_c$ stays above a positive constant, and also when $\lambda_c = 1/\ln n$. It fails when $\lambda_c = n^{-a}$ with $a > 0$. Then the theorem only bounds $W/\lambda_c$ by a constant, which @cor:shth-window already did.

::: remark rem:shth-d4 (The definition of D4)
D4 calls a function $p^*$ a sharp threshold of a sequence if $\mu_p \to 0$ for $p \le (1 - \eta) p^*$ and $\mu_p \to 1$ for $p \ge (1 + \eta) p^*$, for each $\eta > 0$ (@def:gnp-sharp-threshold). Let $p_c(m) \le \frac{1}{2}$ for all $m$. Then the sequence has a sharp threshold in the sense of @def:shth-sharp exactly when $p_c$ is a sharp threshold in the sense of D4.

Let $W(\varepsilon)/p_c \to 0$ for each $\varepsilon$, and fix $\eta$ and $\varepsilon$. For large $m$, $W(\varepsilon) < \eta p_c$. Since $p_\varepsilon \le p_c \le p_{1 - \varepsilon}$, $p \ge (1 + \eta) p_c$ then gives $p > p_{1 - \varepsilon}$ and $\mu_p > 1 - \varepsilon$, and $p \le (1 - \eta) p_c$ gives $\mu_p < \varepsilon$. Conversely, let $p_c$ be a sharp threshold in the sense of D4, and let $0 < \eta \le 1$. For large $m$, $\mu_{(1 + \eta) p_c} > 1 - \varepsilon$ and $\mu_{(1 - \eta) p_c} < \varepsilon$, so $W(\varepsilon) < 2 \eta p_c$. Since $\eta$ is arbitrary, $W(\varepsilon)/p_c \to 0$.

For $p_c > \frac{1}{2}$ the two differ: D4 compares with $p_c$, this chapter with $1 - p_c$. The AND of $n$ bits, $A = \{1\}$, has $\mu_p = p^n$ and $p_c = 2^{-1/n} \to 1$. In the sense of D4, $p_c$ is a sharp threshold: $(1 + \eta) p_c > 1$ for large $n$, so the second condition is empty, and $((1 - \eta) p_c)^n \to 0$. In the sense of this chapter the threshold is coarse (@exr:shth-and). D4 also calls a threshold function *coarse* if it is not a sharp threshold up to a constant factor. That use is about threshold functions, not about one sequence of windows.
:::

## Graph properties

A graph property on $n$ vertices lives on $N = \binom{n}{2}$ bits, one for each pair. A permutation of the vertices permutes the pairs, and a graph property is kept by all of them. These permutations move each pair to each other pair (@exr:shth-transitive), so a nontrivial increasing graph property (@def:gnp-monotone) is a transitive up-set on $N$ bits. A decreasing property is the complement of an increasing one. @thm:shth-friedgut-kalai applies with $N$ in place of $n$, and $\ln N = 2 \ln n + \ln((n - 1)/(2n))$, so $\ln N/\ln n \to 2$.

::: corollary cor:shth-graphs (Graph properties) {lean="none: planned for Math3/D9/Ch08Threshold.lean, which is not written yet"}
Let $A_n$ be a nontrivial increasing graph property on $n$ vertices for each $n \ge 2$. If $\ln(1/\lambda_c(A_n)) = o(\ln n)$, then $(A_n)$ has a sharp threshold.
:::

::: proof
The property is transitive on $N = \binom{n}{2}$ bits, and $\ln(1/\lambda_c)/\ln N \to 0$ since $\ln N \ge \ln n$ for $n \ge 3$. Apply @cor:shth-sharp.
:::

Many properties have $\ln(1/p_c)/\ln n \to a$ for some $a > 0$. The triangle has $p_c \approx 1.61/n$ and connectivity has $p_c \approx \ln n/n$, both with $a = 1$. Then $\ln(1/p_c)/\ln N \to a/2$, and @thm:shth-friedgut-kalai gives only $\limsup W(\varepsilon)/p_c \le 160 \, a \ln(1/\varepsilon)$. It does not tell the triangle from connectivity; the next section does.

The book of O'Donnell proves a form of the theorem for $0 < \varepsilon < \frac{1}{4}$, with a universal constant that it does not name. It credits the theorem to Friedgut and Kalai [@odonnell2014, Theorem 10.29] [@friedgutkalai1996]. Bourgain and Kalai announced a shorter window for graph properties [@bourgainkalai1998]. For each $\delta > 0$ there is a constant $C_\delta$ such that each nontrivial increasing graph property on $n$ vertices has $W(\varepsilon) \le C_\delta \ln(1/\varepsilon)/(\ln n)^{2 - \delta}$. This bounds the length of the window, not its quotient by $\lambda_c$. They add that the exponent $2$ is the right one: "contains a clique of size about $\ln n$" has a window of order $1/(\ln n)^2$. We do not prove this. We read the announcement, not the full paper [@bourgainkalai1997].

::: check chk:shth-friedgut-kalai

1. A transitive up-set on $n = 10^{9}$ bits has $p_c = \frac{1}{2}$. What does @eq:shth-fk give for $W(0.1)$? Is the bound useful?
2. In Step 4, why is $k \ge 1$, and why does the proof need $\min(1, kq)$?
3. Find $A^*$ for the majority of $3$ bits and for the set of points with $x_1 = x_2 = 1$.
:::
