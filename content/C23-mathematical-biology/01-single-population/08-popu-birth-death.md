---
title: Chance and extinction
---

Ten animals reach an empty island. Each gives birth at the rate $\lambda = 1.2$ per year and dies at the rate $\mu = 1$ per year. The logistic equation and its relatives say that the colony grows, since $\lambda > \mu$. But ten animals can die before they breed, by bad luck. What is the chance that the colony dies out?

## The linear birth and death process

The models so far treat the size as a real number that changes smoothly. A small population consists of a few individuals, and each birth and each death is a chance event. The randomness that comes from the chance events in the lives of individuals is called **demographic stochasticity**. It matters most when the population is small, and it can end a population that the deterministic model says will grow.

::: definition def:popu-birth-death (Linear birth and death process) {lean="none: a definition of a model, with no statement to check"}
Let $\lambda, \mu > 0$. The linear birth and death process is the [[continuous-time-markov-chain|continuous-time Markov chain]] $N(t)$ on $\{0, 1, 2, \dots\}$ with the jump rates
$$ q(n, n + 1) = \lambda n , \qquad q(n, n - 1) = \mu n . $$
Each of the $n$ individuals gives birth at the rate $\lambda$ and dies at the rate $\mu$, independently of the others. The state $0$ absorbs. We write $T = \inf\{t : N(t) = 0\}$ for the time of extinction, with $T = \infty$ if the population never dies out.
:::

The chain does not explode. Its jump chain $Y_0, Y_1, \dots$ moves by $\pm 1$, so $Y_k \le m + k$ when $Y_0 = m$. The total rate in state $n$ is $(\lambda + \mu) n$. If the jump chain reaches $0$, then $1/q(0) = \infty$ enters the sum; otherwise
$$ \sum_{k \ge 0} \frac{1}{q(Y_k)} \ge \sum_{k \ge 0} \frac{1}{(\lambda + \mu)(m + k)} = \infty . $$
So by @thm:ctq-explosion the explosion time is infinite almost surely, and $N(t)$ is defined for all $t \ge 0$. The population dies out exactly when the jump chain reaches $0$.

::: theorem thm:popu-extinction (The probability of extinction) {lean="none: Mathlib has no continuous-time Markov chains"}
For the linear birth and death process with $N(0) = m \ge 1$,
$$ \mathbb{P}(T < \infty) = \min \Big( 1, \frac{\mu}{\lambda} \Big)^{m} . $$
:::

::: proof
The jump chain moves from $n \ge 1$ to $n + 1$ with probability $p = \lambda n/((\lambda + \mu) n) = \lambda/(\lambda + \mu)$, and to $n - 1$ with probability $1 - p = \mu/(\lambda + \mu)$, whatever $n$ is. Until it reaches $0$, it is the walk of the gambler's ruin with $\rho = (1 - p)/p = \mu/\lambda$. Let $A_L$ be the event that the walk from $m$ reaches $0$ before $L$, for $L > m$. By @prop:gamblers-ruin,
$$ \mathbb{P}(A_L) = \frac{\rho^m - \rho^L}{1 - \rho^L} \quad (\rho \ne 1) , \qquad \mathbb{P}(A_L) = 1 - \frac{m}{L} \quad (\rho = 1) . $$
A path that reaches $0$ does so after finitely many steps, so it stays below some $L$ until then. Hence the events $A_L$ increase with $L$, and their union is $\{T < \infty\}$. So $\mathbb{P}(T < \infty) = \lim_{L \to \infty} \mathbb{P}(A_L)$. If $\rho < 1$, the limit is $\rho^m$. If $\rho > 1$, divide by $\rho^L$ to get the limit $1$. If $\rho = 1$, the limit is $1$.
:::

::: example ex:popu-colonists (Ten colonists)
With $\lambda = 1.2$ and $\mu = 1$, the colony of ten dies out with probability $(1/1.2)^{10} = (5/6)^{10} = 0.1615$. So 16 percent of such colonies fail, though the deterministic growth law $x' = (\lambda - \mu) x$ says that they grow. A single founder fails with probability $5/6$. In a simulation by the function `Path` below, 3194 of 20000 colonies of ten died out, a fraction of $0.160$. The runs stop when a colony passes 1000 animals, since from there the chance of extinction is $(5/6)^{1000}$, which is negligible.

