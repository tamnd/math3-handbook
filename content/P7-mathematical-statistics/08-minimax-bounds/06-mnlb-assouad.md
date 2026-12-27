---
title: "Assouad's lemma"
---

With all $2^m$ words as hypotheses, some pairs are near each other. But we can use these near pairs. To find a word means to find $m$ bits, and each bit is a problem with two hypotheses (@fig:mnlb-cube).

::: figure fig:mnlb-cube {fig=p7-mnlb-cube width=0.55}
The cube $\{0, 1\}^3$. Each corner is a parameter. Each edge joins two neighbours, which differ in one bit, and is a test between two laws. The four thick edges are the tests for the first bit.
:::

::: theorem thm:mnlb-assouad (Assouad's lemma) {lean="none: planned with hammingDist"}
For each word $w \in \{0, 1\}^m$ let $P_w$ be a law of the sample and $q(w)$ a point with
$$ d \big( q(w), q(w') \big)^2 \ge 4 s^2 \, d_H(w, w') \quad \text{for all } w, w' . $$ {#eq:mnlb-cube-distance}
Let $\delta$ be the largest $d_{TV}(P_w, P_{w'})$ over all neighbours, that is, words with $d_H(w, w') = 1$. Then for each estimator $T$
$$ \frac{1}{2^m} \sum_w E_w \, d \big( T, q(w) \big)^2 \ge \frac m2 \, s^2 (1 - \delta) . $$ {#eq:mnlb-assouad}
:::

::: proof
Let $\hat w$ be the first word in a fixed order for which $d(T, q(\hat w))$ is least. Then $d(q(\hat w), q(w)) \le 2 \, d(T, q(w))$ for each $w$. By @eq:mnlb-cube-distance
$$ d \big( T, q(w) \big)^2 \ge s^2 d_H(\hat w, w) = s^2 \sum_{k=1}^m \mathbf{1}_{\hat w_k \ne w_k} . $$
Fix $k$. The $2^m$ words form $2^{m-1}$ pairs $(w, w')$ that differ only in the bit $k$. For each pair $\hat w_k$ is a test between $P_w$ and $P_{w'}$, so by @prop:umpt-error-sum $P_w(\hat w_k \ne w_k) + P_{w'}(\hat w_k \ne w'_k) \ge 1 - \delta$. The mean over all $w$ of the chance of an error in the bit $k$ is therefore at least $\frac12 (1 - \delta)$. The sum over $k$ gives the claim.
:::

This is **Assouad's lemma**. The worst risk is at least the mean, so the right side also bounds the maximum over the cube.

## A second proof

Take all functions $f_w$ of @eq:mnlb-many-bumps. By @eq:mnlb-hamming-loss the condition holds with $4 s^2 = L_1^2 \kappa \, m^{-2\beta - 1}$. For neighbours the relative entropy of the samples is at most $\frac{2n}{b} L_1^2 \kappa \, m^{-2\beta - 1}$. Let $m$ be the least integer with $m^{2\beta + 1} \ge \frac4b L_1^2 \kappa \, n$. Then the relative entropy is at most $\frac12$, so $\delta \le \frac12$ by Pinsker's inequality. The lemma gives the lower bound
$$ \frac m2 \cdot \frac{L_1^2 \kappa}{4} m^{-2\beta - 1} \cdot \frac12 = \frac{L_1^2 \kappa}{16} \, m^{-2\beta} $$ {#eq:mnlb-second-proof}
for the worst integrated error. We needed neither @lem:mnlb-fano nor @lem:mnlb-varshamov-gilbert.

::: example ex:mnlb-constants (Constants for functions with a Lipschitz bound)
Let $\beta = 1$ in the regression model with errors from $N(0, \sigma^2)$. We give the bounds for $n \to \infty$, for the integrated error over $[0, 1]$, as multiples of $L^{2/3} (\sigma^2/n)^{2/3}$.

For the lower bounds let each cell have a tent $\pm \frac Lm t(mx - k + 1)$ with $t(u) = \min(u, 1 - u)$. A bound on the slope is enough for the class, so the tents may touch. We have $\int_0^1 t^2 = \frac{1}{12}$, and for neighbours the integral of the squared difference is $4 s^2 = \frac{L^2}{3 m^3}$. The two laws are normal, so $1 - \delta \approx 2 \Phi(-v)$ with $v^2 = \frac{n s^2}{\sigma^2}$. The bound $m s^2 \Phi(-v)$ of @thm:mnlb-assouad is $12^{-1/3} v^{4/3} \Phi(-v)$ times our unit. The best choice $v = 0.915$ gives $0.0699$.

With the same tents and the words of @lem:mnlb-varshamov-gilbert, Fano's bound is at least $s^2 \cdot \frac m8 \big( 1 - \frac{16 v^2}{\ln 2} \big)$. The best choice of $v$ gives $0.0022$.

For the upper bound take the kernel $1 - \lvert u \rvert$. At a point inside $(0, 1)$ the squared bias is at most $\frac{L^2 h^2}{9}$, and the variance is $\frac{2 \sigma^2}{3 n h}$, up to factors that go to $1$. With the best $h$ the sum is $0.693$. The two pieces of the length $h$ at the ends do not matter in the limit.
:::

So for this problem Assouad's lemma loses a factor of $10$ against the upper bound, and Fano's lemma with our words a factor of $316$. All have the same rate.

| Method | Hypotheses | Good for | Weak point |
| --- | --- | --- | --- |
| Le Cam (@thm:mnlb-le-cam) | two laws | one number, such as $f(x_0)$ | too small if many numbers are unknown |
| Fano (@lem:mnlb-fano) | $M$ laws with large distances | any distance; needs only many points | small constants |
| Assouad (@thm:mnlb-assouad) | a cube with $2^m$ laws | a loss that is a sum over $m$ parts | needs the form of a cube |

::: check chk:mnlb-assouad
1. What does @thm:mnlb-assouad say for $m = 1$? Compare with @thm:mnlb-le-cam.
2. How many tests between neighbours has a cube with $m = 10$?
3. The estimator in Assouad's lemma need not come from a word. Where does the proof use this?
:::
