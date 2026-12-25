---
title: Epidemics as branching processes
---

One infected person comes to a town. Either the disease soon disappears, or it goes through the town. We now read the branching process in this way: the children of an individual are the people that it infects. But a town is finite, and nobody is infected twice.

::: definition def:brp-reed-frost (Reed-Frost model)
Let $n \ge 1$ and $0 \le p \le 1$. In the **Reed-Frost model** generation 0 consists of one infective person, and $n$ other people are susceptible. Each infective person infects each susceptible person with probability $p$, independently of all other pairs. The newly infected people are the infective people of the next generation, and those of the old generation are immune. The epidemic ends when a generation has no infective people. Its final size $T$ is the number of people infected in all, with the first one.
:::

::: lean def:brp-reed-frost
:::

If there are $i$ infective people, a susceptible person escapes with probability $(1 - p)^i$. The program uses this.

::: algorithm alg:brp-reed-frost (Final size of an epidemic)

```go file=examples/P4/branching/branching.go region=reedfrost
// ReedFrost simulates an epidemic from one infective and n susceptibles.
// It returns the final size, which counts the first infective.
func ReedFrost(n int, p float64, rng *rand.Rand) int {
    susceptible, infective := n, 1
    for infective > 0 {
        hit := 1 - math.Pow(1-p, float64(infective))
        infective = 0
        for range susceptible {
            if rng.Float64() < hit {
                infective++
            }
        }
        susceptible -= infective
    }
    return n + 1 - susceptible
}
```
:::

::: lean alg:brp-reed-frost
:::

::: definition def:brp-reproduction (Basic reproduction number) {lean="none: this library has only the formula, not the mean number of infected people"}
The **basic reproduction number** $R_0$ is the mean number of people that one infective person infects when all others are susceptible. In the Reed-Frost model $R_0 = np$.
:::

@fig:brp-epidemic shows the final sizes of 10 000 simulated epidemics with $n = 1000$. For $R_0 = 0.8$ about 97 percent have at most 25 cases, and the largest one has 167. For $R_0 = 2$ an epidemic either stays below 25 cases or infects about 800 people. Nothing lies between.

::: figure fig:brp-epidemic {fig=p4-brp-epidemic width=1.0 panels=2}
Final sizes of 10 000 simulated epidemics among $n = 1000$ susceptible people. Each bar collects 25 sizes, and its height is the fraction of the epidemics. (a) For $R_0 = 0.8$ the bars decrease quickly. (b) For $R_0 = 2$ there are two groups: about 0.2 of the epidemics stay below 25 cases, and in the others between 691 and 862 people are infected.
:::

## Why the start is a branching process

With $p = R_0/n$ the number of people that the first person infects has the law $\operatorname{Bin}(n, R_0/n)$, which is close to the Poisson law with the mean $R_0$ (@thm:poisson-limit). As long as few people have been infected, the same holds for each later infective person. Let $N$ be the total progeny of the branching process with Poisson offspring of the mean $R_0$, and let $q$ be its extinction probability.

::: theorem thm:brp-epidemic (The start of an epidemic) {lean="none: the coupling of the epidemic with a branching process is long and is not in Lean yet"}
Fix $R_0 > 0$, and let $p = R_0/n$ with $n \ge R_0$. For $1 \le k \le n$
$$ \lvert \mathbb{P}(T > k) - \mathbb{P}(N > k) \rvert \le (R_0 + R_0^2) \, \frac{k^2}{n} . $$
So if $k_n \to \infty$ and $k_n^2 / n \to 0$, then $\mathbb{P}(T > k_n) \to 1 - q$.
:::

::: proof
*The order does not matter.* Toss one coin for each pair of people, with probability $p$ for "contact". A contact transmits the disease as soon as one of the two is infective and the other is susceptible. The people infected in the end are those that a chain of contacts joins to the first person. So we may treat the infected people one by one from a list, as in @sec:brp-progeny. In each step we take one person from the list, toss the coins to all people not yet infected, and add the newly infected ones to the list. The number of people ever put on the list is $T$.