```go file=examples/C23/growth/birthdeath.go region=gillespie
// Path simulates the birth-death process from m individuals up to the time
// tmax, or until the population is 0 or above limit. It returns the jump
// times and the sizes after each jump.
func Path(lambda, mu float64, m int, tmax float64, limit int, rng *rand.Rand) (ts []float64, ns []int) {
    t, n := 0.0, m
    ts, ns = []float64{0}, []int{m}
    for n > 0 && n <= limit {
        t += rng.ExpFloat64() / ((lambda + mu) * float64(n))
        if t > tmax {
            break
        }
        if rng.Float64() < lambda/(lambda+mu) {
            n++
        } else {
            n--
        }
        ts, ns = append(ts, t), append(ns, n)
    }
    return ts, ns
}
```
:::

## Extinction by a given time

The theorem gives the chance of extinction at some time. The [[kolmogorov-backward-equation|backward equation]] gives it by each time $t$. Let $p(t) = \mathbb{P}(N(t) = 0)$ for $N(0) = 1$.

The process has a branching property. All rates are per individual, so each of $m$ founders starts a family that grows without regard to the others. The families are independent copies of the process from one individual, and the population is empty at time $t$ exactly when all $m$ families are. So $\mathbb{P}(N(t) = 0 \mid N(0) = m) = p(t)^m$.

::: proposition prop:popu-extinct-by (Extinction by time t) {lean="none: Mathlib has no continuous-time Markov chains"}
For $\lambda \ne \mu$,
$$ p(t) = \frac{\mu \big( e^{(\lambda - \mu) t} - 1 \big)}{\lambda e^{(\lambda - \mu) t} - \mu} , $$ {#eq:popu-extinct-by}
and for $\lambda = \mu$, $p(t) = \lambda t/(1 + \lambda t)$. In both cases $p(t)$ increases to $\min(1, \mu/\lambda)$ as $t \to \infty$.
:::

::: proof
Since the chain does not explode, it is the minimal chain, and by @thm:ctq-backward its transition probabilities solve the backward equation. For the state $1$ and the target $0$ this reads
$$ p'(t) = \mu P_t(0, 0) + \lambda P_t(2, 0) - (\lambda + \mu) p(t) = \mu + \lambda p(t)^2 - (\lambda + \mu) p(t) , $$
by the branching property with $m = 2$, and since $0$ absorbs. So $p$ solves the Riccati equation $p' = (1 - p)(\mu - \lambda p)$ with $p(0) = 0$. Its right side is a polynomial in $p$, so the solution is unique, and it suffices to check the formulas.

Let $\lambda \ne \mu$ and $E = e^{(\lambda - \mu) t}$. The denominator $\lambda E - \mu$ has the sign of $\lambda - \mu$ for all $t \ge 0$, so it is never $0$. From @eq:popu-extinct-by,
$$ 1 - p = \frac{(\lambda - \mu) E}{\lambda E - \mu} , \qquad \mu - \lambda p = \frac{\mu (\lambda - \mu)}{\lambda E - \mu} , $$
and the quotient rule gives
$$ p' = \frac{\mu (\lambda - \mu) E \big( (\lambda E - \mu) - \lambda (E - 1) \big)}{(\lambda E - \mu)^2} = \frac{\mu (\lambda - \mu)^2 E}{(\lambda E - \mu)^2} = (1 - p)(\mu - \lambda p) . $$
Also $p(0) = 0$. For $\lambda = \mu$, the function $p = \lambda t/(1 + \lambda t)$ has $p' = \lambda/(1 + \lambda t)^2 = \lambda (1 - p)^2$, which is the Riccati equation with $\lambda = \mu$. The function $p$ increases, since $\{N(t) = 0\} \subseteq \{N(t') = 0\}$ for $t < t'$. As $t \to \infty$, $E \to \infty$ if $\lambda > \mu$, which gives the limit $\mu/\lambda$, and $E \to 0$ if $\lambda < \mu$, which gives the limit $1$.
:::

The limit agrees with @thm:popu-extinction: since $0$ absorbs, $\{T < \infty\}$ is the increasing union of the events $\{N(t) = 0\}$, and $p(t)^m \to \min(1, \mu/\lambda)^m$.

