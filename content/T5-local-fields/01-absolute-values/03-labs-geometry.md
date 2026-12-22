---
title: Discs and triangles
---

## Triangles

In this section $K$ is a nonarchimedean valued field. Its distance $\lvert x - y \rvert$ is an [[ultrametric]]. Three points $x, y, z$ of $K$ form a triangle with the sides $\lvert x - y \rvert$, $\lvert y - z \rvert$ and $\lvert x - z \rvert$. By @eq:padl-isosceles, in a sum of two terms of different size the larger one decides. We use this for $x - z = (x - y) + (y - z)$. If two sides are different, the third side is equal to the larger of the two. So in each triangle the two longest sides are equal, and only the shortest one is free.

::: figure fig:labs-triangles {fig=t5-labs-triangles width=0.95}
Three triangles with their side lengths. Left: the numbers $0$, $4$ and $6$ with the $2$-adic distance. Middle: the numbers $0$, $1$ and $2$ with the $3$-adic distance. Right: the functions $0$, $1$ and $1 + t$ in $\mathbb{F}_3((t))$ with the distance $3^{-\operatorname{ord}_0(f - g)}$.
:::

::: example ex:labs-triangles (Three triangles)
@fig:labs-triangles shows three cases.

- In $\mathbb{Q}$ with $\lvert x \rvert_2$ the points $0$, $4$, $6$ have the differences $4$, $2$, $6$ with the sizes $\frac14$, $\frac12$, $\frac12$.
- In $\mathbb{Q}$ with $\lvert x \rvert_3$ the points $0$, $1$, $2$ have the differences $1$, $1$, $2$, and all three sizes are $1$.
- In $\mathbb{F}_3((t))$ with $c = 3$ the points $0$, $1$, $1 + t$ have the differences $1$, $t$, $1 + t$ with the sizes $1$, $\frac13$, $1$.

There is no triangle with three equal sides for the $2$-adic distance. Suppose that $x - y$ and $y - z$ both have the size $2^{-n}$. Then both are $2^n$ times a quotient of odd numbers. The sum of two such quotients has an even numerator, so $x - z$ is smaller than $2^{-n}$.
:::

Sums of many terms follow the same rule. If one term of $x_1 + \dots + x_n$ is larger than all the others, then the size of the sum is the size of this term. If the sum is $0$ and not all terms are $0$, then at least two terms have the largest size. We use this last form often. It turns an equation into an equation between sizes.

## Discs

For $a \in K$ and a real number $r > 0$ we write
$$ D(a, r) = \{x \in K : \lvert x - a \rvert \leq r\} , \qquad D^{-}(a, r) = \{x \in K : \lvert x - a \rvert < r\} . $$ {#eq:labs-discs}
The first is the *closed disc* and the second the *open disc* with the radius $r$. The names come from the real and the complex case. In our case they mislead, as part 3 of the next proposition shows.

::: proposition prop:labs-discs (Discs in a nonarchimedean field)
Let $K$ be a nonarchimedean valued field.

1. Every point of a disc is a center: if $b \in D(a, r)$, then $D(b, r) = D(a, r)$. The same holds for open discs.
2. Two discs, open or closed, are disjoint, or one of them contains the other.
3. Every disc, open or closed, is both an open set and a closed set of $K$.
4. Let $A$ and $B$ be disjoint discs. Then $\lvert a - b \rvert$ is the same number for all $a \in A$ and $b \in B$.
:::

::: proof
1. Let $\lvert b - a \rvert \leq r$. If $\lvert x - a \rvert \leq r$, then $\lvert x - b \rvert \leq \max(\lvert x - a \rvert, \lvert a - b \rvert) \leq r$. So $D(a, r) \subseteq D(b, r)$, and by symmetry the discs are equal. For open discs we write $<$ in place of $\leq$.

2. Let $c$ be a point of both discs. By part 1 it is a center of both. So each disc is the set of all $x$ for which $\lvert x - c \rvert$ lies in an interval $[0, r]$ or $[0, r)$. Of two such intervals one contains the other.

3. Let $A$ be a disc with radius $r$. If $c \in A$, then $D^{-}(c, r) \subseteq A$ by part 1, so $A$ is open. If $c \notin A$, then $D^{-}(c, r)$ is disjoint from $A$. Otherwise the two have a common point $d$, and part 1 gives $c \in D^{-}(c, r) = D^{-}(d, r) \subseteq A$. So the complement of $A$ is open, and $A$ is closed.

4. Let $a, a' \in A$ and $b \in B$, and let $r$ be the radius of $A$. Since $a$ is a center of $A$ and $b \notin A$, we have $\lvert a - a' \rvert < \lvert a - b \rvert$ in both cases, for a closed and for an open disc. So $\lvert a' - b \rvert = \lvert (a' - a) + (a - b) \rvert = \lvert a - b \rvert$. In the same way we can move $b$ in $B$.
:::

