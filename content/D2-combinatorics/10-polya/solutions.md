---
title: Solutions
---

## Check yourself

::: answer chk:pol-groups
1. $\rho^3 \rho^3 = \rho^6 = \rho^0$, so the set is closed under products, and each element is its own inverse. The orbit of $001001$ is $\{001001, 100100, 010010\}$, and its stabilizer is $\{\rho^0, \rho^3\}$. Indeed $3 \cdot 2 = 6$.
2. The orbit is $\{0110, 0011, 1001, 1100\}$, and the stabilizer is $\{e, \tau_3\}$, where $\tau_3$ swaps the places $0, 3$ and the places $1, 2$. Indeed $4 \cdot 2 = 8 = \lvert D_4 \rvert$.
3. A rotation can take a face to each of the 4 faces, and 3 rotations keep a face in place. So there are $4 \cdot 3 = 12$ rotations.
:::

::: answer chk:pol-burnside
1. $N_3(4) = (81 + 9 + 2 \cdot 3)/4 = 24$.
2. By @eq:pol-bracelets, $\frac{1}{2} \cdot 8 + \frac{1}{2} \cdot 2^3 = 8$, the same as $N_2(5) = (32 + 4 \cdot 2)/5 = 8$.
3. $\gcd(8, 12) = 4$ cycles of 3 places each, so it fixes $2^4 = 16$ words.
:::

::: answer chk:pol-cycle-index
1. $Z(C_6) = \frac{1}{6} (p_1^6 + p_2^3 + 2 p_3^2 + 2 p_6)$ and $Z(D_6) = \frac{1}{2} Z(C_6) + \frac{1}{4} (p_2^3 + p_1^2 p_2^2)$.
2. The cycle type is $m = (0, 1, 1, 0, 0)$, with $z_m = 2 \cdot 3 = 6$, so there are $120/6 = 20$ such permutations.
3. $\frac{1}{24} (3^8 + 6 \cdot 3^2 + 3 \cdot 3^4 + 8 \cdot 3^4 + 6 \cdot 3^4) = \frac{7992}{24} = 333$.
:::

::: answer chk:pol-polya
1. $\frac{1}{3} \bigl( (b + w)^3 + 2 (b^3 + w^3) \bigr) = b^3 + b^2 w + b w^2 + w^3$, with the necklaces $000$, $001$, $011$ and $111$ for $0$ white and $1$ black, read from $w^3$ to $b^3$.
2. The coefficient of $b^3 w^3$ is 2. The three black faces meet at a corner, or two of them are opposite and the third joins them, a band around the cube.
3. Term by term: $70 + 6 \cdot 2 + 3 \cdot 6 + 8 \cdot 4 + 6 \cdot 6 = 168$, and $168/24 = 7$.
:::

::: answer chk:pol-graphs
1. The pair $\{4, 5\}$ is fixed, the pairs $\{1, 2\}, \{2, 3\}, \{1, 3\}$ form a 3-cycle, and the 6 pairs with one vertex in each cycle form one 6-cycle.
2. The coefficient of $y^3$: $20$ from $(1 + y)^6$, $9 \cdot 4$ from $9 (1 + y)^2 (1 + y^2)^2$, $8 \cdot 2$ from $8 (1 + y^3)^2$ and $0$ from the last term. So $(20 + 36 + 16)/24 = 3$.
3. The coefficient of $x^4$ in $(1 - x)^{-1} (1 - x^2)^{-1} (1 - x^3)^{-2}$ is 5, so $c_4 = 11 - 5 = 6$: the path, the star, the 4-cycle, the triangle with a pendant edge, the 4-cycle with a diagonal and $K_4$.
:::

::: answer chk:pol-trees
1. $1 + p_1 t + \frac{1}{2} (p_1^2 + p_2) t^2 + \frac{1}{6} (p_1^3 + 3 p_1 p_2 + 2 p_3) t^3 + \dots$, and the last coefficient is $Z(S_3)$.
2. With $R = 1 + x + x^2 + 2 x^3 + \dots$, the coefficients of $x^3$ in $R^3$, $R(x) R(x^2)$ and $R(x^3)$ are $13$, $3$ and $1$. So $r_4 = (13 + 9 + 2)/6 = 4$. These are the four butyl radicals. The free bond is at the end of a chain of 4 or at its second atom, or at the end or the centre of a branched chain.
3. The marked alkanes give 4, the pairs of radicals give 3 and the equal pairs give 1, so $a_4 = 4 - (3 - 1) = 2$.
:::

## Exercises

::: solution exr:pol-fixed-points
1. $\rho^r$ has $\gcd(r, 8)$ cycles of length $8/\gcd(r, 8)$. So $\rho^0$ fixes 256 words, $\rho^4$ fixes 16, $\rho^2$ and $\rho^6$ fix 4 each, and the four odd turns fix 2 each.
2. $(256 + 16 + 2 \cdot 4 + 4 \cdot 2)/8 = 288/8 = 36$. @eq:pol-necklaces gives $(256 + 2^4 + 2 \cdot 2^2 + 4 \cdot 2)/8 = 36$ as well.
3. The even turns $\rho^0, \rho^2, \rho^4, \rho^6$. The orbit is $\{01010101, 10101010\}$, and $2 \cdot 4 = 8$.
:::

