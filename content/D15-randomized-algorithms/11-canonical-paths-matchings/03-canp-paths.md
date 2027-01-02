---
title: Canonical paths
---

Let $P$ be an irreducible, reversible transition matrix on a finite set $S$ with the stationary law $\pi$ and the flows $Q(x, y) = \pi(x) P(x, y)$. A *transition* is an ordered pair $t = (z, z')$ of different states with $P(z, z') > 0$, and we write $Q(t) = Q(z, z')$.

::: definition def:canp-canonical-path (Canonical path) {lean="none: planned for Math3/D15/Ch11CanonicalPaths.lean, as a List of states with List.Nodup and a chain condition"}
A **canonical path** system for $P$ gives, for each ordered pair $(x, y)$ of different states, a sequence
$$
\Gamma_{xy} = (x = z_0, z_1, \dots, z_k = y)
$$
of distinct states such that each $(z_{i-1}, z_i)$ is a transition. We write $t \in \Gamma_{xy}$ if $t = (z_{i-1}, z_i)$ for some $i$, and $|\Gamma_{xy}| = k$ is the *length* of the path. We write $\ell = \max_{x \ne y} |\Gamma_{xy}|$.
:::

The states of a path are distinct, so a path uses each transition at most once. We write $\Gamma_{xy}$ and not $\gamma_{xy}$, as some books do, because $\gamma$ is the spectral gap.

::: definition def:canp-congestion (Congestion of canonical paths) {lean="none: planned for Math3/D15/Ch11CanonicalPaths.lean, as a Finset.sup over the transitions"}
The **congestion** of the canonical paths $\Gamma$ is
$$
\rho = \max_{t} \frac{1}{Q(t)} \sum_{(x, y) \, : \, t \in \Gamma_{xy}} \pi(x) \pi(y) ,
$$
with the maximum over all transitions $t$, and the sum over the ordered pairs of different states whose path uses $t$.
:::

Think of $\pi(x) \pi(y)$ as the amount of goods that $x$ sends to $y$, and of $Q(t)$ as the capacity of the transition $t$. Then $\rho$ is the worst ratio of load to capacity. @fig:canp-paths shows the load on one transition.

::: figure fig:canp-paths {fig=d15-canp-paths width=0.9}
Four canonical paths from states on the left to states on the right use the same transition $t = (z, z')$. The load on $t$ is the sum of $\pi(x) \pi(y)$ over these pairs, and the congestion compares it with the flow $Q(t)$.
:::

::: theorem thm:canp-canonical-paths (Canonical paths bound the gap) {lean="none: planned for Math3/D15/Ch11CanonicalPaths.lean, from Finset.sum_mul_sq_le_sq_mul_sq and Finset.sum_comm"}
Let $P$ be irreducible and reversible, and let $\Gamma$ be a canonical path system with the congestion $\rho$ and the longest length $\ell$. Then
$$
\frac{1}{\gamma} \le \rho \, \ell .
$$
:::

The plan of the proof is as follows. We bound $\operatorname{Var}_\pi(f)$ by $\rho \ell \, \mathcal{E}(f)$ for every $f$, and then apply @prop:canp-variational. We write each difference $f(y) - f(x)$ as a sum of differences along the path $\Gamma_{xy}$, and we bound its square by the Cauchy-Schwarz inequality. Then we change the order of the two sums, so that the sum over the pairs through each transition appears.

::: proof
For a transition $t = (z, z')$ put $df(t) = f(z') - f(z)$. For $x \ne y$ the differences along $\Gamma_{xy}$ add up to $f(y) - f(x)$. By the Cauchy-Schwarz inequality for the $|\Gamma_{xy}|$ terms,
$$
\big(f(x) - f(y)\big)^2 = \Big(\sum_{t \in \Gamma_{xy}} df(t)\Big)^2
    \le |\Gamma_{xy}| \sum_{t \in \Gamma_{xy}} df(t)^2
    \le \ell \sum_{t \in \Gamma_{xy}} df(t)^2 .
$$
We put this into @eq:canp-variance, where the pairs with $x = y$ give $0$. Each path uses a transition at most once, so we can change the order of the sums:
$$
\begin{aligned}
    2 \operatorname{Var}_\pi(f)
    &\le \ell \sum_{x \ne y} \pi(x) \pi(y) \sum_{t \in \Gamma_{xy}} df(t)^2
    = \ell \sum_{t} df(t)^2 \sum_{(x, y) \, : \, t \in \Gamma_{xy}} \pi(x) \pi(y) \\
    &\le \ell \rho \sum_{t} Q(t) \, df(t)^2
    \le \ell \rho \sum_{z, z' \in S} Q(z, z') \big(f(z) - f(z')\big)^2
    = 2 \ell \rho \, \mathcal{E}(f) .
\end{aligned}
$$
The second inequality is the definition of $\rho$. The third holds because the sum over all pairs $(z, z')$ contains the sum over the transitions, and its other terms are not negative. So $\mathcal{E}(f) / \operatorname{Var}_\pi(f) \ge 1/(\rho \ell)$ for each $f$ that is not constant, and @prop:canp-variational gives $\gamma \ge 1/(\rho \ell)$.
:::

If $P$ is also lazy, @eq:canp-lazy-mixing turns the theorem into
$$
t_{\mathrm{mix}}(\varepsilon) \le \Big\lceil \rho \, \ell \, \ln \frac{1}{\varepsilon \, \pi_{\min}} \Big\rceil \qquad (0 < \varepsilon < \tfrac12) .
$$ {#eq:canp-paths-mixing}
The proof used only the length of each path through $t$. So the bound stays true with $\rho \ell$ replaced by the maximum over $t$ of $\frac{1}{Q(t)} \sum \pi(x) \pi(y) |\Gamma_{xy}|$, where the sum is over the pairs whose path uses $t$. This number is at most $\rho \ell$, and the theorem is stated in this form in [@jerrum2003, Theorem 5.2] and [@sinclair1992, Theorem 5]. The form with $\rho \ell$ is [@sinclair1992, Corollary 6].

::: example ex:canp-cube (The bound on the cube)
Take the lazy walk on $\{0, 1\}^d$: it stays with probability $\frac12$, and else it flips a random bit. So $\pi(x) = 2^{-d}$ and $Q(t) = 2^{-d} / (2d)$ for each transition. Use the routes of @ex:canp-cube-loads. Each transition carries $2^{d-1}$ routes, each with the weight $4^{-d}$, so
$$
\rho = \frac{2^{d-1} \cdot 4^{-d}}{2^{-d} / (2d)} = d , \qquad \ell = d , \qquad \frac{1}{\gamma} \le d^2 .
$$
The true value is $\gamma = 1/d$ by @prop:mixt-eigenvalues. So the method loses a factor of $d$ here, and @eq:canp-paths-mixing with $\pi_{\min} = 2^{-d}$ gives $t_{\mathrm{mix}}(\varepsilon) \le \lceil d^2 (d \ln 2 + \ln(1/\varepsilon)) \rceil$, a factor $d$ above the bound from the true gap. The loss comes from the Cauchy-Schwarz step. It bounds the square of a sum of $d$ differences by $d$ times the sum of their squares, and this is sharp only when the $d$ differences are equal.
:::

The program computes congestions exactly with rational numbers. Its function `Congestion` routes every pair, adds the weight $\pi(x) \pi(y)$ to each transition of the path, and divides by the flow.

```go file=examples/D15/matchings/paths.go region=congestion
// Congestion routes each pair (I, F) with I a state of c, F in targets and
// I != F along its canonical path, and returns the maximum over the
// transitions t of (1/Q(t)) sum pi(I)pi(F), the sum over the pairs whose
// path uses t, and the length of the longest path.
func (g *Graph) Congestion(c *Chain, targets []uint64, pathsFirst bool) Load {
    load := map[[2]uint64]*big.Rat{}
    var l Load
    for a, i := range c.States {
        for _, f := range targets {
            if f == i {
                continue
            }
            w := new(big.Rat).Mul(c.Pi[a], c.Pi[c.Index[f]])
            st := g.CanonicalPath(i, f, pathsFirst)
            if len(st) > l.Length {
                l.Length = len(st)
            }
            for _, s := range st {
                k := [2]uint64{s.From, s.To}
                if x, ok := load[k]; ok {
                    x.Add(x, w)
                } else {
                    load[k] = new(big.Rat).Set(w)
                }
            }
        }
    }
    l.Rho = new(big.Rat)
    for k, x := range load {
        r := new(big.Rat).Quo(x, c.Q(c.Index[k[0]], c.Index[k[1]]))
        if r.Cmp(l.Rho) > 0 {
            l.Rho, l.Worst = r, k
        }
    }
    return l
}
```

The argument `targets` lets the same function route only to some states. @sec:canp-broder needs this.

## Paths and conductance

Canonical paths also bound the conductance (@def:mixt-conductance). Let $0 < \pi(A) \le \frac12$. Each path from a state $x \in A$ to a state $y \notin A$ leaves $A$ at some transition from $A$ to $A^c$. So
$$
\pi(A) \, \pi(A^c) \le \sum_{t \text{ from } A \text{ to } A^c} \ \sum_{(x, y) \, : \, t \in \Gamma_{xy}} \pi(x) \pi(y) \le \rho \, Q(A, A^c) ,
$$
and $\Phi(A) \ge \pi(A^c) / \rho \ge 1/(2\rho)$. With @thm:mixt-cheeger this gives $\gamma \ge \Phi_*^2 / 2 \ge 1/(8 \rho^2)$. This bound does not depend on $\ell$. It is weaker than @thm:canp-canonical-paths when $\ell < 8 \rho$, which is the case in all our examples. Sinclair gives this route through the conductance before his direct bound [@sinclair1992, Theorem 3 and Corollary 4].

::: check chk:canp-paths

1. The proof needs the states of a path to be distinct. Which step uses this?
2. For the cube with $d = 10$, compare the bounds $1/(\rho \ell)$ and $1/(8 \rho^2)$ with the true gap.
:::
