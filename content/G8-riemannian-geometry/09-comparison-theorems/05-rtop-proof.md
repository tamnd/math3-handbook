---
title: The proof
---

*Plan.* Let $\ell(t) = d(p, c(t))$ and $y = \mathrm{md}_k \circ \ell$. Where $\ell$ is smooth, @eq:rtop-md-hessian gives $y'' + ky \le 1$. In the model there is equality (@eq:rtop-model-ode). So the difference $w$ of the two functions satisfies $w'' + kw \le 0$, with $w(0) = 0$ and $w'(0) \le 0$, and Sturm's idea gives $w \le 0$. The problem is that $c$ can cross the cut locus of $p$. There $y$ is not smooth. But a smooth function touches it from above, and this is enough.

## An inequality for functions that are not smooth

Let $y$ be a continuous function on an open interval, and let $k, m \in \mathbb{R}$. We say that $y'' + ky \le m$ *in the sense of support functions* if the following holds for each $t_0$ and each $\varepsilon > 0$. There is a $C^2$ function $z$ near $t_0$ with
$$ z \ge y , \qquad z(t_0) = y(t_0) , \qquad z''(t_0) + kz(t_0) \le m + \varepsilon . $$ {#eq:rtop-support}
For a $C^2$ function $y$ this is the usual inequality: then $z - y$ has a minimum at $t_0$, so $y''(t_0) \le z''(t_0)$. If $h$ is $C^2$ with $h'' + kh = m_1$, then $y - h$ satisfies the inequality with $m - m_1$ in place of $m$.

::: lemma lem:rtop-minimum (Minimum principle)
Let $0 < t_1 < D_k$, and let $u$ be continuous on $[0, t_1]$ with $u(0) \ge 0$, $u(t_1) \ge 0$ and $u'' + ku \le 0$ on $(0, t_1)$ in the sense of support functions. Then $u \ge 0$.
:::

::: proof
Choose $k_1 > k$ near $k$ and a small $\tau > 0$ with $t_1 + \tau < D_{k_1}$. Then $s(t) = \mathrm{sn}_{k_1}(t + \tau)$ is positive on $[0, t_1]$, and $s'' = -k_1 s$. Suppose that $u$ is negative somewhere. Then $\frac{u}{s}$ has a minimum $-\mu < 0$ at a point $t_0 \in (0, t_1)$. Let $z$ be as in @eq:rtop-support for $u$, $t_0$ and $\varepsilon$. Near $t_0$ we have $z + \mu s \ge u + \mu s \ge 0$, with equality at $t_0$. So
$$ 0 \le (z + \mu s)''(t_0) \le \varepsilon - kz(t_0) - \mu k_1 s(t_0) = \varepsilon - \mu (k_1 - k) s(t_0) . $$
For small $\varepsilon$ the right side is negative. This is a contradiction.
:::

## The distance along a geodesic

::: proposition prop:rtop-support (The distance function along a geodesic)
Let $M$ be complete and connected, $n \ge 2$, $K \ge k$ and $p \in M$. Let $c \colon [0, b] \to M$ be a geodesic of unit speed and $\ell(t) = d(p, c(t))$, and suppose that $\ell < D_k$. Then $y = \mathrm{md}_k \circ \ell$ satisfies $y'' + ky \le 1$ on $(0, b)$ in the sense of support functions.
:::

::: proof
Let $0 < t_0 < b$ and $\ell_0 = \ell(t_0)$.

*The case $\ell_0 = 0$.* Then $c(t_0) = p$, and $\ell(t) = |t - t_0|$ near $t_0$. So $y(t) = \mathrm{md}_k(t - t_0)$, which is smooth with $y'' + ky = 1$.

*A nearer point.* Let $\ell_0 > 0$. Let $\sigma \colon [0, \ell_0] \to M$ be a shortest geodesic of unit speed from $p$ to $x_0 = c(t_0)$. Let $0 < \delta < \ell_0$, $p_1 = \sigma(\delta)$ and $r_1 = d(p_1, \cdot)$ (@fig:rtop-support). The geodesic $\sigma$ is shortest from $p_1$ to $x_0$. If $x_0$ were the cut point of $p_1$ along $\sigma$, then $p_1$ would be the cut point of $x_0$ along the reversed $\sigma$ (@exr:svar-cut-symmetric). But the reversed $\sigma$ is shortest up to $p$, which is behind $p_1$. So $x_0$ comes before the cut point of $p_1$ along $\sigma$. By @thm:svar-cut-domain $x_0 \notin \operatorname{Cut}(p_1)$, and $r_1$ is smooth near $x_0$.

*The support function.* By the triangle inequality $\ell(t) \le \delta + r_1(c(t))$ near $t_0$, with equality at $t_0$. So $z(t) = \mathrm{md}_k(\delta + r_1(c(t)))$ is smooth near $t_0$, $z \ge y$ and $z(t_0) = y(t_0)$.

*Its second derivative.* Let $\rho = \ell_0 - \delta = r_1(x_0)$ and $\lambda = (r_1 \circ c)'(t_0) = \langle \operatorname{grad} r_1, c'(t_0) \rangle$. By @thm:rtop-hessian $(r_1 \circ c)''(t_0) \le \frac{\mathrm{cs}_k(\rho)}{\mathrm{sn}_k(\rho)} (1 - \lambda^2)$. So
$$ z''(t_0) \le \mathrm{cs}_k(\ell_0) \lambda^2 + \mathrm{sn}_k(\ell_0) \frac{\mathrm{cs}_k(\rho)}{\mathrm{sn}_k(\rho)} (1 - \lambda^2) , $$
and $\mathrm{sn}_k(\ell_0) \, \mathrm{cs}_k(\rho) = \mathrm{cs}_k(\ell_0) \, \mathrm{sn}_k(\rho) + \mathrm{sn}_k(\ell_0 - \rho)$ by the addition formula. With @eq:rtop-cs we get
$$ z''(t_0) + kz(t_0) \le \mathrm{cs}_k(\ell_0) + k \, \mathrm{md}_k(\ell_0) + \frac{\mathrm{sn}_k(\delta)}{\mathrm{sn}_k(\ell_0 - \delta)} = 1 + \frac{\mathrm{sn}_k(\delta)}{\mathrm{sn}_k(\ell_0 - \delta)} . $$ {#eq:rtop-error}
The last term is the price for the nearer point. It goes to $0$ with $\delta$.
:::

::: figure fig:rtop-support {fig=g8-rtop-support width=1.0}
(a) The flat cylinder $\mathbb{R}^2/(\mathbb{Z} \times \{0\})$, with $p = (0, 0)$ and the geodesic $c(t) = (t, 0.3)$. At $t_0 = \frac12$ it meets the cut locus of $p$ (dashed), and two shortest geodesics lead to $c(t_0)$. The point $p_1$ is on one of them. (b) The function $y = \frac12 d(p, c(t))^2$ (thick) has a corner at $t_0$. The functions $z$ for $\delta = 0.1$ and $\delta = 0.2$ are smooth, touch $y$ at $t_0$, and are never smaller.
:::

At a cut point the corner of $y$ points up, as in the figure. This is why a support from above exists. For $K \le k$ we would need a support from below, and at a cut point there is none.

## The end of the proof

::: proof (Proof of @thm:rtop-toponogov)
As shown in @sec:rtop-statement, part 1 is enough. Let $p$, $q$, $\gamma$, $c$, $a$, $b$, $\alpha$ be as there, and $\ell(t) = d(p, c(t))$. If $a = 0$, then $p = q$, and $\ell(b) \le b = \operatorname{side}_k(0, b, \alpha)$. So let $a > 0$.

*Step 1. First let $a$, $b$ and $\ell$ be smaller than $D_k$.* Let $y = \mathrm{md}_k \circ \ell$, let $\hat{y}(t) = \mathrm{md}_k(\operatorname{side}_k(a, t, \alpha))$ and $w = y - \hat{y}$. By @prop:rtop-support and @eq:rtop-model-ode we have $w'' + kw \le 0$ on $(0, b)$ in the sense of support functions, and $w(0) = 0$. We claim that $w \le 0$.

*The initial slope.* Let $0 < s < \min(a, \operatorname{inj}(q))$. Then $q \notin \operatorname{Cut}(\gamma(s))$ (@exr:svar-cut-symmetric). So for small $t$ the function $\eta(t) = d(\gamma(s), c(t))$ is smooth, and $\eta'(0) = -\cos\alpha$, since the gradient of $d(\gamma(s), \cdot)$ at $q$ is $-\gamma'(0)$. The rest of $\gamma$ from $\gamma(s)$ to $p$ has the length $a - s$. So
$$ \ell(t) \le (a - s) + \eta(t) = a - t \cos\alpha + O(t^2) . $$ {#eq:rtop-initial}
Hence $y(t) \le \mathrm{md}_k(a) - t \, \mathrm{sn}_k(a) \cos\alpha + O(t^2)$. By @eq:rtop-model-ode there is a constant $C$ with $w(t) \le Ct^2$ for small $t$.

*The comparison.* Suppose that $w(t_1) > 0$ for some $t_1 \in (0, b]$. Let $\mu = w(t_1)/\mathrm{sn}_k(t_1) > 0$ and $u = w - \mu \, \mathrm{sn}_k$ on $[0, t_1]$. Then $u(0) = u(t_1) = 0$ and $u'' + ku \le 0$ in the sense of support functions. By @lem:rtop-minimum $u \ge 0$. So $\mu \, \mathrm{sn}_k(t) \le w(t) \le Ct^2$ for small $t$. This is false, since $\mathrm{sn}_k(t) = t + O(t^3)$.

So $\mathrm{md}_k(\ell(b)) \le \mathrm{md}_k(\operatorname{side}_k(a, b, \alpha))$. Since $\mathrm{md}_k$ increases on $[0, D_k]$, this is the claim.

*Step 2. The general case.* For $k \le 0$ step 1 is all. Let $k > 0$. By @thm:svar-bonnet-myers $a \le D_k$ and $\ell \le D_k$, and $b \le D_k$ is a hypothesis. Let $0 < k_1 < k$. Then $K \ge k_1$, and $a$, $b$ and $\ell$ are smaller than $D_{k_1}$. By step 1 and @eq:rtop-cosines
$$ \mathrm{md}_{k_1}(\ell(b)) \le \mathrm{md}_{k_1}(a - b) + \mathrm{sn}_{k_1}(a) \, \mathrm{sn}_{k_1}(b) \, (1 - \cos\alpha) . $$
Both sides are continuous in $k_1$. For $k_1 \to k$ we get $\mathrm{md}_k(\ell(b)) \le \mathrm{md}_k(\operatorname{side}_k(a, b, \alpha))$, and the claim follows as before.
:::

The proof uses that $\gamma$ is shortest only in @eq:rtop-initial, for $\ell(0) = a$. On the sphere of radius $\frac23$ with $a = \pi$ we have $\ell(0) = \frac{\pi}{3} < a$. Then $\gamma$ says nothing about the slope of $\ell$ at $0$.

::: check chk:rtop-proof
1. Where does the proof use $n \ge 2$?
2. Let $u$ be continuous on $\mathbb{R}$ with $u'' \le 0$ in the sense of support functions. Show with @lem:rtop-minimum that $u$ is concave.
3. In @prop:rtop-support, why do we not take $z = \mathrm{md}_k(d(p, c(t)))$ itself at each $t_0$?
:::
