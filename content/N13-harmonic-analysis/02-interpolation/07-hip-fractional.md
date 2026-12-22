---
title: Fractional integration
---

Let $0 < a < n$. We study the operator
$$ T_a f(x) = \int_{\mathbb{R}^n} \frac{f(y)}{|x - y|^{n - a}} \, dy . $$ {#eq:hip-fractional}
For $n = 3$ and $a = 2$ this is, up to a constant, the electric potential of the charge density $f$. The kernel $|x|^{a - n}$ is in weak $L^{n/(n-a)}$ and in no $L^r$, so Young's inequality does not apply. If $f$ is a function on the line and $a = 1$ were allowed, $T_a$ would be an integration. In this sense $T_a$ integrates $a$ times, so $T_a f$ should be better than $f$. How much better?

Scaling gives the only candidate.

::: example ex:hip-scaling (The rescaled bump)
Let $f \ge 0$ be a bump, continuous with compact support and not $0$, and let $f_\lambda(x) = f(\lambda x)$ for $\lambda > 0$. The substitution $y \mapsto y / \lambda$ gives $T_a f_\lambda(x) = \lambda^{-a} (T_a f)(\lambda x)$. So
$$ \frac{\lVert T_a f_\lambda \rVert_q}{\lVert f_\lambda \rVert_p} = \lambda^{-a - \frac nq + \frac np} \, \frac{\lVert T_a f \rVert_q}{\lVert f \rVert_p} . $$
If the exponent of $\lambda$ is not $0$, the ratio is unbounded for $\lambda \to 0$ or for $\lambda \to \infty$. So a bound $\lVert T_a f \rVert_q \le C \lVert f \rVert_p$ can hold only if $\frac1q = \frac1p - \frac an$.
:::

The bound holds for almost all these pairs. Hedberg found a short proof that compares $T_a f$ with the maximal function at each point.

::: lemma lem:hip-hedberg (Hedberg's inequality) {lean="none: Mathlib has the maximal function but no fractional integrals"}
Let $0 < a < n$, $1 \le p < \frac na$ and $f \in L^p(\mathbb{R}^n)$. Then for every $x \in \mathbb{R}^n$
$$ \int_{\mathbb{R}^n} \frac{|f(y)|}{|x - y|^{n - a}} \, dy \le C \, \lVert f \rVert_p^{\frac{ap}{n}} \, Mf(x)^{1 - \frac{ap}{n}} , \qquad C = \frac{n \omega_n}{a} + B , $$ {#eq:hip-hedberg}
where $B = \big( \frac{n \omega_n}{(n - a) p' - n} \big)^{1/p'}$ for $p > 1$ and $B = 1$ for $p = 1$.
:::

::: proof
We cut the integral at a radius $r$. Near $x$ the maximal function controls it, and far from $x$ the norm of $f$ does.

*The near part.* For $y \ne 0$ we have $|y|^{a-n} = (n - a) \int_{|y|}^\infty s^{a - n - 1} \, ds$. By Tonelli's theorem
$$ \int_{B_r(0)} |f(x - y)| \, |y|^{a - n} \, dy = (n - a) \int_0^\infty s^{a - n - 1} \int_{\{|y| < \min(r, s)\}} |f(x - y)| \, dy \, ds . $$
The inner integral is at most $\omega_n \min(r, s)^n \, Mf(x)$. So the near part is at most
$$ (n - a) \, \omega_n \, Mf(x) \Big( \int_0^r s^{a-1} \, ds + r^n \int_r^\infty s^{a-n-1} \, ds \Big) = \frac{n \omega_n}{a} \, r^a \, Mf(x) . $$

*The far part.* For $p = 1$ it is at most $r^{a-n} \lVert f \rVert_1$. For $p > 1$ we use Hölder's inequality and polar coordinates. The condition $p < \frac na$ says that $(n - a) p' > n$, so
$$ \int_{\{|y| \ge r\}} |f(x - y)| \, |y|^{a-n} \, dy \le \lVert f \rVert_p \Big( n \omega_n \int_r^\infty s^{(a - n) p' + n - 1} \, ds \Big)^{1/p'} = B \, r^{a - \frac np} \lVert f \rVert_p . $$

*The radius.* If $Mf(x) = 0$, then $f = 0$ almost everywhere, and if $Mf(x) = \infty$, there is nothing to prove. Otherwise choose $r$ with $r^{n/p} = \lVert f \rVert_p / Mf(x)$. Then $r^a Mf(x)$ and $r^{a - n/p} \lVert f \rVert_p$ are both equal to $\lVert f \rVert_p^{ap/n} Mf(x)^{1 - ap/n}$.
:::

::: figure fig:hip-hedberg {fig=n13-hip-hedberg width=0.75}
The two bounds of the proof for $n = 1$, $a = \frac12$, $p = \frac43$, $f = 1_{[-1, 1]}$ and $x = 0$. The near part is at most $4 r^{1/2}$, and the far part is at most $2 r^{-1/4}$. The sum is least at $r = 4^{-4/3} = 0.157$. There it is $4.762$. The integral is $4$.
:::

@fig:hip-hedberg shows the two bounds in one case. The sum of an increasing and a decreasing power of $r$ is smallest, up to a constant, where the two are equal.

::: theorem thm:hip-hls (Hardy-Littlewood-Sobolev inequality) {lean="none: Mathlib has the Gagliardo-Nirenberg-Sobolev inequality but no fractional integrals"}
Let $0 < a < n$, $1 \le p < \frac na$ and $\frac1q = \frac1p - \frac an$. For $f \in L^p(\mathbb{R}^n)$ the integral in @eq:hip-fractional converges absolutely for almost every $x$.

1. If $p > 1$, then $\lVert T_a f \rVert_q \le C \lVert f \rVert_p$ with a constant $C$ that depends on $n$, $a$ and $p$ only.
2. If $p = 1$, then $q = \frac{n}{n - a}$ and $\lVert T_a f \rVert_{q,\infty} \le C \lVert f \rVert_1$ with a constant $C$ that depends on $n$ and $a$ only.
:::

::: proof
The maximal function $Mf$ is finite almost everywhere, so the integral converges there by @lem:hip-hedberg. Let $C_1$ be the constant of the lemma. The relation of $p$ and $q$ says that $1 - \frac{ap}{n} = \frac pq$.

1. We raise @eq:hip-hedberg to the power $q$ and integrate:
$$ \lVert T_a f \rVert_q \le C_1 \lVert f \rVert_p^{\frac{ap}{n}} \lVert Mf \rVert_p^{\frac pq} \le C_1 C_p^{\frac pq} \, \lVert f \rVert_p , $$
where $C_p$ is the constant of @prop:ldiff-maximal-lp.

2. Let $\alpha > 0$ and $\lVert f \rVert_1 > 0$. If $|T_a f(x)| > \alpha$, then $Mf(x)^{1/q} > \alpha / (C_1 \lVert f \rVert_1^{a/n})$. By @thm:ldiff-maximal-inequality
$$ |\{ |T_a f| > \alpha \}| \le 3^n \lVert f \rVert_1 \Big( \frac{C_1 \lVert f \rVert_1^{a/n}}{\alpha} \Big)^q = 3^n \Big( \frac{C_1 \lVert f \rVert_1}{\alpha} \Big)^q , $$
because $1 + \frac{aq}{n} = q$.
:::

Part 1 is the **Hardy-Littlewood-Sobolev inequality**. @fig:hip-hls shows its exponents in the type diagram. The two end points of the segment are left out. At $p = 1$ there is no strong bound, and at $p = \frac na$ the function $T_a f$ need not be bounded. @exr:hip-hls-ends gives the examples.

::: figure fig:hip-hls {fig=n13-hip-hls width=0.62}
The exponents of @thm:hip-hls for $n = 3$ and $a = 2$: the open segment from $(1, \frac13)$ to $(\frac23, 0)$ on the line $\frac1q = \frac1p - \frac an$. The empty circles are the end points. At $(1, \frac13)$ only the weak bound holds. The dot is $L^{6/5} \to L^6$.
:::

There is a second way to end the proof. The computation of part 2 works for each $p$ with $1 \le p < \frac na$, because $M$ is of weak type $(p, p)$, and it shows that $T_a$ is of weak type $(p, q)$. So @thm:hip-marcinkiewicz gives part 1 between two such exponents.

::: check chk:hip-fractional
1. Let $n = 1$ and $a = \frac12$. For which $p$ does the theorem give a strong bound, and what is $q$ for $p = \frac32$?
2. Why does the near part of the integral not use the norm of $f$, and why does the far part need $p < \frac na$?
3. Is there a bound $\lVert T_a f \rVert_p \le C \lVert f \rVert_p$ for some $p$?
:::
