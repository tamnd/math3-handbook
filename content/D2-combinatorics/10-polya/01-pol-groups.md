---
title: Groups of permutations
---

A symmetry of an object permutes its parts. A rotation of a cube permutes its 6 faces, a turn of a necklace permutes the places of its beads, and a relabelling of the vertices of a graph permutes its pairs of vertices. The symmetries of an object have two properties: two symmetries done one after the other give a symmetry, and each symmetry can be undone. This section turns these two properties into a definition, and proves the one fact about such sets that the chapter needs.

## Permutation groups

As in D1, a [[permutation]] of a finite set $X$ is a bijection $X \to X$. We write $g h$ for the composition $g \circ h$, which applies $h$ first, and $e$ for the identity.

::: definition def:pol-permutation-group (Permutation group)
A **permutation group** on a finite set $X$ is a nonempty set $G$ of permutations of $X$ such that $g h \in G$ and $g^{-1} \in G$ for all $g, h \in G$.
:::

::: lean def:pol-permutation-group
:::

If $g \in G$, then $e = g g^{-1} \in G$. So each permutation group holds the identity. The number $\lvert G \rvert$ of its elements is its order. Four examples run through the chapter.

1. The [cyclic group]{.idx} $C_n$ on the places $\{0, 1, \dots, n - 1\}$ holds the $n$ turns $\rho^r : i \mapsto i + r \pmod{n}$, for $0 \le r < n$. Since $\rho^r \rho^s = \rho^{r+s}$ and $(\rho^r)^{-1} = \rho^{n-r}$, it is a permutation group of order $n$.
2. The [dihedral group]{.idx} $D_n$ on the same places holds the $n$ turns and the $n$ reflections $\tau_r : i \mapsto r - i \pmod{n}$. Put the places at the corners of a regular $n$-gon. Then the turns are its rotations and the $\tau_r$ are its mirror images. You can check that $\tau_r \tau_s = \rho^{r-s}$, $\tau_r \rho^s = \tau_{r-s}$ and $\rho^s \tau_r = \tau_{r+s}$, so $D_n$ is a permutation group of order $2n$.
3. The [symmetric group]{.idx} $S_n$ holds all the $n!$ permutations of $[n]$.
4. The rotations of a cube form a permutation group on its 6 faces, on its 8 corners and on its 12 edges. We find its order below.

## Actions, orbits and stabilizers

A colouring of the faces of a cube is not a face, but a rotation moves it too. So we need a group that permutes one set and moves the elements of a second set.

Let $G$ be a permutation group on $X$, and let $Y$ be a finite set. Suppose that each $g \in G$ gives a permutation $y \mapsto g \cdot y$ of $Y$, with $(g h) \cdot y = g \cdot (h \cdot y)$ for all $g, h \in G$ and $y \in Y$. Then we say that $G$ acts on $Y$. Since $e \cdot y = e \cdot (e \cdot y)$ and $y \mapsto e \cdot y$ is a bijection, $e \cdot y = y$. Then $g^{-1} \cdot (g \cdot y) = e \cdot y = y$, so $g^{-1}$ undoes $g$ on $Y$ too.

