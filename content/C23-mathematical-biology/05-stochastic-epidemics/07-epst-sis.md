---
title: Endemic infection and the time to extinction
---

Some infections give no lasting immunity: a person who recovers becomes susceptible again. Then the infection can stay in a population for a long time. The differential equation of such a model has a stable level with a positive fraction of infected persons. The chain has the absorbing state 0 and dies out with probability 1. How long does the infection stay, as a function of the size of the population?

## The SIS chain

The **SIS model** splits a closed population of $n$ persons into the susceptible and the infected ones. Each pair of a susceptible and an infected person makes contacts at the rate $\lambda/n$, as in @def:epst-standard, and each infected person recovers at the rate 1 and becomes susceptible again. So the number $I(t)$ of infected persons is a Markov chain on $\{0, 1, \dots, n\}$, with the rates
$$ b_i = \frac{\lambda i (n - i)}{n} \ \text{ from } i \text{ to } i + 1 , \qquad d_i = i \ \text{ from } i \text{ to } i - 1 . $$
Here $b_i$ and $d_i$ are rates of the chain, not the drift $b$ of @sec:epst-kurtz, and the sums $D_i$ below are numbers, not sets. The state 0 is absorbing. Let $\tau_n$ be the time at which $I$ reaches 0. As in @sec:epst-sellke and @sec:epst-kurtz, $\tau$ with an index is a random time; here it is the time of extinction.

This is a density-dependent chain (@def:epst-density-dependent) with $L = \{1, -1\}$, $\beta_1(x) = \lambda x (1 - x)$ and $\beta_{-1}(x) = x$. The drift is $b(x) = \lambda x (1 - x) - x$. On $D = [0, 1]$ the total rate is at most $\lambda/4 + 1$, and $|b'| \le \lambda + 1$. So part 2 of @thm:epst-kurtz applies: on each fixed interval $[0, t_1]$, the fraction $I/n$ stays within $O(n^{-1/2})$ of the solution of
$$ x' = \lambda x (1 - x) - x = (\lambda - 1) x - \lambda x^2 . $$
For $\lambda > 1$ and $x(0) > 0$, the solution tends to the level $x^* = 1 - 1/\lambda$. For $\lambda \le 1$ it tends to 0.

@fig:epst-sis shows one run with $n = 100$ and $\lambda = 1.5$, from $33$ infected persons. For a long time the run stays near the level $100 x^* = 33.3$. Then a run of bad luck takes it to 0.

::: figure fig:epst-sis {fig=c23-epst-sis width=0.8}
One run of the SIS chain with $n = 100$ and $\lambda = 1.5$, from $I(0) = 33$. The dashed line is the level $n (1 - 1/\lambda) = 33.3$ of the differential equation. The run stays near it and dies out at the time $\tau_n = 917.8$. The run comes from the fixed seed 20270104 of the figure program.
:::

## The mean time to extinction

