---
title: The size of a large epidemic
---

In the town the large outbreaks ended between 656 and 886 cases. How large are the deviations of a major outbreak from $n z$, and how do they depend on the law of the infectious time?

We answer this in a setting where small outbreaks do not occur: the number $m = m_n$ of first cases grows with $n$, with $m_n/n \to \mu > 0$. By @thm:epst-threshold, with $m$ fixed, a small outbreak has the probability $q^m$. So for large $m$ the epidemic is major with a probability close to 1, and the start is not a matter of chance.

## The law of large numbers

Let $0 < E I < \infty$ and $R_0 = \lambda E I$, with any $R_0 > 0$. Let
$$ h(x) = 1 - e^{-R_0 (x + \mu)} - x , \qquad 0 \le x \le 1 . $$
Then $h(0) = 1 - e^{-R_0 \mu} > 0$, $h(1) = -e^{-R_0 (1 + \mu)} < 0$, and $h'' < 0$. A strictly concave function that is positive at 0 and negative at 1 has exactly one root $z$ in $(0, 1)$. Indeed, if $z_1 < z_2$ were two roots, then concavity between $0$ and $z_2$ would give $h(z_1) > 0$. Also $h > 0$ on $[0, z)$ and $h < 0$ on $(z, 1]$. Let $\rho = 1 - z$, the fraction that escapes. The root satisfies
$$ 1 - z = e^{-R_0 (z + \mu)} . $$ {#eq:epst-final-mu}
For $\mu \to 0$ and $R_0 > 1$ this becomes the final size equation of Chapter 4.

The derivative at the root is $h'(z) = R_0 e^{-R_0 (z + \mu)} - 1 = R_0 \rho - 1$. Concavity gives $h(0) \le h(z) + h'(z)(0 - z) = -z h'(z)$, so
$$ 1 - R_0 \rho = -h'(z) \ge \frac{h(0)}{z} > 0 . $$ {#eq:epst-slope}
So at the end of a large epidemic the fraction $\rho$ is below $1/R_0$: the epidemic passes the threshold, as in @thm:sirm-final-size.

::: theorem thm:epst-lln (Law of large numbers for the final size) {lean="none: the proof uses the Glivenko-Cantelli theorem and the Sellke construction, which have no Lean form in this handbook"}
Let $\lambda > 0$ and $0 < E I < \infty$. Let $m_n/n \to \mu > 0$, and let $T_n$ be the final size of the standard epidemic with $n$ susceptible and $m_n$ infected persons. Then $T_n/n \to z$ in probability, where $z$ is the root of @eq:epst-final-mu in $(0, 1)$.
:::

::: proof
By @cor:epst-final-index we may take $T_n = \min\{ k : C_n(\lambda W_{k+m_n}/n) \le k \}$, where $C_n(a)$ is the number of $n$ independent exponential thresholds of mean 1 that are at most $a$, and the $I_j$ are independent of them. Indeed $Q_{(k+1)} > a$ holds exactly when $C_n(a) \le k$. Let $F(a) = 1 - e^{-a}$. By @prop:slaw-glivenko-cantelli, $\sup_a |C_n(a)/n - F(a)| \to 0$ in probability.

By the strong law (@thm:slaw-kolmogorov), $W_k/k \to E I$ almost surely. As $\lfloor xn \rfloor + m_n \ge m_n \to \infty$,
$$ \sup_{0 \le x \le 1} \Big| \frac{W_{\lfloor xn \rfloor + m_n}}{n} - (x + \mu) E I \Big| \le \frac{n + m_n}{n} \sup_{k \ge m_n} \Big| \frac{W_k}{k} - E I \Big| + E I \sup_{x} \Big| \frac{\lfloor xn \rfloor + m_n}{n} - x - \mu \Big| \to 0 $$
almost surely. As $F$ has the Lipschitz constant 1, the function $D_n(k) = C_n(\lambda W_{k+m_n}/n) - k$ satisfies
$$ \Delta_n = \sup_{0 \le x \le 1} \Big| \frac{D_n(\lfloor xn \rfloor)}{n} - h(x) \Big| \to 0 \quad \text{in probability.} $$
Let $0 < \varepsilon < z$. Let $\eta_1 > 0$ be the minimum of $h$ on $[0, z - \varepsilon]$. If $z + \varepsilon/2 < 1$, let $-\eta_2 < 0$ be the maximum of $h$ on $[z + \varepsilon/2, 1]$; otherwise $T_n \le n < (z + \varepsilon) n$ anyway. On the event $\Delta_n < \min(\eta_1, \eta_2)$, we have $D_n(k) > 0$ for $k \le (z - \varepsilon) n$, and $D_n(k) < 0$ for $k = \lceil (z + \varepsilon/2) n \rceil$. So $(z - \varepsilon) n < T_n < (z + \varepsilon) n$ for large $n$, with a probability that tends to 1.
:::

In this theorem no small outbreak occurs, since $h(0) > 0$: the $m_n$ first cases infect a positive fraction of the town at once. This is why the argument for the early phase in step 5 of the proof of @thm:epst-threshold is not needed here.

## The central limit theorem

::: theorem thm:epst-clt (Central limit theorem for the final size) {lean="none: the proof uses martingale inequalities in a continuous parameter and the central limit theorem, which have no Lean form in this handbook"}
In the setting of @thm:epst-lln, let also $\operatorname{Var} I < \infty$ and $\sqrt n (m_n/n - \mu) \to 0$. Then
$$ \sqrt n \Big( \frac{T_n}{n} - z \Big) \Rightarrow N(0, \sigma^2) , \qquad \sigma^2 = \frac{\rho z + \lambda^2 \rho^2 (z + \mu) \operatorname{Var} I}{(1 - R_0 \rho)^2} . $$ {#eq:epst-clt-variance}
:::

The proof has four steps. An exact identity writes $T_n$ as the count of thresholds below the final pressure. A first-order expansion around the limit point splits the error into a part from the thresholds and a part from the infectious times. Martingale inequalities show that both parts may be read at fixed points instead of at the random final point. At fixed points the two parts are independent sums, and the central limit theorem gives their laws.

::: proof
We use the representation of the proof of @thm:epst-lln and write $T = T_n$, $m = m_n$ and $a_k = \lambda W_{k+m}/n$.

1\. An exact identity. The rule does not stop at $T - 1$, so $Q_{(T)} \le a_{T-1}$, that is $C_n(a_{T-1}) \ge T$. It stops at $T$, so $C_n(a_T) \le T$. As $a_{T-1} \le a_T$ and $C_n$ does not decrease, $T \le C_n(a_{T-1}) \le C_n(a_T) \le T$. For $T = 0$ the second inequality by itself gives $C_n(a_0) = 0$. So in all cases
$$ T = C_n(A_n) , \qquad A_n = a_T = \frac{\lambda W_{T+m}}{n} . $$

2\. The expansion. Let $F(a) = 1 - e^{-a}$ and $a^* = R_0 (z + \mu)$, so that $F(a^*) = z$ and $F'(a^*) = \rho$. Let
$$ B_n(a) = \frac{C_n(a) - n F(a)}{\sqrt n} , \qquad V_n(k) = \frac{W_k - k E I}{\sqrt n} , \qquad U_n = \sqrt n \Big( \frac{T}{n} - z \Big) . $$
Then $A_n = R_0 (T + m)/n + \lambda V_n(T + m)/\sqrt n$, so
$$ \sqrt n (A_n - a^*) = R_0 U_n + R_0 \sqrt n \Big( \frac{m}{n} - \mu \Big) + \lambda V_n(T + m) . $$
By step 1, $U_n = \sqrt n (F(A_n) - F(a^*)) + B_n(A_n)$. The mean value theorem gives a point $\zeta_n$ between $A_n$ and $a^*$ with $F(A_n) - F(a^*) = F'(\zeta_n)(A_n - a^*)$. Hence
$$ \big( 1 - R_0 F'(\zeta_n) \big) U_n = F'(\zeta_n) \Big( R_0 \sqrt n \Big( \frac{m}{n} - \mu \Big) + \lambda V_n(T + m) \Big) + B_n(A_n) . $$
By @thm:epst-lln and the strong law, $A_n \to a^*$ in probability, so $F'(\zeta_n) \to \rho$, and $1 - R_0 F'(\zeta_n) \to 1 - R_0 \rho > 0$ by @eq:epst-slope.

3\. The thresholds at a fixed point. For one exponential threshold $Q$, the process $M(a) = (1\{Q \le a\} - F(a))/(1 - F(a))$ is a martingale in $a$ for the information $\{ 1\{Q \le u\} : u \le a \}$. Indeed, for $a < b$, on $\{Q \le a\}$ both $M(a)$ and $M(b)$ equal 1. On $\{Q > a\}$ we have $M(a) = -F(a)/(1 - F(a))$, and
$$ E[M(b) \mid Q > a] = \frac{1}{1 - F(b)} \Big( \frac{F(b) - F(a)}{1 - F(a)} - F(b) \Big) = -\frac{F(a)}{1 - F(a)} . $$
Also $E M(a)^2 = F(a)/(1 - F(a)) = e^a - 1$. The sum $Z(a) = (C_n(a) - n F(a))/(1 - F(a))$ of $n$ independent copies is a martingale with $E Z(a)^2 = n (e^a - 1)$. Its increments are orthogonal to the past, so $E(Z(b) - Z(a))^2 = n (e^b - e^a)$ for $a < b$. Fix $\delta > 0$. By @thm:mart-doob-lp with $p = 2$, applied on finite sets of points of $[a^*, a^* + \delta]$, and by monotone convergence over finer and finer sets,
$$ E \sup_{a^* \le a \le a^* + \delta} |Z(a) - Z(a^*)|^2 \le 4 n (e^{a^* + \delta} - e^{a^*}) . $$
The sets are rational points together with the ends. The paths of $Z$ are continuous from the right, so the supremum over them is the supremum over the interval. Now
$$ B_n(a) - B_n(a^*) = \frac{(1 - F(a))(Z(a) - Z(a^*)) + (F(a^*) - F(a)) Z(a^*)}{\sqrt n} , $$
and $|F(a) - F(a^*)| \le \delta$ on the interval. So the supremum of $|B_n(a) - B_n(a^*)|$ over $[a^*, a^* + \delta]$ has a second moment at most $2 \cdot 4 (e^{a^* + \delta} - e^{a^*}) + 2 \delta^2 (e^{a^*} - 1)$, which tends to 0 as $\delta \to 0$, uniformly in $n$. On $[a^* - \delta, a^*]$ we use $|Z(a) - Z(a^*)| \le |Z(a) - Z(a^* - \delta)| + |Z(a^*) - Z(a^* - \delta)|$, and the same argument gives a bound that tends to 0, with 16 in place of 4. Given $\varepsilon > 0$, choose $\delta$ such that both bounds are below $\varepsilon^3/2$. Then by Chebyshev's inequality
$$ P\big( |B_n(A_n) - B_n(a^*)| > \varepsilon \big) \le P(|A_n - a^*| > \delta) + \varepsilon , $$
and the first term tends to 0. So $B_n(A_n) - B_n(a^*) \to 0$ in probability.

4\. The infectious times at a fixed point. Let $k_n = \lfloor (z + \mu) n \rfloor$. The sums $W_k - k E I$ form a martingale in $k$ with orthogonal increments of variance $\operatorname{Var} I$. By @thm:mart-doob-lp with $p = 2$, for $\delta > 0$,
$$ E \max_{|k - k_n| \le \delta n} \big| V_n(k) - V_n(k_n) \big|^2 \le 4 \delta \operatorname{Var} I + 16 \delta \operatorname{Var} I = 20 \delta \operatorname{Var} I . $$
The first term is the maximum above $k_n$. For the maximum below $k_n$ we compare with the value at $k_n - \lfloor \delta n \rfloor$, as in step 3. By @thm:epst-lln and $m/n \to \mu$, $|T + m - k_n| \le \delta n$ with a probability that tends to 1. As in step 3, $V_n(T + m) - V_n(k_n) \to 0$ in probability.

5\. The limit. The variable $B_n(a^*)$ is a function of the thresholds, and $V_n(k_n)$ is a function of the infectious times. The two families are independent by @cor:epst-final-index, so $B_n(a^*)$ and $V_n(k_n)$ are independent. The count $C_n(a^*)$ is a sum of $n$ independent indicators with the mean $z$, so @thm:chf-clt gives $B_n(a^*) \Rightarrow N(0, z \rho)$. Also $V_n(k_n) = \sqrt{k_n/n} \, (W_{k_n} - k_n E I)/\sqrt{k_n} \Rightarrow N(0, (z + \mu) \operatorname{Var} I)$, by @thm:chf-clt and @thm:wconv-slutsky. If $\operatorname{Var} I = 0$, then $V_n = 0$. By independence, the characteristic function of $\rho \lambda V_n(k_n) + B_n(a^*)$ is the product of the two characteristic functions. It converges to the characteristic function of $N(0, z \rho + \rho^2 \lambda^2 (z + \mu) \operatorname{Var} I)$, so @thm:chf-levy-continuity gives convergence in law to this normal law. By steps 2 to 4 and the assumption on $m_n$,
$$ U_n = \frac{\rho \lambda V_n(k_n) + B_n(a^*) + o_P(1)}{1 - R_0 \rho + o_P(1)} , $$
where $o_P(1)$ tends to 0 in probability. @thm:wconv-slutsky gives $U_n \Rightarrow N(0, \sigma^2)$.
:::

The two terms of $\sigma^2$ have clear sources. The term $\rho z$ is the variance of the count of the thresholds below a fixed pressure. The term $\lambda^2 \rho^2 (z + \mu) \operatorname{Var} I$ comes from the sum of the infectious times of the $(z + \mu) n$ infected persons. The factor $(1 - R_0 \rho)^{-2}$ enlarges both. The limit $z$ is the crossing of the line $y = x$ with the curve $y = F(R_0 (x + \mu))$. At the crossing the line has the slope 1 and the curve has the slope $R_0 \rho < 1$. If the two slopes are close, a small shift of the curve moves the crossing far.

With $\mu = 0$ the formula is that of Britton and Pardoux [@brittonpardoux2018, Theorem 3.3.2, page 54], who state it for one first case, "conditionally upon the event that the epidemic takes off". They exploit "the independence of the two processes", which "follows from that of the two collections of random variables" $(I_i)$ and $(Q_i)$, and they refer to work of Scalia-Tomba for a more complete justification. Our theorem needs $\mu > 0$, which removes the condition on take-off.

::: example ex:epst-clt-town (A town of ten thousand)
Let $n = 10\,000$, $m = 100$, so $\mu = 0.01$, and $R_0 = 2$ with $E I = 1$. The root of @eq:epst-final-mu is $z = 0.80347$, so $n z = 8034.7$, and $\rho = 0.19653$, $1 - R_0 \rho = 0.60694$. For the constant law, $\operatorname{Var} I = 0$, and $\sigma^2 = \rho z/(1 - R_0 \rho)^2$, which gives the standard deviation $\sqrt{n \sigma^2} = 65.47$ for $T$. For the exponential law, $\operatorname{Var} I = 1$, and the standard deviation is $87.74$. The package ran each case $2\,000$ times, with the generator PCG and the seeds $(10000, 0)$ and $(10000, 1)$. The means were $8030.6$ and $8029.9$, and the standard deviations $65.67$ and $88.36$.
:::

```go file=examples/C23/stochastic/stochastic.go region=clt
// Variance returns the variance of the normal limit of sqrt(n) (T/n - z), for the rate lambda,
// the law of I, and m/n -> mu.
func Variance(lambda float64, law Law, mu float64) float64 {
    r0 := lambda * law.Mean
    z := Fraction(r0, mu)
    rho := 1 - z
    num := rho*z + lambda*lambda*rho*rho*(z+mu)*law.Var
    return num / ((1 - r0*rho) * (1 - r0*rho))
}
```

::: pitfall pit:epst-clt-fixed-m (A normal law with few first cases)
For a fixed $m$ the final size is not close to a normal law, since with the probability $q^m$ the outbreak is small. A normal law fitted to all runs of the town of @sec:epst-opening has its mean near 391 and fits no run. The formula with $\mu = 0$ describes only the major outbreaks. Britton and Pardoux state this case [@brittonpardoux2018, Theorem 3.3.2, page 54], and this chapter does not prove it.
:::

::: check chk:epst-final-size-clt
1. Show that $\sigma^2 \to \infty$ if $\mu = 0$ and $R_0 \downarrow 1$. Which factor causes this?
2. In step 1 of the proof, why is $C_n(a_{T-1}) \ge T$?
3. In @ex:epst-clt-town, what is the standard deviation of $T$ for the gamma law of shape 2, with $\operatorname{Var} I = 1/2$? Use $z = 0.80347$.
:::
