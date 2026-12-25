---
title: Conductance and Cheeger's inequality
---

Picture two large rooms joined by a narrow door. A visitor who walks at random stays long in the first room, not because the room is large, but because the door is narrow. This section measures the width of the door.

::: definition def:mixt-conductance (Conductance of a chain)
Let $P$ be irreducible with the stationary law $\pi$. For $A, B \subseteq S$ let
$$ Q(A, B) = \sum_{x \in A} \sum_{y \in B} \pi(x) P(x, y) $$
be the flow from $A$ to $B$, and for $A \ne \emptyset$ let $\Phi(A) = \frac{Q(A, A^c)}{\pi(A)}$. The **conductance of a chain** is
$$ \Phi_* = \min \Big\{ \Phi(A) : A \subseteq S , \ 0 < \pi(A) \le \tfrac12 \Big\} . $$
:::

::: lean def:mixt-conductance
:::

So $Q(A, B)$ is the probability that a stationary chain is in $A$ at the time $0$ and in $B$ at the time $1$. The number $\Phi(A)$ is the probability to leave $A$ in one step from a stationary start in $A$. Irreducibility gives $\Phi_* > 0$. Also $Q(A, A^c) = Q(A^c, A)$, also without reversibility: both are $\pi(A) - Q(A, A)$, because $Q(S, A) = \pi(A) = Q(A, S)$. A set with a small $\Phi(A)$ is a bottleneck, and $\Phi_*$ is also called the bottleneck ratio of the chain.

The definition uses only the flow between different states, so the lazy version of $P$ has half the conductance of $P$.

::: proposition prop:mixt-bottleneck (The bottleneck bound)
Let $P$ be irreducible, reversible or not. For each $A$ with $0 < \pi(A) \le \frac12$ and each $t \ge 0$ we have $d(t) \ge \frac12 - t \, \Phi(A)$. So
$$ t_{\mathrm{mix}}(\tfrac14) \ge \frac{1}{4 \Phi(A)} , \qquad \text{and in particular} \qquad t_{\mathrm{mix}}(\tfrac14) \ge \frac{1}{4 \Phi_*} . $$
:::

::: proof
Start the chain with the law $\mu(x) = \pi(x) \mathbf{1}_A(x)/\pi(A)$. As $\mu \le \pi/\pi(A)$, also $\mu P^r \le \pi P^r/\pi(A) = \pi/\pi(A)$ for each $r$. If the chain is outside $A$ at the time $t$, then it left $A$ at some step $r + 1 \le t$. So
$$ \mu P^t(A^c) \le \sum_{r = 0}^{t - 1} \sum_{x \in A} \mu P^r(x) P(x, A^c) \le t \, \frac{Q(A, A^c)}{\pi(A)} = t \, \Phi(A) . $$
Since $\pi(A^c) \ge \frac12$, we get $d_{TV}(\mu P^t, \pi) \ge \pi(A^c) - \mu P^t(A^c) \ge \frac12 - t \Phi(A)$. The law $\mu P^t$ is a mean of the laws $P^t(x, \cdot)$, so its distance to $\pi$ is at most $d(t)$. If $d(t) \le \frac14$, then $t \Phi(A) \ge \frac14$.
:::

::: lean prop:mixt-bottleneck
:::

The proposition needs one good set, not the best one. It is the usual way to prove that a chain is slow.

::: example ex:mixt-dumbbell (Two cliques and an edge)
Join two complete graphs with 8 vertices each by one edge, and take the lazy walk (@fig:mixt-dumbbell). The graph has 57 edges, so the degrees add up to 114, and $\pi(x) = \deg(x)/114$. For each edge between $x$ and $y$ the flow from $x$ to $y$ is $\frac{1}{2 \cdot 114}$. Let $A$ be one of the cliques. Then $\pi(A) = \frac12$, one edge leaves $A$, and
$$ \Phi(A) = \frac{1/228}{1/2} = \frac{1}{114} . $$
@exr:mixt-cliques shows that no set is better, so $\Phi_* = \frac{1}{114}$. The proposition gives $t_{\mathrm{mix}}(\frac14) \ge 28.5$, and the true value is 50. The complete graph on 16 vertices has the same number of states, and its lazy walk has $t_{\mathrm{mix}}(\frac14) = 2$.
:::

::: figure fig:mixt-dumbbell {fig=p4-mixt-dumbbell width=1.0}
Two complete graphs with 8 vertices, joined by one edge. The shaded set $A$ carries half of the stationary mass, and only the orange edge leads out of it. Its flow is $\frac{1}{228}$ of the total mass in each step.
:::

::: algorithm alg:mixt-conductance (The conductance by search)
The function tries all sets of states, each given by the bits of a number. The work doubles with each further state, so this serves for about 20 states.

