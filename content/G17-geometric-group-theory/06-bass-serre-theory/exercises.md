---
title: Exercises
---

::: exercise exr:bsth-circle {level=1}
Let $n \in \mathbb{Z}$ act on the line by $x \mapsto x + 3n$. Describe the quotient graph, and check @eq:bsth-rank.
:::

::: exercise exr:bsth-five-letters {level=1}
Find the normal form of $su^5s^3u^{-2}su^3sus$ in $\mathbb{Z}/2 * \mathbb{Z}/3 = \langle s, u \mid s^2, u^3 \rangle$, and that of its inverse.
:::

::: exercise exr:bsth-valences {level=1}
Which valences has the tree of $\mathbb{Z}/4 *_{\mathbb{Z}/2} \mathbb{Z}/6$? For which amalgams is the tree a line?
:::

::: exercise exr:bsth-fa-quotient {level=1}
Show that each quotient of a group with property FA has property FA.
:::

::: exercise exr:bsth-free-in-amalgam {level=2}
Let $[A : C] \geq 2$ and $[B : C] \geq 3$. Show that $A *_C B$ contains a free group of rank $2$. Start with $a \in A \setminus C$ and with elements $b, b' \in B \setminus C$ for which $bC \neq b'C$.
:::

::: exercise exr:bsth-centre {level=2}
Let $C \neq A$ and $C \neq B$. Show that the centre of $A *_C B$ lies in $C$.
:::

::: exercise exr:bsth-trefoil {level=2}
Show that the centre of the trefoil group $\langle a, b \mid a^2 = b^3 \rangle$ is infinite cyclic.
:::

::: exercise exr:bsth-hnn-torsion {level=2}
Show with Britton's lemma, and without the tree, that each element of finite order of an HNN extension is conjugate to an element of the base group.
:::

::: exercise exr:bsth-bs-finite {level=3}
Show that $BS(m, n)$ is residually finite only if $|m| = 1$, $|n| = 1$ or $|m| = |n|$. Compare the subgroups $\langle a^m \rangle$ and $\langle a^n \rangle$ in a finite quotient.
:::

::: exercise exr:bsth-fa-amalgam {level=3}
Let $H$ be a subgroup of $A *_C B$ with property FA. Show that $H$ lies in a conjugate of $A$ or of $B$. Deduce that each homomorphism from $SL(3, \mathbb{Z})$ to $SL(2, \mathbb{Z})$ is trivial.
:::

::: exercise exr:bsth-area {level=3}
Show that the word $[t^nat^{-n}, a]$ has the area $2^{n+1} - 2$ in $BS(1, 2)$. For the lower bound count at each $g$ how often a word runs through the edge from $g$ to $ga$, and let $\mathbb{Z}[G]$ keep the account.
:::

::: exercise exr:bsth-two-generators {level=4 source=higmanneumann1949}
Show that each countable group is a subgroup of a group with two generators.
:::

::: exercise exr:bsth-random-matrices {level=2 compute=true}
Write $200$ random matrices of $SL(2, \mathbb{Z})$ as words in $S$ and $U$, and check the words. How long are they?
:::

::: exercise exr:bsth-lean-orders {level=2 lean=true}
Prove in Lean that the matrices $S$ and $U$ of @thm:bsth-sl2 satisfy $S^2 = U^3 = -I$ and have the orders $4$ and $6$.
:::

## Talk about it

1. Explain without formulas why a group that acts on a tree is easier to understand than a group that acts on a grid.
2. A word in $BS(2, 3)$ is a walk in a tree. What does a pinch look like for the walker, and why can a long walk end at the start only if there is one?
