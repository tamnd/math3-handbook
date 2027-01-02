---
title: Correlated equilibria
---

This section turns the traffic light of @sec:creq-opening into a definition. In this section $G$ is a finite game in the sense of @def:sgam-strategic-game, with the players $N = \{1, \dots, n\}$, the strategy sets $S_i$ and the payoffs $u_i$. A correlated strategy is a probability $\mu \in \Delta(S)$ on the set of profiles. We read it as a device: it draws a profile $s$ with the law $\mu$, and it tells each player $i$ only her own coordinate $s_i$, as an instruction. The definition is due to Aumann, in 1974 [@hartmascolell2000, Section 1].

## The definition

::: definition def:creq-correlated-equilibrium (Correlated equilibrium) {lean="none: Mathlib has no games in strategic form"}
A correlated strategy $\mu \in \Delta(S)$ is a **correlated equilibrium** of $G$ if for every player $i$ and all strategies $a, b \in S_i$,
$$ \sum_{s_{-i} \in S_{-i}} \mu(a, s_{-i}) \bigl( u_i(a, s_{-i}) - u_i(b, s_{-i}) \bigr) \ge 0 . $$ {#eq:creq-ce}
For $\varepsilon \ge 0$, a correlated strategy $\mu$ is an $\varepsilon$-correlated equilibrium if for every player $i$ and every map $\phi : S_i \to S_i$,
$$ \sum_{s \in S} \mu(s) \bigl( u_i(\phi(s_i), s_{-i}) - u_i(s) \bigr) \le \varepsilon . $$ {#eq:creq-eps-ce}
:::

Here is why @eq:creq-ce says that the players obey. Let $\mu_i(a) = \sum_{s_{-i}} \mu(a, s_{-i})$ be the probability that player $i$ gets the instruction $a$. If $\mu_i(a) > 0$, then after the instruction $a$ her belief about the others is the conditional probability
$$ \mu(s_{-i} \mid a) = \frac{\mu(a, s_{-i})}{\mu_i(a)} , $$
a belief in the sense of @sec:sgam-dominance. Divide @eq:creq-ce by $\mu_i(a)$. The result says that if the others obey, then the strategy $a$ gives player $i$ at least as much as $b$, in the mean over her belief. So obedience is a best response to the belief that the instruction gives. If $\mu_i(a) = 0$, the instruction $a$ never comes, and both sides of @eq:creq-ce are $0$. The inequalities @eq:creq-ce are linear in $\mu$. There are $\sum_i |S_i| (|S_i| - 1)$ of them that are not trivial, since for $b = a$ the left side is $0$.

The form @eq:creq-eps-ce lets a player plan a disobedience for each instruction at once: the map $\phi$ says what she plays after each instruction. The two forms agree for $\varepsilon = 0$. If $\mu$ satisfies @eq:creq-ce, then for a map $\phi$, sum @eq:creq-ce over $a \in S_i$ with $b = \phi(a)$. The sum is the left side of @eq:creq-eps-ce with the opposite sign, so it is at least $0$, and @eq:creq-eps-ce holds with $\varepsilon = 0$. Conversely, let $\mu$ satisfy @eq:creq-eps-ce with $\varepsilon = 0$, and let $a, b \in S_i$. Take the map $\phi$ with $\phi(a) = b$ and $\phi(c) = c$ for $c \ne a$. Only the profiles with $s_i = a$ give nonzero terms in @eq:creq-eps-ce, and then it is @eq:creq-ce. So a $0$-correlated equilibrium is a correlated equilibrium.

::: remark rem:creq-mediator (A correlated equilibrium is a Nash equilibrium with a device)
Add the device to the game. In the new game, nature first draws $s$ with the law $\mu$ and tells each player $i$ her instruction $s_i$. Then each player chooses her strategy. A pure strategy of player $i$ in the new game is a map $\phi : S_i \to S_i$, and obedience is the identity map. If the others obey and player $i$ uses $\phi$, her mean payoff is $\sum_s \mu(s) u_i(\phi(s_i), s_{-i})$. So by the form @eq:creq-eps-ce, $\mu$ is a correlated equilibrium if and only if the profile of identity maps is a pure Nash equilibrium of the new game. A mixed deviation is a mean of pure maps, so it gains nothing either. This is a game with private information in the sense of Chapter 6, with a common prior $\mu$ on the types.
:::

A player may also be asked to commit before she sees her instruction: she either follows the device blindly or plays a fixed strategy $b$. The next definition asks only that the device beat every fixed strategy.

::: definition def:creq-coarse-correlated-equilibrium (Coarse correlated equilibrium) {lean="none: Mathlib has no games in strategic form"}
A correlated strategy $\mu \in \Delta(S)$ is a **coarse correlated equilibrium** of $G$ if for every player $i$ and every strategy $b \in S_i$,
$$ \sum_{s \in S} \mu(s) \bigl( u_i(s) - u_i(b, s_{-i}) \bigr) \ge 0 . $$ {#eq:creq-cce}
For $\varepsilon \ge 0$, it is an $\varepsilon$-coarse correlated equilibrium if for every player $i$ and every $b \in S_i$,
$$ \sum_{s \in S} \mu(s) \bigl( u_i(b, s_{-i}) - u_i(s) \bigr) \le \varepsilon . $$ {#eq:creq-eps-cce}
:::

The map $\phi$ that is constant with the value $b$ turns @eq:creq-eps-ce into @eq:creq-eps-cce. So every $\varepsilon$-correlated equilibrium is an $\varepsilon$-coarse correlated equilibrium, and for $\varepsilon = 0$ every correlated equilibrium is a coarse correlated equilibrium. For the same reason @eq:creq-cce for the strategy $b$ is the sum of the inequalities @eq:creq-ce over $a \in S_i$, with this $b$.

::: remark rem:creq-two-strategies (Two strategies)
If a player has only two strategies, $S_i = \{a, b\}$, then @eq:creq-cce for the strategy $b$ is the sum of @eq:creq-ce for the pair $(a, b)$ and for the pair $(b, b)$. The second term is $0$. So for this player the coarse inequality for $b$ is the inequality @eq:creq-ce for $(a, b)$, and the two kinds of equilibrium give the same conditions. In particular, in a game where each player has two strategies, the coarse correlated equilibria are exactly the correlated equilibria. With three strategies they differ: @exr:creq-cce-not-ce gives a coarse correlated equilibrium of rock, paper and scissors that is not a correlated equilibrium.
:::

## Three examples

The programs of this chapter compute the vertices of the sets below with an exact simplex method in rational arithmetic. We add the payoffs of the two players in the first two examples for one reason only: their sum is a linear function of $\mu$, and the largest sum is one natural aim of a designer who treats both players in the same way.

::: example ex:creq-chicken (Chicken)
Write $\mu = (a, b, c, d)$ for the probabilities of the profiles $SS$, $SG$, $GS$ and $GG$ of chicken, where the first letter is the strategy of player 1. The inequalities @eq:creq-ce of player 1 are
$$ a (6 - 7) + b (2 - 0) \ge 0 , \qquad c (7 - 6) + d (0 - 2) \ge 0 , $$
for the instructions $S$ and $G$. Those of player 2 use the columns, and they are $a(6 - 7) + c(2 - 0) \ge 0$ and $b(7 - 6) + d(0 - 2) \ge 0$. So the correlated equilibria are the $\mu \in \Delta(S)$ with
$$ 2 b \ge a , \qquad c \ge 2 d , \qquad 2 c \ge a , \qquad b \ge 2 d . $$ {#eq:creq-chicken}
By @rem:creq-two-strategies they are also the coarse correlated equilibria. The program finds five vertices of this set:
$$ SG , \quad GS , \quad \tfrac49 SS + \tfrac29 SG + \tfrac29 GS + \tfrac19 GG , \quad \tfrac25 SG + \tfrac25 GS + \tfrac15 GG , \quad \tfrac12 SS + \tfrac14 SG + \tfrac14 GS . $$
The first two are the pure equilibria, with the payoffs $(2, 7)$ and $(7, 2)$. The third is the mixed equilibrium, with the payoffs $(\frac{14}{3}, \frac{14}{3})$. The fourth gives each driver $\frac{18}{5}$, and the fifth gives each driver $\frac{21}{4}$. @fig:creq-opening draws the set in the tetrahedron $\Delta(S)$.

The sum of the payoffs is $12 a + 9 b + 9 c$. Since $a + b + c + d = 1$, it equals $9 (1 - d) + 3 a$. The first and third inequalities of @eq:creq-chicken give $b + c \ge a$, so $1 - d = a + b + c \ge 2 a$, and
$$ 12 a + 9 b + 9 c = 9 (1 - d) + 3 a \le 9 + \tfrac32 . $$
Equality needs $d = 0$ and $a = \frac12$, and then $b = c = \frac14$ by the first and third inequalities. So the largest sum over all correlated equilibria is $\frac{21}{2}$, and only the light $\frac12 SS + \frac14 SG + \frac14 GS$ of @sec:creq-opening attains it. The largest sum at a Nash equilibrium is $\frac{28}{3}$, at the mixed equilibrium.
:::

::: example ex:creq-battle (The battle of the sexes)
In the battle of the sexes of @sec:sgam-opening, the payoffs are $(2, 1)$ at $OO$, $(1, 2)$ at $FF$ and $(0, 0)$ at $OF$ and $FO$. Write $\mu = (a, b, c, d)$ for the probabilities of $OO$, $OF$, $FO$ and $FF$. The inequalities @eq:creq-ce are
$$ 2 a \ge b , \qquad d \ge 2 c , \qquad a \ge 2 c , \qquad 2 d \ge b . $$
The program finds five vertices: the pure equilibria $OO$ and $FF$, with the payoffs $(2, 1)$ and $(1, 2)$; the mixed equilibrium
$$ \tfrac29 OO + \tfrac49 OF + \tfrac19 FO + \tfrac29 FF , $$
in which the row player goes to the opera with the probability $\frac23$ and the column player with the probability $\frac13$, with the payoffs $(\frac23, \frac23)$; and the two points $\frac14 OO + \frac12 OF + \frac14 FF$ and $\frac25 OO + \frac15 FO + \frac25 FF$, with the payoffs $(\frac34, \frac34)$ and $(\frac65, \frac65)$.

The public coin $\frac12 OO + \frac12 FF$ is a correlated equilibrium. It gives each player $\frac32$, and the players never miss each other. Here the sum of the payoffs is $3 (a + d)$, so the largest sum is $3$, and it is attained by every correlated equilibrium with $b = c = 0$. These are the mixtures of the two pure equilibria. In this game a device gains nothing over a public coin.
:::

::: example ex:creq-shapley (Shapley's game)
In Shapley's game each player has three strategies $0$, $1$, $2$, and the payoff matrices are
$$ A = \begin{pmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix} , \qquad B = \begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 1 & 0 & 0 \end{pmatrix} . $$
The game has exactly one Nash equilibrium, in which both players use the uniform mixed strategy, and it gives each player $\frac13$ (@exr:creq-shapley-nash). The program maximizes and minimizes several linear functions of the payoffs over the correlated equilibria. The maximum of $u_1 - u_2$ and of $u_2 - u_1$ is $0$, so every correlated equilibrium gives both players the same payoff. This payoff runs over the interval $[\frac13, \frac12]$. The end $\frac13$ comes from the Nash equilibrium. The end $\frac12$ comes from the correlated equilibrium that puts $\frac16$ on each of the six profiles with $s_1 \ne s_2$.

The coarse correlated equilibria give more. Their payoff vectors fill the triangle with the corners $(\frac13, \frac13)$, $(\frac23, \frac13)$ and $(\frac13, \frac23)$. For instance the profiles $(0, 1)$, $(1, 0)$ and $(2, 1)$, each with the probability $\frac13$, give the payoffs $(\frac23, \frac13)$. @fig:creq-polytope draws the payoff sets of chicken and of Shapley's game.
:::

::: figure fig:creq-polytope {fig=c21-creq-polytope width=0.95}
The payoff vectors of correlated equilibria. Left: chicken, where the correlated and the coarse correlated equilibria agree. The payoffs fill the quadrilateral with the corners $(\frac{18}{5}, \frac{18}{5})$, $(7, 2)$, $(\frac{21}{4}, \frac{21}{4})$ and $(2, 7)$. The dots are the payoffs of the three Nash equilibria. Right: Shapley's game. The correlated equilibria give the segment from $(\frac13, \frac13)$ to $(\frac12, \frac12)$, and the coarse correlated equilibria give the shaded triangle. The dot is the payoff of the Nash equilibrium.
:::

## The set of correlated equilibria

::: proposition prop:creq-polytope (Correlated equilibria form a polytope) {lean="none: the Lean exercise proves that the set is convex"}
Let $G$ be a finite game.

1. The set of correlated equilibria of $G$ is a polytope in $\mathbb{R}^S$, and so is the set of coarse correlated equilibria. The first set lies in the second.
2. If $\sigma$ is a Nash equilibrium of $G$, then the product $\mu(s) = \sigma_1(s_1) \cdots \sigma_n(s_n)$ is a correlated equilibrium. In particular the set of correlated equilibria is not empty.
3. For every function $w : S \to \mathbb{R}$, the linear function $\mu \mapsto \sum_s w(s) \mu(s)$ has a maximum on the set of correlated equilibria, and some vertex of the polytope attains it.
:::

::: proof
1. The set of correlated equilibria is the set of $\mu \in \mathbb{R}^S$ with $\mu(s) \ge 0$ for all $s$, with $\sum_s \mu(s) \le 1$ and $-\sum_s \mu(s) \le -1$, and with the inequalities @eq:creq-ce, each written as a linear form in $\mu$ that is $\le 0$. These are finitely many linear inequalities, so the set is a polyhedron (@def:cvxs-polyhedron). It lies in $[0, 1]^S$, so it is bounded. By @prop:cvxs-minkowski-weyl-bounded it is a polytope. The same argument with @eq:creq-cce applies to the coarse correlated equilibria. The sentence after @def:creq-coarse-correlated-equilibrium proves the inclusion.

2. Let $\mu$ be the product of the $\sigma_j$. Fix $i$ and $a, b \in S_i$, and write $\sigma_{-i}(s_{-i}) = \prod_{j \ne i} \sigma_j(s_j)$. Then $\mu(a, s_{-i}) = \sigma_i(a) \sigma_{-i}(s_{-i})$, and the left side of @eq:creq-ce is
$$ \sigma_i(a) \sum_{s_{-i}} \sigma_{-i}(s_{-i}) \bigl( u_i(a, s_{-i}) - u_i(b, s_{-i}) \bigr) = \sigma_i(a) \bigl( u_i(a, \sigma_{-i}) - u_i(b, \sigma_{-i}) \bigr) , $$
by @eq:sgam-mixed-payoff for the profiles $(e_a, \sigma_{-i})$ and $(e_b, \sigma_{-i})$. If $\sigma_i(a) = 0$, this is $0$. If $\sigma_i(a) > 0$, then $a$ maximizes $u_i(\cdot, \sigma_{-i})$ on $S_i$ by @prop:sgam-multilinear, part 4, so the bracket is at least $0$. By Nash's theorem (@thm:nfix-nash) the game has a Nash equilibrium, so the set is not empty.

3. By part 1 the set is a bounded polyhedron, and it is closed, since it is given by inequalities $\le$ between continuous functions. So it is compact by @thm:heine-borel. By part 2 it is not empty. By Minkowski's theorem (@thm:cvxs-minkowski) it is the convex hull of its extreme points, its vertices, and by @prop:cvxs-extreme-active it has finitely many of them, say $v_1, \dots, v_k$ with $k \ge 1$. Let $f(\mu) = \sum_s w(s) \mu(s)$, and let $v_l$ give the largest of the numbers $f(v_1), \dots, f(v_k)$. Each point of the set is $\mu = \sum_r \lambda_r v_r$ with $\lambda \in \Delta_k$, and $f$ is linear, so $f(\mu) = \sum_r \lambda_r f(v_r) \le f(v_l)$.
:::

Part 3 says that the best correlated equilibrium for a linear aim is the solution of a linear program. It has one variable $\mu(s)$ for each profile, the constraints $\mu \ge 0$ and $\sum_s \mu(s) = 1$, and the inequalities @eq:creq-ce. The simplex method of C4 solves it, and this is how the program of this chapter found the numbers in the examples. For two players with $m$ and $n$ strategies the program has $m n$ variables and $m (m - 1) + n (n - 1)$ inequalities of the form @eq:creq-ce. This is a small problem, in contrast to the search for a Nash equilibrium in Chapter 4. For many players the number $|S|$ of variables grows exponentially with the number of players, and then the linear program is large.

The proof of part 2 uses Nash's theorem, and so a fixed point theorem. But the set of correlated equilibria is given by linear inequalities, and linear inequalities have their own theory of duality. @sec:creq-existence uses it to prove that the set is not empty with no fixed point theorem.

The polytope also has a simple shape in the smallest case. In a game where each player has two strategies and the payoffs are generic, @exr:creq-two-by-two finds all vertices of the set of correlated equilibria for the three generic patterns of signs of the incentives.

::: check chk:creq-correlated
1. Is $\frac12 SG + \frac12 GG$ a correlated equilibrium of chicken? Use @eq:creq-chicken.
2. In the battle of the sexes, find a correlated equilibrium that gives the column player more than $\frac32$ and the row player more than $1$.
3. Why is the set of $\varepsilon$-coarse correlated equilibria convex for every $\varepsilon \ge 0$?
:::
