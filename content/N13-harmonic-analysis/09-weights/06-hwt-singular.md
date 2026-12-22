---
title: Singular integrals
---

Let $T$ be a Calderón-Zygmund operator with the constants $A$ and $\delta$ and the kernel $K$ (@def:hcz-operator), for example the Hilbert transform. Is $T$ bounded on $L^p(w)$ for $w \in A_p$? The splitting of $f$ in the proof of @thm:hcz-weak does not work here, because its pieces have the mean zero for the measure $dx$, and not for $w \, dx$. Coifman and Fefferman compared $T$ with $M$ instead. The comparison takes place inside small cubes and in the measure $dx$, and @eq:hwt-a-infinity carries it over to $w \, dx$.

## The good lambda inequality

We work with the maximal truncated operator $T^* f = \sup_{\varepsilon > 0} |T_\varepsilon f|$, where $T_\varepsilon f(x) = \int_{|x - y| > \varepsilon} K(x, y) f(y) \, dy$ (@eq:hcz-maximal-truncation).

::: lemma lem:hwt-coifman-fefferman (Coifman-Fefferman) {lean="none: new; Mathlib has neither singular integrals nor classes of weights"}
Let $w$ be an $A_\infty$ weight with the constants $D \ge 1$ and $\theta > 0$ in @eq:hwt-a-infinity. There is a constant $C_0$ that depends only on $n$ and $\delta$ such that for all $f \in L^1(\mathbb{R}^n)$, $\alpha > 0$ and $\gamma > 0$
$$ w(\{T^* f > 2\alpha, \ Mf \le \gamma \alpha\}) \le D \, (C_0 A \gamma)^\theta \, w(\{T^* f > \alpha\}) . $$ {#eq:hwt-good-lambda}
:::

::: figure fig:hwt-good-lambda {fig=n13-hwt-good-lambda width=0.95}
The sets of @eq:hwt-good-lambda for the Hilbert transform and a sum of two bumps $f$ on the line, with $\alpha = 0.18$. The set $\{H^* f > \alpha\}$ (gray) contains the set $\{H^* f > 2 \alpha\}$ (accent). For small $\gamma$ the condition $Mf \le \gamma \alpha$ removes almost all of the second set.
:::

The idea is to divide $U = \{T^* f > \alpha\}$ into cubes $Q$ that have a point $z \notin U$ nearby. The part of $f$ far from $Q$ gives almost the same value of $T^* f$ on $Q$ as at $z$, and there it is at most $\alpha$. So $T^* f > 2\alpha$ comes from the part of $f$ near $Q$. This part is small in $L^1$, because $Mf \le \gamma \alpha$ somewhere in $Q$.

::: proof
*The set $U$.* For $f \in L^1$ the function $T_\varepsilon f$ is continuous. Indeed, for $x' \to x$ condition 3 of @def:hcz-kernel gives $K(x', y) \to K(x, y)$ for $y \ne x$. The integrands are bounded by $A \varepsilon^{-n} |f|$, and the indicator functions of $|x' - y| > \varepsilon$ converge for $|x - y| \ne \varepsilon$. So dominated convergence applies. Hence $U$ is open as a union of open sets. By @eq:hcz-maximal-bounds, $|U| \le \frac{C A}{\alpha} \lVert f \rVert_1 < \infty$.

