---
title: Hercules and the hydra
---

The second task of Hercules was to kill the hydra of Lerna, an animal with many heads. When he cut off one head, new ones grew. Kirby and Paris made a mathematical game from this story and published it together with their theorem on Goodstein sequences [@kirby1982]. The hydra is a tree, the heads are its leaves, and the new heads grow in a definite way. Hercules cuts one head in each step. The hydra becomes larger and larger. Can he win?

## The rules

::: definition def:indp-hydra (Hydra and battle) {lean="none: planned in math3-lean on the codes of Chapter 3"}
A *hydra* is a finite rooted tree in which the children of each node have an order from left to right. A *head* is a node without children that is not the root.

The **hydra game** goes on in *stages*, which are numbered by $s, s + 1, s + 2, \dots$ from a first stage $s \ge 0$. At stage $n$ Hercules chooses a head $x$ and cuts it off. Let $p$ be the parent of $x$.

1. If $p$ is the root, nothing grows.
2. If $p$ is not the root, let $q$ be the parent of $p$, and let $T$ be the part of the hydra from $p$ upwards after the cut. The hydra grows $n$ new copies of $T$ at $q$, right next to $T$. So $q$ now has $n + 1$ equal branches in the place of the one that was damaged.

Then stage $n + 1$ begins. The *battle* ends when only the root is left, and then Hercules has won. A *strategy* is a rule that says which head he cuts.
:::

The number of new copies is the number of the stage. So the hydra grows faster and faster. @fig:indp-hydra-step shows one cut at stage 2.

::: figure fig:indp-hydra-step {fig=f13-indp-hydra-step width=0.95}
A cut at stage 2. On the left is the hydra before the cut, with the head to be cut marked. Its parent $p$ keeps one head. On the right is the hydra after the cut. Two copies of the damaged branch have grown at the grandparent $q$, so there are three equal branches. The other parts of the hydra do not change.
:::

::: example ex:indp-small-battles (Small hydras)
All battles begin at stage 1.

1. *One head on the root.* Hercules cuts it and wins after 1 step. With $k$ heads on the root he needs $k$ steps, because nothing grows.
2. *One head on a neck.* The root has one child $p$, and $p$ has one child $x$. Hercules cuts $x$ at stage 1. Now $p$ has no children, and the root gets 1 copy of $p$. So there are two heads on the root, and he needs 2 more steps. This makes 3 steps.
3. *A neck and a head.* To the hydra of part 2 we add one head at the root. If Hercules cuts this head first, the neck is cut at stage 2 and gives three heads. This makes $1 + 1 + 3 = 5$ steps. If he begins with the neck, he has $1 + 3 = 4$ steps.

So the order of the cuts changes the length.
:::

@fig:indp-hydra-battle shows the beginning of a longer battle. The hydra is a path with three edges, and it has one head. After two steps it has three heads, and after three steps it has six.

::: figure fig:indp-hydra-battle {fig=f13-indp-hydra-battle width=0.95}
The first eight hydras of a battle that begins at stage 1 with a path of three edges. Hercules always cuts the head on the right. Below each hydra stand its stage and its ordinal. The battle takes 37 steps.
:::

## The ordinal of a hydra

The number of heads can go up in a step, and so can the number of nodes. What goes down? The damaged branch becomes simpler, and the hydra gets many copies of the simpler branch in return. This is the situation of @thm:onot-multiset: one thing is replaced by any finite number of smaller things. To use it at all heights at once we give each node an ordinal.

