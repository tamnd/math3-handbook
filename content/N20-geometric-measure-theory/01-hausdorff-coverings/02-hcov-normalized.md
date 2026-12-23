---
title: The constant in front
---

This section takes Hausdorff measure from N6 and puts a constant in front of the sums. New are the constant for real dimensions and the measure that uses balls only.

## Hausdorff measure with a constant

The ball of radius $r$ in $\mathbb{R}^n$ has the volume $\omega_n r^n$ with $\omega_n = \pi^{n/2} / \Gamma(\frac n2 + 1)$. The formula makes sense for every real number $s \ge 0$, so we set
$$ \omega_s = \frac{\pi^{s/2}}{\Gamma(\frac s2 + 1)} , \qquad \text{for example} \quad \omega_0 = 1 , \quad \omega_1 = 2 , \quad \omega_2 = \pi , \quad \omega_3 = \tfrac{4\pi}{3} . $$ {#eq:hcov-omega}
A set of diameter $d$ is now charged with the volume of a ball of diameter $d$, that is, with $\omega_s 2^{-s} d^s$.

::: definition def:hcov-hausdorff (Hausdorff measure with the constant)
Let $s \ge 0$, $0 < \delta \le \infty$ and $A \subset \mathbb{R}^n$. Let
$$ \mathcal{H}^s_\delta(A) = \inf \Big\{ \frac{\omega_s}{2^s} \sum_j (\operatorname{diam} U_j)^s : A \subset \bigcup_j U_j , \ \operatorname{diam} U_j \le \delta \Big\} , \qquad \mathcal{H}^s(A) = \sup_{\delta > 0} \mathcal{H}^s_\delta(A) , $$ {#eq:hcov-hausdorff}
where the $U_j$ are countably many nonempty subsets of $\mathbb{R}^n$, and $(\operatorname{diam} U)^0 = 1$. The number $\mathcal{H}^s_\infty(A)$ is the *content* of $A$ of dimension $s$.
:::

So $\mathcal{H}^s$ is the measure of @def:haus-measure times $\omega_s 2^{-s}$. *From here on $\mathcal{H}^s$ always has the constant.* The factor changes no statement about null sets, about infinite measure or about dimension. In particular we keep the following facts.

- $\mathcal{H}^s_\delta$ and $\mathcal{H}^s$ are outer measures, every Borel set is measurable for $\mathcal{H}^s$, and closed sets $U_j$ are enough (@thm:haus-properties).
- If $f$ is Lipschitz with the constant $L$ on $A$, then $\mathcal{H}^s(f(A)) \le L^s \, \mathcal{H}^s(A)$ (@prop:haus-lipschitz), and $\mathcal{H}^s(rA) = r^s \, \mathcal{H}^s(A)$ for $r > 0$ (@prop:haus-scaling).
- $\mathcal{H}^0$ is the counting measure, since $\omega_0 = 1$ (@prop:haus-counting).

For $s = 1$ the constant is $\omega_1 / 2 = 1$, and nothing changes: $\mathcal{H}^1$ is the length on the line (@prop:haus-lebesgue-line). For $s = 2$ it is $\pi/4$, the area of a disc of diameter $1$. @fig:hcov-constant shows it for other values of $s$.

::: figure fig:hcov-constant {fig=n20-hcov-constant width=0.8}
The constant $\omega_s 2^{-s}$ for $0 \le s \le 6$. For a whole number $s$ it is the volume of a ball of diameter $1$. It is $1$ at $s = 0$ and at $s = 1$, and a little larger between them, at most $1.039$. After that it falls quickly, since a ball of diameter $1$ fills less and less of a cube with side $1$.
:::

::: example ex:hcov-cantor-value (The Cantor set)
Let $C$ be the middle thirds Cantor set and $s = \log 2 / \log 3 = 0.6309$. The measure of N6 gives $C$ a value between $\frac12$ and $1$ (@prop:haus-cantor), and @exr:haus-hausdorff shows that it is $1$. With the constant we get $\mathcal{H}^s(C) = \omega_s 2^{-s} = 1.0351$.
:::

Closed covers also give a fact about sets that are not Borel sets. For every $A \subset \mathbb{R}^n$ there is a Borel set $G \supset A$ with $\mathcal{H}^s(G) = \mathcal{H}^s(A)$. If $\mathcal{H}^s(A) = \infty$, take $G = \mathbb{R}^n$. Otherwise choose for each $k$ closed sets $U_{kj}$ that cover $A$, with diameters at most $\frac1k$ and with a sum in @eq:hcov-hausdorff below $\mathcal{H}^s_{1/k}(A) + \frac1k$. Then $G = \bigcap_k \bigcup_j U_{kj}$ has $\mathcal{H}^s_{1/k}(G) \le \mathcal{H}^s_{1/k}(A) + \frac1k$ for each $k$.

## Covers by balls

In a proof we often have balls and no other sets. What changes if a cover may use only balls?

::: definition def:hcov-spherical (Spherical Hausdorff measure)
Let $s \ge 0$, $0 < \delta \le \infty$ and $A \subset \mathbb{R}^n$. Let $\mathcal{S}^s_\delta(A)$ be the infimum of $\omega_s \sum_j r_j^s$ over all countable covers of $A$ by closed balls $\overline{B}(x_j, r_j)$ with $2 r_j \le \delta$. The **spherical Hausdorff measure** of $A$ is $\mathcal{S}^s(A) = \sup_{\delta > 0} \mathcal{S}^s_\delta(A)$.
:::

The centers need not lie in $A$. The proof of @thm:haus-properties applies word for word, so $\mathcal{S}^s$ is an outer measure and a measure on the Borel sets.

::: proposition prop:hcov-spherical (Comparison of the two measures)
For every $s \ge 0$ and every $A \subset \mathbb{R}^n$,
$$ \mathcal{H}^s(A) \le \mathcal{S}^s(A) \le 2^s \, \mathcal{H}^s(A) . $$ {#eq:hcov-spherical}
:::

::: proof
A closed ball of radius $r$ has the diameter $2r$ and the charge $\omega_s 2^{-s} (2r)^s = \omega_s r^s$. So every cover by balls is allowed for $\mathcal{H}^s_\delta$ with the same sum. This is the first inequality.

For the second, let $\varepsilon > 0$, and let nonempty sets $U_j$ with $d_j = \operatorname{diam} U_j \le \frac\delta2$ cover $A$. Choose $x_j \in U_j$. If $d_j > 0$, then $U_j \subset \overline{B}(x_j, d_j)$, the diameter of this ball is at most $\delta$, and its charge is
$$ \omega_s d_j^s = 2^s \cdot \omega_s 2^{-s} d_j^s . $$
If $d_j = 0$, then $U_j = \{ x_j \}$. For $s > 0$ we take a ball around $x_j$ with a charge below $2^{-j} \varepsilon$. For $s = 0$ the ball and the point both have the charge $1$. The sum over $j$ gives $\mathcal{S}^s_\delta(A) \le 2^s \, \mathcal{H}^s_{\delta/2}(A) + \varepsilon$. Let $\varepsilon \to 0$ and then $\delta \to 0$.
:::

So the two measures have the same null sets and the same sets of infinite measure. The factor $2^s$ is not the best one. A set of diameter $d$ lies in a ball of radius $d \sqrt{n/(2n+2)}$ by @exr:hcov-jung, and this replaces $2^s$ by $\big( \frac{2n}{n+1} \big)^{s/2}$. In the next two sections we will see that for $s = n$ no factor is needed at all.

::: check chk:hcov-normalized
1. Compute $\omega_s 2^{-s}$ for $s = 2$ and $s = 3$. What are $\mathcal{H}^2$ and $\mathcal{H}^3$ of a single point?
2. Let $A$ be a set with two points at distance $1$. Find $\mathcal{H}^0(A)$, $\mathcal{H}^0_\delta(A)$ for $\delta < 1$, and $\mathcal{H}^0_\infty(A)$.
3. N6 defines $\mathcal{H}^s$ with no constant. Which of these statements changes: $\mathcal{H}^s(A) = 0$, $\mathcal{H}^s(A) < \infty$, $\mathcal{H}^s(A) \le 1$, $\dim_H A = s$?
:::
