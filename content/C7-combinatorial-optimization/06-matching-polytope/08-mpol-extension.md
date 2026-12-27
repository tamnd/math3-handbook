---
title: Fewer inequalities with more unknowns
---

How many inequalities does the condition $\lvert x_1 \rvert + \dots + \lvert x_{10} \rvert \le 1$ need? With the ten unknowns only, we need one for each choice of the signs in $\pm x_1 \pm \dots \pm x_{10} \le 1$. These are $2^{10} = 1024$, and each of them is a facet. Now allow more unknowns. Write $x_i = p_i - q_i$ with $p_i, q_i \ge 0$ and $\sum_i (p_i + q_i) = 1$. Each point of the polytope has this form, and each point of this form is in the polytope. So 20 inequalities and some equations are enough.

The polytope is the shadow of a body in a space of higher dimension, and the shadow has many more facets than the body. Can the perfect matching polytope also be a shadow of something small?

## Extension complexity

::: definition def:mpol-extension-complexity (Extended formulation, extension complexity) {lean="none: not in Mathlib"}
Let $P \subseteq \mathbb{R}^d$ be a polytope. An **extended formulation** of $P$ is a system
$$ Cx + Dy = e, \qquad Fx + Gy \le h $$ {#eq:mpol-extended-system}
with unknowns $x \in \mathbb{R}^d$ and $y \in \mathbb{R}^k$, such that $P$ is the set of all $x$ for which some $y$ solves the system with $x$. Its *size* is the number of its inequalities. The smallest size of an extended formulation of $P$ is the **extension complexity** $\operatorname{xc}(P)$.
:::

The facets of $P$ with the equations of its affine hull are an extended formulation without any $y$. The weights of a mixture are one too: if $v_1, \dots, v_q$ are the corners of $P$, take $x = \sum_j \lambda_j v_j$, $\sum_j \lambda_j = 1$ and $\lambda \ge 0$. So $\operatorname{xc}(P)$ is at most the number of the facets, and at most the number of the corners.

## The table of the slacks

Let $P = \{x : Ax \le b\}$ be a polytope with the rows $a_1, \dots, a_p$ of $A$, and let $P$ be also the hull of the points $v_1, \dots, v_q$. The *slack matrix* $S$ has the entries $S_{ij} = b_i - a_i v_j \ge 0$. They say how far the point $v_j$ is from equality in row $i$. The *nonnegative rank* $\operatorname{rk}_+(S)$ is the smallest $r$ for which $S = TW$ with nonnegative matrices $T$ with $r$ columns and $W$ with $r$ rows. A column of $T$ times the row of $W$ with the same number is a matrix of rank 1. So $\operatorname{rk}_+(S)$ is also the smallest number of nonnegative matrices of rank 1 with the sum $S$.

::: theorem thm:mpol-yannakakis (Yannakakis) {lean="none: not in Mathlib; one example is checked by the Go tests"}
Let $P = \{x : Ax \le b\}$ be the hull of $v_1, \dots, v_q$ with $q \ge 1$, and let each row of $Ax \le b$ be tight at some point of $P$. Then $\operatorname{xc}(P) = \operatorname{rk}_+(S)$.
:::

::: proof
*From a factorization to a formulation.* Let $S = TW$ with $r = \operatorname{rk}_+(S)$. Look at the system
$$ Ax + Ty = b, \qquad y \ge 0 $$ {#eq:mpol-factor-system}
with $r$ inequalities. If $(x, y)$ is a solution, then $Ax = b - Ty \le b$, so $x \in P$. For the point $v_j$ let $y$ be the column $j$ of $W$. Then $Ty$ is the column $j$ of $S$, which is $b - Av_j$. So $(v_j, y)$ is a solution. The set of all $x$ that belong to a solution is convex, contains each $v_j$ and lies in $P$. So it is $P$, and $\operatorname{xc}(P) \le r$.

*From a formulation to a factorization.* Let @eq:mpol-extended-system be an extended formulation of $P$ with $r$ inequalities. The inequality $a_i x \le b_i$ holds for each of its solutions $(x, y)$. By @cor:pldy-valid it is a combination of the system: there are a row $t_i \ge 0$ and a row $u_i$ with any signs, such that
$$ u_i C + t_i F = a_i, \qquad u_i D + t_i G = 0, \qquad u_i e + t_i h \le b_i . $$
Take a solution $(x, y)$ for a point $x \in P$ at which row $i$ is tight. Then $b_i = a_i x = u_i (Cx + Dy) + t_i (Fx + Gy) \le u_i e + t_i h$. So the last inequality above is an equality.

For each $j$ choose $y_j$ such that $(v_j, y_j)$ is a solution, and put $w_j = h - F v_j - G y_j \ge 0$. Then
$$ t_i w_j = t_i h - (a_i - u_i C) v_j + u_i D y_j = t_i h + u_i e - a_i v_j = b_i - a_i v_j = S_{ij} . $$
So $S$ is the product of the matrix with the rows $t_i$ and the matrix with the columns $w_j$. Both are nonnegative, and $r$ is the number between them. Hence $\operatorname{rk}_+(S) \le \operatorname{xc}(P)$.
:::

The left side of the theorem does not depend on the system and the points. So more valid rows that are tight somewhere, or more points of $P$, do not change the nonnegative rank.

::: pitfall pit:mpol-loose-row (A row that is never tight)
Describe the point $P = \{0\}$ in $\mathbb{R}^1$ by $x \le 0$, $-x \le 0$ and $x \le 1$. The third row is never tight. The slack matrix has one column with the entries 0, 0, 1 and the nonnegative rank 1. But the equation $x = 0$ describes $P$ without any inequality, so $\operatorname{xc}(P) = 0$.
:::

## A hexagon with five inequalities

Number the corners of a regular hexagon $0, \dots, 5$. Let side $i$ join the corners $i$ and $i + 1$, and choose the unit such that the next two corners have the distance 1 from it. The two opposite corners have the distance 2. So the first row of $S$ is $(0, 0, 1, 2, 2, 1)$, and each next row is shifted by one place. Is $S$ a sum of fewer than six nonnegative matrices of rank 1?

```go file=examples/C7/matchpoly/hexagon.go region=hexagon
w = [][]int{ // the five sides of the roof, at the corners 0, …, 5
    {0, 1, 0, 0, 1, 0}, // the bottom
    {0, 0, 1, 1, 0, 0}, // the two slopes
    {1, 0, 0, 0, 0, 1},
    {0, 0, 0, 1, 2, 1}, // the two triangles
    {1, 2, 1, 0, 0, 0},
}
t = [][]int{ // each side of the hexagon as a sum of sides of the roof
    {0, 1, 0, 1, 0},
    {0, 0, 1, 1, 0},
    {1, 0, 2, 0, 0},
    {0, 0, 1, 0, 1},
    {0, 1, 0, 0, 1},
    {1, 2, 0, 0, 0},
}
```

The matrices `t` and `w` have the product $S$. For the first row check it by hand: $(0, 0, 1, 1, 0, 0) + (0, 0, 0, 1, 2, 1) = (0, 0, 1, 2, 2, 1)$. By the theorem five inequalities are enough. Which body do they describe? Stretch the hexagon to the coordinates $(s, t)$ with $\lvert s \rvert \le 1$ and $\lvert s \rvert + \lvert t \rvert \le 2$, and take
$$ z \ge 0, \qquad z \le 1 - s, \qquad z \le 1 + s, \qquad t \le 1 + z, \qquad -t \le 1 + z . $$ {#eq:mpol-roof}
This is a roof over a rectangle, as in @fig:mpol-extension. For given $s$ the largest $z$ is $1 - \lvert s \rvert$, and it allows all $t$ with $\lvert t \rvert \le 2 - \lvert s \rvert$. So the shadow of the roof on the plane of $s$ and $t$ is the hexagon.

::: figure fig:mpol-extension {fig=c7-mpol-extension width=0.8}
A hexagon as the shadow of a body with five faces. The body is a roof: a rectangle at the bottom, two sloping sides that meet in the ridge, and two triangles that lean outward. The dotted lines go from the corners of the roof to the corners of the shadow.
:::

Four inequalities are not enough. If they were, the matrix $S$ would have a factorization with $r \le 4$. Choose $r$ minimal, so that no column of $T$ is zero. Then the solutions of @eq:mpol-factor-system form a bounded set $Q$. For if $Q$ is unbounded in a direction $(d, g) \ne 0$, then $g \ge 0$ and $Ad = -Tg \le 0$. Since $P$ is bounded, $d = 0$, and then $Tg = 0$ gives $g = 0$. So $Q$ is a polytope with at most four inequalities besides equations. A polytope of dimension 2 with at most four sides has at most four corners. In dimension 3 each corner lies on three of the at most four planes, which leaves four choices. In dimension 4 or more there would be only one corner. But each corner of the hexagon is the image of a corner of $Q$, and there are six. So a regular hexagon has the extension complexity 5.

## Small and large shadows

What is known for the polytopes of this book?

- *Spanning trees.* The system of @thm:spst-tree-polytope has an inequality for each set of vertices. Kipp Martin found an extended formulation with $O(n^3)$ inequalities [@martin1991]. It is @exr:mpol-tree-extension.
- *Perfect matchings.* Thomas Rothvoss proved that $\operatorname{xc}(\operatorname{PM}(K_n)) = 2^{\Omega(n)}$ for even $n$ [@rothvoss2017]. So no small linear program has the perfect matchings as its shadow.
- *Tours and cuts.* Fiorini, Massar, Pokutta, Tiwary and de Wolf proved two bounds [@fiorini2015]. The hull of all cuts of $K_n$ has the extension complexity $2^{\Omega(n)}$, and the hull of all tours through $n$ cities has at least $2^{\Omega(\sqrt n)}$. The work of Rothvoss gives $2^{\Omega(n)}$ for the tours too.

We state these three lower bounds without proof and use them nowhere. For matchings there is a fast algorithm, and there is a fast search for violated inequalities. So a lower bound for $\operatorname{xc}$ says nothing about the time that a problem needs. It only excludes one method: one linear program of polynomial size with $\operatorname{PM}(K_n)$ as its shadow.

::: check chk:mpol-extension
1. Write down the slack matrix of a triangle, where the distance of each corner from the opposite side is 1. What is its nonnegative rank?
2. $\operatorname{PM}(K_6)$ has 25 facets. Find an extended formulation with fewer inequalities.
3. What is the extension complexity of a cube in $\mathbb{R}^3$ at most? What does the slack matrix look like for the two rows $x_1 \ge 0$ and $x_1 \le 1$?
4. In @eq:mpol-roof, which point $(s, t, z)$ lies over the corner $(1, 1)$? Which over the corner $(0, 2)$?
:::