::: proposition prop:epst-sis-exact (The mean time to extinction) {lean="none: the proof uses the martingale of a continuous-time chain, which has no Lean form in this handbook"}
For $1 \le k \le n$ let $E_k$ be the mean for the start $I(0) = k$. Then $E_k \tau_n = D_1 + \dots + D_k$, where
$$ D_i = \sum_{j = i}^{n} \frac{b_i b_{i+1} \cdots b_{j-1}}{d_i d_{i+1} \cdots d_j} . $$
In particular
$$ E_1 \tau_n = \sum_{i=1}^{n} \frac{\lambda^{i-1} (n - 1)!}{n^{i-1} (n - i)! \, i} . $$ {#eq:epst-sis-mean}
:::

::: proof
1\. An equation. Let $h(0) = 0$ and $h(k) = D_1 + \dots + D_k$, so that $h(i) - h(i - 1) = D_i$. From the definition, $d_n D_n = 1$ and $d_i D_i = 1 + b_i D_{i+1}$ for $1 \le i < n$. As $b_n = 0$, this says
$$ b_i \big( h(i + 1) - h(i) \big) + d_i \big( h(i - 1) - h(i) \big) = -1 , \qquad 1 \le i \le n , $$
where the first term is absent for $i = n$. So $(Q h)(i) = -1$ for $i \ge 1$, and $(Q h)(0) = 0$.

2\. A martingale. By @lem:epst-chain-martingale with $f = h$, the process $h(I(t)) - h(k) - \int_0^t (Q h)(I(s)) \, ds = h(I(t)) - h(k) + t \wedge \tau_n$ is a martingale. So
$$ E_k [t \wedge \tau_n] = h(k) - E_k h(I(t)) \le h(k) . $$

3\. The limit. As $t \to \infty$, monotone convergence gives $E_k \tau_n \le h(k) < \infty$, so $\tau_n < \infty$ almost surely. Then $I(t) = 0$ for large $t$, so $h(I(t)) \to 0$, with $|h| \le h(n)$. Dominated convergence gives $E_k \tau_n = h(k)$.

4\. The formula. For $k = 1$ and $i \ge 1$, $b_1 \cdots b_{i-1} = \lambda^{i-1} (i - 1)! \, (n - 1)!/(n^{i-1} (n - i)!)$ and $d_1 \cdots d_i = i!$. Their quotient is the term of @eq:epst-sis-mean.
:::

::: example ex:epst-sis-numbers (The mean time for $\lambda = 1.5$)
The sum @eq:epst-sis-mean gives these values, with the mean infectious time as the unit of time.

| $n$ | $E_1 \tau_n$ | $\frac{1}{n} \ln E_1 \tau_n$ |
| --- | --- | --- |
| 10 | 3.28669 | 0.1190 |
| 50 | 31.744 | 0.0692 |
| 100 | 737.09 | 0.0660 |

For $n = 100$ the start from $33$ persons gives $E_{33} \tau_{100} = 2379.21$. This is about 3 times $E_1 \tau_{100}$. From one case the infection dies out soon with a probability close to $1/\lambda = 2/3$, as in @cor:epst-extinction, and these short runs lower the mean. The program checks the sum against the solution of the linear equations of step 1.
:::

```go file=examples/C23/stochastic/chains.go region=sismean
// SISMean returns the mean time to extinction of the SIS chain from one infected person, by
// the sum of the exact formula.
func SISMean(n int, lambda float64) float64 {
    sum, term := 0.0, 1.0 // term = lambda^(i-1) (n-1)! / (n^(i-1) (n-i)!)
    for i := 1; i <= n; i++ {
        sum += term / float64(i)
        term *= lambda * float64(n-i) / float64(n)
    }
    return sum
}
```

## Fast and slow extinction

::: theorem thm:epst-sis (Time to extinction of the SIS chain) {lean="none: the proof uses limits of sums of real numbers and the formula of the proposition, whose proof needs continuous-time chains"}
1. If $0 < \lambda < 1$, then
$$ E_1 \tau_n \to \frac{1}{\lambda} \ln \frac{1}{1 - \lambda} . $$
2. If $\lambda > 1$, then
$$ \frac{1}{n} \ln E_1 \tau_n \to \kappa(\lambda) = \ln \lambda - 1 + \frac{1}{\lambda} . $$
:::

Here $\kappa$ is a function, not the law $\kappa_a$ of @sec:epst-sellke. The limit $\kappa(\lambda)$ is positive for $\lambda > 1$, as $\kappa(1) = 0$ and $\kappa'(\lambda) = (\lambda - 1)/\lambda^2 > 0$. So below the threshold the mean time stays bounded, and above it the mean time grows exponentially in $n$. The proof of part 2 compares the sum with its largest term. This term has the size $e^{n \kappa}$, and the sum has at most $n$ terms.

::: proof
For $i \le n$ the term of @eq:epst-sis-mean is
$$ a_i = \frac{\lambda^{i-1}}{i} \prod_{j=1}^{i-1} \Big( 1 - \frac{j}{n} \Big) , $$
and we let $a_i = 0$ for $i > n$.

1\. Part 1. For fixed $i$, the term $a_i$ increases with $n$ to $\lambda^{i-1}/i$. By monotone convergence for series, $E_1 \tau_n = \sum_i a_i \to \sum_{i \ge 1} \lambda^{i-1}/i = -\ln(1 - \lambda)/\lambda$.

2\. A comparison function. Let $\lambda > 1$ and $c_i = \lambda^i \prod_{j=0}^{i-1} (1 - j/n)$, so that $a_i = c_i/(\lambda i)$. Let
$$ \psi(x) = x \ln \lambda + \int_0^x \ln(1 - u) \, du , \qquad 0 \le x \le 1 . $$
Then $\psi'(x) = \ln(\lambda (1 - x))$ is positive for $x < 1 - 1/\lambda$ and negative after it. So the largest value of $\psi$ is $\psi(1 - 1/\lambda)$. With $\int_0^x \ln(1 - u) \, du = -(1 - x) \ln(1 - x) - x$, this value is $\kappa(\lambda)$.

3\. Bounds for $c_i$. On $[j/n, (j + 1)/n]$ we have $\ln(1 - u) \le \ln(1 - j/n)$, so $\frac{1}{n} \ln c_i \ge \psi(i/n)$ for $1 \le i \le n$. On $[(j - 1)/n, j/n]$ we have $\ln(1 - j/n) \le \ln(1 - u)$, so
$$ \frac{1}{n} \sum_{j=1}^{i-1} \ln \Big( 1 - \frac{j}{n} \Big) \le \int_0^{(i-1)/n} \ln(1 - u) \, du \le \int_0^{i/n} \ln(1 - u) \, du + \frac{1 + \ln n}{n} . $$
In the last step, $|\ln(1 - u)|$ increases, so its integral over an interval of the length $1/n$ is at most its integral over $[1 - 1/n, 1]$, which is $(1 + \ln n)/n$. Hence $\frac{1}{n} \ln c_i \le \psi(i/n) + (1 + \ln n)/n \le \kappa + (1 + \ln n)/n$.

4\. Part 2. As $c_i/(\lambda n) \le a_i \le c_i/\lambda$ and there are $n$ terms, for $i_n = \lceil (1 - 1/\lambda) n \rceil$
$$ \psi(i_n/n) - \frac{\ln(\lambda n)}{n} \le \frac{1}{n} \ln E_1 \tau_n \le \kappa + \frac{1 + \ln n}{n} + \frac{\ln n}{n} . $$
As $n \to \infty$, $\psi(i_n/n) \to \psi(1 - 1/\lambda) = \kappa$, since $\psi$ is continuous. Both bounds tend to $\kappa$.
:::

The theorem leaves out $\lambda = 1$. There $a_i$ increases to $1/i$ as $n \to \infty$, so $E_1 \tau_n \to \infty$. But $a_i \le 1/i$, so $E_1 \tau_n \le H_n = 1 + 1/2 + \dots + 1/n$, which grows only like $\ln n$.

For $\lambda = 1.5$ the limit is $\kappa = 0.072132$. The table of @ex:epst-sis-numbers approaches it slowly, because $E_1 \tau_n$ is $e^{n \kappa}$ times a factor that changes slowly with $n$. For $\lambda < 1$ and a start from a fixed number $k$ of persons, the mean time also stays bounded as $n \to \infty$. The start from $n$ persons takes longer: @exr:epst-sis-from-n shows that $H_n \le E_n \tau_n \le H_n/(1 - \lambda)$. For $\lambda = 0.5$ the program gives $E_n \tau_n = 7.7397$, $12.2208$ and $16.8058$ for $n = 100$, $1000$ and $10\,000$.

## The critical community size

With $\lambda > 1$ an infection dies out soon in a small population and stays for a long time in a large one. The **critical community size** is the size of population that separates the two cases. The passage is gradual, so each definition of it needs a choice.

Bartlett raised the question for measles in English towns. He wrote: "This notion of a critical size is difficult to discuss quantitatively" [@bartlett1956, Section 7, page 97]. His rough argument asked for about 700 infected persons on average, which "would imply a rather larger town than Manchester" [@bartlett1956, page 99]. He compared this with the records of 1917 to 1951. In these records measles had no extinction in Manchester as a whole, while the notifications faded out for more than a fortnight in smaller towns such as Preston [@bartlett1956, page 99]. In his concluding remarks he wrote that fade-out "largely decides whether the deterministic approximation has any relevance or not" [@bartlett1956, page 107].

Britton and Pardoux [@brittonpardoux2018, pages 62 and 63] give a modern version for the SIR model with births and deaths, in which the infection is endemic. They ask that the mean number of infected persons lies 3 standard deviations above 0 in a Gaussian approximation. This gives their formula (4.1.4),
$$ N_c = \frac{9}{\varepsilon^2 (1 - 1/R_0)^2 R_0} , $$
where $\varepsilon$ is the length of the infectious period relative to the length of life. For measles before vaccination they take $R_0 \approx 15$, an infectious period of one week and a life of 75 years, so $\varepsilon \approx 1/3750$. They drop the factor $(1 - 1/R_0)^2 = 0.87$ and get $N_c \approx 9 \cdot 3750^2/15 \approx 8 \cdot 10^6$. The full formula gives $9.7 \cdot 10^6$, which is the same size. This agrees with the observation that measles stayed endemic in the United Kingdom but died out quickly in Iceland [@brittonpardoux2018, page 63].

The SIS chain shows the mechanism in its simplest form. By @thm:epst-sis, the mean time is $e^{n \kappa}$ times a factor whose logarithm is small compared with $n$. For $\lambda = 1.5$, one more person multiplies the mean time by about $e^{0.072}$, so about 14 more persons multiply it by $e$.

::: pitfall pit:epst-sis-forever (The equation says forever)
The solution of $x' = \lambda x (1 - x) - x$ stays near $x^*$ for all time, while the chain dies out with probability 1. This does not contradict @thm:epst-kurtz, which holds on a fixed interval $[0, t_1]$ as $n \to \infty$. The two limits do not commute: for fixed $n$ and $t \to \infty$ the chain is at 0, and for fixed $t$ and $n \to \infty$ it is near $x^*$. The time $\tau_n$ lies beyond each fixed $t_1$, but it is finite.
:::

::: check chk:epst-sis
1. Compute $E_1 \tau_2$ from @eq:epst-sis-mean, and check it with the rates: from 1 infected person in a population of 2, what can happen first?
2. In the proof of @thm:epst-sis, why does the upper bound need the factor $n$, and why does it not change the limit?
3. Let $\lambda = 2$. Compute $\kappa(2)$, and estimate how many more persons multiply the mean time $E_1 \tau_n$ by 10.
:::