::: solution exr:pol-necklaces-five
1. $(3^5 + 4 \cdot 3)/5 = 51$.
2. The coefficient of $r^2 b^2 g$ in $\frac{1}{5} (p_1^5 + 4 p_5)$ is $\frac{1}{5} \cdot \frac{5!}{2! \, 2! \, 1!} = 6$. Directly: a turn other than $e$ has one cycle of 5 places, so it fixes only the words of one colour. So each of the 30 words lies in an orbit of 5, and there are $30/5 = 6$ orbits.
3. Both give $3, 6, 11, 24, 51, 130, 315$.
:::

::: solution exr:pol-bracelets-four
1. Bracelets: $Z(D_4)$ at $k = 3$ is $(81 + 6 + 27 + 54)/8 = 21$. Necklaces: $(81 + 9 + 2 \cdot 3)/4 = 24$.
2. For each colour $a$ and the two other colours $c, c'$, the necklaces $a a c c'$ and $a a c' c$ are mirror images and not turns of each other. These are the 3 pairs.
3. By @eq:pol-necklaces and @eq:pol-bracelets, both counts are $2, 3, 4, 6, 8$ for $n = 1, \dots, 5$. A bracelet is one necklace or two, so equal counts mean that it is always one.
:::

::: solution exr:pol-tetrahedron
1. The orbit of a face has 4 faces, and 3 rotations keep a face in place, so there are 12 rotations. The list has $1 + 8 + 3 = 12$, so it is complete.
2. On the corners: $\frac{1}{12} (p_1^4 + 8 p_1 p_3 + 3 p_2^2)$. On the edges: a turn by a third moves the edges in two 3-cycles, and a half turn fixes the two edges on its axis and swaps the other four in pairs, so $\frac{1}{12} (p_1^6 + 8 p_3^2 + 3 p_1^2 p_2^2)$.
3. Corners: $(16 + 32 + 12)/12 = 5$, with the inventory $b^4 + b^3 w + b^2 w^2 + b w^3 + w^4$. Edges: $(64 + 32 + 48)/12 = 12$.
:::

::: solution exr:pol-square-edges
1. The identity gives $p_1^4$, the quarter turns $p_4$ and the half turn $p_2^2$. A reflection in a diagonal swaps the sides in two pairs, $p_2^2$. A reflection in the line through the midpoints of two opposite sides fixes those two sides and swaps the other two, $p_1^2 p_2$.
2. The sum is $p_1^4 + 2 p_4 + 3 p_2^2 + 2 p_1^2 p_2$, divided by 8. On the corners the diagonal reflections gave $p_1^2 p_2$ and the others gave $p_2^2$.
3. The two counts are the same polynomial at $p_j = k$.
:::

::: solution exr:pol-graphs-four
1. A transposition fixes the pair inside it and the pair of its two fixed points, and moves the other 4 pairs in two 2-cycles. Two disjoint transpositions fix the pairs inside them and give $2 \binom{2}{2} = 2$ cycles of length 2 between them. A 3-cycle gives one 3-cycle inside and one of length 3 with the fixed point. A 4-cycle gives one 4-cycle and one 2-cycle. With the numbers $1, 6, 3, 8, 6$ of the cycle types, the result is @eq:pol-pairs-4.
2. $\frac{1}{24} \bigl( (1 + y)^6 + 9 (1 + y)^2 (1 + y^2)^2 + 8 (1 + y^3)^2 + 6 (1 + y^2)(1 + y^4) \bigr) = 1 + y + 2 y^2 + 3 y^3 + 2 y^4 + y^5 + y^6$.
3. $S_6$ permutes the 6 pairs in all $720$ ways, but the pair group has only $24$ elements. Under $S_6$ two sets of pairs are equivalent when they have the same size, so the classes are the 7 sizes.
:::

::: solution exr:pol-congruences
1. The sum is $n N_k(n)$, and $N_k(n)$ is an integer.
2. The sum is $n M_k(n)$, and $M_k(n)$ counts the Lyndon words, by @thm:mob-lyndon-count.
3. The divisors of $p^2$ with $\mu(d) \ne 0$ are $1$ and $p$, so the sum is $k^{p^2} - k^p$.
4. With $\varphi(1), \varphi(2), \varphi(3), \varphi(6) = 1, 1, 2, 2$, the sum of part 1 is $k^6 + k^3 + 2 k^2 + 2 k$.
:::

