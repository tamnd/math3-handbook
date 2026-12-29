---
title: Elections
---

We now answer the questions on voting of Chapter 4 and of the front matter. A rule $f \colon \{-1, 1\}^n \to \{-1, 1\}$ turns the votes into a result, and $\operatorname{Inf}_i[f]$ is the probability that the vote of $i$ decides it.

## Three candidates

Under impartial culture each voter ranks three candidates in one of the six orders, uniformly and independently. The rule $f$ decides each of the three pairs, and the result is rational when it is a ranking.

::: corollary cor:mjst-condorcet (The majority is the most rational rule) {lean="none: planned for Math3/D9/Ch10Stablest.lean, which is not written yet"}
For each $\eta > 0$ there is a $\delta > 0$ with this property. Let $n \ge 1$, and let $f \colon \{-1, 1\}^n \to \{-1, 1\}$ have $\operatorname{Inf}_i[f] \le \delta$ for $i = 1, \dots, n$. Let $f$ decide each of the three pairs under impartial culture. Then
$$ \Pr[\text{rational}] \le \frac{3}{4} + \frac{3}{2\pi} \arcsin \frac{1}{3} + \eta . $$
:::

::: proof
By @thm:nstb-kalai, $\Pr[\text{rational}] = \frac{3}{4} - \frac{3}{4} \operatorname{Stab}_{-1/3}[f]$. Here $C'_{-1/3} = 9 + 3/(2/3) = \frac{27}{2}$. Choose $\varepsilon \in (0, e^{-e}]$ with $\frac{81}{2} \psi(\varepsilon) \le \eta$, and put $\delta = 4 \varepsilon$. Then $\operatorname{Inf}_i^{\le k(\varepsilon)}[f] \le \operatorname{Inf}_i[f] \le 4 \varepsilon$. Part 2 of @cor:mjst-negative with $\rho = -\frac{1}{3}$ gives $\operatorname{Stab}_{-1/3}[f] \ge -\frac{2}{\pi} \arcsin \frac{1}{3} - 54 \, \psi(\varepsilon)$, since $\arcsin$ is odd. Put this into the formula of Kalai.
:::

By @cor:nstb-guilbaud, the majority of $n$ voters reaches the bound $0.91226$ in the limit, and its influences are of order $1/\sqrt{n}$. So the bound cannot be lowered. The corollary asks for no fairness within a pair, and its proof needs only low-degree influences. @cor:nstb-alike gives $0.91925$ for the rules with equal coefficients at level $1$. With small influences this gap of $0.007$ closes.

## The machine that reads the votes

Return to the machine of @sec:mjst-opening, with $\rho = \frac{1}{2}$ and the probability @eq:mjst-agree that the results agree. Let $f$ be balanced with all $\operatorname{Inf}_i[f] \le 4 \varepsilon$, where $0 < \varepsilon \le e^{-e}$. Then $F = \frac{1}{2}(1 + f)$ has the mean $\frac{1}{2}$ and all influences at most $\varepsilon$. By @thm:mjst-majority-stablest and part 3 of @prop:mjst-lambda, with $C_{1/2} = 15$,
$$ \operatorname{Stab}_{1/2}[f] = 4 \operatorname{Stab}_{1/2}[F] - 1 \le 4 \Lambda_{1/2}(\tfrac{1}{2}, \tfrac{1}{2}) - 1 + 60 \, \psi(\varepsilon) = \tfrac{1}{3} + 60 \, \psi(\varepsilon) . $$
So the results agree with the probability at most $\frac{2}{3} + 30 \psi(\varepsilon)$. This is below $0.7$ when $\psi(\varepsilon) < \frac{1}{900}$. The dictator reaches $0.75$, but its one voter decides every result.

## More than two candidates in one vote

Let each voter name one of $k \ge 3$ candidates. Khot, Kindler, Mossel and O'Donnell conjectured that the plurality rule is the most stable among rules with small influences in which each candidate wins with the probability $1/k$. In Gaussian space the conjecture says that the $k$ cones over a regular simplex form the most stable partition into $k$ parts of equal measure. We give dated results without checking their proofs. In 2016 Heilman, Mossel and Neeman showed that the cones are not best for unequal measures, for each $k \ge 3$ and $\rho \ne 0$ [@heilmanmosselneeman2016]. A preprint of Heilman, revised on 9 August 2023, claims the conjecture for $k = 3$ and $-\frac{1}{43} < \rho < \frac{1}{10}$ [@heilman2023]. His preprint of 31 July 2026 claims it for $k = 3$ and $-\frac{1}{2} \le \rho \le \frac{2}{5}$ [@heilman2026]. A preprint of Lu of 18 December 2026 claims that for each $\rho \in (0, 1)$ the cones are not best for large $k$ [@lu2026a]. On 29 December 2026 we know of no refereed version of these preprints.

::: check chk:mjst-elections

A machine reads each vote correctly with probability $0.9$. Find $\rho$, and the limit for $\mathrm{Maj}_n$ of the probability @eq:mjst-agree that the results agree.
:::