```go file=examples/P4/mixing/mixing.go region=conductance
// Conductance returns the smallest Q(A, not A) / pi(A) over the sets A with 0 < pi(A) <= 1/2, and a set where it is
// attained. Bit x of the set says whether x is in A. The work grows like 2^n, so n should be at most about 20.
func Conductance(P Matrix, pi []float64) (phi float64, set uint) {
    n := len(P)
    phi = math.Inf(1)
    for A := uint(1); A < 1<<n; A++ {
        mass, flow := 0.0, 0.0
        for x := range n {
            if A>>x&1 == 0 {
                continue
            }
            mass += pi[x]
            for y := range n {
                if A>>y&1 == 0 {
                    flow += pi[x] * P[x][y]
                }
            }
        }
        if mass <= 0.5+1e-12 && flow/mass < phi {
            phi, set = flow/mass, A
        }
    }
    return phi, set
}
```
:::

::: lean alg:mixt-conductance
:::

For larger chains a search is hopeless, and one relies on the next theorem or on a guess of a good set. For the lazy walk on $\{0, 1\}^3$ the program finds $\Phi_* = \frac16$, with a face of the cube as the best set.

## Cheeger's inequality

A small gap and a bottleneck are two signs of a slow chain. For reversible chains they always come together. This is the **Cheeger inequality for chains**. The link is a formula for the gap as a minimum. For $f : S \to \mathbb{R}$ let
$$ \mathcal{E}(f) = \langle (I - P) f, f \rangle_\pi = \frac12 \sum_{x, y} \pi(x) P(x, y) (f(x) - f(y))^2 . $$ {#eq:mixt-dirichlet}
To see the second form, expand the square. The terms with $f(x)^2$ and with $f(y)^2$ add up to $\langle f, f \rangle_\pi$ each, the latter by stationarity. In the basis of @eq:mixt-eigenbasis we have $\mathcal{E}(f) = \sum_j (1 - \lambda_j) \langle f, f_j \rangle_\pi^2$. So
$$ \mathcal{E}(f) \ge \gamma \, \langle f, f \rangle_\pi \quad \text{if } \pi(f) = 0 , \qquad \text{with equality for } f = f_2 . $$ {#eq:mixt-gap-minimum}

::: theorem thm:mixt-cheeger (Cheeger inequality for chains) {lean="none: Cheeger's inequality needs an eigenvector and a long argument over level sets, which are not in Lean yet"}
Let $P$ be irreducible and reversible. Then
$$ \frac{\Phi_*^2}{2} \le \gamma \le 2 \Phi_* . $$
:::

::: proof
Plan: the indicator function of a set, put into @eq:mixt-gap-minimum, gives the upper bound. For the lower bound we cut the eigenfunction $f_2$ at each level, and one of the level sets must have a small flow.

*Upper bound.* Let $0 < \pi(A) \le \frac12$ and $f = \mathbf{1}_A - \pi(A)$. Then $\pi(f) = 0$ and $\langle f, f \rangle_\pi = \pi(A) \pi(A^c)$. Only pairs with one state in $A$ count in @eq:mixt-dirichlet, so $\mathcal{E}(f) = Q(A, A^c)$. By @eq:mixt-gap-minimum, $\gamma \le \frac{Q(A, A^c)}{\pi(A) \pi(A^c)} \le 2 \Phi(A)$.

*Lower bound, step 1: a function on a small set.* Let $f = f_2$, with the sign chosen such that $\pi(f > 0) \le \frac12$. Let $g = f^+$. As $\pi(f) = 0$ and $f \ne 0$, $g$ is not zero. Since $g \ge f$ and $P$ has nonnegative entries, $Pg \ge Pf$. So where $f(x) > 0$, we have $(I - P) g(x) \le (I - P) f(x) = \gamma g(x)$. Multiply by $\pi(x) g(x)$ and sum. The states with $g(x) = 0$ add nothing, so
$$ \mathcal{E}(g) \le \gamma \, \langle g, g \rangle_\pi . $$ {#eq:mixt-cheeger-step}

*Step 2: level sets.* For $u > 0$ let $A_u = \{ x : g(x)^2 > u \}$. If $A_u$ is not empty, then $\pi(A_u) \le \frac12$, so $\Phi_* \pi(A_u) \le Q(A_u, A_u^c)$. Integrate over $u$. The integral of $\mathbf{1}_{\{g(x)^2 > u\}}$ is $g(x)^2$, and the integral of $\mathbf{1}_{\{g(x)^2 > u \ge g(y)^2\}}$ is $(g(x)^2 - g(y)^2)^+$. So
$$ \Phi_* \langle g, g \rangle_\pi \le \sum_{x, y} \pi(x) P(x, y) \big( g(x)^2 - g(y)^2 \big)^+ = \frac12 \sum_{x, y} \pi(x) P(x, y) \, |g(x)^2 - g(y)^2| , $$ {#eq:mixt-levels-sum}
by detailed balance.

*Step 3: the Cauchy-Schwarz inequality.* Write $|g(x)^2 - g(y)^2| = |g(x) - g(y)| \, (g(x) + g(y))$. The right side of @eq:mixt-levels-sum is at most the square root of the product of $\mathcal{E}(g)$ and
$$ \frac12 \sum_{x, y} \pi(x) P(x, y) (g(x) + g(y))^2 = \langle g, g \rangle_\pi + \langle Pg, g \rangle_\pi = 2 \langle g, g \rangle_\pi - \mathcal{E}(g) \le 2 \langle g, g \rangle_\pi . $$
So $\Phi_*^2 \langle g, g \rangle_\pi^2 \le 2 \, \mathcal{E}(g) \langle g, g \rangle_\pi \le 2 \gamma \, \langle g, g \rangle_\pi^2$, by @eq:mixt-cheeger-step.
:::

The theorem is about $\gamma$, not $\gamma_*$, and it needs no laziness. For the mixing time we need $\gamma_*$. So for a lazy reversible chain, and not in general, it combines with @thm:mixt-spectral-bounds to
$$ t_{\mathrm{mix}}(\varepsilon) \le \Big\lceil \frac{2}{\Phi_*^2} \log \frac{1}{\varepsilon \, \pi_{\min}} \Big\rceil . $$ {#eq:mixt-cheeger-mixing}

Each side of the inequality is of the right order for some chains.

- The lazy walk on $\{0, 1\}^n$ has $\gamma = \frac1n$. Half of the cube, the set $x_1 = 0$, has $\Phi(A) = \frac{1}{2n}$, and the theorem says $\Phi_* \ge \frac \gamma2 = \frac{1}{2n}$. So $\gamma = 2 \Phi_*$.
- The lazy walk on the cycle with an even number $n$ of states has $\Phi_* = \frac1n$. At least two edges leave each nonempty proper subset, each with the flow $\frac{1}{4n}$, and half of the cycle has exactly two. The gap is at most $\frac{\pi^2}{n^2}$, of the order of $\Phi_*^2$ and not of $\Phi_*$.
- The two cliques of @ex:mixt-dumbbell have $\gamma \approx 0.0144$, between $\frac12 \Phi_*^2 \approx 3.85 \cdot 10^{-5}$ and $2 \Phi_* \approx 0.0175$.

## A sampler that gets stuck

The Metropolis algorithm of P1 (@alg:metropolis, @thm:metropolis-stationary) gives for each law $\pi$ on a finite set a chain with the stationary law $\pi$. It is used where $\pi$ is easy to compute up to a factor and hard to sample. The theorem promises the right law in the limit. The conductance says how long the limit can take.

::: example ex:mixt-two-modes (A target with two modes)
Let $S = \{0, \ldots, 30\}$ and
$$ \pi(x) \propto \exp\Big( - 6 \Big( \frac{(x - 15)^2 - 64}{64} \Big)^2 \Big) . $$
This law has two equal modes at $7$ and $23$, and $\pi(15) = e^{-6} \pi(7)$. The proposal steps up or down with probability $\frac12$ each (@fig:mixt-metropolis). To get from one mode to the other the chain must pass the states near $15$. For $A = \{0, \ldots, 14\}$ we have $\pi(A) \approx 0.4998$ and only one way out, so
$$ \Phi(A) = \frac{\pi(14) P(14, 15)}{\pi(A)} \approx 4.115 \cdot 10^{-4} , \qquad t_{\mathrm{mix}}(\tfrac14) \ge \frac{1}{4 \Phi(A)} \approx 607.5 . $$
The program finds $\gamma \approx 1.574 \cdot 10^{-4}$. The smallest eigenvalue is about $-0.697$, so $\gamma_* = \gamma$ and $t_{\mathrm{rel}} \approx 6352$. By @thm:mixt-spectral-bounds the mixing time is at least 4403. The powers of the $31 \times 31$ matrix give $t_{\mathrm{mix}}(\frac14) = 4432$.
:::

::: figure fig:mixt-metropolis {fig=p4-mixt-metropolis width=1.0 panels=2}
The Metropolis chain of @ex:mixt-two-modes. In (a) the dashed line is the bottleneck between $14$ and $15$. In (b) a path from $7$, simulated with a fixed seed, first reaches the other mode $23$ after 4992 steps. It is back at $7$ after 14641 steps.
:::

Look at the first 4000 steps of the path. The chain moves all the time, and nothing in the output shows that half of the target is missing. A user who does not know $\pi$ would report one mode. If the constant $6$ in the target grows, then $\Phi(A)$ falls exponentially, and the mixing time grows at least exponentially (@exr:mixt-depth). For this reason much work on sampling is the search for proposals that jump over a bottleneck.

::: pitfall pit:mixt-conductance-local (Fast inside is not fast)
Keep the chain of the example in $A = \{0, \ldots, 14\}$ by a rejection of the step to $15$. Then its mixing time is 20, against 4432 for the full chain. Statistics from one long run in one mode measure this speed and not the mixing time. Runs from different starts can show the problem, but only if some of them start in different modes.
:::

::: check chk:mixt-conductance
1. Find $\Phi_*$ for the chain on two states with $P(0, 1) = P(1, 0) = a$.
2. A chain has a set $A$ with $\pi(A) = 0.3$ and $Q(A, A^c) = 10^{-6}$. Bound $t_{\mathrm{mix}}(\frac14)$ from below.
3. Which of the results of this section need reversibility?
:::
