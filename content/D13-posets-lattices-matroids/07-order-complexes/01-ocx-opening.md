---
title: A hexagon in the Boolean lattice
---

Take the Boolean lattice $B_3$ of the subsets of $\{1, 2, 3\}$, and remove its least element $\varnothing$ and its greatest element $\{1, 2, 3\}$. Six subsets are left: the three sets $1$, $2$, $3$ with one element and the three sets $12$, $13$, $23$ with two elements. Draw each of the six as a point. Join two points by a line when one set lies in the other. Each set with one element lies in two sets with two elements, so there are six lines. The picture is the hexagon of @fig:ocx-hexagon.

Now count, with a sign for each size. Give $-1$ to the empty set of points, $+1$ to each point and $-1$ to each line. The sum is
$$ -1 + 6 - 6 = -1 . $$
This is the Möbius function $\mu(\varnothing, \{1, 2, 3\}) = (-1)^3$ of @thm:mob-boolean. It is not by chance. By Hall's theorem (@thm:mob-hall), $\mu(s, t)$ is the sum of $(-1)^i c_i$, where $c_i$ counts the chains $s = u_0 < u_1 < \dots < u_i = t$. Here $c_1 = 1$, and a chain of length $2$ or $3$ is a point or a line of the hexagon, with $s$ and $t$ added. So $c_2 = 6$ and $c_3 = 6$.

For a set with four elements the same count needs one more term. The proper nonempty subsets of $\{1, 2, 3, 4\}$ are $14$ points. There are $36$ pairs of a smaller set in a larger one. There are $24$ chains of three sets, one for each order in which the four elements can be added, and each such chain is a triangle. The triangles fit together into the surface of a ball, drawn flat in @fig:ocx-sphere. The count is
$$ -1 + 14 - 36 + 24 = 1 = \mu_{B_4}(\varnothing, \{1, 2, 3, 4\}) . $$

So Hall's chain count is a count of the faces of a space, with signs. This chapter makes the space precise and uses it. A space can often be cut, glued, shrunk or built piece by piece, and each of these steps tells us something about $\mu$. We never use topology: every result is a statement about finite families of finite sets, with a proof by counting.

@sec:ocx-complexes defines complexes and the signed count, the *reduced Euler characteristic*. @sec:ocx-hall proves Hall's theorem in this language, and @sec:ocx-faces goes back from complexes to posets. @sec:ocx-dismantling removes elements one at a time, and it gives a fixed point theorem for posets. @sec:ocx-shellable builds a complex piece by piece, in a good order. @sec:ocx-labels and @sec:ocx-lattices label the covers of a poset and read $\mu$ from the labels, for the distributive lattices of Chapter 5 and the semimodular lattices of Chapter 4. @sec:ocx-ranks counts chains through chosen ranks.

## Conventions

All posets in this chapter are finite. A poset may be empty. As in D2 Chapter 9, a chain with $k + 1$ elements has the length $k$, and $x \lessdot y$ says that $y$ covers $x$. For $s < t$ in a poset $P$, the *open interval* $(s, t)$ is the subposet of the elements $z$ with $s < z < t$. It is empty when $t$ covers $s$. A poset with a least element $\hat{0}$ and a greatest element $\hat{1}$ is *bounded*. Its *proper part* is $\overline{P} = P \setminus \{\hat{0}, \hat{1}\}$, the open interval $(\hat{0}, \hat{1})$ when $\hat{0} \ne \hat{1}$. A graded poset has a rank function $\rho$ as in @def:mob-graded. We write $\mu(s, t)$ for the Möbius function of D2 Chapter 9 and $[n] = \{1, \dots, n\}$.

::: check chk:ocx-opening

1. List the six lines of the hexagon as pairs of sets.
2. In $B_4$, how many pairs $S \subset T$ of proper nonempty subsets have $\lvert S \rvert = 1$ and $\lvert T \rvert = 3$? Check that the three kinds of pairs give $36$ in total.
3. How many of the $24$ triangles contain the point $1$? How many contain the point $12$?
:::
