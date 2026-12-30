---
title: The minimax theorem
---

In the mixed game of a matrix $A$, a strategy $x$ guarantees player 1 the amount
$$ \min_{y \in \Delta_n} x^{\mathsf T} A y = \min_j \, (x^{\mathsf T} A)_j , $$ {#eq:zsum-pure-reply}
since $x^{\mathsf T} A y = \sum_j y_j (x^{\mathsf T} A)_j$ is an average of the numbers $(x^{\mathsf T} A)_j$. So against a known mixed strategy a pure reply is as good as any reply. In the same way $\max_x x^{\mathsf T} A y = \max_i (A y)_i$.

::: theorem thm:zsum-minimax (Minimax theorem) {lean="none: no Lean tie is planned"}
Let $A$ be an $m \times n$ matrix. Then
$$ \max_{x \in \Delta_m} \min_{y \in \Delta_n} x^{\mathsf T} A y = \min_{y \in \Delta_n} \max_{x \in \Delta_m} x^{\mathsf T} A y . $$ {#eq:zsum-minimax}
So the mixed game of $A$ has a value, written $\mathrm{val}(A)$, both players have optimal strategies, and the saddle points are the pairs in $X^* \times Y^*$.
:::

The proof rests on one geometric step. Either player 2 has a mixed strategy that keeps every row at most $0$, or player 1 has a mixed strategy that makes every column positive. To see this, collect the vectors that player 2 can force and everything above them, and separate this set from the origin.

::: proof
*The maxima and minima exist.* The function $g(x) = \min_j (x^{\mathsf T} A)_j$ is a minimum of $n$ linear functions, so it is continuous. The simplex $\Delta_m$ is closed and bounded, so it is compact by @thm:heine-borel, and $g$ has a maximum on it by @thm:extreme-value-rn. By @eq:zsum-pure-reply this is the left side of @eq:zsum-minimax. The same holds for $h(y) = \max_i (A y)_i$ on $\Delta_n$.

*The alternative.* Let $B$ be an $m \times n$ matrix. We show that some $y \in \Delta_n$ has $B y \le 0$, or some $x \in \Delta_m$ has $(x^{\mathsf T} B)_j > 0$ for every $j$. Let
$$ K = \{ B y + w : y \in \Delta_n , \ w \in \mathbb{R}^m , \ w \ge 0 \} . $$
The set $K$ is convex, since a convex combination of $B y + w$ and $B y' + w'$ is $B y'' + w''$ with $y''$ and $w''$ the same combinations. It is closed: let $B y_k + w_k \to z$. By @thm:bolzano-weierstrass-rn a subsequence of $(y_k)$ converges to some $y$, which lies in the closed set $\Delta_n$. Along it $w_k \to z - B y$, and a limit of vectors $w_k \ge 0$ is $\ge 0$. So $z \in K$.

If $0 \in K$, then $B y = -w \le 0$ for some $y$ and $w$, and we are done. Otherwise apply @thm:cvxs-separation to $C = K$ and the point $0$. With $p$ the point of $K$ nearest to $0$ and $a = -p$, @eq:cvxs-separation says $\langle -p, k \rangle \le \langle -p, p \rangle < 0$ for all $k \in K$, that is,
$$ \langle p, k \rangle \ge \lVert p \rVert^2 > 0 \qquad \text{for all } k \in K . $$
@fig:zsum-separation shows this for $m = 2$. For $k = B y + t e_i$ with $t \ge 0$, this says $\langle p, B y \rangle + t p_i > 0$ for every $t$, so $p_i \ge 0$. Since $p \ne 0$, the sum $s = p_1 + \dots + p_m$ is positive, and $x = p / s$ lies in $\Delta_m$. With $k = B e_j$ we get $(x^{\mathsf T} B)_j = \langle p, B e_j \rangle / s \ge \lVert p \rVert^2 / s > 0$.

*The two values agree.* Let $\overline{v}$ be the right side of @eq:zsum-minimax, and let $c < \overline{v}$. Apply the alternative to $B = A - c J$, where $J$ is the matrix of ones. A $y \in \Delta_n$ with $B y \le 0$ would give $(A y)_i \le c$ for each $i$, so $h(y) \le c < \overline{v}$, which is false. So some $x \in \Delta_m$ has $(x^{\mathsf T} A)_j - c > 0$ for each $j$, since $x^{\mathsf T} J = \mathbf 1^{\mathsf T}$. Then $g(x) > c$. As $c < \overline{v}$ was arbitrary, the left side of @eq:zsum-minimax is at least $\overline{v}$. With @eq:zsum-lower-upper the two sides are equal.

So the game has a value. The maximizers of $g$ are optimal for player 1 and the minimizers of $h$ are optimal for player 2, and they exist by the first step. @prop:zsum-saddle gives the saddle points.
:::

::: figure fig:zsum-separation {fig=c21-zsum-separation width=0.7}
The set $K$ of the proof for a matrix $B$ with two rows and four columns $b_1, \dots, b_4$ (the dots): the hull of the columns, moved up and to the right by every $w \ge 0$. It does not contain $0$. The nearest point $p$ of $K$ to $0$ is a normal of a line that separates $0$ from $K$, and $p$ has no negative entry.
:::

The minimax theorem says that in a mixed game it does not hurt to move first, even if the other player sees the mixed strategy: an optimal strategy guarantees $\mathrm{val}(A)$ against every reply. In hide and seek of @sec:zsum-opening, $\mathrm{val}(A) = \frac16$.

::: remark rem:zsum-two-proofs (Two proofs)
C4 proves the same theorem as @thm:lpsx-minimax, in its own letters: $P$ for the matrix, $y^*$ for the row player and $x^*$ for the column player. There the proof uses linear programming duality (@thm:lpsx-duality), and @alg:lpsx-game computes the value and optimal strategies with one linear program. The proof above uses only the separation of a point from a closed convex set. The alternative in it is a form of Farkas's lemma, and the same separation argument also proves the duality theorem, so the two proofs are close. The proof of Sion's theorem in @sec:zsum-sion uses no separation: it needs only compactness and connectedness.
:::

The minimax theorem has a use outside games. In statistics, a decision rule is chosen against an unknown state of nature, and the risk of the rule depends on both. The minimax rule of P7 minimizes the largest risk. Suppose that nature is a player who chooses the state to make the risk large. Then the minimax rule is an optimal strategy of the statistician in a zero-sum game against nature, and a prior on the states plays the part of a mixed strategy of nature. @exr:zsum-statistics works out a small case.

::: check chk:zsum-minimax
1. Why is $\min_y x^{\mathsf T} A y$ attained at a pure strategy $y = e_j$?
2. In the proof, why does every entry of $p$ satisfy $p_i \ge 0$?
3. What does the alternative give for $B = \begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix}$?
:::
