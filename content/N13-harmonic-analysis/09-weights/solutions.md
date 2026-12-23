---
title: Solutions
---

## Check your understanding

::: answer chk:hwt-opening
1. Here $n = 2$ and $p = 3$. So $M$ is bounded exactly for $-2 < a < 4$.
2. For $f = 1_{[1, 2]}$ the right side is $0$. On $[0, 1]$ we have $Mf \ge \frac16$, so the left side is positive.
3. In the division by $f_Q$. If $f_Q$ could be infinite, take $f = (w + \varepsilon)^{-1/(p-1)}$ on $Q$, which is bounded. Then $f^p w \le f$, and we let $\varepsilon \to 0$ after the division.
:::

::: answer chk:hwt-condition
1. The same number. The first factor is multiplied by $5$, and the second by $(5^{-1/(p-1)})^{p-1} = \frac15$.
2. It is $\frac32$, because $p = p' = 2$. The weight is in $A_1$. As in @ex:hwt-log-weight, let $|a| \le b$. The mean over $[a, b]$ is at most the mean $2 (\frac b2)^{-1/2}$ over $[0, \frac b2]$, and this is $2 \sqrt2 \, w(b)$.
3. In the near part. Kolmogorov's inequality has the factor $\frac{1}{1-s}$. The function $Mf_1$ is in weak $L^1$ only, and its integral over $Q$ can be infinite.
:::

::: answer chk:hwt-weak
1. By @eq:hwt-share, $\frac14 \le 4 \, \frac{w(E)}{w(Q)}$. So the share is at least $\frac{1}{16}$.
2. For centered balls @thm:hmx-radon holds for each Radon measure with a constant that depends only on $n$. We have no such theorem for all balls that contain $x$, so the constant could depend on $w$ in one more way.
3. For $p > 2$. Then $M$ is bounded on $L^p(|x| \, dx)$ by @prop:hwt-power, so the weak bound holds. For $1 < p \le 2$ the mean of $|x|^{-1/(p-1)}$ over $[0, 1]$ is infinite, so $|x|$ is not in $A_p$. For $p = 1$ the condition @eq:hwt-a1 fails too, because $|x|$ has the essential infimum $0$ on $[0, 1]$.
:::

::: answer chk:hwt-reverse-holder
1. Only for $\varepsilon < 1$, because $w^{1 + \varepsilon} = |x|^{-(1 + \varepsilon)/2}$ must be integrable near $0$.
2. With $2^{nk}$ the bound for $|Q_j \cap U_{k+1}|$ would be $\frac{2^n \alpha_k}{\alpha_{k+1}} |Q_j| = |Q_j|$, which says nothing. The quotient of two heights must be larger than $2^n$.
3. On $L^4(w)$ yes, because $A_3 \subseteq A_4$. On $L^{2.9}(w)$ this depends on $w$. We know that $w \in A_q$ for some $q < 3$, but $q$ can be above $2.9$. An example is $|x|^{1.95}$, which is in $A_q$ only for $q > 2.95$.
:::

::: answer chk:hwt-factors
1. For $S = 0$ it gives $\mathcal{R} h = h$. For $Sh = h$ and $B = 1$ it gives $\mathcal{R} h = \sum_k 2^{-k} h = 2h$, so the factor $2$ in property 2 is reached.
2. $|x|^{1/2} = \frac{1}{|x|^{-1/2}}$, with $w_1 = 1$ and $w_2 = |x|^{-1/2}$.
3. For $h = 0$ also $g = \mathcal{R} h = 0$. Then $w_1$ and $w_2$ are $0$, and they are not weights.
:::

::: answer chk:hwt-singular
1. The proof uses that the set $\{T^* f > \alpha\}$ is open and that all truncated integrals at the one point $z$ are at most $\alpha$. The function $Tf$ is defined only almost everywhere, and $|Tf(z)| \le \alpha$ would say nothing about the truncated integrals.
2. The condition $A_p$ is used in @thm:hwt-muckenhoupt: for $I_N < \infty$, and for the last inequality of @eq:hwt-t-by-m. For @eq:hwt-good-lambda the class $A_\infty$ is enough.
3. No. The weight $|x|$ is not in $A_2$, and @prop:hwt-necessary applies.
:::

