---
title: Small or large
---

In the town of @sec:epst-opening the final sizes split into small ones and ones near $n z$, and in @fig:epst-triangle the law for $n = 60$ and $R_0 = 3$ has two humps. Does this split become sharp as $n \to \infty$, and with which probabilities?

## The branching process of the start

At the start almost every contact reaches a susceptible person. One infectious person with the infectious time $I$ makes contacts at the total rate $\lambda$. Given $I$, the count of persons that it infects has a law close to the Poisson law with mean $\lambda I$. Let $\xi$ have the mixed Poisson law
$$ P(\xi = j) = E\Big[ e^{-\lambda I} \frac{(\lambda I)^j}{j!} \Big] , \qquad j = 0, 1, 2, \dots $$
Its probability generating function and its mean are
$$ f(s) = E s^{\xi} = E e^{-\lambda I (1 - s)} = \varphi(\lambda (1 - s)) , \qquad f'(1) = \lambda E I = R_0 . $$
Consider the branching process of P4 (@def:brp-offspring) with the offspring law of $\xi$ and $m$ ancestors. Let $N_m$ be its total progeny, the ancestors included, as in @def:brp-progeny. Let $q$ be the extinction probability of the process with one ancestor. The lines of the $m$ ancestors are independent, and $N_m$ is finite exactly when all of them die out, so $P(N_m < \infty) = q^m$. Since $p_0 = f(0) = \varphi(\lambda) > 0$, we have $p_1 < 1$. So @thm:brp-criticality and @thm:extinction-probability apply: $q$ is the smallest root of $f(s) = s$ in $[0, 1]$, $q = 1$ if $R_0 \le 1$, and $q < 1$ if $R_0 > 1$.

The comparison of an epidemic with a branching process is the subject of @thm:brp-epidemic in P4. That theorem treats the [[reed-frost-model|Reed-Frost model]], with a bound on the distance of the laws. We take from it only the idea of a list of open cases, and we give a new proof that fits the standard epidemic.

## The threshold theorem

::: theorem thm:epst-threshold (Threshold theorem for the standard epidemic) {lean="none: the proof couples order statistics with a branching process and uses the Glivenko-Cantelli theorem, which have no Lean form in this handbook"}
Fix $m \ge 1$, $\lambda > 0$ and a law $L$ with $0 < E I < \infty$. For each $n$ let $T_n$ be the final size of the standard epidemic with $n$ susceptible and $m$ infected persons.

1. For each $k \ge 0$, $P(T_n = k) \to P(N_m = k + m)$ as $n \to \infty$.
2. If $R_0 \le 1$, then $T_n$ converges in law to $N_m - m$, which is finite almost surely. In particular $(T_n)$ is bounded in probability: for each $\varepsilon > 0$ there is a $K$ with $P(T_n > K) < \varepsilon$ for all $n$.
3. If $R_0 > 1$, let $z \in (0, 1)$ be the root of $1 - z = e^{-R_0 z}$. Then for each $\varepsilon \in (0, z)$
$$ P(T_n \le \varepsilon n) \to q^m , \qquad P\big( |T_n/n - z| < \varepsilon \big) \to 1 - q^m . $$
:::

Part 3 is a form of the **threshold theorem for epidemics**. An outbreak with $|T_n/n - z| < \varepsilon$ is a **major outbreak**. So for $R_0 > 1$ there is a major outbreak with a probability close to $1 - q^m$, and otherwise the outbreak is small, with no sizes between. For $R_0 \le 1$ no major outbreak happens.

The proof rests on four ideas. We write the ordered thresholds of all $n$ through one sequence of exponential variables, which couples the epidemics for all $n$ on one space. As $n \to \infty$ the start of the epidemic becomes a list of open cases of the branching process, which gives parts 1 and 2. For part 3, a law of large numbers shows that the final size cannot stop between $\delta n$ and $b n$ for $b < z$, nor far above $z n$. A comparison with a branching process of a smaller rate bounds the probability of a stop before $\delta n$.

