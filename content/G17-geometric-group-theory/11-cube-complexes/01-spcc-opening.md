---
title: Squares and commuting letters
---

Let four circles $a, b, c, d$ meet in one point. We glue three squares to them, along the words $[a, b]$, $[b, c]$ and $[c, d]$. The new space $S$ has the fundamental group
$$ A = \langle a, b, c, d \mid [a, b], \ [b, c], \ [c, d] \rangle $$
by @prop:cw-presentation. The four letters and the three pairs form the graph of @fig:spcc-opening (a), a path with four vertices. So the graph determines both $S$ and $A$.

::: example ex:spcc-two-words (Two words)
1. The word $c\,a\,b\,a^{-1}c^{-1}b^{-1}$ is $1$ in $A$. Since $a$ commutes with $b$, we may exchange $b$ and $a^{-1}$. This gives $c\,a\,a^{-1}b\,c^{-1}b^{-1}$, and after a cancellation $c\,b\,c^{-1}b^{-1}$. This word is the inverse of the relation $[b, c]$.
2. The word $a\,d\,a^{-1}d^{-1}$ is not $1$ in $A$. Let $F_2$ be the free group on $x, y$. The map $a \mapsto x$, $d \mapsto y$, $b \mapsto 1$, $c \mapsto 1$ sends the three relations to $1$, so it extends to a homomorphism $A \to F_2$ (@thm:pres-dyck). The image of the word is $[x, y] \neq 1$.
:::

In the first case we used two moves: exchange two neighbouring letters that commute, and cancel. In the second case we needed a new idea for one word. We would like to know that the two moves decide each case.

The space $S$ contains more than the presentation. The line through the middle of a square that starts at the midpoint of a side $b$ ends at the midpoint of the opposite side, which is also $b$. So these lines close up. In $S$ there are four of them, one for each letter, and two of them cross exactly if the letters commute. The crossing pattern of the lines gives the graph back. This observation has a converse, and it turns many complexes of squares into subcomplexes of finite covers of spaces like $S$.

We ask three questions:

1. How can we decide whether a word is $1$, and which subgroups can we read from the graph?
2. Which other groups are subgroups of such a group?
3. Can finite quotients of the group separate its elements, and separate an element from a subgroup?

The answers are in Sections 11.4, 11.5 and 11.6. Before that we need cubes of all dimensions, since three letters that commute with each other fill a cube.

::: check chk:spcc-opening
1. Is $b\,d\,b^{-1}d^{-1}$ equal to $1$ in $A$?
2. Find two letters that generate a subgroup $\mathbb{Z}^2$, and two that generate a free group of rank $2$. For the first pair, show that there is no further relation: find a homomorphism $A \to \mathbb{Z}^2$.
:::
