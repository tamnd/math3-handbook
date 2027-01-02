---
title: Sellke's construction
---

In the runs of @sec:epst-opening the final size depends on who meets whom and when. Can we compute the final size without the order of the meetings, from a few independent numbers?

## The standard epidemic

The rules of @sec:epst-opening, with a general law of the infectious time, make the following model. A contact from person $j$ to person $i$ comes at the points of a Poisson process, and the clock of this process starts when $j$ is infected.

::: definition def:epst-standard (Standard stochastic epidemic) {lean="none: Mathlib has no stochastic epidemic model, and its Poisson processes are not in a form that this definition could use"}
Let $n, m \ge 1$ be integers, let $\lambda > 0$, and let $L$ be a probability law on $[0, \infty)$. Persons $1, \dots, n$ are susceptible at time 0, and persons $n + 1, \dots, n + m$ are infected at time 0. Take the following random elements, all independent:

1. for each person $j$ an infectious time $I^{(j)}$ with the law $L$;
2. for each ordered pair $(j, i)$ with $j \ne i$ and $i \le n$ a Poisson process $\Pi_{j,i}$ on $[0, \infty)$ with the rate $\lambda/n$ (@def:ppp-poisson).

Let $w(j, i)$ be the first point of $\Pi_{j,i}$ if it is smaller than $I^{(j)}$, and $w(j, i) = \infty$ otherwise. Let $\tau_j = 0$ for $j > n$. For $i \le n$ let $\tau_i$ be the smallest sum of the numbers $w$ along a path $j_0, j_1, \dots, j_r = i$ with $j_0 > n$, and $\tau_i = \infty$ if every such sum is infinite. Person $j$ is infectious on $[\tau_j, \tau_j + I^{(j)})$ and removed after it. Let
$$ S(t) = \#\{ i \le n : \tau_i > t \} , \qquad I(t) = \#\{ j \le n + m : \tau_j \le t < \tau_j + I^{(j)} \} , $$
and let $T = \#\{ i \le n : \tau_i < \infty \}$ be the final size. The process $(S(t), I(t))_{t \ge 0}$ is the **standard stochastic epidemic**. If $E I^{(1)} < \infty$, then $R_0 = \lambda E I^{(1)}$.
:::

Here $I$ names two things: the random variable $I^{(j)}$ with the law $L$, and the count $I(t)$. We write $I$ without an index for a variable with the law $L$, and $\varphi(\theta) = E e^{-\theta I}$ for $\theta \ge 0$. The law $L$ may give mass to $0$. A person with $I^{(j)} = 0$ is removed at the moment of its infection and infects nobody.

The definition says in exact words what the rules of @sec:epst-opening say. Person $j$ makes contacts with person $i$ at the times $\tau_j + u$ with $u \in \Pi_{j,i}$ and $u < I^{(j)}$. The first of these times is $\tau_j + w(j, i)$. The shortest path sums satisfy $\tau_i = \min_j (\tau_j + w(j, i))$ for $i \le n$, so a susceptible person is infected at the first contact that it gets from an infectious person. The numbers $w$ are positive with probability 1, and the population is finite, so the shortest sums exist and the method of Dijkstra finds them in the order of time. The later points of $\Pi_{j,i}$ come after $i$ is infected and change nothing. So the model uses only the first points $E_{j,i}$ of the processes. These are independent, with the exponential law of rate $\lambda/n$, and independent of the infectious times.

In a population of $n$ susceptible persons, one infectious person makes contacts at the total rate $n \cdot \lambda/n = \lambda$ for a mean time $E I$. So $R_0 = \lambda E I$ is the mean number of persons that it infects at the start. The rate per pair is $\lambda/n$ with the number $n$ of susceptible persons, not $n + m$. For a fixed $m$ the difference disappears as $n \to \infty$. In @sec:epst-final-size-clt, where $m/n$ has a positive limit, it changes the constants, so we keep $\lambda/n$ in the whole chapter.

## Thresholds and pressure

