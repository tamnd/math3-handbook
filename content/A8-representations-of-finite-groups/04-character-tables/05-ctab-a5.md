---
title: The table of A5
---

## The classes

The group $A_5$ has $60$ elements: the identity, $15$ products of two transpositions, $20$ $3$-cycles and $24$ $5$-cycles. The first three sets are classes of $A_5$, since their centralizers in $S_5$ contain an odd permutation. For example, $(1\ 2)$ commutes with $(1\ 2)(3\ 4)$, and $(4\ 5)$ commutes with $(1\ 2\ 3)$. The centralizer of $g = (1\ 2\ 3\ 4\ 5)$ in $S_5$ has $120/24 = 5$ elements, so it is $\langle g \rangle \subseteq A_5$. By @prop:alt-class-split the $5$-cycles split into two classes of $12$. Let $K$ be the class of $g$, and $K'$ the class of $g^2 = (1\ 3\ 5\ 2\ 4)$. This is the class equation @eq:alt-a5-classes of A3.

So $g$ and $g^2$ are not conjugate in $A_5$ (A3, @ex:alt-classes-a5). Conjugation by $(1\ 2)$ maps $A_5$ to itself and $K$ to $K'$. Indeed, if it mapped $K$ to $K$, then every element of $S_5 = A_5 \cup (1\ 2)A_5$ would map $K$ to $K$, and $K$ would be the whole class of $g$ in $S_5$. The five classes give five irreducible characters, with $\sum \chi(1)^2 = 60$.

## Three rows from geometry

By A3, @exr:alt-icosahedron-a5, the rotation group of the regular icosahedron is isomorphic to $A_5$. Its action on $\mathbb{R}^3$ is a representation of degree $3$. A rotation through the angle $\theta$ has the eigenvalues $1, e^{i\theta}, e^{-i\theta}$, so its trace is $1 + 2\cos\theta$. @fig:ctab-icosahedron sorts the $59$ rotations other than $1$ by their axes, as in @fig:alt-icosahedron-classes.

::: figure fig:ctab-icosahedron {fig=a8-ctab-icosahedron width=0.95}
Left: the icosahedron with one axis of each kind, through two opposite vertices, through the centers of two opposite faces, and through the midpoints of two opposite edges. Right: the rotations by kind, with their numbers and traces. The turns through $\pm 2\pi/5$ have the trace $\varphi$, and the turns through $\pm 4\pi/5$ have the trace $1 - \varphi$.
:::

The values come from Section 4.4: $1 + 2\cos(2\pi/5) = \varphi$ and $1 + 2\cos(4\pi/5) = 1 - \varphi$. A turn through $2\pi/3$ has the trace $0$, and a half turn has the trace $-1$. A rotation of order $5$ through $2\pi/5$ maps to a $5$-cycle. If this lies in $K'$, compose the isomorphism with conjugation by $(1\ 2)$. Then it lies in $K$, and its square, a turn through $4\pi/5$, lies in $K'$. Conjugate matrices have equal traces, so the character $\chi_3$ of this representation takes the values
$$ \chi_3 = 3, -1, 0, \varphi, 1 - \varphi $$
on the classes of $1$, $(1\ 2)(3\ 4)$, $(1\ 2\ 3)$, $K$ and $K'$. With $\varphi^2 + (1 - \varphi)^2 = 2\varphi^2 - 2\varphi + 1 = 3$ we get
$$ \langle \chi_3, \chi_3 \rangle = \frac{1}{60}\left(9 + 15 + 0 + 12 \cdot 3\right) = 1 . $$
So $\chi_3$ is irreducible.

Let $c$ be conjugation by $(1\ 2)$. It is an automorphism of $A_5$, so $\chi_3' = \chi_3 \circ c$ is the character of an irreducible representation of degree $3$. It swaps the values on $K$ and $K'$:
$$ \chi_3' = 3, -1, 0, 1 - \varphi, \varphi . $$
Since $\varphi \ne 1 - \varphi$, it is a new character. The two rows differ by the sign of $\sqrt{5}$.

The permutation character $\pi$ of $A_5$ on $\{1, \dots, 5\}$ takes the values $5, 1, 2, 0, 0$. Then $\chi_4 = \pi - 1 = 4, 0, 1, -1, -1$ has the norm $\frac{1}{60}(16 + 0 + 20 + 12 + 12) = 1$, so it is irreducible.

## The last row

