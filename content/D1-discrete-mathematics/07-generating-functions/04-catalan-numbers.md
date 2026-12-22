---
title: The Catalan numbers
---

We come back to the question of the opening. A binary tree is empty, or it is a root together with an ordered pair $(L, R)$ of binary trees, the left and the right subtree of the root. The nodes of the tree are the root and the nodes of $L$ and $R$. @fig:gf-binary-trees shows the five binary trees with three nodes. Left and right are different here: a root with only a left child and a root with only a right child are two different trees.

::: definition def:catalan-number (Catalan number)
For $n \ge 0$, the **Catalan number** $C_n$ is the number of binary trees with $n$ nodes.
:::

::: lean def:catalan-number
:::

The empty tree gives $C_0 = 1$. A tree with $n + 1$ nodes is a root, a left subtree with some number $k$ of nodes, and a right subtree with $n - k$ nodes. By the sum rule over $k$ and the product rule,
$$ C_{n+1} = \sum_{k=0}^{n} C_k C_{n-k} = C_0 C_n + C_1 C_{n-1} + \dots + C_n C_0 \qquad (n \ge 0) . $$ {#eq:gf-catalan-rule}
From this rule, $C_1 = 1$, $C_2 = 2$, $C_3 = 5$, $C_4 = 14$, $C_5 = 42$ and $C_6 = 132$. The right side of @eq:gf-catalan-rule is a convolution of the sequence with itself, so @eq:gf-convolution turns the rule into an equation for the generating function.

::: proposition prop:gf-catalan-equation (The equation of the Catalan series)
The generating function $C(x) = \sum_{n \ge 0} C_n x^n$ satisfies
$$ C(x) = 1 + x \, C(x)^2 . $$ {#eq:gf-catalan-equation}
:::

::: proof
By @eq:gf-convolution, the coefficient of $x^n$ in $C(x)^2$ is $\sum_{k=0}^n C_k C_{n-k} = C_{n+1}$. So the coefficient of $x^{n+1}$ in $x C(x)^2$ is $C_{n+1}$ for each $n \ge 0$, and its constant term is 0. Adding 1 gives the constant term $C_0 = 1$.
:::

::: lean prop:gf-catalan-equation
:::

## The formula

With numbers in place of series, the quadratic formula would solve @eq:gf-catalan-equation as $C = \frac{1 - \sqrt{1 - 4x}}{2x}$. We have no square roots of series in this chapter, but the idea behind the formula still works. The quadratic formula comes from completing the square, and so does the next proof.

::: theorem thm:catalan-formula (The Catalan formula)
For each $n \ge 0$,
$$ C_n = \frac{1}{n + 1} \binom{2n}{n} = \frac{(2n)!}{n! \, (n + 1)!} . $$ {#eq:gf-catalan-formula}
:::

::: proof
Let $D(x) = 1 - 2x C(x) = \sum_{n \ge 0} d_n x^n$. Then $d_0 = 1$ and $d_n = -2 C_{n-1}$ for $n \ge 1$. By @eq:gf-catalan-equation, $x C(x)^2 = C(x) - 1$, so
$$ D(x)^2 = 1 - 4x C(x) + 4x \cdot x C(x)^2 = 1 - 4x C(x) + 4x (C(x) - 1) = 1 - 4x . $$
Differentiate with @prop:gf-derivative: $2 D(x) D'(x) = -4$. Multiply by $D(x)$ and use $D(x)^2 = 1 - 4x$:
$$ (1 - 4x) D'(x) = -2 D(x) . $$
Compare the coefficients of $x^n$: $(n + 1) d_{n+1} - 4n \, d_n = -2 d_n$, that is,
$$ (n + 1) \, d_{n+1} = (4n - 2) \, d_n \qquad (n \ge 0) . $$
For $n \ge 1$ put in $d_{n+1} = -2C_n$ and $d_n = -2 C_{n-1}$, and divide by $-2$:
$$ C_n = \frac{4n - 2}{n + 1} \, C_{n-1} \qquad (n \ge 1) . $$ {#eq:gf-catalan-ratio}
Now we prove @eq:gf-catalan-formula by induction on $n$. For $n = 0$ both sides are 1. Let $n \ge 1$ and let the formula hold for $n - 1$. Then
$$ C_n = \frac{2(2n - 1)}{n + 1} \cdot \frac{(2n - 2)!}{(n - 1)! \, n!} = \frac{2n (2n - 1) (2n - 2)!}{n (n - 1)! \cdot (n + 1) n!} = \frac{(2n)!}{n! \, (n + 1)!} , $$
where we multiplied the numerator and the denominator by $n$.
:::

::: lean thm:catalan-formula
:::

The rule @eq:gf-catalan-ratio is a fast way to compute: $C_7 = \frac{26}{8} \cdot 132 = 429$ and $C_8 = \frac{30}{9} \cdot 429 = 1430$. It also shows the growth. The factor $\frac{4n - 2}{n + 1}$ is less than 4 and tends to 4, so $C_n$ grows by a factor of nearly 4 at each step, a little more slowly than $4^n$. A careful estimate gives $C_n \approx 4^n / (n^{3/2} \sqrt{\pi})$.

## Dyck paths

The Catalan numbers count many other families, and the rule @eq:gf-catalan-rule is the common thread. A Dyck path of length $2n$ is a path in the plane from $(0, 0)$ to $(2n, 0)$ with steps $U = (1, 1)$ and $D = (1, -1)$ that never goes below the horizontal axis. We write it as a word in the letters $U$ and $D$. A word with $n$ letters $U$ and $n$ letters $D$ is a Dyck path exactly when each of its first parts has at least as many letters $U$ as letters $D$. @fig:gf-dyck shows the five Dyck paths of length 6.

::: figure fig:gf-dyck {fig=d1-dyck-paths width=0.95}
The five Dyck paths of length 6, with steps up and down that never go below the axis. Under each path is its word in the letters $U$ and $D$.
:::

::: proposition prop:gf-dyck-count (Counting Dyck paths)
For each $n \ge 0$, the number of Dyck paths of length $2n$ is $C_n$.
:::

::: proof
Let $c_n$ be the number of Dyck paths of length $2n$; then $c_0 = 1$ for the empty path. A path $P$ of length $2n + 2$ starts with $U$. Let $(2k + 2, 0)$ be the first point after the start where $P$ returns to the axis. Then $P = U P_1 D P_2$, where $P_1$ is the part between the first step and this return, lifted by one unit, and $P_2$ is the rest. Here $P_1$ is a Dyck path of length $2k$, since it does not touch the axis before its end, and $P_2$ is a Dyck path of length $2(n - k)$. Conversely, each choice of $k$ and of $P_1$ and $P_2$ gives a path $U P_1 D P_2$ of length $2n + 2$ whose first return is at $(2k + 2, 0)$. So $c_{n+1} = \sum_{k=0}^{n} c_k c_{n-k}$. This is the rule @eq:gf-catalan-rule with the same start $c_0 = C_0$, so $c_n = C_n$ for each $n$ by strong induction.
:::

::: lean prop:gf-dyck-count
:::

Lattice paths give a second proof of the Catalan formula, with no generating functions at all.

::: proof (Second proof of @thm:catalan-formula)
Turn each step $U$ into a step east and each step $D$ into a step north. A word with $n$ letters of each kind becomes a lattice path from $(0, 0)$ to $(n, n)$ (@def:lattice-path). A first part of the word with $u$ letters $U$ and $d$ letters $D$ ends at the point $(u, d)$. So the word is a Dyck path exactly when its lattice path never goes above the diagonal $y = x$. By @cor:bin-paths-below with $m = n$ there are $\binom{2n}{n} - \binom{2n}{n-1} = \frac{1}{n+1}\binom{2n}{n}$ such paths. By @prop:gf-dyck-count this number is $C_n$.
:::

## Bracketings and triangulations

The proof of @prop:gf-dyck-count matches Dyck paths with binary trees. Send the empty tree to the empty word, and a tree with the subtrees $L$ and $R$ to the word
$$ w(T) = U \, w(L) \, D \, w(R) . $$
By induction on the number of nodes, $w$ is a bijection from the binary trees with $n$ nodes onto the Dyck paths of length $2n$; the decomposition $U P_1 D P_2$ above is its inverse. A third family hides in the same trees. Hang a leaf on each empty place of a binary tree $T$ with $n$ nodes. Count the empty places by induction: the empty tree has one, and a root adds the empty places of $L$ and of $R$. So there are $n + 1$ leaves, and we name them $a, b, c, \dots$ from left to right. Now read the tree as a bracketing: a leaf is its name, and a node is the bracketed product $(X Y)$ of its left part $X$ and its right part $Y$. @fig:gf-bijections shows the three objects for one tree.

::: figure fig:gf-bijections {fig=d1-catalan-bijections width=0.9}
A binary tree with three nodes, its Dyck path $UUDDUD$ and its bracketing $((ab)(cd))$. The four small leaves $a$, $b$, $c$ and $d$ sit on the empty places of the tree, from left to right.
:::

So $C_n$ counts the ways to put brackets into a product $a_0 a_1 \cdots a_n$ of $n + 1$ factors, so that each pair of brackets holds a product of two factors. For $abcd$ these are $(((ab)c)d)$, $((a(bc))d)$, $((ab)(cd))$, $(a((bc)d))$ and $(a(b(cd)))$. Each bracketing tells a computer an order in which to do $n$ multiplications.

::: proposition prop:gf-triangulations (Triangulations of a polygon)
For each $n \ge 1$, a convex polygon with $n + 2$ vertices can be cut into triangles by diagonals that do not cross in exactly $C_n$ ways.
:::

::: proof
Let $t_n$ be the number of such triangulations of a convex polygon with the vertices $0, 1, \dots, n + 1$ in order, and set $t_0 = 1$ for a polygon with two vertices, a segment. In a triangulation the side from $0$ to $n + 1$ lies in exactly one triangle. Its third vertex $k$ is one of $1, \dots, n$. The triangle cuts the polygon into the polygon with the vertices $0, \dots, k$ and the polygon with the vertices $k, \dots, n + 1$. These have $k + 1$ and $n - k + 2$ vertices, and the rest of the triangulation is one triangulation of each. So $t_n = \sum_{k=1}^{n} t_{k-1} t_{n-k}$, which is @eq:gf-catalan-rule with the index shifted by one. Since $t_0 = 1$, $t_n = C_n$ by strong induction. @fig:gf-triangulations shows the case $n = 4$.
:::

::: lean prop:gf-triangulations
:::

::: figure fig:gf-triangulations {fig=d1-triangulations width=0.95}
The fourteen triangulations of a convex hexagon. Each one has three diagonals and four triangles. A hexagon has $n + 2 = 6$ vertices, and $C_4 = 14$.
:::

Three proofs in this section used the same pattern: cut an object at one natural place into two smaller objects of the same family. The pattern always gives the rule @eq:gf-catalan-rule, and the generating function does the rest. [@stanley2015] lists more than two hundred families that the Catalan numbers count.

::: check chk:gf-catalan
1. Compute $C_9$ from $C_8 = 1430$ by @eq:gf-catalan-ratio.
2. Find the binary tree whose Dyck path is $UDUDUD$.
3. List the 5 bracketings of a product $abcd$ again, and find the bracketing of the tree whose root has only a right child, which has only a right child.
:::
