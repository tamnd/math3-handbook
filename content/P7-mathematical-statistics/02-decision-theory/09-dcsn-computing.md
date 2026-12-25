---
title: Computing minimax rules
---

@thm:dcsn-minimax-finite says that a least favorable prior exists, but its proof does not find one. This section computes it by a game that is repeated many times, and then treats a problem with a parameter in an interval.

## Repeated play

Let $\Theta = \{\theta_1, \ldots, \theta_k\}$ with $k \ge 2$, let $\delta_1, \ldots, \delta_J$ be finitely many rules, and let all risks $R(\theta_i, \delta_j)$ lie in $[0, 1]$. Think of two players. One player holds a prior and puts more weight on the parameters where the risks were large. The other one answers each prior with a best rule. The first player multiplies the weights by exponential factors, a method that was found in many fields [@arorahazankale2012].

::: algorithm alg:dcsn-least-favorable (A least favorable prior by multiplicative weights)
Input: the risks $R(\theta_i, \delta_j)$, the number $N$ of rounds. Output: a prior $\bar\pi$, a randomized rule $\bar\delta$, and bounds $V_- \le V_+$.

1. Let $\eta = \sqrt{8 \ln k/N}$, and let $G_i = 0$ for $i = 1, \ldots, k$.
2. In each round $t = 1, \ldots, N$ let $\pi^{(t)}_i = e^{\eta G_i} / \sum_l e^{\eta G_l}$. Find a rule $\delta_{j_t}$ with the least Bayes risk for the prior $\pi^{(t)}$. Add $R(\theta_i, \delta_{j_t})$ to $G_i$ for each $i$.
3. Let $\bar\pi = \frac1N \sum_t \pi^{(t)}$. Let $\bar\delta$ choose the rule $\delta_j$ with the chance $\frac1N \, \lvert \{t : j_t = j\} \rvert$.
4. Return $V_- = \min_j r(\bar\pi, \delta_j)$ and $V_+ = \max_i R(\theta_i, \bar\delta) = \max_i \frac{G_i}{N}$.
:::

```go file=examples/P7/risk/risk.go region=play
// Play repeats a finite decision problem. The entry risk[j][i] in [0, 1] is
// the risk of rule j at parameter i. It returns the mean of the priors, the
// share of each rule, and the lower and the upper bound for the minimax value.
func Play(risk [][]float64, rounds int) (prior, share []float64, low, high float64) {
	k, n := len(risk[0]), float64(rounds)
	eta := math.Sqrt(8 * math.Log(float64(k)) / n)
	prior, share = make([]float64, k), make([]float64, len(risk))
	total := make([]float64, k) // the sum of the risks so far
	for range rounds {
		p := weights(total, eta)
		j := best(risk, p)
		share[j] += 1 / n
		for i := range p {
			prior[i] += p[i] / n
			total[i] += risk[j][i]
		}
	}
	for i := range total {
		high = max(high, total[i]/n)
	}
	return prior, share, bayes(risk[best(risk, prior)], prior), high
}
```

