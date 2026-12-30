---
title: Exclusion on few resources
---

Gause fed his two species of *Paramecium* on one food, the bacterium *Bacillus pyocyaneus* [@gause1934, page 97]. Suppose that three species share two foods instead. Can all three live on at constant sizes? Each species needs the foods at a level at which its births balance its deaths. With three species these are three conditions on two numbers, and in general three conditions on two numbers have no common solution. This section turns that count into a theorem.

## The model of consumers and resources

Let $n$ species with the sizes $x_1, \dots, x_n$ live on $k$ resources with the levels $R_1(t), \dots, R_k(t)$. Species $i$ turns a unit of resource $j$ into new individuals at the rate $b_{ij} \ge 0$, and it dies at the rate $m_i > 0$:
$$ x_i' = x_i \Big( \sum_{j=1}^{k} b_{ij} R_j(t) - m_i \Big) , \qquad i = 1, \dots, n . $$ {#eq:lvco-resources}
Here $B = (b_{ij})$ is an $n \times k$ matrix, and $\mathbf{m} = (m_1, \dots, m_n)$. We make no assumption on how the resources change, except that $R_j$ is continuous. They can be fed in, used up, or depend on the consumers in any way. In vector form the bracket is $(B\mathbf{R}(t) - \mathbf{m})_i$.

::: theorem thm:lvco-exclusion (Fewer resources than species) {lean="none: Mathlib has the logarithm and linear algebra, but no statement about these systems"}
Let $B$ be a real $n \times k$ matrix, let $\mathbf{m} \in \mathbb{R}^n$, and let $\mathbf{R} \colon [0, \infty) \to \mathbb{R}^k$ be continuous. Let $\mathbf{x} \colon [0, \infty) \to \mathbb{R}^n$ be differentiable, let it solve @eq:lvco-resources, and let $x_i(0) > 0$ for all $i$. Suppose that $\mathbf{x}$ is bounded: $x_i(t) \le M$ for all $i$ and $t$. If $\mathbf{m}$ is not in the column space of $B$, then there is a vector $\mathbf{c}$ with $\mathbf{c}^{\mathsf T} B = \mathbf{0}$ and $\mathbf{c}^{\mathsf T} \mathbf{m} > 0$, and
$$ \min \{ x_i(t) : c_i > 0 \} \to 0 \qquad \text{as } t \to \infty . $$
In particular $\min_i x_i(t) \to 0$.
:::

::: proof
Step 1. The vector $\mathbf{c}$. The column space $U$ of $B$ is a subspace of $\mathbb{R}^n$, and $\mathbf{m} \notin U$. Let $\mathbf{c} = \mathbf{m} - \mathbf{u}$, where $\mathbf{u}$ is the orthogonal projection of $\mathbf{m}$ onto $U$. Then $\mathbf{c} \ne \mathbf{0}$ and $\mathbf{c}$ is orthogonal to $U$, so $\mathbf{c}^{\mathsf T} B = \mathbf{0}$. Also $\mathbf{c}^{\mathsf T} \mathbf{m} = \mathbf{c}^{\mathsf T} \mathbf{c} + \mathbf{c}^{\mathsf T} \mathbf{u} = \lvert \mathbf{c} \rvert^2 > 0$.

Step 2. The sizes stay positive. Put $g_i(t) = (B \mathbf{R}(t) - \mathbf{m})_i$, a continuous function. The derivative of $x_i(t) \exp \big( -\int_0^t g_i \big)$ is $0$, so $x_i(t) = x_i(0) \exp \big( \int_0^t g_i \big) > 0$.

Step 3. A sum of logarithms falls at a constant rate. Put $L(t) = \sum_i c_i \ln x_i(t)$. Then
$$ L'(t) = \sum_i c_i \frac{x_i'}{x_i} = \mathbf{c}^{\mathsf T} \big( B \mathbf{R}(t) - \mathbf{m} \big) = - \mathbf{c}^{\mathsf T} \mathbf{m} , $$
so $L(t) = L(0) - (\mathbf{c}^{\mathsf T} \mathbf{m}) t \to -\infty$.

Step 4. The conclusion. Let $I_+ = \{ i : c_i > 0 \}$ and $I_- = \{ i : c_i < 0 \}$. For $i \in I_-$ we have $c_i \ln x_i \ge c_i \ln M$, since $\ln x_i \le \ln M$. If $I_+$ were empty, $L$ would be bounded below by $\sum_i c_i \ln M$, which is false. So $I_+$ is not empty, and
$$ \sum_{i \in I_+} c_i \ln x_i(t) = L(t) - \sum_{i \in I_-} c_i \ln x_i(t) \le L(t) - \sum_{i \in I_-} c_i \ln M \to -\infty . $$
Each term on the left is at most $c_i \ln M$. So the smallest of the $x_i(t)$ with $i \in I_+$ tends to $0$.
:::

