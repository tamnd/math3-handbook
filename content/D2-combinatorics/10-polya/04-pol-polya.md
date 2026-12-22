---
title: Pólya's theorem
---

The cycle index at $p_j = k$ counts all the colourings up to $G$. The row of @fig:pol-opening asks for more: the number of classes with a given number of faces of each colour. Pólya's theorem finds all these numbers at once, as the coefficients of one polynomial. The idea is to give each colour a variable, and to put power sums of the variables in place of the $p_j$.

## Weights and the inventory

Let $G$ be a permutation group on $X$, and let the colours be $1, \dots, k$. Give the colour $i$ the variable $y_i$, and give the colouring $f : X \to [k]$ the weight
$$ w(f) = \prod_{x \in X} y_{f(x)} = y_1^{a_1} y_2^{a_2} \cdots y_k^{a_k} , $$
where $a_i$ is the number of points of colour $i$. The colouring $g \cdot f = f \circ g^{-1}$ has the same colours at other points, so it has the same weight. So all the colourings in an orbit $O$ have one weight, $w(O)$.

::: definition def:pol-pattern-inventory (Pattern inventory)
The **pattern inventory** of $G$ with $k$ colours is the polynomial $\sum_O w(O)$, summed over the orbits $O$ of the colourings $X \to [k]$ under $G$.
:::

::: lean def:pol-pattern-inventory
:::

The coefficient of $y_1^{a_1} \cdots y_k^{a_k}$ in the pattern inventory is the number of orbits whose colourings have $a_i$ points of colour $i$ for each $i$. At $y_1 = \dots = y_k = 1$ the inventory is the number of all orbits. The two colours black and white with the variables $b$ and $w$ give the inventory of the faces of the cube
$$ b^6 + b^5 w + 2 b^4 w^2 + 2 b^3 w^3 + 2 b^2 w^4 + b w^5 + w^6 , $$
read off @fig:pol-opening.

## The theorem

The proof of Burnside's lemma works with weights.

::: lemma lem:pol-weighted-burnside (Burnside's lemma with weights)
Let $G$ act on a finite set $Y$, and let $w$ be a function on $Y$ with values in a ring that contains the rationals, such that $w(g \cdot y) = w(y)$ for all $g$ and $y$. Write $w(O)$ for its value on an orbit $O$. Then
$$ \sum_{O} w(O) = \frac{1}{\lvert G \rvert} \sum_{g \in G} \; \sum_{y \,:\, g \cdot y = y} w(y) . $$
:::

::: proof
Sum $w(y)$ over the pairs $(g, y)$ with $g \cdot y = y$. Summed by $g$, this is $\sum_g \sum_{g \cdot y = y} w(y)$. Summed by $y$, it is $\sum_y \lvert G_y \rvert \, w(y)$. As in the proof of @thm:pol-burnside, the points of an orbit $O$ give $\lvert O \rvert$ terms equal to $(\lvert G \rvert / \lvert O \rvert) \, w(O)$, which add up to $\lvert G \rvert \, w(O)$.
:::

::: lean lem:pol-weighted-burnside
:::

With $w \equiv 1$, the lemma is @thm:pol-burnside.

::: theorem thm:pol-polya (Pólya's theorem) {lean="none: rests on the weighted Burnside lemma and the count of fixed colourings by cycles"}
Let $G$ be a permutation group on $X$. The pattern inventory of $G$ with $k$ colours is the cycle index $Z(G)$ with each $p_j$ replaced by the power sum
$$ p_j = y_1^j + y_2^j + \dots + y_k^j . $$ {#eq:pol-power-sum}
:::

::: proof
Apply @lem:pol-weighted-burnside to the colourings, with the weight $w(f)$. Fix $g \in G$ with the cycles $C_1, \dots, C_c$. By @lem:pol-fixed-colourings, the colourings fixed by $g$ are those that give each cycle $C_t$ one colour $i_t$. Such a colouring has the weight $y_{i_1}^{\lvert C_1 \rvert} \cdots y_{i_c}^{\lvert C_c \rvert}$. The colours $i_1, \dots, i_c$ are free, so the sum of these weights factors:
$$ \sum_{g \cdot f = f} w(f) = \prod_{t=1}^{c} \bigl( y_1^{\lvert C_t \rvert} + \dots + y_k^{\lvert C_t \rvert} \bigr) = p_1^{m_1(g)} p_2^{m_2(g)} \cdots p_n^{m_n(g)} . $$
Divide the sum over $g$ by $\lvert G \rvert$.
:::

The theorem is also called the **Pólya enumeration theorem**. It replaces a count of orbits, which needs the group, by a substitution into one polynomial. The group enters only through its cycle index, so two groups with the same cycle index have the same inventories. `Inventory` in `examples/D2/polya` does the substitution for two colours, with $p_j = 1 + y^j$, and the coefficient of $y^j$ counts the classes with $j$ points of the second colour.

## Two examples

For the corners of a square, put $p_j = b^j + w^j$ in @eq:pol-square. The identity term is $(b + w)^4$, and the coefficient of $b^2 w^2$ in it is 6. The term $2 p_4$ has no such monomial. The term $3 p_2^2 = 3 (b^2 + w^2)^2$ gives $3 \cdot 2$, and the term $2 p_1^2 p_2$ gives $2 \cdot 2$. So the coefficient in the inventory is $(6 + 6 + 4)/8 = 2$. In the same way the whole inventory is
$$ b^4 + b^3 w + 2 b^2 w^2 + b w^3 + w^4 , $$
and @fig:pol-inventory draws the 6 classes with their terms.

::: figure fig:pol-inventory {fig=d2-pol-inventory width=0.95}
The 6 colourings of the corners of a square with two colours, up to rotation and reflection, under the terms of the pattern inventory. The two colourings with two black corners are coloured: the black corners are adjacent in one and opposite in the other, so $b^2 w^2$ has the coefficient 2.
:::

For the faces of a cube with three colours $r$, $s$ and $t$, how many classes have two faces of each colour? Put $p_j = r^j + s^j + t^j$ into @eq:pol-cube and find the coefficient of $r^2 s^2 t^2$ term by term.

1. In $p_1^6$ it is the multinomial coefficient $6!/(2! \, 2! \, 2!) = 90$.
2. In $p_1^2 p_4$ it is 0, since $p_4$ paints 4 faces with one colour.
3. In $p_1^2 p_2^2$ the two 2-cycles must get different colours and the two fixed faces the third colour. There are $3 \cdot 2 = 6$ ways.
4. In $p_3^2$ it is 0.
5. In $p_2^3$ the three 2-cycles get the three colours, in $3! = 6$ ways.

So the number is $(90 + 3 \cdot 6 + 6 \cdot 6)/24 = 144/24 = 6$. The sum of all the coefficients is 57, the number of @sec:pol-cycle-index.

::: check chk:pol-polya
1. Find the pattern inventory of $C_3$ on 3 places with two colours $b$ and $w$, and list a necklace for each term.
2. With the inventory of the faces of the cube, how many classes have 3 black faces? Describe them.
3. Find the coefficient of $b^4 w^4$ in the inventory of the corners of a cube with two colours.
:::