::: solution exr:pol-graph-counts
1. The ratio is about $1.238$ for $n = 10$, $1.129$ for $n = 11$ and $1.072$ for $n = 12$.
2. Both give $1, 1, 2, 4, 6, 6, 6, 4, 2, 1, 1$ for $0, \dots, 10$ edges.
3. The coefficient of $x^5$ in $\prod_{n \le 4} (1 - x^n)^{-c_n}$ with $c_1, \dots, c_4 = 1, 1, 2, 6$ is 13. The factor $(1 - x^5)^{-c_5}$ adds $c_5$, so $c_5 = 34 - 13 = 21$.
:::

::: hint exr:pol-polya-second-proof
A permutation of the points keeps the number of points of each colour. In part 2, a colouring fixed by $g$ gives each cycle one colour, and the monomial of the choice in the expanded product is its weight. In part 3, multiply the count for $Y_a$ by $y_1^{a_1} \cdots y_k^{a_k}$ and sum over $a$.
:::

::: hint exr:pol-pairs-five
The cycle types of $S_5$ give the following terms. $1^5$ gives $p_1^{10}$ (1 permutation); $2\,1^3$ gives $p_1^4 p_2^3$ (10); $2^2\,1$ gives $p_1^2 p_2^4$ (15); $3\,1^2$ gives $p_1 p_3^3$ (20); $3\,2$ gives $p_1 p_3 p_6$ (20); $4\,1$ gives $p_2 p_4^2$ (30); $5$ gives $p_5^2$ (24). At $p_k = 2$ the sum is $4080/120 = 34$.
:::

::: hint exr:pol-cube-colours
Part 1 gives 57 and 240. In part 2, a quarter turn and a half turn about an edge axis both give $k^3$, and the integrality follows from the count. In part 3, the coefficient of $y_1 \cdots y_6$ comes only from $p_1^6$, and it is $6!/24 = 30$. Part 4 gives $168/24 = 7$.
:::

::: hint exr:pol-necklaces-ones
Put $p_d = 1 + y^d$ in @prop:pol-cyclic-cycle-index. The coefficient of $y^j$ in $(1 + y^d)^{n/d}$ is $\binom{n/d}{j/d}$ when $d \mid j$, and 0 otherwise. For $n = 6$ and $j = 3$ the sum is $(20 + 2 \cdot 2)/6 = 4$: $000111$, $001011$, $001101$ and $010101$. When $\gcd(n, j) = 1$, no turn other than $e$ fixes a word with $j$ black beads. For $n = 2j + 1$ the number is the Catalan number $C_j$.
:::

::: hint exr:pol-alcohols
The three free bonds of the root form a multiset of 3 objects of $\mathcal{R}$, and the hydrogen atom is the object of size 0. The values are $1, 1, 2, 4, 8, 17$. The 8 pentyl radicals: 3 from the chain of 5, 4 from 2-methylbutane and 1 from neopentane. In part 4 the carbon atoms form a chain with the free bond at one of its atoms, so there are $\lceil n/2 \rceil$ such radicals.
:::

::: hint exr:pol-frobenius
In part 1, $(g, g)$ fixes $(x, x')$ exactly when $g$ fixes both, so $g$ fixes $\operatorname{fix}(g)^2$ pairs. The diagonal pairs $(x, x)$ form at least one orbit, and the pairs of different points at least one more. For $C_n$, only $e$ has fixed points, and the mean of $\operatorname{fix}(g)^2$ is $n^2/n = n$. In part 4, the mean of $\operatorname{fix}(g)$ is 1 by @thm:pol-burnside.
:::

::: hint exr:pol-redfield
A bijection with $h f = f g$ maps each cycle of $g$ onto a cycle of $h$ of the same length. It is fixed by the image cycle and the image of one point of each cycle. Apply @thm:pol-burnside to $G \times H$, which has $\lvert G \rvert \lvert H \rvert$ elements. For $C_3$ the formula gives $6 \cdot \frac{1}{9} + 3 \cdot \frac{4}{9} = 2$: the turns and the reflections of $\{0, 1, 2\}$.
:::

::: hint exr:pol-polya-trees
A plane tree with $n$ vertices forgets its order and gives a rooted tree, and each rooted tree arises. For part 2, $h_n \ge n^{n-1}/n!$, and $n^{n-1}/n!$ grows like $e^n$ by Stirling's formula. The ratios $h_{n+1}/h_n$ approach $1/\rho$ from below, with an error of order $1/n$, and with $n^{-3/2}$ the ratio is $\rho^{-1} (1 - 3/(2n) + \dots)$.
:::

::: hint exr:pol-cayley-isomers
Removing all the leaves of a tree with at least 3 vertices lowers each largest distance by 1 and keeps the centre. A tree with a central vertex is a multiset of radicals of the same largest height, at least two of them; a tree with a central edge is a pair of radicals of equal height. There are 18 isomers of $\mathrm{C}_8 \mathrm{H}_{18}$, and 11 trees with 8 vertices of degree at most 3, so 7 have a carbon atom with 4 carbon neighbours.
:::