If $k < n$, the column space of $B$ has dimension at most $k < n$, so it is a proper subspace of $\mathbb{R}^n$. Then the theorem applies to every $\mathbf{m}$ outside this subspace, and a subspace of lower dimension has volume $0$. So with fewer resources than species, a bounded community of this form loses a species for almost every choice of the death rates. This is the principle of **competitive exclusion** in the form of a theorem. The theorem does not say which species goes, and it does not say that one fixed species tends to $0$. Only the smallest of the sizes $x_i$ with $c_i > 0$ does.

::: example ex:lvco-three-on-two (Three species on two resources)
Let species 1 eat only resource 1, species 2 only resource 2, and species 3 both, with
$$ B = \begin{pmatrix} 1 & 0 \\ 0 & 1 \\ 1 & 1 \end{pmatrix} , \qquad \mathbf{m} = \begin{pmatrix} 1 \\ 1 \\ 1.5 \end{pmatrix} . $$
These numbers are invented. A steady state of all three would need $R_1 = 1$, $R_2 = 1$ and $R_1 + R_2 = 1.5$, which is false. The vector $\mathbf{c} = (1, 1, -1)$ has $\mathbf{c}^{\mathsf T} B = (1 - 1, 1 - 1) = \mathbf{0}$ and $\mathbf{c}^{\mathsf T} \mathbf{m} = 0.5$, so
$$ \frac{d}{dt} \ln \frac{x_1 x_2}{x_3} = -0.5 , \qquad \frac{x_1(t) x_2(t)}{x_3(t)} = \frac{x_1(0) x_2(0)}{x_3(0)} e^{-t/2} . $$
This holds whatever the resources do. If the three sizes stay bounded, then $\min(x_1, x_2) \to 0$. @fig:lvco-resources shows the three lines on which each species breaks even. Each pair of lines meets, at $(1, 1)$, $(0.5, 1)$ and $(1, 0.5)$, but no point lies on all three.
:::

::: figure fig:lvco-resources {fig=c23-lvco-resources width=0.6}
The plane of the two resource levels $R_1$ and $R_2$ in @ex:lvco-three-on-two. Species $i$ breaks even on the line $(B\mathbf{R})_i = m_i$, which is normal to its row $\mathbf{b}_i$ of $B$, drawn as an arrow. The three lines $R_1 = 1$, $R_2 = 1$ and $R_1 + R_2 = 1.5$ meet in pairs, but they have no common point.
:::

## One resource

On one resource the count is $n$ conditions on one number. Each species has its own level of the resource at which it breaks even, and the species with the lowest level wins.

::: theorem thm:lvco-one-resource (The lowest break-even level wins) {lean="none: Mathlib has the logarithm, but no statement about these systems"}
Let $k = 1$ in @eq:lvco-resources, so that $x_i' = x_i (b_i R(t) - m_i)$ with $b_i > 0$, $m_i > 0$ and $R$ continuous. Let $x_i(0) > 0$ for all $i$. Call $m_i / b_i$ the **break-even level** of species $i$, and suppose that
$$ \frac{m_1}{b_1} < \frac{m_i}{b_i} \qquad \text{for } i = 2, \dots, n . $$
If $x_1$ is bounded above for $t \ge 0$, then $x_i(t) \to 0$ for every $i \ge 2$, and
$$ x_i(t) \le C_i \exp \Big( -b_i \Big( \frac{m_i}{b_i} - \frac{m_1}{b_1} \Big) t \Big) $$
with a constant $C_i$.
:::

::: proof
As in Step 2 of the proof of @thm:lvco-exclusion, all sizes stay positive. Fix $i \ge 2$ and put $\delta_i = m_i/b_i - m_1/b_1 > 0$. Then
$$ \frac{d}{dt} \Big( \frac{\ln x_i}{b_i} - \frac{\ln x_1}{b_1} \Big) = \Big( R - \frac{m_i}{b_i} \Big) - \Big( R - \frac{m_1}{b_1} \Big) = -\delta_i . $$
Let $x_1(t) \le M$. Integration gives
$$ \frac{\ln x_i(t)}{b_i} = \frac{\ln x_i(0)}{b_i} - \frac{\ln x_1(0)}{b_1} + \frac{\ln x_1(t)}{b_1} - \delta_i t \le \frac{\ln x_i(0)}{b_i} - \frac{\ln x_1(0)}{b_1} + \frac{\ln M}{b_1} - \delta_i t . $$
Multiply by $b_i$ and take the exponential. This is the bound, and it tends to $0$.
:::