::: answer chk:hwt-extrapolation
1. $W = w \cdot (\mathcal{R}' h) (\mathcal{R} k)^{-1} = w$.
2. If $f = 0$ on a large set or everywhere, the proof still needs a function $\mathcal{R} k$ that is positive. Otherwise the factor $(\mathcal{R} k)^{1 - r}$ of $W$ is infinite.
3. No. Let $\mathcal{F}$ be the family of all pairs with $\lVert g \rVert_r \le \lVert f \rVert_r$. For $p > r$ it contains a pair with $f \in L^p$ and $g \notin L^p$, for example $f = c \, 1_{[0, 1]^n}$ and $g = |x|^{-b} \, 1_{\{|x| < 1\}}$ with $\frac np < b < \frac nr$.
:::

::: answer chk:hwt-sharp
1. The powers $\frac12$ and $2$.
2. No. The intervals of each length have the total length $1$, so $\sum_Q |Q| = \infty$. But disjoint sets $E_Q \subseteq [0, 1)$ with $|E_Q| \ge \eta |Q|$ would give $\eta \sum_Q |Q| \le 1$.
3. In the bounds of $M_w^\tau$ and $M_v^\tau$. By @thm:hmx-dyadic their norms are at most $p$ and $p'$ for all measures. The reason is that the maximal dyadic cubes are disjoint.
:::

::: answer chk:hwt-computing
1. One cell gives the product $1$. Both cells give $\frac52 \cdot \frac58 = \frac{25}{16}$, which is the result.
2. Each block of old cells is also a block of new cells, with the same means. So the largest value runs over more blocks.
3. The terms become smaller, so $g$ is closer to $h$, and properties 1 and 2 still hold. But property 3 has the factor $2B$, so it becomes weaker.
:::

## Exercises

::: solution exr:hwt-two-values
For $p = 2$ the product is $\frac{a + b}{2} \cdot \frac12 \big( \frac1a + \frac1b \big) = \frac{(a + b)^2}{4ab}$. For general $p$ it is
$$ \frac{a + b}{2} \, \Big( \frac{a^{-1/(p-1)} + b^{-1/(p-1)}}{2} \Big)^{p-1} . $$
Only the quotient $\frac ba$ matters. If it tends to $0$ or to $\infty$, the product tends to $\infty$.
:::

::: solution exr:hwt-dual
Let $v = w^{1-p'}$. As $(1 - p')(1 - p) = 1$, we have $v^{-1/(p'-1)} = v^{1-p} = w$. So the product of the means for $v$ and $p'$ is $v_Q \, (w_Q)^{p'-1} = \big( w_Q \, (v_Q)^{p-1} \big)^{p'-1}$, because $(p-1)(p'-1) = 1$. The supremum over $Q$ is $[w]_{A_p}^{p'-1}$. This is finite. The function $v$ is a weight, because $w_Q > 0$ and so $v_Q < \infty$.

For $w = |x|$ and $p = 3$ we have $p' = \frac32$ and $v = |x|^{-1/2}$. The means over $[0, 1]$ are $\frac12$ and $2$. The two products are $\frac12 \cdot 2^2 = 2$ and $2 \cdot (\frac12)^{1/2} = \sqrt2 = 2^{p'-1}$.
:::

::: solution exr:hwt-constant
The Cauchy-Schwarz inequality for $1 = w^{1/2} w^{-1/2}$ gives $1 \le w_Q \, (\frac1w)_Q$ for each cube $Q$, where the second mean can be infinite. So $[w]_{A_2} \ge 1$. Let $[w]_{A_2} = 1$. Then equality holds for each cube, and $w^{1/2}$ is a constant multiple of $w^{-1/2}$ almost everywhere on $Q$. So $w$ is constant almost everywhere on $Q$. For the cubes $[-i, i]^n$, $i = 1, 2, \dots$, the constants agree, so $w$ is constant almost everywhere.
:::

::: solution exr:hwt-dilation
The set $\{rx : x \in Q\}$ is a cube. The substitution $y = rx$ shows that the means of $W$ and $W^{-1/(p-1)}$ over $Q$ are the means of $w$ and $w^{-1/(p-1)}$ over this cube. If $Q$ runs through all cubes, so does this cube. Hence $[W]_{A_p} = [w]_{A_p}$.
:::

::: solution exr:hwt-power
*Necessity, $a \le -n$.* Let $f$ be the indicator function of $\{1 < |x| < 2\}$. Then $\int |f|^p \, |x|^a \, dx < \infty$. For $|x| < 1$ the ball $B_3(x)$ contains $\{1 < |y| < 2\}$, so $Mf(x) \ge c > 0$. As $\int_{|x| < 1} |x|^a \, dx = \infty$, the function $Mf$ is not in $L^p(|x|^a \, dx)$.

*Necessity, $a \ge n(p - 1)$.* Let $f(x) = \frac{1}{|x|^n \log(1/|x|)}$ for $|x| < \frac12$ and $f = 0$ elsewhere. For $|x| < \frac12$ we have $|x|^a \le |x|^{n(p-1)}$. In polar coordinates
$$ \int f^p \, |x|^a \, dx \le n \omega_n \int_0^{1/2} \frac{dr}{r \log^p (1/r)} = \frac{n \omega_n}{(p-1) (\log 2)^{p-1}} , \qquad \int f \, dx = n \omega_n \int_0^{1/2} \frac{dr}{r \log(1/r)} = \infty . $$
So $f \in L^p(|x|^a \, dx)$ and $Mf = \infty$ everywhere.

*Powers in $A_1$.* Let $0 \le b < n$ and $u = |x|^{-b}$, which is locally integrable. Let $Q$ be a cube with the diameter $d = \sqrt n \, \ell(Q)$, and let $x \in Q$, $x \ne 0$. If $|y| \ge d$ for all $y \in Q$, then $|x| \le |y| + d \le 2 |y|$ and $u(y) \le 2^b u(x)$ for these $y$. So $u_Q \le 2^b u(x)$. In the other case $Q$ lies in the ball $\{|y| < 2d\}$. Then $u(x) \ge (2d)^{-b}$, and
$$ u_Q \le \frac{1}{\ell(Q)^n} \int_{|y| < 2d} |y|^{-b} \, dy = \frac{n \omega_n}{n - b} \cdot \frac{(2d)^{n-b}}{\ell(Q)^n} \le \frac{n \omega_n (2 \sqrt n)^n}{n - b} \, u(x) . $$
So $u \in A_1$, and $[u]_{A_1}$ is at most the larger of $2^b$ and the last constant.

*Sufficiency.* Let $-n < a < n(p-1)$. By @ex:hwt-factor-power, $|x|^a = w_1 w_2^{1-p}$, where one of the factors is $1$ and the other one is a power $|x|^{-b}$ with $0 \le b < n$. Both are in $A_1$, and so $|x|^a \in A_p$ by @eq:hwt-jones. @thm:hwt-muckenhoupt gives the bound of $M$.
:::

::: solution exr:hwt-nested
Let $\theta = \frac{q-1}{p-1} > 1$ and $u = w^{-1/(q-1)}$. Then $u^\theta = w^{-1/(p-1)}$. By Jensen's inequality $(u_Q)^\theta \le (u^\theta)_Q$. We raise this to the power $p - 1$, and find that $(u_Q)^{q-1} \le \big( (w^{-1/(p-1)})_Q \big)^{p-1}$. Multiply by $w_Q$ and take the supremum over $Q$.

By @prop:hwt-power and @thm:hwt-muckenhoupt, $|x|^{1/2}$ is in $A_q$ for $\frac12 < q - 1$, that is, for $q > \frac32$. For $1 < q \le \frac32$ it is not.
:::

::: solution exr:hwt-doubling
Use @eq:hwt-share for the set $E = Q$ in the cube $rQ$. As $\frac{|Q|}{|rQ|} = r^{-n}$, we get $r^{-np} \le [w]_{A_p} \, \frac{w(Q)}{w(rQ)}$. This is the first claim.

Let $Q$ be a cube. The cube $3Q$ contains a translate $Q'$ of $Q$ that is disjoint from $Q$ up to a null set. By @eq:hwt-share $w(Q') \ge c \, w(3Q)$ with $c = \frac{3^{-np}}{[w]_{A_p}}$, and $0 < c < 1$. So $w(3Q) \ge w(Q) + w(Q') \ge w(Q) + c \, w(3Q)$, and $w(3Q) \ge \frac{w(Q)}{1 - c}$. By induction $w(3^k Q) \ge (1 - c)^{-k} \, w(Q)$, which tends to $\infty$.
:::

::: solution exr:hwt-jump-general
Let the share $\theta$ of an interval lie in $x > 0$. If $0 < \theta < 1$, then the mean is $1 - \theta + \theta t$ and the essential infimum is $1$. For $\theta \to 1$ the quotient tends to $t$, and it is never above $t$. If $\theta = 0$ or $\theta = 1$, the quotient is $1$. So $[w]_{A_1} = t$.

As $[w]_{A_p} \le [w]_{A_1}$, the upper bound follows. For the lower bound take $\theta = \frac12$. The mean of $w$ is at least $\frac t2$. The function $w^{-1/(p-1)}$ is $1$ on one half, so its mean is at least $\frac12$. The product is at least $\frac t2 \cdot 2^{-(p-1)} = 2^{-p} \, t$.
:::

::: solution exr:hwt-small-power
As $0 < s < 1$, Jensen's inequality for the concave function $y^s$ gives $(w^s)_Q \le (w_Q)^s$. For $v = w^{-1/(p-1)}$ it gives $(v^s)_Q \le (v_Q)^s$. Here $v^s = (w^s)^{-1/(p-1)}$. So
$$ (w^s)_Q \, \big( (v^s)_Q \big)^{p-1} \le \big( w_Q \, (v_Q)^{p-1} \big)^s \le [w]_{A_p}^s . $$
The function $w^s$ is positive almost everywhere, and the first inequality shows that it is locally integrable. So it is a weight.
:::

::: solution exr:hwt-log
*Part 1.* Let $b = \log w$. As $|b| \le w + \frac1w$, the function $b$ is locally integrable. By Jensen's inequality for the exponential function $e^{b_Q} \le w_Q$ and $e^{-b_Q} \le (\frac1w)_Q$. So
$$ (e^{b - b_Q})_Q = w_Q \, e^{-b_Q} \le w_Q \Big( \frac1w \Big)_Q \le [w]_{A_2} , \qquad (e^{b_Q - b})_Q = \Big( \frac1w \Big)_Q e^{b_Q} \le [w]_{A_2} . $$
As $e^{|y|} \le e^y + e^{-y}$, the mean of $e^{|b - b_Q|}$ over $Q$ is at most $2 [w]_{A_2}$. Jensen's inequality again gives $\exp \big( \frac{1}{|Q|} \int_Q |b - b_Q| \, dx \big) \le 2 [w]_{A_2}$. Take the logarithm and the supremum over $Q$.

*Part 2.* If $\lVert b \rVert_{\mathrm{BMO}} = 0$, then $b$ is constant almost everywhere, and $[e^{cb}]_{A_2} = 1$. Otherwise @eq:hbm-exponential applies. The means of $e^{c(b - b_Q)}$ and $e^{-c(b - b_Q)}$ over $Q$ are both at most $1 + \frac{ea}{1-a}$. In the product of the means of $e^{cb}$ and $e^{-cb}$ the factors $e^{c b_Q}$ and $e^{-c b_Q}$ cancel. So this product is at most $\big( 1 + \frac{ea}{1-a} \big)^2$.
:::

::: solution exr:hwt-necessary
Let $I$ and $J$ be neighboring intervals of the length $\ell$, and let $f \ge 0$ be bounded with $f = 0$ outside $I$. For almost every $x \in J$ we have $Hf(x) = \frac1\pi \int_I \frac{f(y)}{x - y} \, dy$. The number $x - y$ has one sign for all $y \in I$, and $|x - y| \le 2 \ell$. So
$$ |Hf(x)| \ge \frac{1}{2 \pi \ell} \int_I f \, dy = \frac{f_I}{2\pi} \qquad \text{for almost every } x \in J . $$
The hypothesis gives
$$ (f_I)^p \, w(J) \le (2\pi B)^p \int_I f^p \, w \, dx . $$
For $f = 1_I$ this is $w(J) \le (2\pi B)^p \, w(I)$. We exchange $I$ and $J$ and get $w(I) \le (2\pi B)^p \, w(J)$.

Now let $\varepsilon > 0$ and $f = (w + \varepsilon)^{-1/(p-1)} 1_I$. This function is bounded, and $f^p w \le f$. So the inequality of the hypothesis gives $(f_I)^p \, w(J) \le (2\pi B)^p \, \ell f_I$. We divide by $\ell f_I$, and $\varepsilon \to 0$ gives $w_J \, (v_I)^{p-1} \le (2\pi B)^p$ with $v = w^{-1/(p-1)}$. As $w_I \le (2\pi B)^p \, w_J$, we have $w_I \, (v_I)^{p-1} \le (2\pi B)^{2p}$. The interval $I$ is arbitrary.
:::

::: solution exr:hwt-riesz
Let $j = 1$; for the other $j$ exchange the coordinates. Let $f(x) = \frac{1}{|x|^n \log (1/|x|)}$ for $|x| < \frac12$ and $f = 0$ elsewhere. By the solution of @exr:hwt-power, $f \in L^p(w)$ and $\int f \, dx = \infty$. For $i \ge 3$ let $f_i = f$ where $|x| > \frac1i$, and $f_i = 0$ elsewhere. These functions are bounded with compact support. Also $\lVert f_i \rVert_{L^p(w)} \le \lVert f \rVert_{L^p(w)}$ and $\lVert f_i \rVert_1 \to \infty$.

Let $G = \{x : 2 < |x| < 3, \ x_1 > \frac12 |x|\}$. For $x \in G$ and $|y| < \frac12$ we have $x_1 - y_1 \ge 1 - \frac12 = \frac12$ and $|x - y| \le 4$. So
$$ R_1 f_i(x) = c_n \int \frac{x_1 - y_1}{|x - y|^{n+1}} \, f_i(y) \, dy \ge \frac{c_n}{2 \cdot 4^{n+1}} \, \lVert f_i \rVert_1 \qquad (x \in G) . $$
Hence $\lVert R_1 f_i \rVert_{L^p(w)} \ge \frac{c_n}{2 \cdot 4^{n+1}} \, w(G)^{1/p} \, \lVert f_i \rVert_1 \to \infty$. The norms of $f_i$ stay bounded, so no constant $C$ exists.
:::

::: solution exr:hwt-fefferman-stein
By @thm:hwt-buckley the operators $T_j = M$ satisfy the hypothesis of @cor:hwt-vector with $\varphi(t) = C t$. The weight $w = 1$ is in $A_p$ with $[w]_{A_p} = 1$. So @eq:hlp-fefferman-stein holds for all sequences of bounded functions with compact support.

Now let the functions $f_j$ be measurable. As $M f_j$ depends only on $|f_j|$, let $f_j \ge 0$. Let $f_{j,i} = \min(f_j, i)$ for $|x| \le i$, and $f_{j,i} = 0$ elsewhere. For $i \to \infty$ these functions increase to $f_j$. By monotone convergence their means over each ball increase to the mean of $f_j$. So $M f_{j,i}$ increases to $M f_j$ at each point. For each $i$ the inequality holds for the functions $f_{j,i}$, and its right side is at most the one for $f_j$. Monotone convergence on the left gives the inequality for the $f_j$.
:::

::: solution exr:hwt-sharp-exponent
Let $0 < \delta < 1$. We have $w = 1 \cdot u^{1-p}$ with $u = |x|^{-(1-\delta)}$. By the solution of @exr:hwt-power with $n = 1$ and $b = 1 - \delta$, $[u]_{A_1} \le \frac4\delta$. So $[w]_{A_p} \le \big( \frac4\delta \big)^{p-1}$ by @eq:hwt-jones.

On $(0, 1)$ we have $f^p w = x^{(\delta - 1) p + (1 - \delta)(p-1)} = x^{\delta - 1}$. So $\lVert f \rVert_{L^p(w)}^p = \frac1\delta < \infty$. For $0 < x < 1$ the ball $(0, 2x)$ with the center $x$ gives
$$ Mf(x) \ge \frac{1}{2x} \int_0^x y^{\delta - 1} \, dy = \frac{x^{\delta - 1}}{2 \delta} = \frac{f(x)}{2 \delta} . $$
Hence $\lVert Mf \rVert_{L^p(w)} \ge \frac{1}{2\delta} \lVert f \rVert_{L^p(w)}$. As $[w]_{A_p} \ge 1$, we may assume $s \ge 0$. The supposed bound says $\frac{1}{2 \delta} \le C \big( \frac4\delta \big)^{s(p-1)}$ for all small $\delta$. So $s(p-1) \ge 1$.
:::

::: solution exr:hwt-rubio-de-francia
*Part 1, from weights to sequences.* Let $F = (\sum_j |f_j|^2)^{1/2}$ and $G = (\sum_j |T_j f_j|^2)^{1/2}$. As $s$ is the dual exponent of $\frac p2$, $\lVert G \rVert_p^2 = \lVert G^2 \rVert_{p/2}$ is the supremum of $\int G^2 u \, dx$ over $u \ge 0$ with $\lVert u \rVert_s = 1$. With the function $U$ for $u$ we have
$$ \int G^2 \, u \, dx = \sum_j \int |T_j f_j|^2 \, u \, dx \le B^2 \sum_j \int |f_j|^2 \, U \, dx = B^2 \int F^2 \, U \, dx \le B^2 \, \lVert F \rVert_p^2 . $$

*Part 1, from sequences to weights.* Let $u \ge 0$ with $\lVert u \rVert_s = 1$. The other functions $u \ne 0$ follow with a factor, and for $u = 0$ take $U = 0$. The set $E = \{U \in L^s : U \ge 0, \ \lVert U \rVert_s \le 1\}$ is convex and closed in the norm, so it is weakly closed. It lies in the unit ball of $L^s$, which is weakly compact by @prop:refl-ellp and @thm:wtop-reflexive-ball. So $E$ is weakly compact. For $T \in \mathcal{T}$ and $f \in L^p$ the function
$$ \Lambda_{T, f}(U) = \int |Tf|^2 \, u \, dx - B^2 \int |f|^2 \, U \, dx $$
is weakly continuous on $E$, because $|f|^2 \in L^{p/2}$. We look for one $U \in E$ with $\Lambda_{T, f}(U) \le 0$ for all $T$ and $f$. The sets $\{U \in E : \Lambda_{T, f}(U) \le 0\}$ are weakly closed. By compactness it is enough to find $U$ for finitely many pairs $(T_1, f_1), \dots, (T_N, f_N)$.

Suppose that there is no such $U$ for these pairs. Let $\Lambda = (\Lambda_{T_1, f_1}, \dots, \Lambda_{T_N, f_N})$. The set $\Lambda(E) \subset \mathbb{R}^N$ is compact, and it is convex, because each component is affine. It does not meet the closed convex set $(-\infty, 0]^N$. By @thm:hahn-separation-strict there is $\lambda \in \mathbb{R}^N$ with
$$ \sup \Big\{ \sum_j \lambda_j y_j : y \in (-\infty, 0]^N \Big\} < \min_{U \in E} \sum_j \lambda_j \Lambda_{T_j, f_j}(U) . $$
The supremum is finite, so all $\lambda_j \ge 0$, and the supremum is $0$. Put $g_j = \lambda_j^{1/2} f_j$, $F = (\sum_j |g_j|^2)^{1/2}$ and $G = (\sum_j |T_j g_j|^2)^{1/2}$. As $|T_j g_j|^2 = \lambda_j |T_j f_j|^2$, we get
$$ \int G^2 \, u \, dx > B^2 \int F^2 \, U \, dx \qquad \text{for all } U \in E . $$
Choose $U \in E$ with $\int F^2 U \, dx = \lVert F^2 \rVert_{p/2}$. For $F \ne 0$ this is a multiple of $F^{p-2}$, and for $F = 0$ take $U = 0$. Then $\lVert G^2 \rVert_{p/2} \ge \int G^2 u \, dx > B^2 \lVert F^2 \rVert_{p/2}$. This contradicts the first statement.

*Part 2.* Let $u_0 = u$, and let $u_{k+1}$ be the function $U$ for $u_k$. Then $\lVert u_k \rVert_s \le \lVert u \rVert_s$. Let $W = \sum_{k \ge 0} 2^{-k} u_k$. So $W \ge u$ and $\lVert W \rVert_s \le 2 \lVert u \rVert_s$. By monotone convergence
$$ \int |Tf|^2 \, W \, dx = \sum_{k=0}^\infty 2^{-k} \int |Tf|^2 \, u_k \, dx \le B^2 \sum_{k=0}^\infty 2^{-k} \int |f|^2 \, u_{k+1} \, dx \le 2 B^2 \int |f|^2 \, W \, dx . $$
Let $\mathcal{T} = \{H\}$, and let the bound for sequences hold on $L^p(\mathbb{R})$. If $u > 0$, then $W$ is a weight, because $L^s \subset L^1_{\mathrm{loc}}$. By @prop:hwt-necessary, $W \in A_2$. So each $u > 0$ in $L^s$ has a majorant in $A_2$ with a norm at most $2 \lVert u \rVert_s$, and $[W]_{A_2}$ has a bound that depends only on $B$.

The paper [@rubiodefrancia1984] builds the theory of factors and of extrapolation on such equivalences. The passage to $L^p(w)$ for all $p$ and all $w \in A_p$ is in the text, by the shorter method of @thm:hwt-extrapolation.
:::

::: solution exr:hwt-a2-theorem
*Part 1.* For $k \in \mathbb{Z}$ let $\alpha_k = 2^{(n+1)k}$, and let $U_k$ be the union of the maximal dyadic cubes $Q$ with $f_Q > \alpha_k$. They exist, because $f_Q \le \frac{\lVert f \rVert_1}{|Q|}$ is small for large cubes. They satisfy $\alpha_k < f_Q \le 2^n \alpha_k < \alpha_{k+1}$ as in @eq:hwt-stopping. So a cube is chosen for at most one $k$. Let $\mathcal{S}$ be the family of all these cubes. For a cube $Q$ of $U_k$ let $E_Q = Q \setminus U_{k+1}$. As in the proof of @thm:hwt-reverse-holder, with $f$ in place of $w$, $|Q \cap U_{k+1}| \le \frac12 |Q|$. So $|E_Q| \ge \frac12 |Q|$. The cubes of one $U_k$ are disjoint, and $E_Q \subseteq U_k \setminus U_{k+1}$. So all sets $E_Q$ are disjoint, and $\mathcal{S}$ is sparse.

Let $M_d f(x) > 0$. This number is finite, because $f$ is bounded. Choose $k$ with $\alpha_k < M_d f(x) \le \alpha_{k+1}$. Then $x$ lies in a cube $Q$ of $U_k$, and $M_d f(x) \le \alpha_{k+1} = 2^{n+1} \alpha_k < 2^{n+1} f_Q \le 2^{n+1} \mathcal{A}_{\mathcal{S}} f(x)$.

*Part 2.* Let $f$ be bounded with compact support. By @thm:hwt-sparse, applied to $|f|$, each norm on the right of @eq:hwt-domination is at most $\frac4\eta [w]_{A_2} \lVert f \rVert_{L^2(w)}$. This gives @eq:hwt-a2-theorem for these $f$. They are dense in $L^2(w)$, and the extension of @thm:hwt-singular has the same bound. The inequality @eq:hwt-domination is the part that we cite. Its proof in [@lerner2013] first bounds $Tf$ by oscillations over the cubes of a sparse family.

*Part 3.* Take $w = |x|^{1 - \delta}$ and $f = |x|^{\delta - 1} 1_{[0, 1]}$ as in @exr:hwt-sharp-exponent for $p = 2$. Then $[w]_{A_2} \le \frac4\delta$ and $f \in L^2(w)$. For $0 < x < 1$ and $0 < y < x$ we have $x + y < 2x$, and so
$$ |Hf(-x)| = \frac1\pi \int_0^1 \frac{y^{\delta - 1}}{x + y} \, dy \ge \frac{1}{2 \pi x} \int_0^x y^{\delta - 1} \, dy = \frac{x^{\delta - 1}}{2 \pi \delta} . $$
As $w$ is even, $\lVert Hf \rVert_{L^2(w)} \ge \frac{1}{2 \pi \delta} \lVert f \rVert_{L^2(w)}$. The truncations $\min(f, i)$ are bounded, and their images at $-x$ increase to $Hf(-x)$ up to the sign. As $[w]_{A_2} \ge 1$, we may assume $s \ge 0$. So the bound for bounded functions gives $\frac{1}{2 \pi \delta} \le C \big( \frac4\delta \big)^s$ for all small $\delta$. Hence $s \ge 1$.
:::

::: solution exr:hwt-compute-hilbert
Put $y_i = w_i^{1/2} x_i$. Then the norm is that of the matrix $\frac1\pi w_i^{1/2} \frac{1}{i - j} w_j^{-1/2}$ on $\ell^2$, with $0$ on the diagonal. The power method for the matrix times its transpose gives lower bounds after $40$ steps (`HilbertNorm`):

| $a$ | $\frac{1}{1 - a^2}$ | $N = 100$ | $N = 200$ | $N = 400$ |
|---|---|---|---|---|
| $0$ | $1$ | $0.984$ | $0.990$ | $0.993$ |
| $\pm 0.5$ | $1.333$ | $1.456$ | $1.533$ | $1.602$ |
| $0.8$ | $2.778$ | $1.935$ | $2.103$ | $2.263$ |
| $0.9$ | $5.263$ | $2.144$ | $2.359$ | $2.569$ |

The values for $a$ and $-a$ are the same. The matrix for $-a$ is the transpose of the matrix for $a$ times $-1$.

For $a = 0.9$ each doubling of $N$ adds about $0.21$, so these numbers are far from the norm. On the line $H$ maps $|x|^{-b}$ with $b = \frac{1 + a}{2}$ to a multiple of $\operatorname{sgn}(x) \, |x|^{-b}$ with the factor $\tan \frac{\pi b}{2}$. The integral of $|x|^{-2b} |x|^a = \frac{1}{|x|}$ diverges like a logarithm. So we must cut this function off, and a table with $N$ cells on each side sees only about $\log N$ of it. This suggests that the norm for $a = 0.9$ is at least $\tan \frac{\pi \cdot 0.95}{2} = 12.7$. This number is $2.4$ times $\frac{1}{1 - a^2}$, as the $A_2$ theorem allows.
:::

::: solution exr:hwt-lean
The double sum $\sum_{i,j} \frac{(w_i - w_j)^2}{w_i w_j}$ is $2 \big( \sum_i w_i \big) \big( \sum_i \frac{1}{w_i} \big) - 2n^2$, because each term is $\frac{w_i}{w_j} + \frac{w_j}{w_i} - 2$. Its terms are $\ge 0$, and the sum is $0$ exactly if all $w_i$ are equal.

```lean
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic

theorem one_le_mean_mul_mean_inv {ι : Type*} {s : Finset ι} (hs : s.Nonempty)
    {w : ι → ℝ} (hw : ∀ i ∈ s, 0 < w i) :
    1 ≤ (∑ i ∈ s, w i) / s.card * ((∑ i ∈ s, (w i)⁻¹) / s.card) ∧
    ((∑ i ∈ s, w i) / s.card * ((∑ i ∈ s, (w i)⁻¹) / s.card) = 1 ↔
      ∀ i ∈ s, ∀ j ∈ s, w i = w j) := by
  have key : ∑ i ∈ s, ∑ j ∈ s, (w i - w j) ^ 2 / (w i * w j) =
      2 * ((∑ i ∈ s, w i) * ∑ i ∈ s, (w i)⁻¹) - 2 * (s.card * s.card) := by
    have h1 : ∀ i ∈ s, ∀ j ∈ s, (w i - w j) ^ 2 / (w i * w j) =
        w i * (w j)⁻¹ + (w i)⁻¹ * w j - 2 := by
      intro i hi j hj
      have := (hw i hi).ne'
      have := (hw j hj).ne'
      field_simp
      ring
    rw [Finset.sum_congr rfl fun i hi => Finset.sum_congr rfl (h1 i hi)]
    simp only [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum,
      ← Finset.sum_mul, Finset.sum_const, nsmul_eq_mul]
    ring
  have h0 : ∀ i ∈ s, ∀ j ∈ s, 0 ≤ (w i - w j) ^ 2 / (w i * w j) := fun i hi j hj =>
    div_nonneg (sq_nonneg _) (mul_pos (hw i hi) (hw j hj)).le
  have hn : (0 : ℝ) < s.card := by exact_mod_cast hs.card_pos
  have hS := Finset.sum_nonneg fun i hi => Finset.sum_nonneg (h0 i hi)
  rw [div_mul_div_comm, one_le_div (mul_pos hn hn), div_eq_one_iff_eq (mul_pos hn hn).ne']
  refine ⟨by linarith, fun h i hi j hj => ?_, fun h => ?_⟩
  · have h2 := (Finset.sum_eq_zero_iff_of_nonneg fun i hi =>
      Finset.sum_nonneg (h0 i hi)).1 (by linarith) i hi
    have h3 := (Finset.sum_eq_zero_iff_of_nonneg (h0 i hi)).1 h2 j hj
    have h4 := (div_eq_zero_iff.1 h3).resolve_right (mul_pos (hw i hi) (hw j hj)).ne'
    linarith [pow_eq_zero_iff two_ne_zero |>.1 h4]
  · have h2 : ∑ i ∈ s, ∑ j ∈ s, (w i - w j) ^ 2 / (w i * w j) = 0 :=
      Finset.sum_eq_zero fun i hi => Finset.sum_eq_zero fun j hj => by simp [h i hi j hj]
    linarith
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
