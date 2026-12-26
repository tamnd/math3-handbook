---
title: Counting with orbits
---

Shade some cells of a 2 by 2 grid. There are $2^4 = 16$ ways. If you may turn the grid, how many different patterns are there? @fig:act-square-colourings sorts the 16 patterns into the orbits of the rotation group $\mathbb{Z}/4$, and there are 6. The orbits have different sizes, 1, 4, 4, 2, 4 and 1, so you cannot divide 16 by 4. This section counts orbits without listing them.

::: figure fig:act-square-colourings {fig=a3-act-square-colourings width=0.95}
The 16 ways to shade the cells of a 2 by 2 grid, in the 6 orbits of the group of rotations. Two patterns are in one orbit when a turn takes one to the other. The orbits have sizes 1, 4, 4, 2, 4 and 1.
:::

## Burnside's lemma

Count the pairs $(g, x)$ with $g \cdot x = x$ in two ways. By the group elements, each $g$ gives $|X^g|$ pairs. By the points, each $x$ gives $|G_x|$ pairs, and $|G_x| = |G| / |G \cdot x|$ by @thm:act-orbit-stabilizer. So each orbit $O$ gives $\sum_{x \in O} |G|/|O| = |G|$ pairs, the same for every orbit. This is **Burnside's lemma**.

