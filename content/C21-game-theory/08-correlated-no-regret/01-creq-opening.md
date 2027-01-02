---
title: A traffic light for chicken
---

Two drivers drive at each other. Each driver can swerve, $S$, or go on, $G$. This is the game of chicken of @exr:sgam-chicken, with the driver of the rows as player 1:

|  | $S$ | $G$ |
| --- | --- | --- |
| $S$ | $(6, 6)$ | $(2, 7)$ |
| $G$ | $(7, 2)$ | $(0, 0)$ |

A driver who goes on while the other swerves gets $7$, and the other gets $2$. If both go on, they crash and get $0$.

## Three equilibria

The game has three Nash equilibria. The two pure equilibria are $(S, G)$ and $(G, S)$. They give $(2, 7)$ and $(7, 2)$, so each of them favors one driver. In the mixed equilibrium each driver swerves with the probability $q$ that makes the other driver indifferent. Against a driver who swerves with the probability $q$, the strategy $S$ gives $6 q + 2 (1 - q) = 2 + 4 q$, and $G$ gives $7 q$. These are equal at $q = \frac23$, and then each driver gets
$$ 2 + 4 \cdot \tfrac23 = \tfrac{14}{3} . $$
In the mixed equilibrium the drivers choose independently, so they crash with the probability $\frac13 \cdot \frac13 = \frac19$. Is there a better way to play?

## A light with three states

Put a traffic light at the crossing. The light draws one of the three profiles $(S, S)$, $(S, G)$ and $(G, S)$, each with the probability $\frac13$. It shows each driver only her own letter. A driver who sees $G$ knows that the other driver sees $S$. A driver who sees $S$ knows only that the profile is $(S, S)$ or $(S, G)$ for player 1, or $(S, S)$ or $(G, S)$ for player 2. So for her, the other driver sees $S$ or $G$, each with the probability $\frac12$.

Suppose that the other driver obeys the light. Does a driver gain if she disobeys?

- She sees $S$. If she obeys, she gets $\frac12 \cdot 6 + \frac12 \cdot 2 = 4$. If she goes on, she gets $\frac12 \cdot 7 + \frac12 \cdot 0 = \frac72$. So she obeys.
- She sees $G$. The other driver swerves. If she obeys, she gets $7$, and if she swerves, she gets $6$. So she obeys.

So each driver obeys if the other driver obeys. The drivers never crash, and each driver gets $\frac13 (6 + 2 + 7) = 5$. This is more than $\frac{14}{3}$, the payoff of the mixed equilibrium, and the light treats both drivers in the same way.

A light that draws $(S, G)$ or $(G, S)$, each with the probability $\frac12$, also works: a driver who sees $S$ knows that the other goes on, and $2 > 0$, and a driver who sees $G$ knows that the other swerves, and $7 > 6$. Each driver gets $\frac92$. This light is a fair coin that chooses one of the two pure equilibria, and everybody sees the coin. The light with three states is better, and it is not a mixture of equilibria. It works because the light keeps a secret. A driver who sees $S$ does not know which instruction the other driver sees.

## The best symmetric light

Can a light do still better? Let the light draw $(S, S)$ with the probability $p$, and $(S, G)$ and $(G, S)$ with the probability $\frac{1 - p}{2}$ each, for $0 \le p \le 1$. A driver who sees $G$ knows that the other driver swerves, and she obeys, since $7 > 6$. A driver sees $S$ with the probability $p + \frac{1 - p}{2} = \frac{1 + p}{2}$. Then the other driver sees $S$ with the conditional probability
$$ \frac{p}{(1 + p)/2} = \frac{2 p}{1 + p} , $$
and $G$ with the conditional probability $\frac{1 - p}{1 + p}$. So obedience gives her $\frac{12 p + 2 (1 - p)}{1 + p} = \frac{2 + 10 p}{1 + p}$, and going on gives her $\frac{14 p}{1 + p}$. She obeys exactly when $2 + 10 p \ge 14 p$, that is, when $p \le \frac12$. Each driver gets
$$ 6 p + \tfrac{1 - p}{2} (2 + 7) = \tfrac92 + \tfrac32 p , $$
which is largest at $p = \frac12$. The light
$$ \tfrac12 (S, S) + \tfrac14 (S, G) + \tfrac14 (G, S) $$
gives each driver $\frac{21}{4}$. At $p = \frac12$ a driver who sees $S$ is indifferent: obedience and going on both give her $\frac{14}{3}$. @sec:creq-correlated shows that no light that the drivers obey gives a total payoff larger than $\frac{21}{2}$, and that the light above is the only one that reaches it.

## What the chapter asks

A light of this kind is a probability $\mu$ on the set $S$ of profiles, together with the rule that each player sees only her own coordinate. We call $\mu$ a correlated equilibrium if each player obeys when the others obey, whatever she sees. @sec:creq-correlated gives the definition, with linear inequalities in $\mu$, and shows that the correlated equilibria form a polytope. Every Nash equilibrium gives one, so the polytope is not empty. @sec:creq-existence proves that it is not empty with no fixed point theorem at all.

The second half of the chapter asks how players find such a light without a designer. Suppose that the drivers meet every day. Each evening a driver looks back, and she compares her total payoff with the payoff that each fixed strategy would have given her. The difference is her regret. @sec:creq-hedge gives an algorithm whose regret grows only like $\sqrt{T}$ over $T$ days, against every sequence of plays of the other driver. @sec:creq-minimax-regret and @sec:creq-swap-regret show what happens when all players use such algorithms: the frequencies of the profiles that they play come close to the set of coarse correlated equilibria, or of correlated equilibria for a stronger kind of regret. So the light of this section is what players who learn well produce, with no light at all.

::: check chk:creq-opening
1. A light draws each of the four profiles of chicken with the probability $\frac14$. Does a driver who sees $G$ obey?
2. The mixed equilibrium is a light too: it draws $S$ or $G$ for each driver independently, with the probability $\frac23$ of $S$. Check that a driver who sees $S$ is indifferent.
3. Why does no light give each driver $6$?
:::