::: example ex:popu-colonists-time (When does the colony fail?)
For the ten colonists with $\lambda = 1.2$ and $\mu = 1$, @eq:popu-extinct-by gives $p(5)^{10} = 0.0640$ and $p(10)^{10} = 0.1248$, against the final value $0.1615$ (@fig:popu-extinction). Most failures come early. With $\lambda = \mu = 1$ the colony dies out with probability $1$, yet $p(5)^{10} = (5/6)^{10} = 0.1615$ and $p(20)^{10} = (20/21)^{10} = 0.6139$.
:::

::: figure fig:popu-extinction {fig=c23-popu-extinction width=0.8}
The probability $p(t)^{10}$ that a colony of ten has died out by time $t$, for three pairs of rates. With $\lambda = 1$ and $\mu = 1.2$ it climbs fastest to $1$. With $\lambda = \mu = 1$ it also tends to $1$, but slowly. With $\lambda = 1.2$ and $\mu = 1$ it levels off at $(5/6)^{10} = 0.1615$ (dashed).
:::

::: proposition prop:popu-mean-extinction (The mean time to extinction) {lean="none: Mathlib has no continuous-time Markov chains"}
Let $N(0) = 1$. If $\lambda < \mu$, then $\mathbb{E}[T] = \frac{1}{\lambda} \ln \frac{\mu}{\mu - \lambda}$. If $\lambda = \mu$, then $T < \infty$ almost surely, but $\mathbb{E}[T] = \infty$.
:::

::: proof
Since $T \ge 0$, $\mathbb{E}[T] = \int_0^\infty \mathbb{P}(T > t) \, dt = \int_0^\infty (1 - p(t)) \, dt$. For $\lambda < \mu$ and $E = e^{(\lambda - \mu) t}$,
$$ 1 - p(t) = \frac{(\lambda - \mu) E}{\lambda E - \mu} = \frac{1}{\lambda} \frac{d}{dt} \ln (\mu - \lambda E) , $$
since $\frac{d}{dt}(\mu - \lambda E) = -\lambda(\lambda - \mu) E$. As $t$ runs from $0$ to $\infty$, $\mu - \lambda E$ runs from $\mu - \lambda$ to $\mu$, so the integral is $\frac1\lambda \ln \frac{\mu}{\mu - \lambda}$. For $\lambda = \mu$, $1 - p(t) = 1/(1 + \lambda t)$, whose integral diverges, while $\mathbb{P}(T < \infty) = 1$ by @thm:popu-extinction.
:::

For $\lambda = 1$ and $\mu = 1.2$, a single individual's family lasts on average $\ln 6 = 1.7918$ years.

::: pitfall pit:popu-critical (Certain extinction is not quick extinction)
The formula @eq:popu-extinct-by is $0/0$ at $\lambda = \mu$, and the formula for $\mathbb{E}[T]$ needs $\lambda < \mu$. At $\lambda = \mu$ one must use $p(t) = \lambda t/(1 + \lambda t)$ instead. Then extinction is certain, yet the mean time is infinite, because the probability $1/(1 + \lambda t)$ of survival to time $t$ falls too slowly. A rule such as "certain extinction comes soon" fails at the border $\lambda = \mu$.
:::

## What the models leave out

::: remark rem:popu-left-out (What the models of this chapter leave out)
Every model of this chapter describes one species by one number, its size. They leave out the ages and the sexes of the individuals, so they cannot tell young from old, or count mates, except through the Allee law. They leave out space: there is no migration, and the whole population feels the same crowding. They leave out other species, except as fixed rates such as the birds of the budworm model or the fleet of the fishery. The conditions of life change only by a fixed rule, as in the seasons; random good and bad years are left out, and the only chance in the chapter is the demographic chance of @sec:popu-birth-death. Finally, the census counts themselves have errors, which @pit:popu-census-digits shows to matter.
:::

::: check chk:popu-birth-death
1. A single individual has $\lambda = 2$ and $\mu = 1$. Find the probability that its family dies out, and the probability that it has died out by time $t = 1$.
2. How many founders with $\lambda = 1.2$ and $\mu = 1$ make the chance of extinction less than $1$ percent?
3. Why does the jump chain of the process move up with the same probability $\lambda/(\lambda + \mu)$ in every state $n \ge 1$?
:::
