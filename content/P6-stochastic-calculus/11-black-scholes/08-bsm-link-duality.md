---
title: "Link: no arbitrage as duality"
---

This section reads @thm:bsm-no-arbitrage as a statement of C4 Optimization. Nothing later depends on it.

## State prices in a market with one period {#sec:bsm-state-prices link=C4}

Take a market with one period and $m$ states $\omega_1, \dots, \omega_m$, each with positive probability, and with the rate $0$. There are $d$ assets. The asset $i$ costs $p_i$ now and pays $D_{ij}$ in the state $\omega_j$; the first asset is the bond, with $p_1 = 1$ and $D_{1j} = 1$. A portfolio $\eta \in \mathbb{R}^d$ costs $\eta \cdot p$ and pays the vector $D^\top \eta \in \mathbb{R}^m$. As in @def:bsm-arbitrage, an arbitrage is a portfolio with $\eta \cdot p \le 0$ and $D^\top \eta \ge 0$, where $\eta \cdot p < 0$ or $D^\top \eta \neq 0$. A vector $q \in \mathbb{R}^m$ with all $q_j > 0$ and $p = D q$ is a vector of state prices: $q_j$ is the price now of one unit paid in the state $\omega_j$ only.

::: proposition prop:bsm-state-prices (State prices)
The market has no arbitrage if and only if it has state prices. Then $\sum_j q_j = 1$, and $\mathbb{Q}(\omega_j) = q_j$ is a probability measure equivalent to $\mathbb{P}$ under which each price is the mean of the payoff: $p_i = \mathbb{E}_{\mathbb{Q}} D_{i \cdot}$.
:::

::: proof
Let $q$ be state prices and let $D^\top \eta \ge 0$. Then $\eta \cdot p = \eta \cdot D q = (D^\top \eta) \cdot q \ge 0$, with equality only if $D^\top \eta = 0$, since all $q_j > 0$. So no portfolio is an arbitrage. The row of the bond gives $1 = p_1 = \sum_j q_j$, and $p_i = \sum_j D_{ij} q_j$ is the mean under $\mathbb{Q}$.

The converse is harder. The market has no arbitrage exactly when the subspace $L = \{ (-\eta \cdot p, D^\top \eta) : \eta \in \mathbb{R}^d \}$ of $\mathbb{R}^{1+m}$ meets the closed positive orthant only at $0$. A theorem of alternatives of the kind of Farkas's lemma, due to Stiemke, then gives a vector with all coordinates positive and orthogonal to $L$. Scaled to the form $(1, q)$, orthogonality says $-\eta \cdot p + \eta \cdot D q = 0$ for all $\eta$, that is, $p = D q$. We do not prove this theorem of alternatives here; see Harrison and Pliska [@harrisonpliska1981].
:::

The proposition is the discrete form of Section 11.3. The density $d\mathbb{Q}/d\mathbb{P}$ takes the value $q_j/\mathbb{P}(\omega_j)$ on $\omega_j$, the state price per unit of probability, and the market price of risk $\theta$ of @prop:bsm-emm fixes this density in continuous time. C4 Chapter 1 proves Farkas's lemma (@thm:cvxs-farkas): exactly one of the systems $A x = b$, $x \ge 0$ and $A^\top y \ge 0$, $b^\top y < 0$ has a solution. In that language, state prices are the dual variables of the problem of the cheapest portfolio that pays at least a given claim.

::: example ex:bsm-binomial (One step of a tree)
A stock costs $100$ and pays $120$ or $90$, and the rate is $0$. State prices solve $q_u + q_d = 1$ and $120 q_u + 90 q_d = 100$, so $q_u = 1/3$ and $q_d = 2/3$. The call with the strike $100$ pays $20$ or $0$, so its price is $20/3 = 6.6667$. It is also the cost of a replicating portfolio: $\xi$ shares and $b$ in the bond with $120 \xi + b = 20$ and $90 \xi + b = 0$ give $\xi = 2/3$ and $b = -60$, and $100 \cdot \frac23 - 60 = 6.6667$. A portfolio of $\xi$ shares bought with borrowed money gains $\xi (20, -10)$ in the two states. This line meets the closed positive quadrant only at $0$, and $q = (1/3, 2/3)$ is orthogonal to it (@fig:bsm-binomial).
:::

::: figure fig:bsm-binomial {fig=p6-bsm-binomial width=0.95}
(a) The tree of one step: the stock at $100$ goes to $120$ with the state price $1/3$ or to $90$ with the state price $2/3$, and the call pays $20$ or $0$. (b) The plane of the gains in the two states. The positive quadrant is shaded. The gains $\xi (20, -10)$ of the portfolios of $\xi$ shares bought with borrowed money form a line through $0$ that meets it only at $0$. The arrow in the direction of $q = (1/3, 2/3)$ is orthogonal to the line.
:::
