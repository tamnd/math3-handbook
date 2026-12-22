---
title: The condition $A_p$
---

## The condition and the dual weight

::: definition def:hwt-ap ($A_p$ weight) {lean="none: new; Mathlib has no classes of weights"}
Let $1 < p < \infty$ and let $w$ be a weight. The $A_p$ characteristic of $w$ is
$$ [w]_{A_p} = \sup_Q \Big( \frac{1}{|Q|} \int_Q w \, dx \Big) \Big( \frac{1}{|Q|} \int_Q w^{-1/(p - 1)} \, dx \Big)^{p - 1} , $$ {#eq:hwt-ap}
where $Q$ runs through all cubes. If $[w]_{A_p} < \infty$, then $w$ is an $A_p$ weight, or a **Muckenhoupt weight** for the exponent $p$. We write $w \in A_p$.
:::

The function $v = w^{-1/(p-1)}$ is the *dual weight*. As $p' - 1 = \frac{1}{p-1}$, we have $v = w^{1 - p'}$. Let $w \in A_p$. The first factor $w_Q$ is positive, so $v_Q$ is finite for each cube. Hence $v$ is locally integrable, and it is a weight. In the symbol $v$ the condition is $w_Q \, (v_Q)^{p-1} \le [w]_{A_p}$. As $(p - 1)(p' - 1) = 1$, we have $v^{1 - p} = w$, and so
$$ [v]_{A_{p'}} = \sup_Q \, v_Q \, (w_Q)^{p' - 1} = [w]_{A_p}^{p' - 1} . $$ {#eq:hwt-dual}
So $w \in A_p$ if and only if $v \in A_{p'}$. For $p = 2$ the dual weight is $\frac1w$ with the same characteristic. The dual weight comes from the pairing: $\int f g \, dx = \int f g w^{-1} \, w \, dx$, and $g w^{-1}$ is in $L^{p'}(w)$ exactly if $g \in L^{p'}(v)$.

Hölder's inequality for $1 = w^{1/p} w^{-1/p}$ gives $1 \le w_Q \, (v_Q)^{p-1}$. So $[w]_{A_p} \ge 1$. The condition says that this inequality can be reversed with one constant, at all places and in all sizes.

::: figure fig:hwt-means {fig=n13-hwt-means width=0.95}
The weight $|x|^{1/2}$ (left) and its dual weight $|x|^{-1/2}$ for $p = 2$ (right) on $[0, 1]$. The dashed lines show the means $\frac23$ and $2$. The product of the means is $\frac43$.
:::

::: example ex:hwt-half (The weight $|x|^{1/2}$ on the line)
Let $p = 2$. On $[0, 1]$ the means of $w = |x|^{1/2}$ and $\frac1w$ are $\frac23$ and $2$, with the product $\frac43$ (@fig:hwt-means). By scaling this is so for each interval with one end at $0$. For the interval $[-s, 1]$ with $0 \le s \le 1$ the product is
$$ \frac43 \cdot \frac{(1 + s^{3/2})(1 + s^{1/2})}{(1 + s)^2} = \frac43 \, (1 + t - 2t^2) , \qquad t = \frac{\sqrt s}{1 + s} \in \Big[0, \frac12\Big] . $$ {#eq:hwt-half}
The largest value is at $t = \frac14$. It is $\frac43 \cdot \frac98 = \frac32$, for $\sqrt s = 2 - \sqrt3$ and $s = 7 - 4 \sqrt3 = 0.0718$. For the interval $[r, 1]$ with $0 < r < 1$ and $u = \sqrt r$ the product is $\frac43 \cdot \frac{1 + u + u^2}{(1 + u)^2} < \frac43$. Every interval is one of these up to scaling and reflection. So $[|x|^{1/2}]_{A_2} = \frac32$ (@fig:hwt-half).
:::

::: figure fig:hwt-half {fig=n13-hwt-half width=0.8}
The product of the means of $|x|^{1/2}$ and $|x|^{-1/2}$ over $[-s, 1]$ against $s$. It is $\frac43$ for $s = 0$ and for $s = 1$, and it has its largest value $\frac32$ at $s = 0.0718$.
:::

A symmetric interval is thus not the worst one: a short piece on the other side of $0$ makes the product larger.

::: example ex:hwt-jump (A jump)
Let $w = 1$ for $x < 0$ and $w = t > 0$ for $x > 0$, and let $p = 2$. If the part $\theta$ of an interval lies in $x > 0$, the product of the means is
$$ (1 - \theta + \theta t) \Big( 1 - \theta + \frac\theta t \Big) = 1 + \theta (1 - \theta) \Big( t + \frac1t - 2 \Big) . $$
The maximum is at $\theta = \frac12$, so $[w]_{A_2} = \frac{(1 + t)^2}{4t}$. It is the same for $t$ and $\frac1t$, and it grows like $\frac t4$ for $t \to \infty$.
:::

## The class $A_1$

For $p \to 1$ the factor $(v_Q)^{p-1}$ in @eq:hwt-ap tends to the supremum of $\frac1w$ on $Q$. This gives the definition for $p = 1$.

::: definition def:hwt-a1 ($A_1$ weight) {lean="none: new; Mathlib has no classes of weights"}
A weight $w$ is an **$A_1$ weight** if there is a constant $C$ such that for each cube $Q$
$$ w_Q \le C \, w(x) \qquad \text{for almost every } x \in Q . $$ {#eq:hwt-a1}
The smallest such $C$ is the characteristic $[w]_{A_1}$.
:::

Condition @eq:hwt-a1 is a statement about $M$. Let $w \in A_1$. The cubes whose centers and sides are rational are countably many, so there is one null set outside which @eq:hwt-a1 holds for all of them. By continuity of $w_Q$ in $Q$ it holds there for all open cubes with $x \in Q$. A ball lies in the cube with the same center and twice its radius as side. So the first of the following bounds holds almost everywhere, and the second follows from @eq:hwt-lower:
$$ Mw \le \frac{2^n}{\omega_n} \, [w]_{A_1} \, w , \qquad\quad Mw \le C w \ \text{ a.e. implies } \ [w]_{A_1} \le \omega_n n^{n/2} \, C . $$ {#eq:hwt-a1-maximal}

If $w \in A_1$ and $p > 1$, then $v \le ([w]_{A_1} / w_Q)^{1/(p-1)}$ on $Q$. So $A_1 \subseteq A_p$ and $[w]_{A_p} \le [w]_{A_1}$. In the same way $A_p \subseteq A_q$ for $p < q$ (@exr:hwt-nested).

::: example ex:hwt-log-weight (A logarithm in $A_1$)
Let $w(x) = \max(1, \log \frac{1}{|x|})$ on the line. Let $Q$ have the end points $a$ and $b$ with $|a| \le b$. The function $w$ decreases in $|x|$, so $w \ge w(b)$ on $Q$. Its mean over $[0, c]$ decreases in $c$. If $a \ge 0$, then $w_Q$ is at most the mean over $[0, b]$. If $a < 0$, then $W(c) = \int_0^c w \, dx$ is concave, and $W(|a|) + W(b) \le 2 W(\frac{|a| + b}{2})$. So in both cases $w_Q$ is at most the mean over $[0, \frac b2]$. For $b \le \frac1e$ this mean is $1 + \log \frac2b \le (2 + \log 2) \, w(b)$. For $b > \frac1e$ it is at most $1 + \log 2e = 2 + \log 2$. Hence $w \in A_1$ with $[w]_{A_1} \le 2 + \log 2 < 2.7$.
:::

::: theorem thm:hwt-coifman-rochberg (Powers of maximal functions) {lean="none: new; Mathlib has no classes of weights"}
Let $f \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$ be not $0$ almost everywhere, with $Mf < \infty$ almost everywhere. Let $0 < s < 1$. Then $(Mf)^s$ is an $A_1$ weight with $[(Mf)^s]_{A_1} \le \frac{C}{1 - s}$, where $C$ depends only on $n$.
:::

The proof splits $f$ into a part near $Q$ and a part far from it. For the near part the weak bound of $M$ on $L^1$ is enough, because $s < 1$. For the far part $M$ has almost constant values on $Q$.

::: proof
Let $Q$ be a cube with the side $\ell$, and let $x \in Q$. Put $f_1 = f 1_{3Q}$ and $f_2 = f - f_1$. Then $Mf \le Mf_1 + Mf_2$. As $0 < s < 1$, also $(Mf)^s \le (Mf_1)^s + (Mf_2)^s$.

*The near part.* By @thm:ldiff-maximal-inequality, $\lVert Mf_1 \rVert_{1,\infty} \le 3^n \lVert f_1 \rVert_1$. @prop:hmx-kolmogorov with the exponents $s < 1$ gives
$$ \frac{1}{|Q|} \int_Q (Mf_1)^s \, dy \le \frac{1}{1 - s} \Big( \frac{3^n}{|Q|} \int_{3Q} |f| \, dy \Big)^s . $$
The cube $3Q$ lies in the closed ball with the center $x$ and the radius $2 \sqrt n \, \ell$. So the right side is at most $\frac{1}{1 - s} \big( 3^n \omega_n (2 \sqrt n)^n \, Mf(x) \big)^s$.

*The far part.* Let $y \in Q$, and let $B_r(y)$ be a ball in which $f_2$ is not $0$ almost everywhere. Then $r > \ell$, because $3Q$ contains all points at a distance below $\ell$ from $Q$. As $|x - y| \le \sqrt n \, \ell \le \sqrt n \, r$, the ball $B_{(1 + \sqrt n) r}(x)$ contains $B_r(y)$. So the mean of $|f_2|$ over $B_r(y)$ is at most $(1 + \sqrt n)^n Mf(x)$. The supremum over $r$ gives $Mf_2(y) \le (1 + \sqrt n)^n Mf(x)$ for all $y \in Q$.

*The sum.* For each $x \in Q$ the mean of $(Mf)^s$ over $Q$ is at most $\frac{C}{1 - s} (Mf(x))^s$. Here we used $c^s \le c$ for the constants $c \ge 1$. As $Mf(x) < \infty$ for some $x \in Q$, the mean is finite, and $(Mf)^s$ is locally integrable. It is positive everywhere, because $f$ is not $0$ almost everywhere. So it is a weight, and @eq:hwt-a1 holds.
:::

The theorem gives many $A_1$ weights. For $f = 1_{[0, 1]}$ on the line it says that $(1 + |x|)^{-s}$ is an $A_1$ weight for $0 < s < 1$, because this function and $(Mf)^s$ have bounded quotients. The exponent $s = 1$ is not possible in general: the mean of $\frac{1}{1 + |x|}$ over $[0, r]$ is $\frac{\log(1 + r)}{r}$, and this is not at most $\frac{C}{1 + r}$ for large $r$.

::: check chk:hwt-condition
1. What is $[5w]_{A_p}$ in terms of $[w]_{A_p}$?
2. Use @eq:hwt-dual and the example to find $[|x|^{-1/2}]_{A_2}$. Is this weight in $A_1$?
3. In the proof of @thm:hwt-coifman-rochberg, where does $s = 1$ fail?
:::