The level $m_i / b_i$ is the resource level at which species $i$ neither grows nor declines. The winner can hold the resource at a level at which every other species declines. Ecologists often write $R^*$ for this level. Note that the theorem needs no equation for $R$: it holds in a lake with seasons as well as in a steady flask.

::: example ex:lvco-chemostat (A chemostat with two species)
A chemostat is a vessel into which fresh medium flows at the rate $q$, and from which the mixture flows out at the same rate. Take the supply level $1$ of the resource, and two species with the uptake rates $b_1 = 5$ and $b_2 = 2$. In units in which one unit of resource makes one unit of a species, and with $q = 1$,
$$ R' = q(1 - R) - R(b_1 x_1 + b_2 x_2) , \qquad x_i' = x_i (b_i R - q) . $$
These numbers are invented. Each species dies at the rate $m_i = q = 1$, since it flows out. The break-even levels are $1/5 = 0.2$ and $1/2 = 0.5$. The sum $\Sigma = R + x_1 + x_2$ has $\Sigma' = q(1 - \Sigma)$, so $\Sigma(t) = 1 + (\Sigma(0) - 1) e^{-qt}$ is bounded. The sizes $x_i$ stay positive, and $R$ stays $\ge 0$, since $R' = q > 0$ where $R = 0$. So $x_1 \le \Sigma$ is bounded too. By @thm:lvco-one-resource species 2 dies out at the rate $b_2 (0.5 - 0.2) = 0.6$. From $(R, x_1, x_2) = (1, 0.01, 0.01)$ the program gives these values.

| $t$ | $R$ | $x_1$ | $x_2$ |
| --- | --- | --- | --- |
| $5$ | $0.20046$ | $0.7968$ | $2.8685 \cdot 10^{-3}$ |
| $10$ | $0.20002$ | $0.79983$ | $1.4303 \cdot 10^{-4}$ |
| $20$ | $0.2$ | $0.8$ | $3.5457 \cdot 10^{-7}$ |
| $40$ | $0.2$ | $0.8$ | $2.1786 \cdot 10^{-12}$ |

From $t = 20$ to $t = 40$ the size $x_2$ falls by the factor $6.14 \cdot 10^{-6}$, and $e^{-0.6 \cdot 20} = 6.14 \cdot 10^{-6}$. The resource settles at the break-even level $0.2$ of the winner, and $x_1$ takes the rest of the supply, $0.8$.

```go file=examples/C23/competition/chemostat.go region=chemostat
// Chemostat returns the field of the chemostat with the dilution rate q, the supply level 1
// and two species with the uptake rates b1 and b2, that is R' = q(1 - R) - R (b1 x1 + b2 x2)
// and x_i' = x_i (b_i R - q).
// The state is (R, x1, x2). The break-even level of species i is q/b_i.
func Chemostat(q, b1, b2 float64) Field {
    return func(z, dz []float64) {
        r, x1, x2 := z[0], z[1], z[2]
        dz[0] = q*(1-r) - r*(b1*x1+b2*x2)
        dz[1] = x1 * (b1*r - q)
        dz[2] = x2 * (b2*r - q)
    }
}
```
:::

::: pitfall pit:lvco-saturation (A growth law that saturates)
The theorems of this section need a growth rate that is linear in the resources. Hsu, Hubbell and Waltman study two predators on one prey that grows logistically, where each predator eats with a rate that saturates as the prey grows. The abstract of their paper reports: "Coexistence for the predators also appears possible for a wide range of parameters" [@hsuhubbellwaltman1978]. So with a saturating rate we cannot expect the conclusion of @thm:lvco-one-resource. Its proof breaks at the first displayed identity, since $x_i'/x_i$ is no longer $b_i R - m_i$.
:::

::: check chk:lvco-exclusion
1. Four species live on two resources. Is the vector $\mathbf{m}$ of their death rates in the column space of $B$ for almost every choice of $\mathbf{m}$?
2. Two species on one resource have $b_1 = 3$, $m_1 = 0.6$ and $b_2 = 1$, $m_2 = 0.3$. Which one wins, and at what rate does the loser decline?
3. In @ex:lvco-three-on-two, suppose that $x_1$ and $x_2$ tend to $0.4$ and $0.3$. What happens to $x_3$?
:::