*The cubes.* Let $Q_1, Q_2, \dots$ be the maximal dyadic cubes $Q$ with $3 \bar Q \subset U$. They exist because $|U| < \infty$, they are disjoint, and their union is $U$, because $U$ is open. By the sum over $j$ and @eq:hwt-a-infinity it is enough to show for each $Q = Q_j$
$$ |\{x \in Q : T^* f(x) > 2 \alpha, \ Mf(x) \le \gamma \alpha\}| \le C_0 A \gamma \, |Q| . $$ {#eq:hwt-local-lambda}
We may assume that the set on the left has a point $x_0$, and that $C_0 A \gamma < 1$.

*A point outside $U$.* Let $\ell = \ell(Q)$. The parent $P$ of $Q$ has the side $2 \ell$, and $3 \bar P$ contains a point $z \notin U$. So $T^* f(z) \le \alpha$. Let $\rho = 4 \sqrt n \, \ell$. Then $|x - z| \le \rho$ and $|x - x_0| \le \rho$ for all $x \in Q$. Put $f_1 = f 1_{B_{3\rho}(z)}$ and $f_2 = f - f_1$.

*The near part.* As $B_{3\rho}(z) \subseteq B_{4\rho}(x_0)$, we have $\lVert f_1 \rVert_1 \le \omega_n (4\rho)^n \, Mf(x_0) \le C \gamma \alpha \, |Q|$. So @eq:hcz-maximal-bounds gives
$$ \big|\big\{ T^* f_1 > \tfrac\alpha2 \big\}\big| \le \frac{2 C A}{\alpha} \lVert f_1 \rVert_1 \le C A \gamma \, |Q| . $$ {#eq:hwt-near}

*The far part.* We claim that for a constant $C_1$ that depends only on $n$ and $\delta$
$$ T^* f_2(x) \le T^* f(z) + C_1 A \, Mf(x_0) \qquad (x \in Q) . $$ {#eq:hwt-far}
Let $\varepsilon > 0$ and $\varepsilon' = \max(\varepsilon, 3 \rho)$. Then $T_\varepsilon f_2(x)$ is the integral of $K(x, y) f(y)$ over $G = \{|x - y| > \varepsilon, \ |y - z| \ge 3 \rho\}$. We compare it with $T_{\varepsilon'} f(z)$, the integral of $K(z, y) f(y)$ over $G' = \{|y - z| > \varepsilon'\}$.

On $G \cap G'$ we have $|y - z| \ge 3 \rho > 2 |x - z|$. So by condition 3 the difference of the kernels is at most $A \rho^\delta |y - z|^{-n-\delta}$. We cut $\{|y - z| \ge 3\rho\}$ into the shells $3 \cdot 2^i \rho \le |y - z| < 3 \cdot 2^{i+1} \rho$, $i \ge 0$. Each shell lies in the ball $B_{2^{i+3} \rho}(x_0)$. So the integral of $A \rho^\delta |y - z|^{-n-\delta} |f(y)|$ is at most
$$ \sum_{i=0}^\infty \frac{A \rho^\delta}{(2^i \rho)^{n + \delta}} \, \omega_n (2^{i+3} \rho)^n \, Mf(x_0) = 8^n \omega_n A \, Mf(x_0) \sum_{i=0}^\infty 2^{-i\delta} . $$

It remains to treat the points $y$ in exactly one of the sets $G$ and $G'$. If $\varepsilon < 2 \rho$, then $|y - z| \ge 3 \rho$ gives $|x - y| \ge 2 \rho > \varepsilon$. So $G$ and $G'$ differ by a sphere, a null set. Let $\varepsilon \ge 2 \rho$. For $y \in G' \setminus G$ we have $|y - z| > \varepsilon$ and $|y - z| \le |x - y| + \rho \le \frac32 \varepsilon$. For $y \in G \setminus G'$ we have $|y - z| \ge |x - y| - \rho > \frac12 \varepsilon$ and $|y - z| \le \varepsilon' \le \frac32 \varepsilon$. In both cases $|y - z| \ge 3 \rho$, so $|x - y| \ge \frac23 |y - z| \ge \frac13 \varepsilon$. By condition 1 the kernel is at most $A \big( \frac3\varepsilon \big)^n$ in absolute value. These points lie in $B_{2 \varepsilon}(x_0)$. So they contribute at most $6^n \omega_n A \, Mf(x_0)$.

Together $|T_\varepsilon f_2(x)| \le |T_{\varepsilon'} f(z)| + C_1 A \, Mf(x_0)$. The supremum over $\varepsilon$ gives @eq:hwt-far.

*The end.* The right side of @eq:hwt-far is at most $\alpha + C_1 A \gamma \alpha$. Let $C_0 \ge 2 C_1$. Then $C_1 A \gamma < \frac12$, and $T^* f_2 \le \frac32 \alpha$ on $Q$. So $T^* f(x) > 2 \alpha$ implies $T^* f_1(x) > \frac\alpha2$, and @eq:hwt-near gives @eq:hwt-local-lambda if $C_0$ is at least the constant there. If $C_0 A \gamma \ge 1$, then @eq:hwt-good-lambda holds because $D \ge 1$.
:::

## The bound for singular integrals

::: theorem thm:hwt-singular (Singular integrals with weights) {lean="none: new; Mathlib has neither singular integrals nor classes of weights"}
Let $T$ be a Calderón-Zygmund operator with the constants $A$ and $\delta$. Let $1 < p < \infty$ and $w \in A_p$. There is a constant $C$ that depends only on $n$, $p$, $\delta$, $A$ and an upper bound of $[w]_{A_p}$ such that for all bounded $f$ with compact support
$$ \lVert T^* f \rVert_{L^p(w)} \le C \lVert f \rVert_{L^p(w)} , \qquad \lVert Tf \rVert_{L^p(w)} \le C \lVert f \rVert_{L^p(w)} . $$ {#eq:hwt-singular}
So $T$ has exactly one continuous extension to $L^p(w)$. It agrees with $T$ on $L^p(w) \cap L^2(\mathbb{R}^n)$.
:::

::: proof
Let $f$ be bounded and $f = 0$ outside $B_R(0)$.

*A finite integral.* For $|x| \ge 2R$ and $|y| < R$ we have $\frac12 |x| \le |x - y| < 2 |x|$. So $T^* f(x) \le A \big( \frac{2}{|x|} \big)^n \lVert f \rVert_1$ and $Mf(x) \ge \frac{\lVert f \rVert_1}{\omega_n (2 |x|)^n}$, and hence $T^* f \le 4^n \omega_n A \, Mf$ there. For $N > 0$ let
$$ I_N = \int_0^N p \, \alpha^{p-1} \, w(\{T^* f > \alpha\}) \, d\alpha . $$
The part of the set in $B_{2R}(0)$ contributes at most $N^p \, w(B_{2R}(0)) < \infty$. The part outside contributes at most $(4^n \omega_n A)^p \int (Mf)^p \, w \, dx$, which is finite by @thm:hwt-muckenhoupt. So $I_N < \infty$.

*Absorption.* The set $\{T^* f > 2\alpha\}$ lies in the union of the set in @eq:hwt-good-lambda and $\{Mf > \gamma \alpha\}$. We multiply by $p \alpha^{p-1}$ and integrate over $(0, N)$. On the left we substitute $2 \alpha$:
$$ 2^{-p} I_{2N} \le D \, (C_0 A \gamma)^\theta I_N + \gamma^{-p} \int (Mf)^p \, w \, dx . $$
Choose $\gamma$ with $D (C_0 A \gamma)^\theta = 2^{-p-1}$. As $I_N \le I_{2N} < \infty$, we can subtract and get $I_{2N} \le 2^{p+1} \gamma^{-p} \int (Mf)^p \, w \, dx$. Let $N \to \infty$. By @eq:hmx-layer-cake and @thm:hwt-muckenhoupt
$$ \int (T^* f)^p \, w \, dx \le 2^{p+1} \gamma^{-p} \int (Mf)^p \, w \, dx \le C \int |f|^p \, w \, dx . $$ {#eq:hwt-t-by-m}

*From $T^*$ to $T$.* We show that almost everywhere
$$ |Tf| \le T^* f + C A \, Mf + 2^{n/2} A \, |f| . $$ {#eq:hwt-t-by-truncation}
Fix $x$ and $\varepsilon > 0$, and let $f_1 = f 1_{B_\varepsilon(x)}$ and $f_2 = f - f_1$. By @prop:hcz-kernel-formula, $Tf_2(y) = \int K(y, u) f_2(u) \, du$ for almost every $y \in B_{\varepsilon/2}(x)$. For $|y - x| < \frac\varepsilon2$ condition 3 and the sum over shells, as in the last proof, give $|Tf_2(y) - T_\varepsilon f(x)| \le C A \, Mf(x)$. So $|Tf(y)| \le T^* f(x) + C A \, Mf(x) + |Tf_1(y)|$ for almost every $y \in B_{\varepsilon/2}(x)$. We take means over this ball. By the Cauchy-Schwarz inequality and the bound of $T$ on $L^2$ the mean of $|Tf_1|$ is at most
$$ \Big( \frac{1}{|B_{\varepsilon/2}|} \int |Tf_1|^2 \, dy \Big)^{1/2} \le 2^{n/2} A \, \Big( \frac{1}{|B_\varepsilon|} \int_{B_\varepsilon(x)} |f|^2 \, dy \Big)^{1/2} . $$
Let $\varepsilon \to 0$. By the Lebesgue differentiation theorem for $|Tf|$ and $|f|^2$ (@thm:ldiff-lebesgue-differentiation) we get @eq:hwt-t-by-truncation for almost every $x$. As $|f| \le Mf$ almost everywhere, @eq:hwt-singular follows.

*The extension.* Let $f \in L^p(w)$, and let $f_i = f$ where $|x| \le i$ and $|f(x)| \le i$, and $f_i = 0$ elsewhere. By dominated convergence $f_i \to f$ in $L^p(w)$. So the bounded functions with compact support are dense, and the linear operator $T$ has exactly one continuous extension $\tilde T$. If also $f \in L^2$, then $f_i \to f$ in $L^2$ too. So $Tf_i \to \tilde T f$ in $L^p(w)$ and $Tf_i \to Tf$ in $L^2$. Subsequences converge almost everywhere, and $w \, dx$ and $dx$ have the same null sets. Hence $\tilde T f = Tf$ almost everywhere.
:::

The first inequality of @eq:hwt-t-by-m holds for each $A_\infty$ weight for which $\int (Mf)^p \, w \, dx$ is finite. So $T$ is controlled by $M$ for a class of weights that is larger than $A_p$.

For the Hilbert transform the condition $A_p$ is also necessary.

::: proposition prop:hwt-necessary (Necessity for the Hilbert transform) {lean="none: new; Mathlib has no Hilbert transform"}
Let $1 < p < \infty$, let $w$ be a weight on $\mathbb{R}$, and let $\int |Hf|^p \, w \, dx \le B^p \int |f|^p \, w \, dx$ for all bounded $f$ with compact support. Then $w \in A_p$ with $[w]_{A_p} \le (2\pi B)^{2p}$.
:::

The proof is @exr:hwt-necessary. It uses two neighboring intervals $I$ and $J$ of the same length. For $f \ge 0$ on $I$ the kernel $\frac{1}{\pi(x-y)}$ has one sign on $J \times I$, so $|Hf|$ is at least a multiple of $f_I$ on $J$. For the Riesz transforms see @exr:hwt-riesz.

::: check chk:hwt-singular
1. Why do we prove @eq:hwt-good-lambda for $T^*$ and not for $T$?
2. In the proof of @thm:hwt-singular, where is $w \in A_p$ used, and where is $w \in A_\infty$ enough?
3. Is $H$ bounded on $L^2(|x| \, dx)$?
:::
