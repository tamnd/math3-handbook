---
title: Which part controls the rest?
---

Take an element $g \in S_4$ that commutes with each element of $V_4 = \{1, (1\ 2)(3\ 4), (1\ 3)(2\ 4), (1\ 4)(2\ 3)\}$. The group $V_4$ sends the point 1 to each of the four points, so some $v \in V_4$ has $v(1) = g(1)$. Then $h = v^{-1}g$ fixes 1 and still commutes with $V_4$. For $w \in V_4$ we get $h(w(1)) = w(h(1)) = w(1)$, so $h$ fixes all points. Hence $g = v$ lies in $V_4$.

This small fact tells us much about $S_4$. Each $g$ acts on the normal subgroup $V_4$ by the conjugation $x \mapsto gxg^{-1}$. This gives a homomorphism $S_4 \to \operatorname{Aut}(V_4)$, and its kernel is the centralizer of $V_4$, which is $V_4$ itself. So $S_4/V_4$ is a group of automorphisms of $V_4$. As $\operatorname{Aut}(V_4)$ has only 6 elements, a group with such a normal subgroup $V_4$ has at most 24 elements.

## A normal subgroup that contains its centralizer

Let $N$ be a normal subgroup of a finite group $G$. The conjugation gives a homomorphism
$$
G \to \operatorname{Aut}(N), \quad g \mapsto (x \mapsto gxg^{-1}), \qquad \text{with kernel } C_G(N) .
$$ {#eq:gfit-action}
If $C_G(N) \le N$, then the kernel is $Z(N)$. So $G/Z(N)$ embeds in $\operatorname{Aut}(N)$, and
$$
|G| \text{ divides } |Z(N)| \cdot |\operatorname{Aut}(N)| .
$$ {#eq:gfit-bound}
We then say that $N$ controls $G$. Only finitely many groups $G$ are possible for a given $N$, and each quotient $G/Z(N)$ is a subgroup of $\operatorname{Aut}(N)$.

The choice $N = G$ always has this property. The subgroup $N$ helps only if it is simpler than $G$. In $S_4$ it is abelian. Can we always find a normal subgroup $N$ of a simple form that controls $G$?

## Two groups where a nilpotent subgroup fails

In $S_5$ the normal subgroups are $1$, $A_5$ and $S_5$ (@cor:alt-normal-sn). Only $1$ is nilpotent, and its centralizer is all of $S_5$. So no nilpotent normal subgroup controls $S_5$. But $A_5$ does. Its centralizer is a normal subgroup that does not contain $A_5$, so it is $1$. By @eq:gfit-action the group $S_5$ embeds in $\operatorname{Aut}(A_5)$. Here a simple group takes the place of $V_4$, as in the right part of @fig:gfit-opening.

Now we make a group that needs both kinds. In $\mathrm{GL}_2(5)$ the scalar matrix $2I$ has order 4, and $(2I)^2 = 4I = -I$. Let
$$
G = \mathrm{SL}_2(5) \cdot \langle 2I \rangle .
$$ {#eq:gfit-sl25-four}
The group $\mathrm{SL}_2(5)$ has order 120 and meets $Z = \langle 2I \rangle$ in $\{\pm I\}$. So $|G| = 120 \cdot 4/2 = 240$. We use two facts about $\mathrm{SL}_2(5)$ that Section 7.4 comes back to: the quotient by $\{\pm I\}$ is isomorphic to $A_5$, and the group is equal to its derived subgroup.

::: example ex:gfit-sl25-four (Neither the center nor a simple group)
Let $N$ be a nilpotent normal subgroup of the group $G$ in @eq:gfit-sl25-four. The image of $N$ in $G/Z \cong A_5$ is nilpotent and normal, so it is $1$, and $N \le Z$. The largest nilpotent normal subgroup is $Z$. Its centralizer is $G$, since scalar matrices commute with everything. So $Z$ does not control $G$.

A nonabelian simple group does not help either, because $G$ has no nonabelian simple normal subgroup $N$. Such an $N$ would meet $Z$ in $1$ and have the image $A_5$ in $G/Z$. Then $G = N \times Z$ and $G' = N' = N$ has order 60. But $\mathrm{SL}_2(5)$ is its own derived subgroup, so it lies in $G'$, and it has 120 elements.

Finally, $\mathrm{SL}_2(5)$ is normal, but its centralizer contains the element $2I$, which is not in $\mathrm{SL}_2(5)$. In this group we need the product of $Z$ and $\mathrm{SL}_2(5)$, and this product is $G$.
:::

## What the chapter finds

Here are the four groups that we use most in this chapter. The last column is the subgroup $F^*(G)$ of Section 7.5.

| Group $G$ | Order | Largest nilpotent normal subgroup | Order of its centralizer | $F^*(G)$ |
| --- | --- | --- | --- | --- |
| $S_4$ | 24 | $V_4$ | 4 | $V_4$ |
| $S_5$ | 120 | $1$ | 120 | $A_5$ |
| $\mathrm{SL}_2(5) \cdot \langle 2I \rangle$ | 240 | $\langle 2I \rangle$ | 240 | $G$ |
| $A_5 \times S_4$ | 1440 | $1 \times V_4$ | 240 | $A_5 \times V_4$ |

For the solvable group $S_4$ the largest nilpotent normal subgroup is enough. Section 7.2 proves this for all finite solvable groups. For the others we must add normal pieces such as $A_5$ and $\mathrm{SL}_2(5)$. The right pieces are not always normal in $G$. In $A_5 \wr \mathbb{Z}/2$ the two factors $A_5$ are exchanged, and each one is normal only in $A_5 \times A_5$. So Section 7.3 first studies subgroups that we reach by several steps, each one normal in the next.

The final answer is that $F^*(G)$ contains its centralizer in every finite group $G$. It is a product of two parts that commute: a nilpotent group, and a product of pieces that are simple up to their centers. The second half of the chapter uses this. If $G$ is $p$-solvable, one prime is enough. If $F^*(G)$ is simple, then $G$ lies between a simple group and its automorphism group.

::: check chk:gfit-opening
1. Show that the subgroup $\{1, (1\ 2)(3\ 4)\}$ of $V_4$ does not contain its centralizer in $S_4$. How large is this centralizer?
2. A finite group $G$ has a normal subgroup $N$ of order 7 with $C_G(N) = N$. Which orders of $G$ does @eq:gfit-bound allow?
3. In $S_3 \times \mathbb{Z}/2$, which normal subgroup of order 6 contains its centralizer and is abelian?
:::
