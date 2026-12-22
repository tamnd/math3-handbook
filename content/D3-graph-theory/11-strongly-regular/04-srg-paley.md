---
title: Paley graphs
---

The conference graphs of @def:srg-conference-graph have irrational eigenvalues, so the integrality condition does not limit them. Number theory gives one for each prime $p$ with $p \equiv 1 \pmod 4$. We work with the residues $0, 1, \dots, p - 1$ modulo $p$ (@def:congruence). A nonzero residue $x$ is a [square modulo p]{.idx} if $x \equiv y^2 \pmod p$ for some $y$.

::: proposition prop:srg-squares-mod-p (Squares modulo a prime)
Let $p$ be an odd prime. Then:

1. exactly $(p - 1)/2$ of the $p - 1$ nonzero residues are squares;
2. the product of two squares is a square, the product of a square and a non-square is a non-square, and the product of two non-squares is a square;
3. if $p \equiv 1 \pmod 4$, then $-1$ is a square.
:::

::: proof
1. If $x^2 \equiv y^2$, then $p$ divides $(x - y)(x + y)$, so $x \equiv y$ or $x \equiv -y$ by @thm:euclid-lemma. Since $p$ is odd, $y \not\equiv -y$ for $y \not\equiv 0$. So each square has exactly two square roots among the nonzero residues, and there are $(p - 1)/2$ squares.
2. A product of squares is the square of the product of the roots. Let $q = y^2$ be a nonzero square, with the inverse $y'$ of $y$ (@prop:inverse-mod-n). If $qt$ is a square $z^2$, then $t = (y'z)^2$ is a square. So a square times a non-square is a non-square. Fix a non-square $t$. The map $x \mapsto tx$ is one to one, so it maps the $(p - 1)/2$ squares onto the $(p - 1)/2$ non-squares. So every non-square has the form $tq$ with $q$ a square, and $(tq)(tq') = t^2qq'$ is a square.
3. Pair each $x$ in $1, \dots, p - 1$ with $-x$. Then $(p - 1)! \equiv (-1)^{(p - 1)/2}\, m^2$ with $m = ((p - 1)/2)!$. The exponent $(p - 1)/2$ is even. Wilson's theorem (@exr:pc-wilson) gives $(p - 1)! \equiv -1$, so $-1 \equiv m^2$.
:::

::: lean prop:srg-squares-mod-p
:::

For $p = 13$ the squares are $1, 4, 9, 3, 12, 10$, the squares of $1, \dots, 6$. For $p \equiv 3 \pmod 4$, $-1$ is not a square (@exr:srg-minus-one).

::: definition def:srg-paley-graph (Paley graph)
Let $p$ be a prime with $p \equiv 1 \pmod 4$. The **Paley graph** $P(p)$ has the residues modulo $p$ as its vertices, and $x$ and $y$ are adjacent when $x - y$ is a nonzero square.
:::

::: lean def:srg-paley-graph
:::

Since $-1$ is a square, $y - x = (-1)(x - y)$ is a square exactly when $x - y$ is, and the rule is symmetric. Each vertex has $(p - 1)/2$ neighbours. The graph $P(5)$ is $C_5$, since the squares modulo 5 are $1$ and $4$. @fig:srg-paley shows $P(13)$.

::: figure fig:srg-paley {fig=d3-srg-paley width=0.85}
The Paley graph $P(13)$. Each vertex $x$ is adjacent to $x \pm 1$, $x \pm 3$ and $x \pm 4$. (a) The adjacent vertices 0 and 1 have the $a = 2$ common neighbours 4 and 10. (b) The nonadjacent vertices 0 and 2 have the $c = 3$ common neighbours 1, 3 and 12.
:::

::: proposition prop:srg-paley-self-complementary (Paley graphs are self-complementary)
Let $t$ be a non-square modulo $p$. The map $x \mapsto tx$ is an isomorphism from $P(p)$ to its complement.
:::

::: proof
The map is one to one, since $t$ has an inverse. For $x \ne y$, $tx - ty = t(x - y)$ is a non-square exactly when $x - y$ is a square, by @prop:srg-squares-mod-p. So adjacent vertices go to nonadjacent ones, and nonadjacent ones to adjacent ones.
:::

::: lean prop:srg-paley-self-complementary
:::

::: theorem thm:srg-paley (Paley graphs are strongly regular) {lean="none: needs quadratic character sums over ZMod p; the proof is long"}
Let $p$ be a prime with $p \equiv 1 \pmod 4$. The Paley graph $P(p)$ is a conference graph, with the parameters
$$ \Big(p, \ \frac{p - 1}{2}, \ \frac{p - 5}{4}, \ \frac{p - 1}{4}\Big) . $$
:::

::: proof
Two kinds of maps are automorphisms of $P(p)$: the translations $x \mapsto x + b$, which keep all differences, and the maps $x \mapsto qx$ with $q$ a nonzero square, which multiply each difference by a square. Let $\{x, y\}$ be an edge. The translation by $-x$ takes it to $\{0, y - x\}$, and the multiplication by the inverse of the square $y - x$, again a square, takes this to $\{0, 1\}$. An automorphism keeps the number of common neighbours, so all adjacent pairs have as many common neighbours as $\{0, 1\}$. Fix a non-square $t$. In the same way every nonadjacent pair goes to $\{0, t\}$, since the quotient of two non-squares is a square. So $P(p)$ is strongly regular, with $k = (p - 1)/2$ and some $a$ and $c$.

Since $p - 2k = 1$, @prop:srg-complement gives the complement the parameters $(p, k, c - 1, a + 1)$. By @prop:srg-paley-self-complementary the complement has the same parameters as $P(p)$, so $c = a + 1$. @eq:srg-relation reads $k(k - a - 1) = kc$, so $c = k - a - 1$. Then $a + 1 = k - a - 1$, which gives $a = (k - 2)/2 = (p - 5)/4$ and $c = (p - 1)/4$.
:::

For $p = 13$ this is $(13, 6, 2, 3)$, as @fig:srg-paley shows. The definition works over any finite field with $q \equiv 1 \pmod 4$ elements. For $q = 9$ it gives the Paley graph $P(9)$ with the parameters $(9, 4, 1, 2)$, which is the rook's graph of the $3 \times 3$ board. The proof did not count a single triangle. Symmetry made the counts constant, and the self-complementary map fixed their values. For $p \equiv 3 \pmod 4$ the same rule gives a tournament, with an arc from $x$ to $y$ when $y - x$ is a square (@exr:srg-paley-tournament).

::: check chk:srg-paley
1. List the squares modulo 17, and give the parameters of $P(17)$.
2. Find a non-square $t$ modulo 13, and check that $x \mapsto tx$ maps the edge $\{0, 1\}$ of $P(13)$ to a non-edge.
3. Which number $m$ with $m^2 \equiv -1 \pmod{13}$ does the proof of @prop:srg-squares-mod-p give?
:::