Sellke's idea is to give each susceptible person a fixed resistance and to let the infection build up a common pressure. Let $Q_1, \dots, Q_n$ have the exponential law of mean 1, and let $I_1, I_2, \dots$ have the law $L$, all independent. Let $Q_{(1)} < Q_{(2)} < \dots < Q_{(n)}$ be the thresholds in increasing order, which are distinct with probability 1, and let $Q_{(n+1)} = \infty$. Let $W_k = I_1 + \dots + I_k$. The **Sellke construction** builds an epidemic in the following steps.

1. The $m$ first infected persons are infected at time 0, with the infectious times $I_1, \dots, I_m$.
2. Suppose that $k$ persons of the $n$ are infected, at the times $0 < t_1 < \dots < t_k$, and that the $j$-th infected person, counted with the first $m$, has the infectious time $I_j$. Let $I_k(t)$ be the number of these $k + m$ persons that are infectious at time $t$, and let
$$ A_k(t) = \frac{\lambda}{n} \int_0^t I_k(u) \, du , \qquad A_k(\infty) = \frac{\lambda}{n} W_{k + m} . $$
3. If $Q_{(k+1)} \le A_k(\infty)$, then the person with the threshold $Q_{(k+1)}$ is infected at the time $t_{k+1} = \inf \{ t : A_k(t) \ge Q_{(k+1)} \}$ and gets the infectious time $I_{m+k+1}$. Otherwise the construction stops, with $T = k$.

The number $A(t) = A_T(t)$ is the pressure at time $t$. It is $\lambda/n$ times the total time that the infected persons have been infectious up to time $t$. A susceptible person is infected at the time when the pressure reaches its threshold, if this happens.

The times increase. The function $A_k$ is continuous and does not decrease, so $A_k(t_{k+1}) = Q_{(k+1)}$. The person infected at $t_k$ adds to the pressure only after $t_k$, so $A_k(t) = A_{k-1}(t)$ for $t \le t_k$. Hence $A_k(t_k) = Q_{(k)} < Q_{(k+1)}$, and $t_{k+1} > t_k$.

## The two models have the same law

An event of an epidemic is a time at which $S$ or $I$ changes. We number the infected persons in the order of infection, with the first $m$ persons first, and we give each event a type. The type says whether a person is infected, and which persons are removed. So an infection of a person with the infectious time 0 is one event, with a removal in its type, and persons with the same end of their infectious time are removed in one event. The event number 0 is at time 0, and its type is the set of the first $m$ persons with the infectious time 0.

::: theorem thm:epst-sellke (Sellke's construction) {lean="none: the proof conditions on the history of a process in continuous time, which has no Lean form in this handbook"}
Let the standard stochastic epidemic of @def:epst-standard and the Sellke construction have the same $n$, $m$, $\lambda$ and $L$. Then the two sequences of event times and event types have the same law. Hence the processes $(S(t), I(t))_{t \ge 0}$ of the two models have the same finite-dimensional laws, and their final sizes $T$ have the same law.
:::

The plan of the proof has four parts. We describe one random step that gives the next event from the history. One elementary fact about conditional laws makes the variables that the history has not used fresh. Both models follow the step, the standard epidemic by its exponential contact times and the Sellke construction by its exponential thresholds. An induction over the events ends the proof.

For $a \ge 0$ with $P(I > a) > 0$, let $\kappa_a$ be the law of $I - a$ given $I > a$, the law of the rest of an infectious time of age $a$.

::: proof
1\. The step. After $r$ events let $h_r$ be the list of the event times and types up to the event number $r$. From $h_r$ we read the time $t$ of the last event, the number $s$ of susceptible persons, the number $k$ of infectious persons, and their ages $a_1, \dots, a_k$, that is the times since their infection. If $k = 0$, nothing happens after $t$. If $k \ge 1$, take independent variables: $Z$ with the exponential law of rate $\lambda k s/n$ ($Z = \infty$ if $s = 0$), $R_j$ with the law $\kappa_{a_j}$ for $j \le k$, and $J$ with the law $L$. Let $\Delta = \min(Z, R_1, \dots, R_k)$. If $Z < \min_j R_j$, the next event is at $t + \Delta$, it is an infection, and the new person is removed at once if $J = 0$. Otherwise the next event is at $t + \Delta$, and it removes the persons with $R_j = \Delta$. As $Z$ has a density and is independent of the $R_j$, the case $Z = \min_j R_j$ has the probability 0. Let $K(h_r, \cdot)$ be the law of the next event that this step gives.

2\. Fresh variables. Let $Y$ be a random element, and let $U_1, \dots, U_p$ be independent variables, independent of $Y$, with the tails $G_v(x) = P(U_v > x)$. Let $a_v(Y) \ge 0$ be measurable functions of $Y$, and let $D = \{ Y \in B, \ U_v > a_v(Y) \text{ for all } v \}$ with $P(D) > 0$. For $B' \subset B$ and $x_v \ge 0$, the independence gives
$$ P\big( Y \in B', \ U_v - a_v(Y) > x_v \ \forall v \big) = E\Big[ 1_{B'}(Y) \prod_v G_v(a_v(Y)) \prod_v \frac{G_v(a_v(Y) + x_v)}{G_v(a_v(Y))} \Big] . $$
So given $D$ and $Y$, the variables $U_v - a_v(Y)$ are independent, and $U_v - a_v(Y)$ has the law of $U_v - a$ given $U_v > a$, at $a = a_v(Y)$. For an exponential $U_v$ of rate $c$ this is again the exponential law of rate $c$ (@thm:exponential-memoryless).

