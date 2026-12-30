---
title: Summary
---

- A zero-sum game has a lower value $\underline{v}$ and an upper value $\overline{v}$, and always $\underline{v} \le \overline{v}$ (@def:zsum-lower-upper-value). A saddle point exists if and only if the game has a value and both players have optimal strategies, and the saddle points form the product $X^* \times Y^*$ (@prop:zsum-saddle).
- Every matrix game has a value in mixed strategies, and both players have optimal strategies (@thm:zsum-minimax). The proof separates the origin from a closed convex set, with no linear programming.
- The optimal strategies form polytopes. An optimal strategy of one player makes every pure strategy in the support of an optimal strategy of the other give exactly the value, and strategies that equalize at a common number are optimal (@prop:zsum-equalizer). A game with $A^{\mathsf T} = -A$ has the value $0$ (@prop:zsum-symmetric). Games with two rows are solved by a lower envelope of lines (@sec:zsum-solving).
- Sion's theorem gives the minimax equality for a compact convex set $X$, a convex set $Y$ and a payoff that is upper semicontinuous and quasiconcave in $x$ and lower semicontinuous and quasiconvex in $y$ (@thm:zsum-sion).
- A continuous game on the square has a value and optimal laws, and the grid games approach it (@thm:zsum-square-minimax). On a set that is not compact the values can differ, as in Wald's game (@prop:zsum-wald).
- The value of a matrix game is $1$-Lipschitz in the entries (@prop:zsum-value-lipschitz). In a discounted stochastic game the Shapley operator is a contraction, its fixed point gives the values, and stationary strategies are optimal (@thm:zsum-shapley-stochastic).
- In fictitious play the payoffs of the empirical mixtures converge to the value (@prop:zsum-robinson), but the rate can be as slow as $t^{-1/n}$ when ties are broken badly (@sec:zsum-next).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\underline{v}$, $\overline{v}$ | the lower and the upper value of a zero-sum game | @sec:zsum-saddle |
| $X^*$ | the optimal strategies of player 1; $Y^*$ is the set for player 2 | @sec:zsum-saddle |
| $\mathrm{val}(A)$ | the value of the mixed game of the matrix $A$ | @sec:zsum-minimax |
| $U(\mu, \nu)$, $G_\mu$, $H_\nu$ | the payoff of two laws on $[0, 1]$, and what one law gets against pure strategies | @sec:zsum-square |
| $\omega$, $A_k$ | the modulus of continuity of $u$, and the grid game of fineness $k$ | @sec:zsum-square |
| $\Psi$, $w^*$ | the Shapley operator and its fixed point | @sec:zsum-stochastic |
| $f_A(t)$ | the gap of the empirical mixtures $x(t)$ and $y(t)$ of fictitious play after $t$ steps | @sec:zsum-next |
