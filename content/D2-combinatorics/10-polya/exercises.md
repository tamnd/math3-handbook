---
title: Exercises
---

::: exercise exr:pol-fixed-points {level=1}
Consider the necklaces with 8 beads.

1. For each turn $\rho^r$ with $0 \le r < 8$, find its cycles on the places and the number of binary words that it fixes.
2. Use @thm:pol-burnside to count the binary necklaces with 8 beads, and check the answer with @eq:pol-necklaces.
3. Which turns fix the word $01010101$? Check @thm:pol-orbit-stabilizer for this word.
:::

::: exercise exr:pol-necklaces-five {level=1 compute=true}
1. Count the necklaces with 5 beads in 3 colours.
2. Count the necklaces with 5 beads of which 2 are red, 2 are blue and 1 is green, by @thm:pol-polya and then by a direct argument.
3. Run `Necklaces` and `BruteNecklaces` of `examples/D2/polya` for $k = 3$ and $n = 1, \dots, 7$, and compare.
:::

::: exercise exr:pol-bracelets-four {level=1}
1. Count the bracelets with 4 beads in 3 colours, and the necklaces with 4 beads in 3 colours.
2. Find the pairs of necklaces that the reflections join into one bracelet.
3. Show that for $n \le 5$ each binary necklace with $n$ beads is its own mirror image.
:::

::: exercise exr:pol-tetrahedron {level=2}
The rotations of a regular tetrahedron form a permutation group on its 4 corners.

1. Show that the group has 12 rotations. They are the identity, 8 turns by a third about an axis through a corner and the centre of the opposite face, and 3 half turns about the axes through the midpoints of opposite edges.
2. Find the cycle index of the group on the corners and on the 6 edges.
3. Count the colourings of the corners and of the edges with two colours, and find the pattern inventory for the corners.
:::

::: exercise exr:pol-square-edges {level=2}
The group $D_4$ acts on the 4 sides of a square as well as on its 4 corners.

1. Find the cycle type of each of the 8 elements on the sides.
2. Show that the cycle index on the sides is @eq:pol-square, although the two kinds of reflections have changed roles.
3. Deduce that there are as many colourings of the sides with $k$ colours up to $D_4$ as there are of the corners.
:::

::: exercise exr:pol-graphs-four {level=2}
1. Derive @eq:pol-pairs-4 from @prop:pol-pairs-cycle-index.
2. Put $p_k = 1 + y^k$ in @eq:pol-pairs-4 and expand, to get the inventory of @fig:pol-graphs-4.
3. Explain why $Z(S_4^{(2)})$ is not $Z(S_6)$, and why $Z(S_6)$ at $p_k = 1 + y^k$ gives $1 + y + \dots + y^6$.
:::

::: exercise exr:pol-congruences {level=2}
1. Show that $n$ divides $\sum_{d \mid n} \varphi(d) \, k^{n/d}$ for all $n, k \ge 1$.
2. Show that $n$ divides $\sum_{d \mid n} \mu(d) \, k^{n/d}$, with the Möbius function of Chapter 9.
3. Let $p$ be a prime. Use part 2 with $n = p^2$ to show that $k^{p^2} \equiv k^p \pmod{p^2}$.
4. Use part 1 with $n = 6$ to check that $6$ divides $k^6 + k^3 + 2 k^2 + 2 k$ for all $k$.
:::

::: exercise exr:pol-graph-counts {level=2 compute=true}
1. Run `GraphCount` of `examples/D2/polya` for $n \le 12$, and find the ratio of $g_n$ to $2^{\binom{n}{2}}/n!$.
2. Run `BruteGraphs` for $n = 5$, and compare the counts by edges with `Inventory` of `Pairs(5)`.
3. Find $c_5 = 21$ from the values $g_1, \dots, g_5$ by the product formula of @sec:pol-graphs.
:::

::: exercise exr:pol-polya-second-proof {level=3}
This exercise proves @thm:pol-polya a second way. Fix numbers $a_1, \dots, a_k \ge 0$ with sum $n = \lvert X \rvert$, and let $Y_a$ be the set of the colourings with $a_i$ points of colour $i$.

1. Show that $G$ acts on $Y_a$.
2. Let $g \in G$ have the cycle type $m$. Show that the number of colourings in $Y_a$ fixed by $g$ is the coefficient of $y_1^{a_1} \cdots y_k^{a_k}$ in $p_1^{m_1} \cdots p_n^{m_n}$, with the power sums @eq:pol-power-sum.
3. Apply @thm:pol-burnside to $Y_a$ for each $a$, and deduce @thm:pol-polya.
:::

::: exercise exr:pol-pairs-five {level=3 compute=true}
1. List the 7 cycle types of $S_5$ and find the cycle type of each on the 10 pairs.
2. Write down $Z(S_5^{(2)})$, and check that it gives $g_5 = 34$.
3. Show that the graphs on 5 vertices with $j$ edges number $1, 1, 2, 4, 6, 6, 6, 4, 2, 1, 1$ for $j = 0, \dots, 10$, and check the values with `Inventory(Pairs(5))`.
:::

