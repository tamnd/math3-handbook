---
title: Self-generation
---

The folk theorem describes the equilibrium payoffs in the limit $\delta \to 1$. For a fixed discount factor we need another tool. It splits an equilibrium payoff into the payoff of the first period and a *promise* of continuation payoffs, as in @eq:rpgm-recursion. The promises are again equilibrium payoffs. So the set of equilibrium payoffs is a fixed point of a simple map on sets. In this section we study pure strategies and no public device. Let $\mathcal{E}(\delta)$ be the set of payoff vectors of the subgame perfect equilibria of $G^\infty(\delta)$ in pure strategies.

::: definition def:rpgm-enforceable (Enforceable payoffs, self-generating sets) {lean="none: no Lean tie is planned"}
Fix $\delta \in (0, 1)$ and a set $W \subset \mathbb{R}^n$. A pair $(a, \gamma)$ of a profile $a \in A$ and a map $\gamma \colon A \to W$ is *admissible with respect to* $W$ if
$$ (1 - \delta) u_i(a) + \delta \gamma_i(a) \ge (1 - \delta) u_i(a_i', a_{-i}) + \delta \gamma_i(a_i', a_{-i}) $$ {#eq:rpgm-admissible}
for each player $i$ and each $a_i' \in A_i$. Its value is $(1 - \delta) u(a) + \delta \gamma(a)$. A vector $x$ is **enforceable** with respect to $W$ if it is the value of an admissible pair. We write $B(W)$ for the set of these vectors. The set $W$ is **self-generating** if $W \subset B(W)$.
:::

Read $\gamma(a')$ as the continuation payoff that the players are promised after the profile $a'$. Admissibility says that nobody gains by a one-shot deviation from $a$ in the first period. The map $B$ is monotone: if $W \subset W'$, then $B(W) \subset B(W')$, since a pair that is admissible with respect to $W$ is admissible with respect to $W'$.

::: theorem thm:rpgm-self-generation (Self-generation) {lean="none: no Lean tie is planned"}
Fix $\delta \in (0, 1)$.

1. If $W$ is a bounded self-generating set, then $B(W) \subset \mathcal{E}(\delta)$.
2. $\mathcal{E}(\delta) = B(\mathcal{E}(\delta))$.

So $\mathcal{E}(\delta)$ is the largest bounded self-generating set: it is bounded and self-generating, and it contains every bounded self-generating set.
:::

::: proof
The plan is to build an automaton whose states are the points of $W$, and to check it with @cor:rpgm-automaton. For part 2 we read the admissible pair off an equilibrium.

*Part 1, first step:* $W \subset \mathcal{E}(\delta)$. For each $x \in W$ choose an admissible pair $(a^x, \gamma^x)$ with respect to $W$ with the value $x$. Take the automaton with $Q = W$, the output $f(x) = a^x$ and the transition $\phi(x, a') = \gamma^x(a')$. The identity map $x \mapsto x$ of $W$ is bounded, since $W$ is bounded. It solves @eq:rpgm-state-values, which here reads $x = (1 - \delta) u(a^x) + \delta \, \gamma^x(a^x)$. By the uniqueness of the bounded solution, the payoff of the automaton started in $x$ is $V(x) = x$. The test of @cor:rpgm-automaton in the state $x$ against $a_i'$ is
$$ (1 - \delta) u_i(a^x) + \delta \gamma^x_i(a^x) \ge (1 - \delta) u_i(a_i', a^x_{-i}) + \delta \gamma^x_i(a_i', a^x_{-i}) , $$
which is @eq:rpgm-admissible. So the automaton started in $x$ is a pure subgame perfect equilibrium with the payoff $x$.

*Part 1, second step:* $B(\mathcal{E}(\delta)) \subset \mathcal{E}(\delta)$. Let $(a, \gamma)$ be admissible with respect to $\mathcal{E}(\delta)$, with the value $x$. For each $a' \in A$ choose a pure subgame perfect equilibrium $\sigma^{a'}$ with the payoff $\gamma(a')$. Let $\sigma$ play $a$ in period $0$, and after the first profile $a'$ let it follow $\sigma^{a'}$. Its continuations after period $0$ are continuations of the $\sigma^{a'}$, so the test @eq:rpgm-one-shot holds at every history but $\varnothing$. At $\varnothing$ the test is @eq:rpgm-admissible. By @prop:rpgm-one-shot, $\sigma$ is a subgame perfect equilibrium, and its payoff is $x$ by @eq:rpgm-recursion. With the first step and the monotonicity of $B$, $B(W) \subset B(\mathcal{E}(\delta)) \subset \mathcal{E}(\delta)$.

*Part 2.* Let $x = U(\sigma)$ for a pure subgame perfect equilibrium $\sigma$. Put $a = \sigma(\varnothing)$ and $\gamma(a') = U(\sigma|_{(a')})$. Each continuation $\sigma|_{(a')}$ is a pure subgame perfect equilibrium, since its continuations are continuations of $\sigma$. So $\gamma$ maps $A$ into $\mathcal{E}(\delta)$. By @eq:rpgm-recursion, $x = (1 - \delta) u(a) + \delta \gamma(a)$. The test @eq:rpgm-one-shot at $\varnothing$ is @eq:rpgm-admissible, so $(a, \gamma)$ is admissible, and $x \in B(\mathcal{E}(\delta))$. With the second step of part 1, $\mathcal{E}(\delta) = B(\mathcal{E}(\delta))$.

Finally, $\mathcal{E}(\delta) \subset V$ by @prop:rpgm-minmax-bound, so it is bounded, and part 2 shows that it is self-generating. Part 1 shows that it contains every bounded self-generating set.
:::

The set $\mathcal{E}(\delta)$ may be empty. In matching pennies $w = (0, 0)$ and the payoffs add up to $0$, so by @prop:rpgm-minmax-bound every subgame perfect equilibrium and each of its continuations pays $(0, 0)$. In a pure profile one player loses in period $0$ and gets $-(1 - \delta) + \delta \cdot 0$. By switching his action he would get $(1 - \delta) + \delta \cdot 0$. So there is no pure subgame perfect equilibrium. The boundedness in part 1 is needed. It lets the payoff of the automaton be computed from the promises. Without it, the set $W = \{ (x, x) : x \ge 1 \}$ would be self-generating in the prisoner's dilemma, by promises that grow without end, although its points with $x > 3$ are not feasible.

::: example ex:rpgm-self-generation-pd (Grim trigger by self-generation)
In the prisoner's dilemma let $W = \{ (3, 3), (1, 1) \}$. The point $(1, 1)$ is the value of $(a, \gamma)$ with $a = (D, D)$ and $\gamma \equiv (1, 1)$, which is admissible since $(D, D)$ is a stage equilibrium. The point $(3, 3)$ is the value of $a = (C, C)$ with $\gamma(C, C) = (3, 3)$ and $\gamma(a') = (1, 1)$ for $a' \ne (C, C)$. This pair is admissible if $3 \ge (1 - \delta) 5 + \delta$, that is $\delta \ge \frac12$. So for $\delta \ge \frac12$ the set $W$ is self-generating, and $(3, 3) \in \mathcal{E}(\delta)$. The automaton of the proof is grim trigger.

Larger sets give more. For $\delta = \frac34$ let $L$ be the segment of the line $3x + 2y = 15$ between $(\frac{13}{3}, 1)$ and $(3, 3)$, and let $L'$ be its mirror image. A point $(x, y) \in L$ with $y \le \frac94$ is the value of $(D, C)$ with the promise $(x', y') = (\frac{4x - 5}{3}, \frac{4y}{3})$, which lies on $L$ again (@fig:rpgm-self-generation). @exr:rpgm-self-generating-pd shows that $L \cup L' \cup \{ (1, 1) \}$ is self-generating, so it lies in $\mathcal{E}(\frac34)$.
:::

::: figure fig:rpgm-self-generation {fig=c21-rpgm-self-generation width=0.55}
Self-generation in the prisoner's dilemma with $\delta = \frac34$. The point $x = (4, \frac32)$ on the segment $L$ is the value $\frac14 u(D, C) + \frac34 \gamma$ with $u(D, C) = (5, 0)$ and the promise $\gamma = (\frac{11}{3}, 2)$, which lies on $L$ again. The two thick segments and the point $(1, 1)$ form a self-generating set. The shaded quadrilateral holds the feasible and individually rational payoffs.
:::

Abreu, Pearce and Stacchetti introduced these ideas for games in which the players see only a public signal of the actions. They define the map $B$ for that setting and prove two results. A bounded self-generating set $W$ has $B(W) \subset V$, where $V$ is now their set of equilibrium payoffs (their Theorem 1), and $V = B(V)$ (their Theorem 2). Together these say that $V$ is the largest bounded fixed point of $B$ [@abreu1990, pp. 1047 to 1049]. Kandori describes the set of equilibrium payoffs in the same way, as the largest bounded set $W$ with $W \subset B(W)$ [@kandori2008, p. 10]. For such games Fudenberg, Levine and Maskin proved a folk theorem. Its main condition asks for action profiles at which, for any two players, no deviation of one and no deviation of the other give the same law of the public outcome [@fudenberg1994].

::: check chk:rpgm-self-generation
1. Show that $\{ (1, 1) \}$ is a self-generating set of the prisoner's dilemma for every $\delta$. Which automaton does the proof build from it?
2. For which $\delta$ is $(3, 3)$ in $B(\{ (3, 3), (1, 1) \})$, with the promise $(1, 1)$ after every profile other than $(C, C)$?
:::