The first example is $Y = X$, with $g \cdot x = g(x)$. The second is the set $Y$ of the colourings of $X$. A colouring is a map $f : X \to K$ to a finite set $K$ of colours, and we let
$$ g \cdot f = f \circ g^{-1} . $$ {#eq:pol-colouring-action}
The colour of $g \cdot f$ at the point $g(x)$ is the colour of $f$ at $x$, so $g$ carries the colours along with the points. The rule $(g h) \cdot f = f \circ h^{-1} \circ g^{-1} = g \cdot (h \cdot f)$ holds, and the inverse in @eq:pol-colouring-action is there to make it hold.

Let $G$ act on $Y$. The [orbit]{.idx} of $y \in Y$ is the set $G \cdot y = \{ g \cdot y : g \in G \}$, and its [stabilizer]{.idx} is the set $G_y = \{ g \in G : g \cdot y = y \}$. Write $y \sim y'$ when $y' = g \cdot y$ for some $g \in G$. The relation is reflexive, since $e \cdot y = y$. It is symmetric, since $y = g^{-1} \cdot y'$. It is transitive, since $g' \cdot (g \cdot y) = (g' g) \cdot y$. So it is an equivalence relation, and the orbits are its classes. The orbits split $Y$ into disjoint parts, and counting up to symmetry means counting the orbits.

For the colourings of the cube, two colourings are in the same orbit exactly when a rotation takes one to the other. The 10 cubes of @fig:pol-opening are one colouring from each orbit. For the words of length $n$ over $k$ letters, a turn $\rho$ of the places acts by @eq:pol-colouring-action and moves each letter one place on. The orbits are the necklaces of D1 and Chapter 7.

## The orbit-stabilizer theorem

@fig:pol-necklace-orbits shows the 16 binary words of length 4 under the turns of $C_4$. The orbits have 1, 4, 4, 2, 4 and 1 words. The stabilizer of $0000$ is all of $C_4$. The stabilizer of $0101$ is $\{ e, \rho^2 \}$, and the stabilizer of $0011$ is $\{ e \}$. In each orbit, the size of the orbit times the size of a stabilizer is 4.

::: figure fig:pol-necklace-orbits {fig=d2-pol-necklace-orbits width=1.0}
The 16 binary words of length 4 in the 6 orbits of the turns. Each column is one orbit, with the number of its words at the top and the turns that fix one of its words at the bottom. The coloured columns are the orbits with a stabilizer of 1 element. In each column the two numbers multiply to $\lvert C_4 \rvert = 4$.
:::

::: theorem thm:pol-orbit-stabilizer (Orbit-stabilizer theorem)
Let a permutation group $G$ act on a finite set $Y$, and let $y \in Y$. Then the stabilizer $G_y$ is a permutation group, and
$$ \lvert G \cdot y \rvert \cdot \lvert G_y \rvert = \lvert G \rvert . $$
:::

::: proof
If $g \cdot y = y$ and $h \cdot y = y$, then $(g h) \cdot y = g \cdot y = y$, and $g^{-1} \cdot y = g^{-1} \cdot (g \cdot y) = y$. So $G_y$ is closed under products and inverses, and it holds $e$.

Sort the elements of $G$ by the point $g \cdot y$ of the orbit. Fix $z = g_0 \cdot y$ in the orbit. If $g \cdot y = z$, then $(g_0^{-1} g) \cdot y = g_0^{-1} \cdot z = y$, so $g_0^{-1} g \in G_y$ and $g = g_0 h$ with $h \in G_y$. Conversely, $(g_0 h) \cdot y = g_0 \cdot y = z$ for each $h \in G_y$. The map $h \mapsto g_0 h$ is injective, so exactly $\lvert G_y \rvert$ elements of $G$ send $y$ to $z$. Each of the $\lvert G \cdot y \rvert$ points of the orbit gets this many, and every element of $G$ sends $y$ to one of them.
:::

::: lean thm:pol-orbit-stabilizer
:::

The theorem finds the order of the group of rotations of a cube. A rotation can take the top face to each of the 6 faces, so the orbit of the top face has 6 elements. A rotation that keeps the top face in place keeps the bottom face too, so it turns the cube about the vertical axis by $0$, $90$, $180$ or $270$ degrees. The stabilizer of the top face has 4 elements, and the group has $6 \cdot 4 = 24$.

The theorem also explains why division failed in D1. If $G$ acts on $Y$ and each stabilizer is $\{e\}$, then each orbit has $\lvert G \rvert$ elements, and there are $\lvert Y \rvert / \lvert G \rvert$ orbits. A seating of $n$ people at a round table is fixed only by $e$, so division works there. A word like $0101$ has a larger stabilizer and a smaller orbit, and division fails.

::: check chk:pol-groups
1. Show that the set of the turns $\rho^0$ and $\rho^3$ of the places $\{0, \dots, 5\}$ is a permutation group, and find the orbit and the stabilizer of the word $001001$ under all of $C_6$.
2. Find the orbit and the stabilizer of the word $0110$ under $D_4$, and check @thm:pol-orbit-stabilizer.
3. Use @thm:pol-orbit-stabilizer to find the number of rotations of a regular tetrahedron.
:::