*One step.* Suppose that at most $k$ people were infected so far, so that $n - a$ people are still susceptible with $a \le k - 1$. The person taken from the list infects $X$ people with $X \sim \operatorname{Bin}(n - a, p)$, given the past. Three laws are close to each other in total variation. A variable $\operatorname{Bin}(n, p)$ is the sum of $\operatorname{Bin}(n - a, p)$ and $a$ more coins, so it is different with probability at most $ap$. For one coin, the distance to the Poisson law with the mean $p$ is $p - p e^{-p} \le p^2$: only the value 1 is more likely for the coin. The Poisson law with the mean $np$ is the law of a sum of $n$ such variables, so its distance to $\operatorname{Bin}(n, p)$ is at most $n p^2$. In all,
$$ d_{TV}\big( \operatorname{Bin}(n - a, p), \operatorname{Poisson}(R_0) \big) \le (k - 1) p + n p^2 = \frac{(k - 1) R_0 + R_0^2}{n} . $$
Two laws $\mu$ and $\nu$ on $\{0, 1, 2, \ldots\}$ with the distance $d = d_{TV}(\mu, \nu) > 0$ have a coupling (@def:coupling) that differs with probability at most $d$. With probability $\min(\mu(j), \nu(j))$ both variables are $j$. The sum of these numbers is $1 - d$. With the remaining probability $d$ choose the two values from the laws $(\mu - \nu)^+/d$ and $(\nu - \mu)^+/d$. Given the past, use this for the law of $X$ and for $\operatorname{Poisson}(R_0)$. The law of the second variable $\xi$ does not depend on the past, so $\xi$ is independent of it, and $X \ne \xi$ has at most the probability above.

*All steps.* Run the epidemic and the branching process together with these couplings, as long as $X = \xi$ and at most $k$ people are infected. While this holds, both lists are equal. At most $k$ people are taken from the list in this time. If no step fails, then both totals are above $k$, or both processes end with the same total of at most $k$. So $\{T > k\}$ and $\{N > k\}$ differ only if some step fails, with probability at most
$$ k \cdot \frac{(k - 1) R_0 + R_0^2}{n} \le (R_0 + R_0^2) \frac{k^2}{n} . $$
Finally, $\mathbb{P}(N > k_n) \to \mathbb{P}(N = \infty) = 1 - q$ as $k_n \to \infty$.
:::

The theorem explains the picture. If $R_0 \le 1$, then $q = 1$, and in a large town the epidemic stays small with high probability. If $R_0 > 1$, there is an outbreak of more than $k_n$ people with probability about $1 - q$. For $R_0 = 2$ this is $1 - 0.2032 = 0.7968$. Among 20 000 simulated epidemics with $n = 1000$, a fraction $0.794$ had more than 100 cases.

::: example ex:brp-city (An outbreak in a city)
Let $n = 10^6$ and $R_0 = 2$. For $k = 20$ the bound is $6 \cdot 400 / 10^6 = 0.0024$. The Borel law gives $\mathbb{P}(N > 20) = 0.7968$, which is $1 - q$ to four digits. So more than 20 people are infected with a probability between $0.794$ and $0.800$. If a line of the branching process has reached a total of 21, it is almost certain that it never ends. So the branching process makes its decision among the first 20 individuals. Up to this point the epidemic behaves differently with a probability of at most $0.0024$.
:::

The theorem says nothing about the size of an outbreak, since the coupling fails when $k$ is of the order $\sqrt n$. The simulated outbreaks have the mean size 798, about $0.797$ of the town. For $R_0 > 1$ the fraction of infected people in an outbreak tends to the positive root $z$ of
$$ 1 - z = e^{-R_0 z} . $$ {#eq:brp-final-size}
We do not prove this. Andersson and Britton treat such limits [@anderssonbritton2000, Chapter 4]. The equation is $f(s) = s$ for $s = 1 - z$, so $z = 1 - q$: in this model the fraction infected in an outbreak equals the probability of an outbreak.

::: check chk:brp-epidemics
1. For $R_0 = 0.8$ and $n = 1000$, the bound of the theorem at $k = 5$ is $0.036$. A simulation of 100 000 epidemics gives $\mathbb{P}(T > 5) = 0.2081$, and the Borel law gives $\mathbb{P}(N > 5) = 0.2073$. Is this consistent?
2. Three infected people come to a large town, and $R_0 = 2$. How likely is an outbreak?
3. Why is $k_n = \sqrt n$ too large for the theorem?
:::