The words "open" and "closed" in the names of the discs say which inequality we take. As sets of the topology both kinds are open and closed. So a disc has no boundary, and a point cannot approach it from outside. In @fig:labs-discs the gaps between the discs are real: by part 4 the distance between two disjoint discs has one fixed value.

::: figure fig:labs-discs {fig=t5-labs-discs width=0.8}
The discs in $\mathbb{Z}_3$ of radius $1$, $\frac13$, $\frac19$ and $\frac{1}{27}$. Each disc contains three discs of the next radius. The $27$ smallest ones are drawn as dots, and the numbers name the classes modulo $9$. Two discs are nested or disjoint.
:::

Here are three consequences.

*No connected pieces.* Let $a \neq b$ be two points of a set $M \subseteq K$. The disc $D^{-}(a, \lvert a - b \rvert)$ contains $a$ and not $b$, and it is open and closed. So $M$ is not connected. The only nonempty connected subsets of $K$ are the single points. A path from $a$ to $b$ does not exist.

*Cauchy sequences.* A sequence $(x_n)$ in $K$ is a Cauchy sequence as soon as $\lvert x_{n + 1} - x_n \rvert \to 0$, because
$$ \lvert x_{n + m} - x_n \rvert \leq \max_{0 \leq i < m} \lvert x_{n + i + 1} - x_{n + i} \rvert . $$ {#eq:labs-cauchy}
In $\mathbb{R}$ the partial sums of $1 + \frac12 + \frac13 + \cdots$ show that this is not enough. So in a complete nonarchimedean field a series $\sum x_n$ converges exactly when $x_n \to 0$.

*Rounding errors do not grow.* If $\lvert x - x' \rvert \leq \varepsilon$ and $\lvert y - y' \rvert \leq \varepsilon$, then $x + y$ and $x' + y'$ differ by at most $\varepsilon$. A long sum of approximate numbers is as good as its worst term. In real arithmetic the errors add up.

::: pitfall pit:labs-radius (A disc does not know its center or its radius)
In $\mathbb{Q}_3$ the discs $D(0, 1)$, $D(7, 1)$ and $D(0, 2)$ are the same set, $\mathbb{Z}_3$, and so is $D^{-}(0, 3)$. All nonzero sizes are powers of $3$, so the radius can move from $1$ up to each number below $3$. When we speak of the radius of a disc in such a field, we mean the largest distance of two of its points. For $\mathbb{Z}_3$ this is $1$.
:::

## The tree of discs

Nested or disjoint: this is how the nodes of a tree lie below each other. We take the discs of $\mathbb{Z}_3$ with the radii $1, \frac13, \frac19, \dots$. The disc with radius $3^{-n}$ and center $a$ is the class $a + 3^n\mathbb{Z}_3$. It splits into the three classes of $a$, $a + 3^n$ and $a + 2 \cdot 3^n$ modulo $3^{n + 1}$. So below each node there are three nodes.

A number $x \in \mathbb{Z}_3$ belongs to one disc of each radius. These discs form a path that goes down from the top, and $x$ is the only common point of all of them. The digits of $x$ say which of the three branches the path takes. So the points of $\mathbb{Z}_3$ are the infinite paths of the tree.

::: figure fig:labs-tree {fig=t5-labs-tree width=0.95}
The discs of $\mathbb{Z}_3$ down to radius $\frac{1}{27}$. The label on each branch is a digit. The thick path belongs to $x = \frac14$, and it passes through the classes of $1$ modulo $3$, of $7$ modulo $9$ and of $7$ modulo $27$.
:::

::: example ex:labs-path (The path of $\frac14$)
We need the classes of $x = \frac14$ modulo $3$, $9$ and $27$. From $4 \cdot 1 \equiv 1 \pmod 3$ and $4 \cdot 7 = 28 \equiv 1 \pmod{27}$ we see $x \equiv 1 \pmod 3$ and $x \equiv 7 \pmod{27}$. Since $7 = 1 + 2 \cdot 3 + 0 \cdot 9$, the first digits are $1, 2, 0$. This is the thick path in @fig:labs-tree. The next digit is $2$, because $4 \cdot 61 = 244 = 3 \cdot 81 + 1$ and $61 = 7 + 2 \cdot 27$. All later digits follow from
$$ \tfrac14 = 1 + 3 \cdot \frac{2}{1 - 9} = 1 + 2 \cdot 3 + 2 \cdot 3^3 + 2 \cdot 3^5 + \cdots . $$
:::

The tree shows distances. Let $x \neq y$ be in $\mathbb{Z}_3$. The two paths have a last common node, and this is the smallest disc that contains both numbers. Its radius is $\lvert x - y \rvert$. The rule for triangles is a statement about three paths: two of them separate last, and the third leaves both of them at the same node.

::: example ex:labs-cluster (Four numbers in the tree)
Take $1$, $4$, $10$ and $28$. The differences are $28 - 1 = 27$, then $10 - 1 = 9$ and $28 - 10 = 18$, and at last $4 - 1 = 3$, $10 - 4 = 6$ and $28 - 4 = 24$. The $3$-adic sizes are $\frac{1}{27}$, then twice $\frac19$, and then three times $\frac13$. So $1$ and $28$ are nearest to each other. The number $10$ joins them at radius $\frac19$, and $4$ joins the three at radius $\frac13$. On the real line the order is another one, and $28$ is far from the rest.
:::

For the whole field $\mathbb{Q}_3$ the tree also goes up. The disc $\mathbb{Z}_3$ is one of three discs in $\frac13\mathbb{Z}_3$, that one is one of three in $\frac19\mathbb{Z}_3$, and so on. Every node then has one neighbor above it and three below it.

The field $\mathbb{F}_3((t))$ gives the same tree. Its discs are the sets $f + t^n\mathbb{F}_3[[t]]$, where $\mathbb{F}_3[[t]]$ is the ring of the power series, and a series $a_0 + a_1t + a_2t^2 + \cdots$ is the path with the digits $a_0, a_1, a_2, \dots$. So the tree cannot tell $\mathbb{Q}_3$ from $\mathbb{F}_3((t))$. The difference is in the addition. In $\mathbb{F}_3((t))$ the digits are added one by one modulo $3$, and in $\mathbb{Q}_3$ there is a carry. @fig:labs-tree is a picture of the metric space, and the two spaces are isometric.

::: check chk:labs-geometry
1. Which of the discs $D(1, \frac19)$, $D(10, \frac19)$, $D(4, \frac13)$ and $D(5, \frac13)$ of $\mathbb{Q}_3$ are equal, nested or disjoint?
2. What is the largest number of points of $\mathbb{Q}_5$ with all distances equal to $1$?
3. Let $x_1 + x_2 + x_3 = 0$ in a nonarchimedean field with $\lvert x_1 \rvert = 5$ and $\lvert x_2 \rvert = 1$. Find $\lvert x_3 \rvert$.
:::