3\. The standard epidemic follows the step. It uses only the first points $E_{j,i}$. Fix $r$, and fix which persons are susceptible, infectious and removed after the event number $r$. Let $U$ be the family of the $E_{j,i}$ with $j$ infectious and $i$ susceptible, and of the $I^{(j)}$ with $j$ infectious. Let $Y$ be the family of all other variables. If $i$ is still susceptible at $t$ and $j$ is infectious, then $E_{j,i} > a_j$, since otherwise $j$ meets $i$ at $\tau_j + E_{j,i} \le t$, while $j$ is infectious. Also $I^{(j)} > a_j$. A change of a variable of $U$ above its level changes no event up to time $t$. So on the fixed pattern, $h_r$ is a function of $Y$, and the event has the form $D$ of part 2, with the levels $a_j$. By part 2, given $h_r$, the numbers $E_{j,i} - a_j$ are independent exponential variables of rate $\lambda/n$, and the numbers $R_j = I^{(j)} - a_j$ have the laws $\kappa_{a_j}$, all independent. Let $Z$ be the smallest of the $k s$ numbers $E_{j,i} - a_j$. It has the exponential law of rate $\lambda k s/n$. If $Z < \min_j R_j$, the pair $(j, i)$ where the minimum is taken has $E_{j,i} - a_j < R_j$, so $j$ meets $i$ at $t + Z$ while $j$ is infectious, and $i$ is infected then. If $\min_j R_j < Z$, no susceptible person is met before $t + \min_j R_j$, and the persons with $R_j = \min_j R_j$ are removed then. The infectious times $I^{(i)}$ of the susceptible persons belong to $Y$, but $h_r$, the event $D$ and the family $U$ do not depend on them. So given $h_r$ they are independent of the numbers $E_{j,i} - a_j$ and $R_j$, which choose the new person, and they have the law $L$. Hence the infectious time of the new person has the law $L$. So the next event has the law $K(h_r, \cdot)$.