::: proposition prop:dcsn-play (The gap after N rounds) {lean="none: Mathlib has Hoeffding's lemma, but no repeated games"}
Let $V$ be the least largest risk of the randomized mixtures of $\delta_1, \ldots, \delta_J$. The numbers of @alg:dcsn-least-favorable satisfy
$$ V_- \le V \le V_+ \le V_- + \sqrt{\frac{\ln k}{2N}} . $$ {#eq:dcsn-gap}
:::

::: proof
A mixture has a largest risk of at least its Bayes risk for $\bar\pi$, which is at least $V_-$. The rule $\bar\delta$ is a mixture with the largest risk $V_+$. This proves the first two inequalities.

Let $G_i^{(t)}$ be the value of $G_i$ after $t$ rounds, and let $W_t = \sum_i e^{\eta G_i^{(t)}}$. Then $W_0 = k$, and
$$ \frac{W_t}{W_{t - 1}} = \sum_i \pi^{(t)}_i \, e^{\eta R(\theta_i, \delta_{j_t})} . $$
This is the mean of $e^{\eta Y}$ for a variable $Y$ with values in $[0, 1]$ and the mean $\rho_t = r(\pi^{(t)}, \delta_{j_t})$. By @lem:lln-hoeffding-lemma it is at most $e^{\eta \rho_t + \eta^2/8}$. Multiply over all rounds and use $W_N \ge e^{\eta N V_+}$:
$$ \eta N V_+ \le \ln k + \eta \sum_{t = 1}^N \rho_t + \frac{\eta^2 N}{8} . $$
Since $\delta_{j_t}$ is a best rule for $\pi^{(t)}$, $\rho_t \le r(\pi^{(t)}, \delta_j)$ for every $j$. The mean over $t$ gives $\frac1N \sum_t \rho_t \le r(\bar\pi, \delta_j)$ for every $j$, so it is at most $V_-$. Hence $V_+ \le V_- + \frac{\ln k}{\eta N} + \frac{\eta}{8}$. For the chosen $\eta$ both terms are $\sqrt{\ln k/(8N)}$.
:::

For the coins with the chances $\frac12$ and $\frac34$ and the $16$ nonrandomized tests of three tosses, $N = 100{,}000$ rounds give $V_- = 0.3382$ and $V_+ = 0.3383$. The exact value is $\frac{23}{68} = 0.33824$. The prior is $\bar\pi = (0.529, 0.471)$, and the shares are $0.431$ for $m = 3$ and $0.569$ for $m = 2$, as in @ex:dcsn-coin. The bound @eq:dcsn-gap for the gap is $0.0019$. The method needs no more memory than the table of the risks. Its error falls only like $N^{-1/2}$, so for exact answers one solves a linear program.

## A normal mean in an interval

Let $X$ have the law $N(\theta, 1)$, where $\theta$ is known to lie in $[-m, m]$, and let the loss be the squared error. The rule $X$ is now a poor one. It gives values outside the interval.

Take the prior with the mass $\frac12$ at $m$ and at $-m$. The likelihoods are proportional to $e^{mx}$ and $e^{-mx}$, so the posterior mean is
$$ \delta_m(x) = m \, \frac{e^{mx} - e^{-mx}}{e^{mx} + e^{-mx}} = m \tanh(mx) . $$ {#eq:dcsn-tanh}
Its risk is the same at both ends. If it is not larger inside the interval, then $\delta_m$ is minimax by @thm:dcsn-minimax. We compute the risk by quadrature on a fine grid of $\theta$.

| $m$ | risk of $\delta_m$ at $\pm m$ | risk of $\delta_m$ at $0$ | best rule $cX$ | largest risk of $\delta_m$ |
| --- | --- | --- | --- | --- |
| $0.5$ | $0.1990$ | $0.0434$ | $0.2000$ | at the ends |
| $1$ | $0.4496$ | $0.3943$ | $0.5000$ | at the ends |
| $1.5$ | $0.4438$ | $1.2165$ | $0.6923$ | at $0$ |

The rule $cX$ has the risk $c^2 + (1 - c)^2 \theta^2$. Its largest value on $[-m, m]$ is smallest for $c = \frac{m^2}{1 + m^2}$, and it is then $\frac{m^2}{1 + m^2}$, the fourth column. For $m = 0.5$ and $m = 1$ the program finds the largest risk at the ends. A grid is not a proof. George Casella and William Strawderman proved that $\delta_m$ is minimax exactly for $m \le 1.0567$ [@casellastrawderman1981]. For $m = 1.5$ the rule $\delta_m$ has a risk above $1$ at $\theta = 0$, more than $X$ itself (@fig:dcsn-bounded-mean). In @exr:dcsn-three-points a prior with a third point at $0$ gives a minimax value near $0.556$.

::: figure fig:dcsn-bounded-mean {fig=p7-dcsn-bounded-mean width=1.0 panels=2}
(a) The rules $m \tanh(mx)$ for $m = 0.5$, $1$ and $1.5$. The dotted line is the rule $x$. (b) Their risks for $\lvert \theta \rvert \le m$. For $m = 0.5$ and $m = 1$ the risk is largest at the ends of the interval (points). For $m = 1.5$ it is largest at $0$.
:::

::: check chk:dcsn-computing
1. How many rounds does @eq:dcsn-gap ask for if $k = 2$ and the gap must be at most $0.001$?
2. The risks of a problem lie in $[0, 5]$. How do we use @alg:dcsn-least-favorable, and what is the bound for the gap?
3. Show that $\lvert \delta_m(x) \rvert < m$, and that $\delta_m(x)/x \to m^2$ for $x \to 0$. Compare this with the best rule $cX$ for small $m$.
:::
