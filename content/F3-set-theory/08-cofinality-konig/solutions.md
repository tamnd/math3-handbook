---
title: Solutions
---

## Check yourself

::: answer chk:cof-cofinality
1. $\operatorname{cf} (\omega \cdot 3 + 2) = 1$, since it is a successor. $\operatorname{cf} \omega^2 = \omega$, with the cofinal set of the $\omega \cdot n$. $\operatorname{cf} (\omega^\omega + \omega^2) = \omega$, with the cofinal set of the $\omega^\omega + \omega \cdot n$.
2. The subsets that contain $\omega$.
3. Both are cofinal: each number lies below a larger even number and a larger prime.
:::

::: answer chk:cof-regular
1. $\aleph_{17}$ and $\aleph_{\omega + 5}$ are successor cardinals, so they are regular. $\operatorname{cf} \aleph_{\omega^2} = \operatorname{cf} \omega^2 = \omega$, so $\aleph_{\omega^2}$ is singular.
2. $\operatorname{cf} \aleph_{\omega_1 + \omega} = \operatorname{cf} (\omega_1 + \omega) = \omega$.
3. In the union bound, which picks an injection from each $\gamma \in X$ into $\kappa$.
:::

::: answer chk:cof-konig
1. In column $0$ the marked value is $0$, so $d(0) = 1$. In column $1$ the marked value is $0$, so $d(1) = 1$. So $d = (1, 1)$.
2. The sum is $6$ and the product is $24$.
3. It picks $d(i) \in L_i \setminus D_i$, it uses that the product $P$ is not empty, and it compares $|S|$ with $|P|$.
:::

::: answer chk:cof-corollaries
1. By @cor:cof-cof-power, $\operatorname{cf} 2^{\aleph_1} > \aleph_1$. By @prop:cof-aleph-omega, $\operatorname{cf} \aleph_{\omega_1} = \operatorname{cf} \omega_1 = \aleph_1$.
2. No: $\operatorname{cf} \aleph_{\omega_1} = \aleph_1 > \aleph_0$.
3. @thm:cof-power-cof, with $\operatorname{cf} \aleph_\omega = \aleph_0$.
:::

::: answer chk:cof-continuum
1. Yes: $\mathsf{CH}$ is the case $\kappa = \aleph_0$ of $\mathsf{GCH}$.
2. The first meets both conditions: it never decreases, and $\aleph_{n + 2}$ is regular and above $\aleph_n$. The second decreases, so it fails the first condition.
3. $\aleph_{\omega + 1}$.
:::

::: answer chk:cof-gch
1. $\aleph_\omega^{\aleph_0} = \aleph_{\omega + 1}$ by part 2. $\aleph_\omega^{\aleph_\omega} = \aleph_{\omega + 1}$ by part 1. $\aleph_1^{\aleph_0} = \aleph_1$ and $\aleph_{\omega_1}^{\aleph_0} = \aleph_{\omega_1}$ by part 3, since $\aleph_0 < \aleph_1$ is below both cofinalities.
2. No: $2^{\aleph_0} \ge \aleph_1$.
3. $\aleph_2^{\aleph_0} = \aleph_2 \cdot \aleph_1^{\aleph_0}$, and $\aleph_1^{\aleph_0} = \aleph_1 \cdot 2^{\aleph_0} = 2^{\aleph_0}$. So $\aleph_2^{\aleph_0} = \aleph_2 \cdot 2^{\aleph_0}$.
:::

## Solutions to the exercises

::: solution exr:cof-small-ordinals
$0$, $1$, $1$, $\omega$, $\omega$, $\omega$, $\omega$ and $\omega_1$. For $\omega_1 \cdot 2 = \omega_1 + \omega_1$, a subset $X$ is cofinal exactly when the set of the $\xi$ with $\omega_1 + \xi \in X$ is cofinal in $\omega_1$. So $\operatorname{cf} (\omega_1 \cdot 2) = \operatorname{cf} \omega_1 = \omega_1$.
:::

::: solution exr:cof-which-regular
The cardinals $\aleph_0$, $\aleph_5$, $\aleph_{\omega + 1}$ and $\aleph_{\omega_1 + 1}$ are regular. The cardinals $\aleph_\omega$ and $\aleph_{\omega \cdot 2}$ are singular, of cofinality $\aleph_0$. The cardinal $\aleph_{\omega_1}$ is singular, of cofinality $\aleph_1$.
:::

::: solution exr:cof-cofinal-subsets
Only $\{\omega + n^2 : n < \omega\}$ and $(\omega + \omega) \setminus \omega$ are cofinal. The element $\omega + 2$ lies above $\{\omega\}$ and $\{\omega + 1\}$, and $\omega$ lies above each even number.
:::