4\. The Sellke construction follows the step. Let $\alpha = A(t)$. After the event number $r$, the infected persons are those with a threshold at most $\alpha$, and the $s$ susceptible persons have thresholds above $\alpha$. Let $U$ be the family of the thresholds of the susceptible persons, with the level $\alpha$, and of the $I_j$ of the infectious persons, with the levels $a_j$, and let $Y$ be all other variables. As in part 3, $h_r$ is a function of $Y$ on the fixed pattern. By part 2, given $h_r$, the numbers $Q_i - \alpha$ of the susceptible persons are independent and exponential of rate 1, and the rests $R_j$ have the laws $\kappa_{a_j}$. Until the next event the pressure grows at the rate $\lambda k/n$. So it reaches the next threshold after the time $(n/(\lambda k)) \min_i (Q_i - \alpha)$. The smallest of $s$ independent exponential variables of rate 1 is exponential of rate $s$, so this time is exponential of rate $\lambda k s/n$. If it comes before $\min_j R_j$, the event is an infection, and the new person gets the next unused variable of the sequence $I_1, I_2, \dots$. It has the law $L$ by the argument of part 3, since $h_r$, $D$ and $U$ do not depend on it. Otherwise the event is a removal. So the next event has the law $K(h_r, \cdot)$.

5\. Induction. The event number 0 has the same law in both models, since its type is the set of $j \le m$ with an infectious time 0. By parts 3 and 4, for each $r$ the law of the event number $r + 1$ given $h_r$ is $K(h_r, \cdot)$ in both models. So by induction over $r$ the lists $h_r$ have the same law in both models. There are at most $n$ infections and at most $n + m$ removals, so after at most $2n + m$ events $k = 0$, and nothing happens. So the whole sequences of events have the same law. Finally $S(t)$ is $n$ minus the number of infections up to time $t$, and $T$ is the number of infections. Also $I(t)$ is $m$ plus the number of infections minus the number of removals up to time $t$. These are functions of the sequence of events, which proves the rest.
:::

Part 1 of the proof shows more for an exponential law $L$ of rate $\gamma$. Then every $\kappa_a$ is exponential of rate $\gamma$, and $\min_j R_j$ is exponential of rate $\gamma k$, so the step depends only on $s$ and $k$. So $(S, I)$ is the Markov chain that jumps from $(s, k)$ to $(s - 1, k + 1)$ at the rate $\lambda s k/n$ and to $(s, k - 1)$ at the rate $\gamma k$. It is the minimal chain of @def:ctq-minimal-chain with these rates, and @alg:ctq-gillespie simulates it. @sec:epst-kurtz compares this chain with the equations of Chapter 4.

## The final size from the thresholds

::: corollary cor:epst-final-index (The final size from the thresholds) {lean="none: the statement is a consequence of the theorem on continuous-time processes, which has no Lean form in this handbook"}
Let $Q_{(1)} < \dots < Q_{(n)}$ be the ordered values of $n$ independent exponential variables of mean 1, let $Q_{(n+1)} = \infty$, and let $I_1, I_2, \dots$ be independent of them, with the law $L$. Let $W_k = I_1 + \dots + I_k$. The final size $T$ of the standard epidemic has the law of
$$ T' = \min \Big\{ k \ge 0 : Q_{(k+1)} > \frac{\lambda}{n} W_{k+m} \Big\} . $$
In the Sellke construction $T = T'$, the infected persons are those with the $T$ smallest thresholds, and the final pressure is $A(\infty) = (\lambda/n) W_{T + m}$.
:::

::: proof
In the Sellke construction the infection number $k + 1$ happens if and only if $Q_{(k+1)} \le A_k(\infty) = (\lambda/n) W_{k+m}$, and the construction stops at the first $k$ for which this fails. As $Q_{(n+1)} = \infty$, it stops at the latest at $k = n$. So $T = T'$, and the infected persons have the thresholds $Q_{(1)}, \dots, Q_{(T)}$. The final pressure is $A_T(\infty) = (\lambda/n) W_{T+m}$. By @thm:epst-sellke, $T$ has the same law in the standard epidemic.
:::

The corollary has three consequences. First, the final size depends on the infectious times only through the sums $W_k$. The order in which people are infected and the course of the epidemic in time do not matter. Second, if each infected person has a latent time before it becomes infectious, the sums $W_k$ and so the law of $T$ do not change, as @exr:epst-latent shows. Third, a change of $\lambda$ to $\lambda/c$ and of every infectious time to $c$ times its value, for a number $c > 0$, does not change $T$. The final size depends on $\lambda$ and $L$ only through the law of $\lambda I$.