::: theorem thm:act-burnside (Burnside's lemma)
Let a finite group $G$ act on a finite set $X$. The number of orbits is the average number of fixed points,
$$ |X / G| = \frac{1}{|G|} \sum_{g \in G} |X^g| . $$ {#eq:act-burnside}
:::

::: proof
Let $F = \{ (g, x) \in G \times X : g \cdot x = x \}$. For fixed $g$ there are $|X^g|$ pairs, so $|F| = \sum_g |X^g|$. For fixed $x$ there are $|G_x|$ pairs, so
$$ |F| = \sum_{x \in X} |G_x| = \sum_{x \in X} \frac{|G|}{|G \cdot x|} . $$
Split the last sum by orbits. An orbit $O$ has $|O|$ points, each with $|G \cdot x| = |O|$, so it adds $|G|$. Hence $|F| = |G| \cdot |X / G|$. Divide by $|G|$.
:::

::: lean thm:act-burnside
:::

Here $X/G$ stands for the set of orbits. The lemma trades a hard count, the orbits, for easy counts, the fixed points of each element. And elements in one conjugacy class have the same number of fixed points, since $X^{hgh^{-1}} = h \cdot X^g$, so you count once for each class.

::: example ex:act-burnside-grid (The grid)
For the grid of @fig:act-square-colourings, the identity fixes all 16 patterns. A quarter turn moves each cell to the next one in a 4-cycle, so a fixed pattern has all four cells the same: 2 patterns. The half turn swaps the cells in two pairs, so a fixed pattern is one colour for each pair: 4 patterns. Thus
$$ \frac{16 + 2 + 4 + 2}{4} = 6 . $$
:::

The pattern in the example holds in general. When $g$ permutes the cells, a colouring is fixed by $g$ exactly when it is constant on each cycle of $g$. So with $k$ colours, $|X^g| = k^{c(g)}$, where $c(g)$ is the number of cycles of $g$ on the cells, fixed cells included.

## Necklaces

A necklace of $n$ beads in $k$ colours is an orbit of $\mathbb{Z}/n$, turning the ring, on the $k^n$ strings of beads. The turn by $i$ steps splits the $n$ positions into $\gcd(i, n)$ cycles, each of length $n / \gcd(i, n)$. So Burnside's lemma gives
$$ N(n, k) = \frac{1}{n} \sum_{i = 0}^{n - 1} k^{\gcd(i, n)} $$ {#eq:act-necklaces}
necklaces.

::: example ex:act-necklaces (Six beads)
For $n = 6$ and $k = 2$ the turns by $0, 1, 2, 3, 4, 5$ steps fix $2^6, 2^1, 2^2, 2^3, 2^2, 2^1$ strings, so
$$ N(6, 2) = \frac{64 + 2 + 4 + 8 + 4 + 2}{6} = \frac{84}{6} = 14 . $$
@fig:act-necklaces shows the 14 necklaces. Their orbit sizes $1, 1, 2, 3, 3$ and nine times 6 add up to 64.
:::

::: figure fig:act-necklaces {fig=a3-act-necklaces width=0.95}
The 14 necklaces of six beads in two colours. Under each ring is the size of its orbit: the number of strings that give that ring when you turn it.
:::

When $n = p$ is prime, $\gcd(i, p) = 1$ for $0 < i < p$, and @eq:act-necklaces reads $N(p, k) = (k^p + (p - 1)k) / p$. This is a whole number, so $p$ divides $k^p - k$. That is Fermat's little theorem (@thm:fermat-little), and the bead proof after it in F1, shown in @fig:necklaces and set out in @exr:pc-necklace-proof, is this same count of orbits.

## The cube

::: example ex:act-cube-colourings (Colouring the faces of a cube)
The 24 rotations of a cube (@ex:act-solids) permute its 6 faces. Sort them by their axes, as in @fig:act-cube-axes, and count the cycles on the faces.

1. The identity: 6 cycles.
2. The 6 quarter turns about face axes: the two faces on the axis stay, the other four form a 4-cycle; 3 cycles.
3. The 3 half turns about face axes: 2 fixed faces and two 2-cycles; 4 cycles.
4. The 8 turns by a third about corner axes: two 3-cycles; 2 cycles.
5. The 6 half turns about edge axes: three 2-cycles; 3 cycles.

With $k$ colours, Burnside's lemma gives
$$ \frac{k^6 + 6k^3 + 3k^4 + 8k^2 + 6k^3}{24} = \frac{k^6 + 3k^4 + 12k^3 + 8k^2}{24} . $$
For $k = 2$ this is $(64 + 48 + 96 + 32)/24 = 240/24 = 10$, and for $k = 3$ it is $(729 + 243 + 324 + 72)/24 = 1368/24 = 57$.
:::

::: pitfall pit:act-burnside-group (Use the right group)
The count depends on the group. If you may also reflect the cube, the group has 48 elements, and some pairs of colourings that are mirror images join one orbit. With 2 colours you still get 10, since every 2-colouring of the faces has a mirror image that a rotation reaches; with more colours the counts differ. For necklaces, a ring that you may also turn over is a bracelet, and the group is $D_n$, not $\mathbb{Z}/n$.
:::

## Computing the count

::: algorithm alg:act-burnside (Count orbits by fixed points)
Input: the list of the elements of a finite permutation group $G$ on $\{0, \dots, n - 1\}$. Output: the number of orbits.

1. For each $g$, count the points $i$ with $g(i) = i$.
2. Add the counts, and divide the sum by $|G|$.
:::

```go file=examples/A3/orbit/orbit.go region=burnside
sum := 0
for _, g := range elems {
    sum += Fixed(g)
}
return sum / len(elems) // the sum is a multiple of |G|
```

The function takes all the elements of the group, so it is practical only for small groups. To count colourings, the program first turns each permutation $g$ of the cells into the permutation of the $k^n$ colourings that it induces (the function `Induced`), and then calls `CountOrbits`. The tests check the grid, the necklaces for $n \leq 7$ against a brute-force count of orbits, and the two counts for the cube.

[George Pólya]{.idx} made the count into a method in 1937 [@polya1937]. He records the number of cycles of each length for every $g$ in one polynomial, the cycle index of the group. Substituting into it counts colourings by how often each colour is used. @exr:act-polya gives the start.

::: check chk:act-counting
1. How many necklaces of 4 beads in 2 colours are there? Compare with the grid.
2. How many ways are there to shade the cells of a 2 by 2 grid in 3 colours, up to rotation?
3. The rotations of a regular tetrahedron permute its 4 faces. How many ways are there to colour the faces in 2 colours, up to rotation?
:::
