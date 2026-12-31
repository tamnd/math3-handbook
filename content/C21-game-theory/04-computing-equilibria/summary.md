---
title: Summary
---

- In a nondegenerate bimatrix game no mixed strategy with $k$ pure strategies in its support has more than $k$ pure best responses (@def:lmkh-nondegenerate). The two supports of an equilibrium then have the same size, and each pair of supports carries at most one equilibrium, which two linear systems find (@prop:lmkh-supports, @alg:lmkh-support-enumeration).
- With positive payoffs, the best-response polytopes $P$ and $Q$ carry labels: a point has the label of each pure strategy that it does not use and of each pure best response of the other player. The equilibria are the completely labeled pairs other than $(0, 0)$, scaled to sum $1$ (@def:lmkh-labels, @prop:lmkh-labels).
- In a nondegenerate game $P$ and $Q$ are simple polytopes: a vertex of $P$ has exactly $m$ labels, and dropping one label leads along an edge to a vertex with one new label (@lem:lmkh-simple).
- The Lemke-Howson algorithm drops one label $k$ at $(0, 0)$, and then at each step it drops the label that appears twice, until the pair is completely labeled (@alg:lmkh-lemke-howson). In the graph $G_k$ the pair $(0, 0)$ and the equilibria have degree $1$ and all other nodes degree $2$, so the path ends at an equilibrium (@thm:lmkh-lemke-howson). The other paths pair the remaining equilibria, so their number is odd (@prop:lmkh-odd).
- There are $d \times d$ games with a unique equilibrium in which every Lemke-Howson path has a length exponential in $d$, at least a constant times $\varphi^{3d/4}$ (@thm:lmkh-savani-von-stengel).
- END-OF-LINE asks for the end of a line, or a start other than $0^n$, in a graph of degree at most $2$ given by two circuits (@def:lmkh-end-of-line). It always has a solution (@prop:lmkh-end-of-line-total). PPAD is the class of search problems that reduce to it (@def:lmkh-ppad), and the search for a Nash equilibrium of a bimatrix game is PPAD-complete (@thm:lmkh-ppad-complete).
- An ε-Nash equilibrium bounds the gain of each player by $\varepsilon$ (@def:lmkh-epsilon-equilibrium). A $\frac12$-equilibrium needs only two rows and one column (@prop:lmkh-half). Small samples of an exact equilibrium give an ε-equilibrium with supports of size $O(\log n / \varepsilon^2)$, so a search over all such supports takes time $n^{O(\log n / \varepsilon^2)}$ (@thm:lmkh-lmm). Under an exponential time hypothesis for PPAD, the time $n^{O(\log n)}$ for a fixed $\varepsilon$ cannot be much improved (@prop:lmkh-eth-lower).
- The equilibria of zero-sum games and the correlated equilibria are solutions of linear programs, and so they are easy to find. The search for a pure equilibrium of a congestion game is PLS-complete, questions about all equilibria are NP-hard, and a game with three players can have only irrational equilibria (@sec:lmkh-classes).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $P$ | the best-response polytope of the row player, the points $x \ge 0$ with $B^{\mathsf T} x \le 1$ | @sec:lmkh-polytopes |
| $Q$ | the best-response polytope of the column player, the points $y \ge 0$ with $A y \le 1$ | @sec:lmkh-polytopes |
| $L(x)$ | the set of the labels of a point of $P$ or $Q$ | @sec:lmkh-polytopes |
| $G_k$ | the graph of the pairs of vertices with all labels except possibly $k$ | @sec:lmkh-algorithm |
| $f_t$ | the Fibonacci numbers with $f_0 = 1$, $f_1 = 2$ | @sec:lmkh-long-paths |
| $N(d, k)$ | the length of the path with the dropped label $k$ | @sec:lmkh-long-paths |
| $\varphi$ | the golden ratio | @sec:lmkh-long-paths |
| $\operatorname{succ}$, $\operatorname{pred}$ | the successor and predecessor circuits | @sec:lmkh-ppad |
| $0^n$ | the string of $n$ zeros | @sec:lmkh-ppad |
| $\varepsilon$ | the bound on the regret of each player in an $\varepsilon$-Nash equilibrium | @sec:lmkh-approximate |