The degrees so far give $1 + 9 + 9 + 16 = 35$, so the last degree is $5$. By Section 4.2, the last row is $\chi_5(g) = -\frac{1}{5}(1 + 3\chi_3(g) + 3\chi_3'(g) + 4\chi_4(g))$ for $g \ne 1$. At $(1\ 2)(3\ 4)$ this is $-\frac{1}{5}(1 - 3 - 3) = 1$, and at $(1\ 2\ 3)$ it is $-\frac{1}{5}(1 + 4) = -1$. On $K$ and $K'$ it is $-\frac{1}{5}(1 + 3 - 4) = 0$, since $\chi_3 + \chi_3' = 1$ there. So $\chi_5 = 5, 1, -1, 0, 0$.

The symmetric square gives a second view of $\chi_5$. By @prop:chor-sym-alt, $\operatorname{Sym}^2$ of $\chi_3$ has the values $\frac{1}{2}(\chi_3(h)^2 + \chi_3(h^2))$. Since $g^2 \in K'$ and $(g^2)^2 = g^4 \in K$, this gives $6, 2, 0, 1, 1$. Its inner product with $1$ is $\frac{1}{60}(6 + 30 + 12 + 12) = 1$, and $\operatorname{Sym}^2\chi_3 - 1 = \chi_5$. So $\chi_5$ is the character of the representation on the quadratic forms on $\mathbb{R}^3$ with trace $0$.

::: theorem thm:ctab-a5 (The table of A5) {lean="none: the statement is a computation with a concrete character table, which is left to a later pass"}
The character table of $A_5$ is the following, with $\varphi = (1 + \sqrt{5})/2$.

| | $1$ | $(1\ 2)(3\ 4)$ | $(1\ 2\ 3)$ | $(1\ 2\ 3\ 4\ 5)$ | $(1\ 3\ 5\ 2\ 4)$ |
|---|---|---|---|---|---|
| size | $1$ | $15$ | $20$ | $12$ | $12$ |
| $1$ | $1$ | $1$ | $1$ | $1$ | $1$ |
| $\chi_3$ | $3$ | $-1$ | $0$ | $\varphi$ | $1 - \varphi$ |
| $\chi_3'$ | $3$ | $-1$ | $0$ | $1 - \varphi$ | $\varphi$ |
| $\chi_4$ | $4$ | $0$ | $1$ | $-1$ | $-1$ |
| $\chi_5$ | $5$ | $1$ | $-1$ | $0$ | $0$ |
:::

::: proof
The rows $1, \chi_3, \chi_3', \chi_4$ are irreducible characters with the norm $1$, and they are pairwise distinct, by the work above. The row $\chi_5 = \operatorname{Sym}^2\chi_3 - 1$ is a character, since $\operatorname{Sym}^2\chi_3$ contains $1$ once. Its norm is $\frac{1}{60}(25 + 15 + 20) = 1$, so it is irreducible, and its degree differs from the others. These are five irreducible characters, and $A_5$ has five classes, so the table is complete by @thm:chor-basis.
:::

@fig:ctab-a5 shows the table with its two symmetries. Conjugation by $(1\ 2)$ swaps the last two columns, and it also swaps the two rows of degree $3$.

::: figure fig:ctab-a5 {fig=a8-ctab-a5 width=0.95}
The table of $A_5$. The four entries $\varphi$ and $1 - \varphi$ are shaded. Above, conjugation by $(1\ 2)$ swaps the two classes of $5$-cycles. At the left, the same swap exchanges the two rows of degree $3$.
:::

## Simplicity from the table

The table shows again that $A_5$ is simple (@thm:alt-a5-simple). By @cor:ctab-simple it suffices that each row other than $1$ takes its degree only at $1$. The row $\chi_3$ takes the values $-1, 0, \varphi, 1 - \varphi$ off $1$, and none of these is $3$. The same holds for $\chi_3'$. The row $\chi_4$ has $0, 1, -1, -1$, and $\chi_5$ has $1, -1, 0, 0$. So every character other than $1$ is faithful. The proof in A3 used the class sizes $1, 15, 20, 12, 12$, which the table also gives.

The table also shows that each element of $A_5$ is conjugate to its inverse, since every column is real. For a $5$-cycle this is not obvious, since $g$ and $g^2$ are not conjugate.

::: check chk:ctab-a5
1. Check that $\langle \chi_3, \chi_3' \rangle = 0$.
2. Use the column of $(1\ 2\ 3\ 4\ 5)$ to find the order of its centralizer in $A_5$.
3. Show that the restriction of $\chi_3$ to the subgroup $A_4$ is the character $\psi$ of Section 4.4.
:::
