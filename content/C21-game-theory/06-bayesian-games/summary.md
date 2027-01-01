---
title: Summary
---

- A finite Bayesian game gives each player a set of types and a payoff that depends on the actions and the types, together with a common prior $p$ on the profiles of types. A type believes the conditional law @eq:bayg-belief of the other types (@def:bayg-bayesian-game). A strategy gives each type a mixed action.
- A Bayes-Nash equilibrium is a Nash equilibrium for the ex ante payoffs (@def:bayg-bayes-nash-equilibrium). Equivalently, every type of positive probability best-responds to its belief (@prop:bayg-interim). Through the agent form, Nash's theorem gives every finite Bayesian game an equilibrium (@prop:bayg-existence). The ex ante form is a game in strategic form, which support enumeration solves in small cases (@ex:bayg-two-types).
- With partitions of a finite set of states, the knowledge operators $K_i$ and the meet describe what players know; an event is common knowledge at $\omega$ exactly when it contains the class $\mathcal{M}(\omega)$ of the meet (@def:bayg-knowledge, @prop:bayg-common-knowledge). With a common prior, posteriors that are common knowledge are equal (@thm:bayg-aumann-agreement), and private information by itself gives no trade (@prop:bayg-no-trade). Hierarchies of beliefs of all orders have a model as types (@thm:bayg-mertens-zamir).
- In the second-price auction with private values, bidding the value is weakly dominant, whatever the distribution of values (@prop:bayg-second-price).
- In the first-price auction with independent values of density $f$, the symmetric equilibrium bid is $\beta(v) = \mathbb{E}[Y_i \mid Y_i < v]$, the mean of the highest other value below $v$. It is the only symmetric equilibrium with a continuous, strictly increasing and differentiable bid, and the two auctions give every value the same mean payment and the seller the same expected revenue (@thm:bayg-first-price). For uniform values $\beta(v) = (n - 1)v/n$, and the revenue is $(n - 1)/(n + 1)$ (@ex:bayg-first-price-uniform).
- In matching pennies with small private payoff shocks, the unique equilibrium is in threshold strategies, and the law of the pure play tends to the mixed equilibrium (@prop:bayg-purified-pennies). Harsanyi's theorem says that this "almost always" happens (@thm:bayg-harsanyi-purification).
- In the investment game with noisy signals, iterated elimination of strictly dominated strategies leaves only the threshold $\frac12$, for every size of the noise (@thm:bayg-global-games). This is the risk dominant equilibrium, in agreement with the theorem of Carlsson and van Damme for games with two players and two actions (@prop:bayg-carlsson-van-damme).
- In a signaling game the sender moves first, and a perfect Bayesian equilibrium asks for best responses of every type and after every message, with beliefs from Bayes's rule on the path (@def:bayg-signaling-game, @def:bayg-perfect-bayesian-equilibrium). The job market has separating equilibria with $e_2 \in [1, 2]$ and pooling equilibria with $e_p \in [0, \frac12]$ (@prop:bayg-spence); the intuitive criterion keeps only the separating equilibrium with $e_2 = 1$ (@prop:bayg-intuitive).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $T_i$ | the set of types of player $i$ | @sec:bayg-games |
| $p$ | the common prior on the profiles of types | @sec:bayg-games |
| $p(t_{-i} \mid t_i)$ | the belief of the type $t_i$ about the types of the others | @sec:bayg-games |
| $U_i(\sigma)$ | the ex ante payoff of player $i$ | @sec:bayg-games |
| $V_i(\alpha, \sigma_{-i} \mid t_i)$ | the interim payoff of the type $t_i$ | @sec:bayg-games |
| $\Pi_i$, $\Pi_i(\omega)$ | the partition of player $i$ and its cell that contains $\omega$ | @sec:bayg-knowledge |
| $K_i(E)$, $K(E)$ | the event that player $i$ knows $E$, and that everybody knows $E$ | @sec:bayg-knowledge |
| $\mathcal{M}(\omega)$ | the class of the meet that contains $\omega$ | @sec:bayg-knowledge |
| $F$, $G$ | the distribution function of one value, and $G = F^{n - 1}$ | @sec:bayg-second-price |
| $Y_i$ | the highest value of the bidders other than $i$ | @sec:bayg-second-price |
| $V_{(2)}$ | the second-highest value | @sec:bayg-second-price |
| $\beta$ | the bid function of a symmetric equilibrium | @sec:bayg-first-price |
| $c_1$, $c_2$ | the thresholds in matching pennies with shocks | @sec:bayg-purification |
| $h(x, k)$, $b(k)$ | the gain of investing against the threshold $k$, and its zero | @sec:bayg-global-games |
| $\mu(t \mid m)$ | the belief of the receiver about the type after the message $m$ | @sec:bayg-signaling |