::: proof
1\. One space for all $n$. Let $E_1, E_2, \dots$ be independent exponential variables of mean 1, and let $I_1, I_2, \dots$ be independent of them, with the law $L$. The ordered values of $n$ independent exponential variables have the density $n! \, e^{-(y_1 + \dots + y_n)}$ on $\{ 0 < y_1 < \dots < y_n \}$. Change to the gaps $d_i = y_i - y_{i-1}$, with $y_0 = 0$. This linear change has the determinant 1, and $y_1 + \dots + y_n = \sum_{i=1}^{n} (n - i + 1) d_i$. So the gaps have the density $\prod_{i=1}^{n} (n - i + 1) e^{-(n - i + 1) d_i}$: they are independent, and the gap number $i$ is exponential of rate $n - i + 1$. Hence
$$ Q^n_{(j)} = \sum_{i=1}^{j} \frac{E_i}{n - i + 1} , \qquad j = 1, \dots, n , $$
have the law of the ordered thresholds, with $Q^n_{(n+1)} = \infty$. Let $T_n = \min\{ k : n Q^n_{(k+1)} > \lambda W_{k+m} \}$. By @cor:epst-final-index this $T_n$ has the law of the final size. Let $\Gamma_j = E_1 + \dots + E_j$. Since $n/(n - i + 1) \ge 1$, we have $n Q^n_{(j)} \ge \Gamma_j$, and $n Q^n_{(j)} \to \Gamma_j$ as $n \to \infty$ for each fixed $j$.

2\. The limit is a branching process. Let $T_\infty = \min\{ k \ge 0 : \Gamma_{k+1} > \lambda W_{k+m} \}$, with $T_\infty = \infty$ if there is no such $k$. The points $\Gamma_1 < \Gamma_2 < \dots$ are the arrival times of a Poisson process of rate 1, so its counts of disjoint intervals are independent and Poisson (@thm:mkv-poisson-increments). Let $W_0 = 0$ and let $\xi_j$ be the number of points $\Gamma_i$ in $(\lambda W_{j-1}, \lambda W_j]$. Given the $I_j$, these intervals are fixed, disjoint and of the lengths $\lambda I_j$, so the $\xi_j$ are independent with the laws $\operatorname{Poisson}(\lambda I_j)$. Hence the $\xi_j$ are independent, and each has the law of $\xi$. Now $\Gamma_{k+1} > x$ holds exactly when at most $k$ points lie in $(0, x]$. So
$$ T_\infty = \min\{ k \ge 0 : \xi_1 + \dots + \xi_{k+m} \le k \} . $$
Let $X_j = m + \sum_{i=1}^{j} (\xi_i - 1)$. Then $X_j \ge m - j > 0$ for $j < m$, and $X$ goes down by at most 1 in each step, so $T_\infty + m = \min\{ j \ge 0 : X_j = 0 \}$. This is the list of open cases of P4 with $m$ ancestors on the list at the start. In each step one individual leaves the list and its $\xi_j$ children join it, and $X_j$ is the length of the list. As in @eq:brp-hitting, which is the case $m = 1$, the list becomes empty for the first time at the step $N_m$. So $T_\infty + m$ has the law of $N_m$.

3\. Parts 1 and 2. Fix $k$, and let $n > k$. The event $T_n = k$ says that $n Q^n_{(j+1)} \le \lambda W_{j+m}$ for $j < k$ and $n Q^n_{(k+1)} > \lambda W_{k+m}$. As $n \to \infty$, $n Q^n_{(j)} \to \Gamma_j$ for $j \le k + 1$. The events $\Gamma_{j+1} = \lambda W_{j+m}$ have the probability 0, since $\Gamma_{j+1}$ has a density and is independent of $W_{j+m}$. So $1\{T_n = k\} \to 1\{T_\infty = k\}$ almost surely, and dominated convergence gives $P(T_n = k) \to P(T_\infty = k) = P(N_m = k + m)$. This is part 1. If $R_0 \le 1$, then $q = 1$ and $N_m < \infty$ almost surely. So $P(T_n \le K) \to P(N_m \le K + m)$, which is close to 1 for large $K$. Given $\varepsilon$, choose $K$ with $P(N_m \le K + m) > 1 - \varepsilon/2$, and then $n_0$ with $P(T_n \le K) > 1 - \varepsilon$ for $n \ge n_0$. As $T_n \le n$, the number $K' = \max(K, n_0)$ gives $P(T_n > K') < \varepsilon$ for all $n$. Convergence of the probabilities of each integer to a law on the integers is convergence in law, which is part 2.

