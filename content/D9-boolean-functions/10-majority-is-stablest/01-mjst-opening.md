---
title: The best fair vote without a leader
---

A club of $n$ members votes yes ($1$) or no ($-1$), and a rule $f \colon \{-1, 1\}^n \to \{-1, 1\}$ turns the votes $x$ into a result. The votes are uniform. A machine reads each vote and makes an error with probability $\delta$, independently at each vote. It reads $y$, and $(x, y)$ is a $\rho$-correlated pair with $\rho = 1 - 2\delta$ (@def:nstb-correlated). By part 2 of @prop:nstb-stability, the machine and the club get the same result with the probability
$$ \Pr[f(x) = f(y)] = 1 - \operatorname{NS}_\delta[f] = \frac{1 + \operatorname{Stab}_\rho[f]}{2} . $$ {#eq:mjst-agree}
The front matter takes $\delta = \frac14$, so $\rho = \frac12$. A large noise stability protects a rule against errors.

For a balanced rule, part 3 of @prop:nstb-stability answers the question: $\operatorname{Stab}_\rho[f] \le \rho$ for $0 < \rho \le 1$, and for $\rho < 1$ only a dictator $x_i$ or $-x_i$ reaches $\rho$. But a dictator gives all the power to one member, since $\operatorname{Inf}_i[x_i] = 1$ (@def:infl-influence). A fair club asks for a balanced rule in which each member has a small influence. Which such rule is the most stable?

The table has six balanced rules on $15$ voters at $\rho = \frac12$. Three of them are halfspaces $\operatorname{sgn}(w x_1 + x_2 + \dots + x_{15})$ with one heavy weight $w$. The weight $w$ is odd, so the sum is odd and never $0$. The cycle is $\mathrm{Maj}_{15}(m_1, \dots, m_{15})$ with $m_i = \mathrm{Maj}_3(x_i, x_{i+1}, x_{i+2})$, where the indices are taken modulo $15$. The test `TestTable` in `examples/D9/stablest` computes each line from the Fourier weights, with @eq:nstb-stability.

| Rule | $\operatorname{Stab}_{1/2}[f]$ | Same result | $\max_i \operatorname{Inf}_i[f]$ |
| --- | --- | --- | --- |
| dictator $x_1$ | 0.500000 | 0.750000 | $1$ |
| halfspace, $w = 13$ | 0.499881 | 0.749941 | $8191/8192 = 0.99988$ |
| halfspace, $w = 9$ | 0.489262 | 0.744631 | $4043/4096 = 0.98706$ |
| halfspace, $w = 5$ | 0.405956 | 0.702978 | $6721/8192 = 0.82043$ |
| $\mathrm{Maj}_{15}$ | 0.346046 | 0.673023 | $429/2048 = 0.20947$ |
| cycle of $\mathrm{Maj}_3$ | 0.322350 | 0.661175 | $1641/8192 = 0.20032$ |

By @thm:nstb-majority, $\operatorname{Stab}_{1/2}[\mathrm{Maj}_n]$ tends to $\frac{2}{\pi} \arcsin \frac12 = \frac13$ as $n$ grows. In the table, only the rules with a large influence are more than $0.05$ above $\frac13$. The value $0.346$ of $\mathrm{Maj}_{15}$ is above $\frac13$ too, but $15$ voters are few, and each of them still has the influence $0.209$.

Is this a theorem? It is, and this chapter proves it. If each influence of a balanced rule is at most $\varepsilon$, then $\operatorname{Stab}_\rho[f]$ is at most $\frac{2}{\pi} \arcsin \rho$ plus an error that tends to $0$ with $\varepsilon$, for each fixed $0 \le \rho < 1$. The majority reaches the bound in the limit, so *majority is stablest*. Sections 10.2 to 10.4 work in Gaussian space, where halfspaces are best. Section 10.5 returns to the cube with the invariance principle, and Sections 10.6 to 10.8 apply the theorem to votes, cuts and surfaces.