A node without children gets the ordinal 0. If the children of a node have the ordinals $\alpha_1, \dots, \alpha_k$, the node gets
$$ \omega^{\alpha_1} \oplus \omega^{\alpha_2} \oplus \dots \oplus \omega^{\alpha_k} , $$ {#eq:indp-hydra-ordinal}
with the natural sum of @def:onot-natural-sum. The *ordinal of the hydra* is the ordinal of its root. The natural sum does not depend on the order, so the order of the branches has no influence on the ordinal. By @prop:onot-trees the ordinal tells us the hydra except for this order: codes are rooted trees, and each code below $\varepsilon_0$ is the ordinal of a hydra.

Four examples. The hydra that is only a root has the ordinal 0. With $k$ heads on the root it is $k$. The neck of @ex:indp-small-battles has the ordinal $\omega^1 = \omega$, and with one more head it is $\omega + 1$. A path with three edges has $\omega^\omega$. A path with $k + 2$ edges has the ordinal $e_k$, since one more edge below puts $\omega$ below.

The ordinals of the eight hydras in @fig:indp-hydra-battle are
$$ \omega^\omega , \; \omega^2 , \; \omega \cdot 3 , \; \omega \cdot 2 + 4 , \; \omega \cdot 2 + 3 , \; \omega \cdot 2 + 2 , \; \omega \cdot 2 + 1 , \; \omega \cdot 2 . $$
They fall in each step. Here is the reason.

::: theorem thm:indp-hydra-ends (Hercules always wins) {lean="none: planned in math3-lean on the codes of Chapter 3"}
Each cut makes the ordinal of the hydra smaller. So each battle ends, from each hydra and each first stage, with each strategy. This remains true if the hydra may choose in each step any finite number of new copies, in the place of the number of the stage.
:::

::: proof
Let the hydra grow $r$ copies in the step, where $r$ is any natural number. We follow the ordinals from the cut down to the root.

*At the parent.* Let $\rho$ be the ordinal of $p$ after the cut. Before the cut $p$ had one more child, the head $x$ with the ordinal 0. So its ordinal was $\rho \oplus \omega^0 = \rho \oplus 1$. By part 2 of @prop:onot-natural-sum, $\rho < \rho \oplus 1$. If $p$ is the root, this is the claim.

*At the grandparent.* Let $p$ have the parent $q$, and let $\sigma$ be the natural sum of the powers for the other children of $q$. The ordinal of $q$ was $\sigma \oplus \omega^{\rho \oplus 1}$. Now it is $\sigma \oplus \omega^\rho \cdot (r + 1)$, because the $r + 1$ equal branches give $r + 1$ equal terms. From $\rho < \rho \oplus 1$ we get $\omega^\rho < \omega^{\rho \oplus 1}$. By part 4 of @prop:onot-natural-sum a natural sum of finitely many ordinals below $\omega^{\rho \oplus 1}$ is below $\omega^{\rho \oplus 1}$. So $\omega^\rho \cdot (r + 1) < \omega^{\rho \oplus 1}$. By part 2 of the proposition the ordinal of $q$ becomes smaller.

*Further down.* Let a node $z$ have a child $y$ whose ordinal went from $\eta$ to $\eta' < \eta$, and let nothing else change at $z$. The ordinal of $z$ went from $\sigma \oplus \omega^\eta$ to $\sigma \oplus \omega^{\eta'}$, where $\sigma$ belongs to the other children. It became smaller too. We use this for the nodes from $q$ down to the root. So the ordinal of the hydra becomes smaller.

An endless battle would give an endless descending sequence of ordinals, and there is none. So each battle ends. It can end only when there is no head left, and then only the root is there.
:::

The theorem has a surprising side: Hercules cannot play badly. He needs no plan, and no plan can save the hydra. It may grow a million copies at stage 1 and still loses.

::: pitfall pit:indp-hydra-below (Where the copies grow)
The copies grow at the *grandparent* of the cut head, one level below the wound. If they could grow at the parent, the hydra could win. Cut a head and let two new heads grow at the same node: then the battle never ends. The proof needs that a whole branch is replaced by copies of a smaller branch, and two new heads are not smaller than the old one.
:::

## How long can a battle be?

With the numbers of the rules, and not with free numbers of copies, the length has a bound. In each step there are finitely many heads to choose from. Consider the tree of all battles from one hydra $h$ at one stage $s$. Each node of it has finitely many successors, and by the theorem it has no endless path. By the lemma of Kőnig it is finite. So there is a longest battle from $(h, s)$. If the hydra may choose the number of copies, the argument fails, and there is no bound even for the hydra of part 2 of @ex:indp-small-battles.

For small hydras a program can look at all battles from stage 1.

| Hydra | Shortest battle | Longest battle |
| --- | --- | --- |
| $\omega$ | 3 | 3 |
| $\omega + 1$ | 4 | 5 |
| $\omega \cdot 2$ | 7 | 9 |
| $\omega^2$ | 10 | 13 |

In these four cases the longest battle comes from one strategy: always cut the head on the right, if the smaller branches stand on the right. The next section studies this strategy.

::: check chk:indp-hydra

1. Draw a hydra with the ordinal $\omega^{\omega + 2} + \omega$. How many heads does it have?
2. A cut at stage 3 hits a head whose parent has two more heads and whose grandparent is the root. How does the ordinal change?
3. Why does the proof use the natural sum and not the ordinary sum of ordinals?
4. Hercules cuts two heads in each step, one after the other, and both cuts count for the same stage. Does he still win always?
:::
