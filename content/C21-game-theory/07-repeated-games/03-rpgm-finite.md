---
title: Finite repetition
---

Suppose that the players know that the game ends after $T$ periods. The *finitely repeated game* $G^T$ is played in the periods $t = 0, \dots, T - 1$ as in @def:rpgm-repeated-game, without a public device, and player $i$ gets $\sum_{t < T} \delta^t \, \mathbb{E} \, u_i(a^t)$, now with $\delta \in (0, 1]$. For $\delta = 1$ this is the plain sum. Strategies are defined at the histories of length less than $T$, and $\sigma$ is a subgame perfect equilibrium if $\sigma|_h$ is a Nash equilibrium of the remaining game $G^{T - \ell(h)}$ for each history $h$ with $\ell(h) < T$. The game $G^T$ is a finite extensive game with simultaneous moves.

We first note one kind of equilibrium that every repeated game has, finite or not.

::: lemma lem:rpgm-stage-nash (Stage equilibria in every period) {lean="none: no Lean tie is planned"}
Let $\alpha^0, \alpha^1, \alpha^2, \dots$ be Nash equilibria of the mixed extension of $G$. The profile that plays $\alpha^t$ in period $t$ after every history is a subgame perfect equilibrium of $G^T$ and of $G^\infty(\delta)$.
:::

::: proof
The plan is to bound the payoff of a deviation period by period. Take a subgame that starts at a history of length $k$, a player $i$ and a strategy $\tau_i$ of the subgame. In period $t \ge k$ the others play $\alpha^t_{-i}$, whatever the history is. So take a history $h$ of length $t$ and a point $\omega$ of the device. Then player $i$ expects $u_i(\tau_i(h, \omega), \alpha^t_{-i}) \le u_i(\alpha^t)$. This holds since $\alpha^t$ is a Nash equilibrium of $G$, and $u_i$ is linear in the mixed action of $i$. Average over $h$ and $\omega$, and add up the periods with their weights. The payoff of $\tau_i$ in the subgame is at most the payoff of the profile.
:::

::: proposition prop:rpgm-finite-unique (A unique stage equilibrium) {lean="none: no Lean tie is planned"}
Suppose that the mixed extension of $G$ has exactly one Nash equilibrium $\alpha^*$. Then for each $T \ge 1$ and each $\delta \in (0, 1]$, the game $G^T$ has exactly one subgame perfect equilibrium: every player $i$ plays $\alpha_i^*$ after every history.
:::

::: proof
The plan is backward induction on the number of periods. The profile is subgame perfect by @lem:rpgm-stage-nash. We prove by induction on $T$ that there is no other. For $T = 1$, $G^1 = G$. Let $T \ge 2$, and let $\sigma$ be a subgame perfect equilibrium of $G^T$.

Take a history $h = (a^0)$ of length $1$. The continuations of $\sigma|_h$ are continuations of $\sigma$, since $(\sigma|_h)|_{h'} = \sigma|_{hh'}$. So $\sigma|_h$ is a subgame perfect equilibrium of $G^{T - 1}$, and by the induction hypothesis it plays $\alpha^*$ after every history. Its payoff to player $i$ is $c_i = u_i(\alpha^*) \sum_{t < T - 1} \delta^t$, the same for every $a^0$.

Now let player $i$ change $\sigma_i$ only in period $0$, to a mixed action $\alpha_i'$. After period $0$ nothing changes, so the payoff of $i$ becomes $u_i(\alpha_i', \sigma_{-i}(\varnothing)) + \delta c_i$. Since $\sigma$ is a Nash equilibrium of $G^T$, this is at most $u_i(\sigma(\varnothing)) + \delta c_i$. So $\sigma(\varnothing)$ is a Nash equilibrium of $G$, and $\sigma(\varnothing) = \alpha^*$. Together with the first step, $\sigma$ plays $\alpha^*$ after every history.
:::

In the prisoner's dilemma $D$ is strictly better than $C$ against each action. So $(D, D)$ is the only Nash equilibrium of the mixed extension: a mixed action that puts weight on $C$ is never a best response. So the finitely repeated prisoner's dilemma has exactly one subgame perfect equilibrium, with $(D, D)$ in every period, however large $T$ is. The argument unravels from the end: in the last period nothing can be rewarded or punished, so both defect; then nothing in period $T - 2$ can change period $T - 1$, and so on. @exr:rpgm-finite-pd shows more: every Nash equilibrium of the finitely repeated prisoner's dilemma plays $(D, D)$ in every period that is reached.

So there is a break between the finite and the infinite horizon. Kandori notes that this break rests on the uniqueness of the stage equilibrium [@kandori2008, p. 4]. If the stage game has several equilibria, a player can be rewarded near the end by a good equilibrium and punished by a bad one, and cooperation can start early. @exr:rpgm-two-equilibria gives an example. Benoit and Krishna proved the following, as Kandori reports. If each player has several equilibrium payoffs in the stage game, then a long finite horizon gives about the same scope for cooperation as the infinite one. Thus the folk theorem holds approximately for $G^T$ as $T \to \infty$ [@kandori2008, p. 4]. We state this and do not prove it. We did not open their paper of 1985 in Econometrica.

::: check chk:rpgm-finite
1. What does the unique subgame perfect equilibrium of the prisoner's dilemma repeated $3$ times give each player when $\delta = 1$?
2. Give two different subgame perfect equilibria of the battle of the sexes repeated twice.
:::
