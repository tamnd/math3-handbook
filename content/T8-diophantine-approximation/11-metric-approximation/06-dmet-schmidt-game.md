---
title: A game with intervals
---

The set of the badly approximable numbers has measure $0$ (@exr:dmet-bad-null). A Cantor set can show that its dimension is $1$. Schmidt found a better proof, a game of two players. It gives the dimension, and it shows that such sets have common points even when there are infinitely many of them.

::: definition def:dmet-schmidt-game (Schmidt's game and winning sets) {lean="none: Mathlib has no topological games of this kind"}
Let $\alpha, \beta \in (0, 1)$, and let $S \subseteq \mathbb{R}$. In **Schmidt's game** Bob first chooses a closed interval $B_0$ of any radius $\rho > 0$. Then Alice chooses a closed interval $A_1 \subseteq B_0$ of radius $\alpha\rho$, Bob chooses $B_1 \subseteq A_1$ of radius $\alpha\beta\rho$, and so on. The radius is multiplied by $\alpha$ in each move of Alice, and by $\beta$ in each move of Bob. Exactly one point $\xi$ lies in all the intervals. Alice wins if $\xi \in S$.

The set $S$ is $(\alpha, \beta)$-winning if Alice has a strategy that wins against all moves of Bob. It is $\alpha$-winning if it is $(\alpha, \beta)$-winning for each $\beta \in (0, 1)$. It is a **winning set** if it is $\alpha$-winning for some $\alpha$.
:::

Often Alice wants to stay away from a point $z$, as in @fig:dmet-game.

::: figure fig:dmet-game {fig=t8-dmet-game width=0.95}
Two rounds with $\alpha = \beta = \frac12$. One row belongs to each move, and time goes down. The dark interval round $z$ is forbidden. Alice moves away from it twice, and then no move of Bob can reach it.
:::

::: theorem thm:dmet-winning-dimension (Schmidt) {lean="none: Mathlib has dimH but no winning sets"}
If $S \subseteq \mathbb{R}$ is a winning set, then $S \cap I$ has the Hausdorff dimension $1$ for each open interval $I \neq \emptyset$.
:::

::: proof
Let $S$ be $\alpha$-winning, let $N \geq 3$ be an integer, and take $\beta = \frac1N$. Alice plays by a winning strategy. Bob starts with an interval $B_0 \subseteq I$ of length $\ell_0$.

*Many games at the same time.* When Alice has chosen an interval of length $\ell$, cut it into $N$ closed intervals of length $\frac\ell N$ side by side. Bob considers the first, the third, the fifth and so on. These are $M \geq \frac N2$ moves, and the gaps between them are at least $\frac\ell N$. We follow all $M$ moves, with the answer of Alice to each. After $k$ rounds there are $M^k$ intervals of length $\ell_k = \ell_0(\frac\alpha N)^k$. The distance between two of them is at least $\ell_k$. Let $E_k$ be their union and $E = \bigcap E_k$. Each point of $E$ is the result of a game that Alice played by her strategy. So $E \subseteq S \cap I$.

*The mass.* As in @sec:dmet-jarnik there is a measure $\mu$ that gives each interval of $E_k$ the mass $M^{-k}$, with $\mu(E) = 1$. Let $U$ be a closed set of diameter $d$ with $\ell_{k+1} \leq d < \ell_k$. It meets at most one interval of $E_k$, so $\mu(U) \leq M^{-k}$. Let $s = \frac{\log M}{\log(N/\alpha)}$. Then $(\ell_{k+1}/\ell_0)^s = M^{-k-1}$, and so $\mu(U) \leq M(d/\ell_0)^s$. By the mass distribution principle (N6, @thm:haus-mass-distribution)
$$ \dim_H(S \cap I) \geq \frac{\log M}{\log(N/\alpha)} \geq \frac{\log N - \log2}{\log N + \log(1/\alpha)} . $$ {#eq:dmet-winning-dimension}
Here $\alpha$ is fixed, and $S$ is $(\alpha, \frac1N)$-winning for every $N \geq 3$. For $N \to \infty$ the right side tends to $1$.
:::

::: proposition prop:dmet-winning-intersection (Infinitely many winning sets) {lean="none: Mathlib has no winning sets"}
Let $0 < \alpha < 1$. If $S_1, S_2, \dots$ are $\alpha$-winning, then $\bigcap_jS_j$ is $\alpha$-winning. If $S$ is $\alpha$-winning, then so is each translate $S + t$.
:::

::: proof
Let Bob play with $\beta$, and number the moves of Alice by $1, 2, 3, \dots$. Alice uses the moves $1, 3, 5, \dots$ for $S_1$, the moves $2, 6, 10, \dots$ for $S_2$, and in general the moves $k \equiv 2^{j-1} \pmod{2^j}$ for $S_j$. Between two consecutive moves for $S_j$ there are $2^j - 1$ other moves of Alice and $2^j$ moves of Bob. Together they multiply the radius by $\beta_j = \beta(\alpha\beta)^{2^j-1}$. So the moves for $S_j$ belong to a game for $S_j$ with the numbers $\alpha$ and $\beta_j$, in which everything between them counts as one move of Bob. Alice follows a winning strategy of this game. The games for all $j$ have the same result $\xi$, and it lies in every $S_j$.

For $S + t$ Alice moves all intervals by $-t$, and plays for $S$.
:::

## The badly approximable numbers win

Let $\mathrm{Bad}$ be the set of the badly approximable numbers: the real $\xi$ with a number $c > 0$ such that $\lvert\xi - \frac pq\rvert \geq \frac c{q^2}$ for all fractions.

::: theorem thm:dmet-bad-winning (Schmidt) {lean="none: Mathlib has neither winning sets nor badly approximable numbers"}
The set $\mathrm{Bad}$ is $\alpha$-winning for $0 < \alpha \leq \frac12$.
:::

The idea: Alice has to avoid the interval of radius $\frac c{q^2}$ round each fraction. She sorts the fractions by $q$. When the ball has a radius a little smaller than $\frac1{q^2}$, only one such fraction is near the ball, and she runs away from it.

::: proof
Let $\beta \in (0, 1)$ and $\gamma = 1 - 2\alpha + \alpha\beta$. Then $0 < \gamma < 1$.

*Running away.* Let the interval of Bob have the center $b$ and the radius $\rho$, and let $z$ be a point. Alice puts her interval as far away from $z$ as possible, so its center is $b + (1 - \alpha)\rho$ or $b - (1 - \alpha)\rho$. The center of the next interval of Bob differs from this by at most $\alpha(1 - \beta)\rho$. So the distance of the center from $z$ grows by at least
$$ (1 - \alpha)\rho - \alpha(1 - \beta)\rho = \gamma\rho $$ {#eq:dmet-run}
in this round. Choose $t$ with $(\alpha\beta)^t \leq \frac\gamma2$. After $t$ rounds of this kind the center has at least the distance $\gamma\rho$ from $z$, and the radius is at most $\frac{\gamma\rho}2$. So every point of the interval has at least the distance $\frac{\gamma\rho}2$ from $z$.

*The plan of Alice.* Let $R = (\alpha\beta)^{-t}$. Alice makes any moves until Bob has an interval of a radius $r \leq \frac1{4R}$. Let $c = \frac{\gamma r}2$. From here on the game has stages of $t$ rounds. Stage $j$ begins with a radius $rR^{1-j}$, and it belongs to the reduced fractions $\frac pq$ with $R^{j-1} \leq q^2 < R^j$. Call such a fraction dangerous if the open interval of radius $\frac c{q^2}$ round it meets the interval of Bob at the start of the stage.

*At most one is dangerous.* Two different fractions of stage $j$ have a distance of at least $\frac1{qq'} > R^{-j}$. Two dangerous ones have a distance of at most
$$ 2rR^{1-j} + 2cR^{1-j} \leq \bigl(\tfrac12 + \tfrac\gamma4\bigr)R^{-j} < R^{-j} . $$ {#eq:dmet-one-danger}
So there is at most one, $z = \frac pq$. If it exists, Alice runs away from it during the $t$ rounds. After them every point of the interval has at least the distance $\frac\gamma2rR^{1-j} = cR^{1-j} \geq \frac c{q^2}$ from $z$. If there is none, she makes any moves.

The result $\xi$ of the game has at least the distance $\frac c{q^2}$ from each fraction $\frac pq$, since each $q$ belongs to one stage. So $\xi \in \mathrm{Bad}$.
:::

So $\mathrm{Bad}$ has measure $0$ and dimension $1$. By @prop:dmet-winning-intersection it meets each of its translates, and for real numbers $t_1, t_2, \dots$ the intersection of all sets $\mathrm{Bad} + t_i$ still has dimension $1$. So a small set in the sense of measure can be a large one for a game. @exr:dmet-sum-of-two uses this to write each real number as a sum of two badly approximable numbers.

::: example ex:dmet-game (A stage near the golden ratio)
Let $\alpha = \beta = \frac12$ and $r = \frac1{64}$. Then $\gamma = \frac14$, $t = 2$, $R = 16$ and $c = \frac1{512}$. Stage $j$ belongs to the denominators $4^{j-1} \leq q < 4^j$.

Let $\theta = \frac{\sqrt5-1}2$. It satisfies $q^2\lvert\theta - \frac pq\rvert \geq 1 - \theta = 0.38\ldots$ for all fractions. If the interval of Bob has the center $\theta$ at the start of stage $j$, no fraction is dangerous, because $q^2(rR^{1-j} + \frac c{q^2}) < \frac14 + \frac1{512}$. Alice has a free choice.

Now let Bob play for the fraction $\frac35$, a convergent of $\theta$. Suppose that stage 2 begins with the center $\frac35$ and the radius $\frac1{1024}$. Now $z = \frac35$ is dangerous. Alice takes the left half, which ends at $\frac35$. Bob goes back as far as he can, to the center $\frac35 - \frac1{4096}$ and the radius $\frac1{4096}$. Alice takes the left half again, and now the interval ends at $\frac35 - \frac1{4096}$. Every later point has at least this distance from $\frac35$, and $\frac1{4096} > \frac c{25} = \frac1{12800}$.
:::

The function `Play` of our program plays for Alice in this case with exact fractions. `Danger` finds the dangerous fractions, and `Away` is the move away from $z$.

```go file=examples/T8/metric/dmet_game.go region=game
// Play lets Alice play for alpha = beta = 1/2 with c = 1/512. The first ball
// has the radius 1/64. A stage has two rounds and divides the radius by 16. In
// stage j the denominators are those with 4^(j-1) <= q < 4^j. It returns the
// last ball and the number of stages with a dangerous fraction.
func Play(b Ball, stages int, bob func(Ball) Ball) (last Ball, danger int) {
    half, c := big.NewRat(1, 2), big.NewRat(1, 512)
    for q := int64(1); stages > 0; stages, q = stages-1, 4*q {
        z := b.C
        if d := Danger(b, q, 4*q, c); len(d) > 0 {
            z, danger = d[0], danger+1
        }
        for range 2 {
            b = bob(Away(b, z, half))
        }
    }
    return b, danger
}
```

If Bob plays for $\frac12$ in five stages, the expansions of all points of the last interval begin with $[0; 2, 47, 1, 1, 5]$. No partial quotient can be larger than $\frac1c = 512$, by the error of a convergent (T1, @thm:cfr-error).

::: check chk:dmet-schmidt-game
1. Is the set of the irrational numbers winning?
2. Can a set $S$ with $\frac12 \notin S$ be $\alpha$-winning for $\alpha > \frac12$?
3. Where does the proof of @thm:dmet-bad-winning use $\alpha \leq \frac12$?
:::
