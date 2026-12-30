---
title: Fictitious play, and what comes next
---

The proofs of this chapter show that optimal strategies exist. Can two players find them by playing the game again and again, and each time answering the past play of the other? G. W. Brown proposed such a procedure in a report of the RAND Corporation of 1949, as a way to solve a game [@daskalakispan2014]. We give it in the simultaneous form of that paper.

::: definition def:zsum-fictitious-play (Fictitious play) {lean="none: no Lean tie is planned"}
Let $A$ be an $m \times n$ matrix. In **fictitious play**, player 1 chooses a row $i_t$ and player 2 a column $j_t$ at each step $t = 1, 2, \dots$. At $t = 1$ the choices are arbitrary. After step $t$, let $x(t) = \frac1t \sum_{\tau \le t} e_{i_\tau} \in \Delta_m$ and $y(t) = \frac1t \sum_{\tau \le t} e_{j_\tau} \in \Delta_n$ be the empirical mixtures. Then each player chooses a pure best reply to the mixture of the other:
$$ i_{t + 1} \in \operatorname*{arg\,max}_i \, e_i^{\mathsf T} A \, y(t) , \qquad j_{t + 1} \in \operatorname*{arg\,min}_j \, x(t)^{\mathsf T} A \, e_j . $$
:::

By @eq:zsum-pure-reply, $\min_j x(t)^{\mathsf T} A e_j$ is the amount that $x(t)$ guarantees to player 1, and $\max_i e_i^{\mathsf T} A y(t)$ is the most that $y(t)$ lets player 1 get. The first is at most $\mathrm{val}(A)$ and the second is at least $\mathrm{val}(A)$, so their difference
$$ f_A(t) = \max_i e_i^{\mathsf T} A \, y(t) - \min_j x(t)^{\mathsf T} A \, e_j \ge 0 $$
measures how far the pair $(x(t), y(t))$ is from a saddle point. The players do not know $\mathrm{val}(A)$; each one only counts the moves of the other.

::: proposition prop:zsum-robinson (Robinson) {lean="none: no Lean tie is planned"}
For every matrix $A$ and every choice in the ties, $f_A(t) \to 0$ as $t \to \infty$. So $\min_j x(t)^{\mathsf T} A e_j$, $x(t)^{\mathsf T} A y(t)$ and $\max_i e_i^{\mathsf T} A y(t)$ all converge to $\mathrm{val}(A)$.
:::

Robinson proved the first claim in "An iterative method of solving a game" [@robinson1951]. We state it in the form of [@daskalakispan2014], and we do not prove it here. The second claim follows from the first, since the three numbers lie in this order and $\mathrm{val}(A)$ lies between the outer two. @exr:zsum-fictitious-limits shows that every limit point of $(x(t), y(t))$ is a saddle point. @fig:zsum-fictitious-play shows the path of the mixtures in matching pennies. It turns around the saddle point $(\frac12, \frac12)$ and slowly comes nearer.

::: figure fig:zsum-fictitious-play {fig=c21-zsum-fictitious-play width=0.6}
Fictitious play in matching pennies for 300 steps, from Heads and Heads, with ties broken to the first strategy. The path joins the points $(x_1(t), y_1(t))$, the shares of Heads. It starts at the corner $(1, 1)$ and turns clockwise around $(\frac12, \frac12)$, in loops that slowly come closer.
:::

How fast is the convergence? Daskalakis and Pan report that Robinson's induction, which removes one row or one column at a time, gives the rate $f_A(t) = O(t^{-1/(m + n - 2)})$, and that Karlin conjectured in 1959 the rate $O(t^{-1/2})$ for all games [@daskalakispan2014]. Their theorem disproves the conjecture in its strong form, where the ties may be broken in any way: for $A = I_n$ the identity matrix and every $n \ge 2$, fictitious play may converge at the rate $\Theta(t^{-1/n})$. The game $I_n$ is hide and seek with $n$ boxes and $d_i = 1$, with the value $1/n$. The paper does not settle the weak form, where ties are broken in the lexicographic order or at random.

Section 8.5 proves @thm:zsum-minimax a third time, by learning rules with small regret. Chapter 3 leaves the zero sums. When the interests of the players are not opposite, there is no value, and the existence of an equilibrium needs the fixed point theorems of Brouwer and Kakutani instead of the separation of convex sets.

::: check chk:zsum-next
1. In matching pennies, start with Heads and Heads and break ties to the first strategy. Find $i_2$, $j_2$ and $f_A(2)$.
2. Why is $f_A(t) \ge 0$ for every $t$?
:::
