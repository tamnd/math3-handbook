---
title: The inequality of John and Nirenberg
---

If the mean of $|f - f_Q|$ over $Q$ is at most $1$, Markov's inequality bounds the part of $Q$ with $|f - f_Q| > \alpha$ by $\frac1\alpha |Q|$. For one cube nothing better is true. But a function of BMO satisfies the bound on all cubes inside $Q$ too. Because of this the part decays exponentially, as for the logarithm in @eq:hbm-log-levels.

For a cube $Q$ let $\mathcal{D}(Q)$ be the family of $Q$, its $2^n$ children (the cubes of side $\frac12 \ell(Q)$ into which we divide it), their children, and so on. If $Q$ is a dyadic cube, these are the dyadic cubes that lie in $Q$.

::: theorem thm:hbm-john-nirenberg (John-Nirenberg inequality) {lean="none: the dyadic case is new and can go to the Lean file of the volume; Mathlib has no BMO"}
Let $Q$ be a cube, let $f \in L^1(Q)$, and let $A > 0$ be a number with $\frac{1}{|R|} \int_R |f - f_R| \, dx \le A$ for all $R \in \mathcal{D}(Q)$. Then for all $\alpha > 0$
$$ |\{ x \in Q : |f(x) - f_Q| > \alpha \}| \le e \, \exp\Big( - \frac{\alpha}{2^n e A} \Big) \, |Q| . $$ {#eq:hbm-john-nirenberg}
In particular this holds for $f \in \mathrm{BMO}(\mathbb{R}^n)$, all cubes $Q$ and $A = \lVert f \rVert_{\mathrm{BMO}}$. It also holds for all dyadic cubes $Q$ and $A = \lVert f \rVert_{\mathrm{BMO}_d}$, if these numbers are finite and not $0$.
:::

This is the **John-Nirenberg inequality**. The idea is a repeated choice of stopping cubes. Go down from $Q$ until the mean of $|f - f_Q|$ is above $e$. The stopping cubes $Q_j$ fill at most the share $\frac1e$ of $Q$, and from $Q$ to $Q_j$ the mean of $f$ moves by at most $2^n e$. In each $Q_j$ the problem starts again (@fig:hbm-john-nirenberg). So with each step of the length $2^n e$ in $\alpha$ we lose the factor $\frac1e$.

::: figure fig:hbm-john-nirenberg {fig=n13-hbm-john-nirenberg width=0.95}
The first two generations of stopping cubes in the unit square $Q$. The function is a multiple of $\log |x - p| + \log |x - q|$ with $A = 1$. For a better view the height is $1.4$ in place of $e$, so each generation fills at most the share $\frac{1}{1.4}$ of the one before. Left: the cubes $Q_j$ in $Q$. Right: the cubes of the second generation in the cubes $Q_j$.
:::

::: proof
Divide $f$ by $A$. So we may assume $A = 1$. For $\alpha \ge 0$ let
$$ F(\alpha) = \sup_{R \in \mathcal{D}(Q)} \frac{1}{|R|} \, |\{ x \in R : |f(x) - f_R| > \alpha \}| . $$
Then $F(\alpha) \le 1$. We show that
$$ F(\alpha) \le \frac1e \, F(\alpha - 2^n e) \qquad (\alpha \ge 2^n e) . $$ {#eq:hbm-jn-step}

*The stopping cubes.* Fix $R \in \mathcal{D}(Q)$. Let $R_1, R_2, \dots$ be the maximal cubes in $\mathcal{D}(R)$ over which the mean of $|f - f_R|$ is above $e$. They are disjoint up to null sets. $R$ is not one of them, because its mean is at most $1$. So the parent of $R_j$ lies in $\mathcal{D}(R)$ too, and its mean is at most $e$. Hence
$$ e < \frac{1}{|R_j|} \int_{R_j} |f - f_R| \, dx \le 2^n e . $$ {#eq:hbm-jn-stopping}
The first inequality gives
$$ \sum_j |R_j| \le \frac1e \int_R |f - f_R| \, dx \le \frac1e |R| . $$ {#eq:hbm-jn-measure}
The second gives $|f_{R_j} - f_R| \le 2^n e$. As in @eq:hmx-stopping-outside, $|f - f_R| \le e$ almost everywhere on $R$ outside the cubes $R_j$.

*The step.* Let $\alpha \ge 2^n e$. As $\alpha \ge e$, almost every $x \in R$ with $|f(x) - f_R| > \alpha$ lies in some $R_j$. There $|f(x) - f_{R_j}| > \alpha - 2^n e$. As $R_j \in \mathcal{D}(Q)$, this holds on a part of $R_j$ of measure at most $F(\alpha - 2^n e) |R_j|$. The sum over $j$ and @eq:hbm-jn-measure give
$$ |\{ x \in R : |f(x) - f_R| > \alpha \}| \le F(\alpha - 2^n e) \sum_j |R_j| \le \frac1e \, F(\alpha - 2^n e) \, |R| . $$
Divide by $|R|$ and take the supremum over $R$.

*The end.* Let $\alpha > 0$, and let $k \ge 0$ be the integer part of $\frac{\alpha}{2^n e}$. We use @eq:hbm-jn-step $k$ times and then $F \le 1$. So
$$ F(\alpha) \le e^{-k} \le e \, \exp\Big( - \frac{\alpha}{2^n e} \Big) , $$
since $k > \frac{\alpha}{2^n e} - 1$. For $\alpha < 2^n e$ we have $k = 0$, and the right side is above $1$. For $R = Q$ this is the claim.
:::

Why does the height $e$ appear? With another height $s > 1$ in place of $e$ the proof gives $F(\alpha) \le s^{-k}$, where $k$ is the integer part of $\frac{\alpha}{2^n s}$. The rate of decay is $\frac{\log s}{2^n s}$, and it is largest for $s = e$.

## All exponents are equivalent

::: corollary cor:hbm-lp-norms (Exponents and exponentials) {lean="none: new; Mathlib has no BMO"}
Let $f \in \mathrm{BMO}(\mathbb{R}^n)$.

1. For $1 \le p < \infty$ and $C_p = 2^n e \, (e \, \Gamma(p + 1))^{1/p}$
$$ \lVert f \rVert_{\mathrm{BMO}} \le \sup_Q \Big( \frac{1}{|Q|} \int_Q |f - f_Q|^p \, dx \Big)^{1/p} \le C_p \, \lVert f \rVert_{\mathrm{BMO}} . $$ {#eq:hbm-lp-norms}
2. For $0 < c < \frac{1}{2^n e \lVert f \rVert_{\mathrm{BMO}}}$ and each cube $Q$, with $a = 2^n e \, c \, \lVert f \rVert_{\mathrm{BMO}} < 1$,
$$ \frac{1}{|Q|} \int_Q e^{c |f - f_Q|} \, dx \le 1 + \frac{e a}{1 - a} . $$ {#eq:hbm-exponential}
So $e^{c|f|}$ is integrable over each cube.
:::

::: proof
Let $\lVert f \rVert_{\mathrm{BMO}} > 0$, let $b = 2^n e \lVert f \rVert_{\mathrm{BMO}}$, and let $d(\alpha)$ be the share of $Q$ where $|f - f_Q| > \alpha$. By @prop:fub-layer-cake and @thm:hbm-john-nirenberg
$$ \frac{1}{|Q|} \int_Q |f - f_Q|^p \, dx = \int_0^\infty p \alpha^{p-1} d(\alpha) \, d\alpha \le e \int_0^\infty p \alpha^{p-1} e^{-\alpha/b} \, d\alpha = e \, \Gamma(p + 1) \, b^p . $$
This is the right half of part 1. The left half is Hölder's inequality. In the same way the mean of $e^{c|f - f_Q|} - 1$ is
$$ \int_0^\infty c \, e^{c \alpha} d(\alpha) \, d\alpha \le e c \int_0^\infty e^{(c - 1/b) \alpha} \, d\alpha = \frac{e c}{1/b - c} = \frac{e a}{1 - a} . $$
Finally $e^{c|f|} \le e^{c|f_Q|} e^{c|f - f_Q|}$.
:::

So a function of BMO is in $L^p$ of each cube for all $p < \infty$. The converse of part 2 holds too. If the means of $e^{c|f - f_Q|}$ have one bound $K$ for some $c > 0$, then $c \, |f - f_Q| \le e^{c|f - f_Q|}$ gives $\lVert f \rVert_{\mathrm{BMO}} \le \frac Kc$. The logarithm shows that more than an exponential bound is not possible. N11 needs a bound of the kind @eq:hbm-exponential for one step in the proof of Harnack's inequality. In N11, Section 7.7 it comes from the same choice of cubes.

::: figure fig:hbm-decay {fig=n13-hbm-decay width=0.95}
The share of $[0, 1)$ where $|f - f_Q| > \alpha$, on a logarithmic scale, for $Q = [0, 1)$ and three functions with $\lVert f \rVert_{\mathrm{BMO}_d} = 1$ on $\mathcal{D}(Q)$. They are a multiple of $\log x$, a multiple of the periodic Hilbert transform of a function with random values $1$ and $-1$ on $64$ equal intervals, and a multiple of a random sum of Haar functions. The straight line is the bound @eq:hbm-john-nirenberg.
:::

@fig:hbm-decay compares the bound with three functions. For $f = \log x$ on $(0, 1)$ we can take $A = \frac2e$. This is the mean oscillation over the intervals $(0, 2^{-j})$. On each other interval of $\mathcal{D}(Q)$ the function varies by at most $\log 2$, so its mean oscillation is at most $\frac12 \log 2 < \frac2e$. The bound decays with the rate $\frac{1}{2eA} = \frac14$, and the true rate is $1$.

::: check chk:hbm-john-nirenberg
1. Let $n = 1$ and $\lVert f \rVert_{\mathrm{BMO}} = 1$. For which $\alpha$ does @eq:hbm-john-nirenberg say something?
2. Where does the proof use the bound of the mean oscillation for the small cubes?
3. Compute the mean of $|\log x + 1|^2$ over $(0, 1)$, and compare it with $(\frac2e)^2$.
:::