::: exercise exr:pol-cube-colours {level=3}
1. Count the colourings of the faces of a cube with 3 colours and with 4 colours, up to rotation.
2. Show that the number with $k$ colours is $(k^6 + 3 k^4 + 12 k^3 + 8 k^2)/24$, and that the formula gives an integer for every $k$.
3. Count the colourings of the faces with 6 different colours, one for each face, by @thm:pol-polya and by a direct argument.
4. Count the colourings of the corners with 4 black and 4 white corners, and describe them.
:::

::: exercise exr:pol-necklaces-ones {level=3}
1. Show that the number of binary necklaces with $n$ beads, $j$ of them black, is
$$ \frac{1}{n} \sum_{d \mid \gcd(n, j)} \varphi(d) \binom{n/d}{j/d} . $$
2. Find the number for $n = 6$ and $j = 3$, and list the necklaces.
3. Show that for $\gcd(n, j) = 1$ the number is $\frac{1}{n} \binom{n}{j}$, and explain this without Burnside's lemma.
4. Compare part 3 for $n = 2j + 1$ with the [[cycle-lemma|cycle lemma]] of Chapter 1 and with the Catalan numbers.
:::

::: exercise exr:pol-alcohols {level=3}
1. Justify @eq:pol-radicals in detail, including the hydrogen atom of size 0.
2. Compute $r_1, \dots, r_6$ from the equation.
3. Draw the 8 pentyl radicals, and say which of them give the same alkane.
4. Count the radicals in which every carbon atom has at most 2 carbon neighbours. What are they?
:::

::: exercise exr:pol-frobenius {level=4 source=frobenius1887}
Burnside's book of 1897 attributes @thm:pol-burnside to this paper of Frobenius. A permutation group $G$ on $X$ is transitive if it has one orbit on $X$. It is 2-transitive if it has one orbit on the ordered pairs $(x, x')$ of different points, with $g \cdot (x, x') = (g(x), g(x'))$.

1. Show that the number of orbits of $G$ on all the ordered pairs $X \times X$ is the mean of $\operatorname{fix}(g)^2$ over $g \in G$.
2. Deduce that the mean of $\operatorname{fix}(g)^2$ is at least 2 when $\lvert X \rvert \ge 2$, and that it is 2 exactly when $G$ is 2-transitive.
3. Check part 2 for $S_n$, and show that $C_n$ is not 2-transitive for $n \ge 4$ by computing the mean.
4. Show that the variance of the number of fixed points of a random element of a transitive group $G$ is the number of orbits on the ordered pairs of different points.
:::

::: exercise exr:pol-redfield {level=4 source=redfield1927}
J. H. Redfield found the theorem of Pólya ten years before Pólya, in a paper on the classes of distributions under two groups. Let $G$ and $H$ be permutation groups on sets $X$ and $W$ with $n$ elements each, and let $G \times H$ act on the bijections $f : X \to W$ by $(g, h) \cdot f = h \circ f \circ g^{-1}$.

1. Show that this is an action, and that the bijections $f$ with $h \circ f = f \circ g$ exist only when $g$ and $h$ have the same cycle type $m$. Show that there are then $z_m$ of them.
2. Deduce Redfield's formula: the number of orbits is $\sum_m z_m \, c_m(G) \, c_m(H)$, where $c_m(G)$ is the coefficient of $p_1^{m_1} \cdots p_n^{m_n}$ in $Z(G)$.
3. Check the formula for $G = H = C_3$, and list the orbits.
4. Let $H = S_{a_1} \times \dots \times S_{a_k}$ permute the places of $k$ blocks of sizes $a_i$. Show that the formula counts the colourings of $X$ with $a_i$ points of colour $i$ up to $G$.
:::

::: exercise exr:pol-polya-trees {level=4 source=polya1937}
Pólya's paper of 1937 also finds the growth of the number $h_n$ of rooted trees. Let $\rho$ be the radius of convergence of $H(x)$.

1. Show that $h_n \le C_{n-1}$, the Catalan number, and deduce $\rho \ge 1/4$.
2. Each rooted tree with $n$ vertices has at most $n!$ labellings. Use Cayley's count $n^{n-1}$ of the labelled rooted trees to show that $\rho \le 1/e$.
3. Compute $h_n$ for $n \le 40$ with the recurrence of Chapter 7, and estimate $1/\rho$ from the ratios $h_{n+1}/h_n$. Pólya proved that $h_n \sim C \, \rho^{-n} n^{-3/2}$, with $1/\rho = 2.9557\ldots$; use this to improve the estimate.
:::

::: exercise exr:pol-cayley-isomers {level=4 source=cayley1875}
A. Cayley counted the alkanes by the centres of their trees. The centre of a tree is the set of the vertices whose largest distance to another vertex is least. It is one vertex or two adjacent vertices.

1. Show that the centre of a tree is one vertex or one edge. (Remove all the leaves and use induction.)
2. Explain how to count the trees with a central vertex and those with a central edge from the radicals of bounded height.
3. Run `Alkanes` of `examples/D2/polya` for $n \le 13$, and compare with Cayley's table, whose totals for $n = 12$ and $n = 13$ were 357 and 799.
4. Find the number of the isomers of $\mathrm{C}_8 \mathrm{H}_{18}$ that have a carbon atom with 4 carbon neighbours.
:::