::: example ex:epst-sellke-six (Six susceptible persons)
Let $n = 6$, $m = 1$ and $\lambda = 1.5$, so $\lambda/n = 0.25$. Suppose that the ordered thresholds are $0.12$, $0.25$, $0.61$, $1.05$, $1.60$ and $2.30$. The infectious times are $1.2$ for the first person and $0.8$, $2.0$, $0.5$, $0.9$ for the next ones, in the order of infection. The pressures $A_k(\infty) = 0.25 \, W_{k+1}$ and the test of the rule are:

| $k$ | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| $W_{k+1}$ | 1.2 | 2.0 | 4.0 | 4.5 | 5.4 |
| $A_k(\infty)$ | 0.30 | 0.50 | 1.00 | 1.125 | 1.35 |
| $Q_{(k+1)}$ | 0.12 | 0.25 | 0.61 | 1.05 | 1.60 |
| infection | yes | yes | yes | yes | no |

So $T = 4$, and the persons with the thresholds $1.60$ and $2.30$ escape. The times need more work. The pressure grows at the rate $0.25$ times the number of infectious persons. It reaches $0.12$ at $t_1 = 0.48$ and $0.25$ at $t_2 = 0.74$. At time $1.2$ the first person recovers, with the pressure $0.595$, so $0.61$ is reached at $t_3 = 1.23$. The pressure then reaches $1.05$ at $t_4 = 2.44$. The last infectious person recovers at $3.34$, with the final pressure $1.35$. The table gave $T$ without these times.
:::

@fig:epst-sellke draws the table. The final size is the first place where a threshold lies above the staircase of the pressure.

::: figure fig:epst-sellke {fig=c23-epst-sellke width=0.7}
The pressure $A_k(\infty)$ as a staircase and the thresholds $Q_{(k+1)}$ as dots, for @ex:epst-sellke-six. The dots for $k = 0, \dots, 3$ lie below the staircase. At $k = 4$ the dot $1.60$ lies above the step $1.35$, so $T = 4$.
:::

The program of @sec:epst-opening uses the corollary. It sorts $n$ thresholds, adds the infectious times one by one, and stops at the first threshold above the pressure.

```go file=examples/C23/stochastic/stochastic.go region=sellke
// FinalSize runs Sellke's construction once. There are n susceptible and m infected persons
// at the start, and the rate per pair is lambda/n. It returns the number of the n susceptible
// persons who are infected in the end.
func FinalSize(n, m int, lambda float64, law Law, r *rand.Rand) int {
    q := make([]float64, n) // the thresholds, in increasing order
    for i := range q {
        q[i] = r.ExpFloat64()
    }
    sort.Float64s(q)
    sum := 0.0 // the sum of the infectious times of the first k+m infected persons
    for j := 0; j < m; j++ {
        sum += law.Draw(r)
    }
    k := 0
    for k < n && q[k] <= lambda/float64(n)*sum {
        sum += law.Draw(r)
        k++
    }
    return k
}
```

Sorting costs of the order of $n \ln n$ steps, and the loop costs at most $n$ steps. The town of 1 000 people takes a few microseconds per run. A direct run of @def:epst-standard follows each contact and needs of the order of $n T$ steps. The package has such a function, `Direct`, and its tests compare the two with $10^5$ runs each.

::: pitfall pit:epst-mixing (Thresholds need uniform mixing)
The construction works because every susceptible person feels the same pressure, which holds since every pair has the same rate $\lambda/n$. In a town of households, or on a network, different persons feel different pressures, and one staircase for all is wrong. Chapter 6 treats epidemics on networks by other means.
:::

::: check chk:epst-sellke
1. In @ex:epst-sellke-six, what is the smallest value of the fifth infectious time, now $0.9$, for which a fifth person is infected?
2. Why are the infection times $t_1 < t_2 < \dots$ of the Sellke construction strictly increasing?
3. Why does the law of $T$ not change if $\lambda$ is halved and every infectious time is doubled?
:::