::: solution exr:cof-finite-sums
1. $6 < 24$, and $0 < 1$.
2. Both are $4$.
3. The sum is $\aleph_0$ and the product is $1$, so the sum is larger. In parts 2 and 3, $\kappa_i < \lambda_i$ fails.
:::

::: solution exr:cof-cof-cof
Let $\theta = \operatorname{cf} \alpha$ and $\eta = \operatorname{cf} \theta$, and let $f : \theta \to \alpha$ and $g : \eta \to \theta$ be strictly increasing and cofinal. The map $f \circ g : \eta \to \alpha$ is strictly increasing. It is cofinal: for $\beta < \alpha$, some $\xi < \theta$ has $f(\xi) \ge \beta$, and some $\zeta < \eta$ has $g(\zeta) \ge \xi$, so $f(g(\zeta)) \ge f(\xi) \ge \beta$. So $\theta \le \eta$. Also $\eta \le \theta$, since $\operatorname{cf} \theta \le \theta$. So $\eta = \theta$.
:::

::: solution exr:cof-aleph-indices
By @prop:cof-aleph-omega: $\operatorname{cf} \omega_{\omega + \omega} = \operatorname{cf} (\omega + \omega) = \omega$, and $\operatorname{cf} \omega_{\omega_1} = \operatorname{cf} \omega_1 = \omega_1$. Also $\operatorname{cf} \omega_{\omega_\omega} = \operatorname{cf} \omega_\omega = \omega$. The cardinal $\omega_{\omega_1 + 1}$ is a successor, so it is regular, and its cofinality is $\omega_{\omega_1 + 1}$.
:::

::: solution exr:cof-konig-finite
For $n = 0$ the sum is $0$ and the product is $1$. Suppose that $\sum_{i < n} \kappa_i \le P - 1$, where $P = \prod_{i < n} \lambda_i \ge 1$. Then $\kappa_n \le \lambda_n - 1$, so
$$\sum_{i \le n} \kappa_i \le P + \lambda_n - 2 \le P \lambda_n - 1,$$
since $P \lambda_n - P - \lambda_n + 1 = (P - 1)(\lambda_n - 1) \ge 0$.
:::

::: solution exr:cof-omega1-omega
$\omega_1 \cdot \omega$ is the supremum of the $\omega_1 \cdot n$, which form a cofinal set of type $\omega$. So its cofinality is $\omega$. Next, $\omega \cdot \omega_1$ is the supremum of the $\omega \cdot \xi$ with $\xi < \omega_1$. Each of these is countable, so it lies below $\omega_1$. So $\omega \cdot \omega_1 = \omega_1$, and its cofinality is $\omega_1$.
:::

::: solution exr:cof-compute
1. Each has cofinality $\omega$. For $\omega^2 \cdot 3$: $\omega^2 \cdot 2$, $\omega^2 \cdot 2 + \omega$, $\omega^2 \cdot 2 + \omega \cdot 2$, $\omega^2 \cdot 2 + \omega \cdot 3$. For $\omega^3 + \omega$: $\omega^3$, $\omega^3 + 1$, $\omega^3 + 2$, $\omega^3 + 3$. For $\omega^5$: $0$, $\omega^4$, $\omega^4 \cdot 2$, $\omega^4 \cdot 3$. For $\omega^\omega$: $1$, $\omega$, $\omega^2$, $\omega^3$.
2. Below $\omega^\omega$ the exponents are natural numbers. If the last exponent is $0$, then $\alpha$ is a successor, and its cofinality is $1$. If it is positive, then $\alpha$ is a limit, and @alg:cof-ordinal gives a cofinal sequence of type $\omega$.
:::

::: solution exr:cof-strong-limits
1. $\aleph_0 < \aleph_1$, and $2^{\aleph_0} \ge \aleph_1$.
2. Section 8.6 shows that $\beth_\omega$ is a strong limit. The $\beth_n$ are cofinal in $\beth_\omega$, so $\operatorname{cf} \beth_\omega = \omega < \beth_\omega$.
3. Each $\lambda < \aleph_\omega$ is at most some $\aleph_n$, and $2^{\aleph_n} = \aleph_{n + 1} < \aleph_\omega$.
:::

::: solution exr:cof-successor-countable
Suppose that $X \subseteq \omega_1$ is countable and cofinal. Then $\omega_1 = \bigcup_{\gamma \in X} \gamma$, and each $\gamma \in X$ is a countable ordinal. By @prop:cho-countable-union, this countable union of countable sets is countable. But $\omega_1$ is not countable. The proof of @prop:cho-countable-union uses countable choice to pick, for each $\gamma \in X$, an enumeration of $\gamma$.
:::