4\. No stop in the middle. Let $R_0 > 1$, and let $g(x) = 1 - e^{-R_0 x} - x$. Then $g(0) = 0$, $g'(0) = R_0 - 1 > 0$, $g'' < 0$ and $g(1) < 0$, so $g > 0$ on $(0, z)$ and $g < 0$ on $(z, 1]$. Let $C_n(a)$ be the number of $j \le n$ with $Q^n_{(j)} \le a$. Then $Q^n_{(k+1)} > a$ holds exactly when $C_n(a) \le k$, so $T_n = \min\{ k : D_n(k) \le 0 \}$ with $D_n(k) = C_n(\lambda W_{k+m}/n) - k$. The law of $C_n$ is that of the count of $n$ independent exponential variables below $a$, so @prop:slaw-glivenko-cantelli gives $\sup_a |C_n(a)/n - (1 - e^{-a})| \to 0$ in probability. By the strong law, $W_k/k \to E I$ almost surely, and this gives $\sup_{x \le 1} |\lambda W_{\lfloor xn \rfloor + m}/n - R_0 x| \to 0$ almost surely. Indeed, given $\eta > 0$ there is a $K$ with $|W_k - k E I| \le \eta k$ for $k \ge K$, so the supremum is at most $\lambda(\eta (n + m) + W_K + (K + m + 1) E I)/n$, which is below $2 \lambda \eta$ for large $n$. As $a \mapsto 1 - e^{-a}$ has the Lipschitz constant 1,
$$ \Delta_n = \sup_{0 \le x \le 1} \Big| \frac{D_n(\lfloor xn \rfloor)}{n} - g(x) \Big| \to 0 \quad \text{in probability.} $$
Fix numbers $0 < \delta < b < z$ and $\varepsilon > 0$. Let $\eta_1 > 0$ be the minimum of $g$ on $[\delta, b]$. If $z + \varepsilon/2 < 1$, let $-\eta_2 < 0$ be the maximum of $g$ on $[z + \varepsilon/2, 1]$; otherwise $T_n \le n < (z + \varepsilon) n$ and there is nothing to prove for large sizes. On the event $\Delta_n < \min(\eta_1, \eta_2)$, we have $D_n(k)/n \ge g(k/n) - \Delta_n > 0$ for $\delta n \le k \le b n$, and $D_n(k) < 0$ for $k = \lceil (z + \varepsilon/2) n \rceil$. So $T_n$ does not lie in $[\delta n, b n]$, and $T_n \le \lceil (z + \varepsilon/2) n \rceil < (z + \varepsilon) n$ for large $n$. Hence
$$ P\big( \delta n \le T_n \le b n \big) + P\big( T_n \ge (z + \varepsilon) n \big) \to 0 . $$ {#eq:epst-no-middle}

5\. A stop before $\delta n$. For $j \le \delta n$ we have $n - i + 1 > (1 - \delta) n$ for all $i \le j$, so $n Q^n_{(j)} \le \Gamma_j/(1 - \delta)$. If $T_n = k$ with $k + 1 \le \delta n$, then $\lambda W_{k+m} < n Q^n_{(k+1)} \le \Gamma_{k+1}/(1 - \delta)$, so $\Gamma_{k+1} > \lambda' W_{k+m}$ with $\lambda' = (1 - \delta) \lambda$. Part 2 with $\lambda'$ in place of $\lambda$ shows that the first such $k$ is finite with the probability $q(\lambda')^m$, where $q(\lambda')$ is the extinction probability for the offspring law with $\lambda'$. So
$$ P(T_n + 1 \le \delta n) \le q\big( (1 - \delta) \lambda \big)^m \quad \text{for all } n . $$
From below, $P(T_n \le \varepsilon n) \ge P(T_n \le K)$ for $n \ge K/\varepsilon$, and $P(T_n \le K) \to P(N_m \le K + m)$ by part 1, which tends to $q^m$ as $K \to \infty$.

6\. The rate $\lambda'$ tends to $\lambda$. Let $f_\lambda(s) = \varphi(\lambda(1 - s))$. The function $h = f_\lambda - \text{id}$ is convex on $[0, 1]$, with $h(q) = h(1) = 0$ and $h'(1) = R_0 - 1 > 0$. So $h(u) < 0$ for some $u < 1$ close to 1. If $h(s) \ge 0$ for some $s \in (q, 1)$, take such a $u$ in $(s, 1)$. Then $s$ lies between $q$ and $u$, and convexity gives $h(s) < 0$, a contradiction. So $f_\lambda(s) < s$ for all $s \in (q, 1)$. The function $\varphi$ is continuous, by dominated convergence. Fix $s \in (q, 1)$. For $\lambda'$ close to $\lambda$ we have $f_{\lambda'}(s) < s$, while $f_{\lambda'}(0) > 0$. So $f_{\lambda'}$ has a fixed point in $(0, s)$, and $q(\lambda') < s$. Hence $\limsup_{\lambda' \to \lambda} q(\lambda') \le q$.

7\. End of the proof. Let $0 < \delta < \varepsilon$. If $T_n + 1 > \delta n$, then $T_n \ge \delta n/2$ for $n \ge 2/\delta$. So part 5 and @eq:epst-no-middle, with $\delta/2$ in place of $\delta$ and $b = \varepsilon$, give
$$ \limsup_{n} P(T_n \le \varepsilon n) \le q\big((1 - \delta)\lambda\big)^m + \limsup_n P\big( \delta n/2 \le T_n \le \varepsilon n \big) = q\big((1 - \delta)\lambda\big)^m . $$
Let $\delta \to 0$. By part 6 the bound tends to at most $q^m$, and with the lower bound of part 5, $P(T_n \le \varepsilon n) \to q^m$. Finally, $|T_n/n - z| < \varepsilon$ fails exactly when $T_n \le (z - \varepsilon) n$ or $T_n \ge (z + \varepsilon) n$. The first event has a probability that tends to $q^m$, by what we proved with $z - \varepsilon \in (0, z)$ in place of $\varepsilon$. The second has a probability that tends to 0 by @eq:epst-no-middle. So $P(|T_n/n - z| < \varepsilon) \to 1 - q^m$.
:::

For $n = 60$ and the exponential law the theorem is already visible. For $R_0 = 3$ the table of @sec:epst-exact-law gives $P(T \le 5) = 0.3345$, and $q = 1/3$, as the corollary below shows. For $R_0 = 1.5$ it gives $0.6135$ against $q = 2/3$. Here a small outbreak can still grow to more than 5 cases and die out.

## The probability of a small outbreak

::: corollary cor:epst-extinction (Extinction probabilities for three laws) {lean="none: the statement rests on the threshold theorem, which has no Lean form in this handbook"}
Let $R_0 > 1$. The probability $q^m$ of part 3 of @thm:epst-threshold has $q$ equal to the smallest root in $[0, 1]$ of $\varphi(\lambda(1 - s)) = s$.

1. For an exponential infectious time, $q = 1/R_0$.
2. For a constant infectious time, $q = e^{-R_0 (1 - q)}$, so $1 - q = z$.
3. Among all laws with the same $R_0$, the constant law has the smallest $q$.
:::

::: proof
1\. For the exponential law with mean $E I$, $\varphi(\theta) = 1/(1 + \theta E I)$. The equation $1/(1 + R_0 (1 - s)) = s$ is $R_0 s^2 - (1 + R_0) s + 1 = 0$, that is $(s - 1)(R_0 s - 1) = 0$. Its smallest root is $1/R_0$.

2\. For $I = c$, $\varphi(\theta) = e^{-\theta c}$, and the equation is $s = e^{-R_0 (1 - s)}$. With $x = 1 - s$ it is $1 - x = e^{-R_0 x}$, the final size equation, whose roots are $0$ and $z$. So the smallest $s$ is $1 - z$.

3\. As $x \mapsto e^{-x}$ is convex, Jensen's inequality gives $\varphi(\theta) \ge e^{-\theta E I}$. So the function $f(s) = \varphi(\lambda(1 - s))$ of any law satisfies $f(s) \ge g(s) = e^{-R_0 (1 - s)}$, the function of the constant law. At the smallest root $q_f$ of $f(s) = s$ we get $g(q_f) \le f(q_f) = q_f$, while $g(0) > 0$. So $g(s) - s$ changes its sign on $[0, q_f]$, and the smallest root of $g(s) = s$ is at most $q_f$. If $I$ is not constant, Jensen's inequality is strict at $\theta = \lambda(1 - q_f)$, which is positive since $q_f < 1$. Then $g(q_f) < q_f$, and this smallest root is below $q_f$.
:::

::: example ex:epst-three-laws (Three laws with $R_0 = 2$)
For the exponential law, $q = 1/2$, the value that the town of @sec:epst-opening showed. For the constant law, the iteration $s \mapsto e^{-2(1 - s)}$ from $s = 0$ gives $q = 0.203188$, and $1 - q = 0.796812 = z$. For the gamma law of shape 2, $\varphi(\theta) = (1 + \theta E I/2)^{-2}$, and the equation is $s (2 - s)^2 = 1$, that is $(s - 1)(s^2 - 3s + 1) = 0$. Its smallest root is $q = (3 - \sqrt 5)/2 = 0.381966$. The same $R_0$ gives major outbreaks with the probabilities $0.50$, $0.80$ and $0.62$. In all three cases a major outbreak infects the fraction $z = 0.797$.
:::

So the final size of a major outbreak depends only on $R_0$, but the chance of a major outbreak depends on the whole law of $I$. A law with more variation gives more persons who recover before they infect anybody. @fig:epst-extinction shows $1 - q$ against $R_0$ for the exponential and the constant laws. The program finds $q$ by the iteration of P1, which increases from $0$ to the smallest root.

```go file=examples/C23/stochastic/stochastic.go region=extinction
// Extinction returns the smallest root in [0, 1] of phi(lambda (1-s)) = s: the probability
// that the branching process with the offspring law Poisson(lambda I) dies out.
func Extinction(lambda float64, law Law) float64 {
    s := 0.0
    for range 10000000 {
        t := law.Laplace(lambda * (1 - s))
        if math.Abs(t-s) < 1e-15 {
            return t
        }
        s = t
    }
    return s
}
```

::: pitfall pit:epst-many-starts (Many first cases)
The theorem keeps $m$ fixed. With $m$ first cases the probability of a small outbreak is $q^m$, which is $2^{-10} \approx 0.001$ for $q = 1/2$ and $m = 10$. If $m$ grows in proportion to $n$, a small outbreak has a probability that tends to 0, and the final size has a normal law around its mean, as @sec:epst-final-size-clt shows.
:::

::: check chk:epst-threshold
1. For the exponential law and $R_0 = 3$, what is the probability of a major outbreak from two first cases?
2. In part 1 of the proof, why is $n Q^n_{(j)} \ge \Gamma_j$, and what does it say about $T_n$ and $T_\infty$?
3. Why does part 3 of @thm:epst-threshold need $\varepsilon < z$?
:::