::: solution exr:cof-aleph-omega-power
1. The sum is at most $\aleph_0 \cdot \aleph_\omega = \aleph_\omega$. It is at least $|\bigcup_n \omega_n| = \aleph_\omega$.
2. König's theorem gives $\aleph_\omega = \sum_n \aleph_n < \prod_n \aleph_{n + 1} \le \prod_n \aleph_\omega = \aleph_\omega^{\aleph_0}$.
3. It is the proof of @thm:cof-power-cof for $\kappa = \aleph_\omega$, with the pieces $\omega_n$ of @fig:cof-konig-pieces.
:::

::: solution exr:cof-continuum-values
$\operatorname{cf} \aleph_{\omega + \omega} = \operatorname{cf} (\omega + \omega) = \omega$, and $\operatorname{cf} 2^{\aleph_0} > \omega$. In general, the results prove $2^{\aleph_0} \ne \aleph_\alpha$ for $\alpha = 0$ and for each limit $\alpha$ with $\operatorname{cf} \alpha = \omega$. For a successor $\alpha$, or a limit $\alpha$ of uncountable cofinality, @rem:cof-easton gives a model in which $2^{\aleph_0} = \aleph_\alpha$.
:::

::: solution exr:cof-hausdorff-powers
1. By induction on $n$. For $n = 0$, $\aleph_0^{\aleph_0} = 2^{\aleph_0} = \aleph_0 \cdot 2^{\aleph_0}$. Then $\aleph_{n + 1}^{\aleph_0} = \aleph_{n + 1} \cdot \aleph_n^{\aleph_0} = \aleph_{n + 1} \cdot \aleph_n \cdot 2^{\aleph_0} = \aleph_{n + 1} \cdot 2^{\aleph_0}$.
2. The product of two infinite cardinals is the larger one (@prop:crd-max).
3. Under $\mathsf{GCH}$, $\aleph_n \cdot 2^{\aleph_0} = \aleph_n \cdot \aleph_1$. This is $\aleph_1$ for $n = 0$ and $\aleph_n$ for $n \ge 1$, as part 1 or part 3 of @prop:cof-gch-powers says.
:::

::: solution exr:cof-two-to-aleph-omega
@cor:cof-cof-power with $\kappa = \aleph_\omega$ gives $\operatorname{cf} 2^{\aleph_\omega} > \aleph_\omega$. But $\operatorname{cf} \aleph_{\omega \cdot 2} = \aleph_0$ and $\operatorname{cf} \aleph_{\omega_1} = \aleph_1$, and both are at most $\aleph_\omega$.
:::

::: solution exr:cof-konig-paper
Put $\lambda_n = \kappa_{n + 1}$. Then $\kappa_n < \lambda_n$, and @thm:cof-konig gives $\sum_n \kappa_n < \prod_n \kappa_{n + 1}$. Since $\kappa_0 \ge 1$, the map that adds the entry $0$ in place $0$ is an injection of $\prod_n \kappa_{n + 1}$ into $\prod_n \kappa_n$. If $\kappa_0 = 0$, the product $\prod_n \kappa_n$ is $0$. For $\kappa_n = \aleph_n$, the weak form gives $\aleph_\omega = \sum_n \aleph_n < \prod_n \aleph_n \le \aleph_\omega^{\aleph_0}$. The reading part has no fixed answer.
:::

::: solution exr:cof-hausdorff-paper
1. Well-order $L$ by choice. By recursion, let $x_\xi$ be the least element, in the well-order, above each $x_\eta$ with $\eta < \xi$ in the order of $L$, and stop when no such element exists. The $x_\xi$ increase in $L$, and when the recursion stops, no element of $L$ lies above all of them.
2. The proofs of @lem:cof-any-map and @prop:cof-cof-cof work for $L$ in place of $\alpha$.
3. $\operatorname{cf} \mathbb{Q} = \operatorname{cf} \mathbb{R} = \omega$, with the cofinal set $\omega$; a finite set is bounded. The cofinality of $\mathbb{Q}$ followed by $\omega_1$ is $\omega_1$, since a cofinal subset must be cofinal in the part $\omega_1$.
:::

::: solution exr:cof-easton-paper
1. If $\kappa \le \lambda$, a set of size $\lambda$ contains a set of size $\kappa$, so $2^\kappa \le 2^\lambda$. The second condition is @cor:cof-cof-power.
2. $(\aleph_2, \aleph_2)$ meets both. $(\aleph_3, \aleph_2)$ decreases. In $(\aleph_{\omega_1}, \aleph_{\omega_1})$, the value at $\aleph_1$ has cofinality $\aleph_1$, which is not above $\aleph_1$. $(\aleph_{\omega_1}, \aleph_{\omega_1 + 1})$ meets both: $\operatorname{cf} \aleph_{\omega_1} = \aleph_1 > \aleph_0$, and $\aleph_{\omega_1 + 1}$ is regular.
:::
