---
title: Stein manifolds
---

What do we want from the functions on a manifold? They should separate points, give coordinates at each point, and show us when a sequence leaves each compact set. For the last demand we use the hull of @def:dhol-hull. For a compact subset $K \ne \emptyset$ of a complex manifold $X$ let
$$ \hat K_X = \bigl\{x \in X : |f(x)| \le \max_K |f| \text{ for all } f \in \mathcal{O}(X)\bigr\} , $$ {#eq:stei-hull}
and $\hat\emptyset_X = \emptyset$. As in @prop:dhol-hull the hull is closed in $X$, a larger $K$ has a larger hull, and a compact hull is its own hull.

::: definition def:stei-stein (Stein manifold) {lean="none: not in Mathlib"}
A complex manifold $X$ of dimension $n$ is a **Stein manifold** if it has three properties.

1. *Holomorphically convex:* $\hat K_X$ is compact for each compact $K \subseteq X$.
2. *Functions separate points:* for $x \ne y$ in $X$ there is $f \in \mathcal{O}(X)$ with $f(x) \ne f(y)$.
3. *Functions give coordinates:* for each $x \in X$ there are $f_1, \dots, f_n \in \mathcal{O}(X)$ such that $(f_1, \dots, f_n)$ is a chart near $x$.
:::

By @thm:hsev-inverse the third property says that the differentials of $f_1, \dots, f_n$ at $x$ are linearly independent. A Stein manifold may have infinitely many components. For $n = 0$ it is a countable discrete set, and each such set is Stein: a function with values that tend to $\infty$ shows that all hulls are finite.

::: proposition prop:stei-examples (Sources of Stein manifolds) {lean="none: rests on def:stei-stein"}
1. An open set $\Omega \subseteq \mathbb{C}^n$ is a Stein manifold exactly if it is a domain of holomorphy.
2. A closed submanifold of a Stein manifold is a Stein manifold.
3. The product of two Stein manifolds is a Stein manifold.
4. A Stein manifold of dimension $n \ge 1$ has no compact component.
:::

::: proof
1. The coordinates of $\mathbb{C}^n$ give properties 2 and 3 for each $\Omega$. Property 1 is equivalent to being a domain of holomorphy by @thm:dhol-cartan-thullen.
2. Let $Y \subseteq X$ be closed of dimension $k$, and let $K \subseteq Y$ be compact. Functions on $X$ restrict to $Y$. So $\hat K_Y \subseteq \hat K_X \cap Y$, a compact set, and $\hat K_Y$ is closed in it. The restrictions separate the points of $Y$. At $x \in Y$ the differentials of the functions of $X$ span the dual of the tangent space of $X$. So their restrictions span the dual of the tangent space of $Y$, and $k$ of them are independent there.
3. Let $K \subseteq X \times Y$ be compact, with the projections $K_1$ and $K_2$. Functions of only one of the two variables show that the hull of $K$ lies in the product of the hulls of $K_1$ and $K_2$. Two different points differ in one component. Charts from functions on $X$ and on $Y$ together are a chart of the product.
4. On a compact component all functions are constant by @prop:stei-constant, and for $n \ge 1$ this contradicts property 2.
:::

So each closed submanifold of $\mathbb{C}^N$ is Stein. In particular this holds for each smooth *affine algebraic manifold*, the common zeros of polynomials if they form a submanifold. The curve $\{zw = 1\}$ is an example. Not Stein are $\mathbb{P}^n$ with $n \ge 1$, tori of positive dimension and Hopf's surface, by part 4. The manifold $\mathbb{C}^2 \setminus \{0\}$ is not Stein, because it is not a domain of holomorphy.

::: example ex:stei-conic (The complement of a conic)
Let $q(z) = z_0^2 + z_1^2 + z_2^2$ and $X = \mathbb{P}^2 \setminus \{q = 0\}$. The manifold $\mathbb{P}^2$ has no functions but constants. On $X$ there are the six functions
$$ S_{jk}(z) = \frac{z_jz_k}{q(z)} , \qquad 0 \le j \le k \le 2 . $$ {#eq:stei-conic}
They do not change if we multiply $z$ by a number. We check the three properties. For $j > k$ put $S_{jk} = S_{kj}$.

- *Hulls.* Let $|S_{jj}| \le c$ on $K$ for all $j$. A point of $\hat K_X$ has a representative with $|z| = 1$, and there $1 = \sum_j |z_j|^2 \le 3c|q(z)|$. The set $\{|z| = 1, |q(z)| \ge 1/(3c)\}$ is compact, and so is its image in $X$. It contains $\hat K_X$.
- *Points and coordinates.* We have $\sum_j S_{jj} = 1$. So at each point some $S_{jj}$ is not $0$, that is, $z_j \ne 0$. Near the point the quotients $z_k/z_j = S_{jk}/S_{jj}$, $k \ne j$, are a chart. Their differentials are combinations of the differentials of the $S_{jk}$, so two of these are independent. If all $S_{jk}$ agree at two points, then these quotients agree, and the points are equal.

So $X$ is Stein. The map $S = (S_{jk})$ takes $X$ onto the set of the symmetric matrices with $S^2 = S$ and trace $1$. Indeed, such a matrix has rank 1, so it is $vv^T$ with $v^Tv = 1$, and it comes from the point $[v]$.
:::

## An exhaustion by polyhedra

We shall prove theorems on $X$ by embedding pieces of $X$ into boxes. Let
$$ Q = \{\zeta \in \mathbb{C} : |\operatorname{Re}\zeta| \le 1, \ |\operatorname{Im}\zeta| \le 1\} $$ {#eq:stei-square}
be the closed square, $sQ$ the square scaled by $s > 0$, and $sQ^\circ$ its interior.

::: proposition prop:stei-polyhedra (Exhaustion by polyhedra) {lean="none: rests on def:stei-stein"}
Let $X$ be a Stein manifold. There are open sets $P_\nu$ and compact sets $K_\nu$, $\nu \ge 1$, in $X$ with
$$ P_\nu \subseteq K_\nu \subseteq P_{\nu + 1} , \qquad \bigcup_\nu P_\nu = X . $$
For each $\nu$ there are an open set $U \supseteq K_\nu$ and a map $F = (f_1, \dots, f_N) \in \mathcal{O}(X)^N$ with these properties.

1. $K_\nu = \{x \in U : F(x) \in Q^N\}$ and $P_\nu = \{x \in U : F(x) \in (Q^\circ)^N\}$.
2. Let $B = (\tfrac{3}{2}Q^\circ)^N$. The map $F$ takes $P' = \{x \in U : F(x) \in B\}$ biholomorphically onto a closed submanifold of the open box $B$.
3. Each neighborhood of $K_\nu$ contains the set $\{x \in U : F(x) \in (sQ^\circ)^N\}$ for some $s > 1$.
:::

The set $K_\nu$ is a *polyhedron*, given by the inequalities $|\operatorname{Re} f_j| \le 1$ and $|\operatorname{Im} f_j| \le 1$ in $U$. In $X$ the same inequalities may have solutions outside $U$. You see such a case in @fig:stei-polyhedron.

::: figure fig:stei-polyhedron {fig=n15-stei-polyhedron width=1.0 panels=2}
Left: the real line in $X = \mathbb{C}$ and the graph of $f_1(x) = x^2 - 2$. The condition $|f_1| \le 1$ holds on two intervals, and $U$ selects one of them, $K$. Right: the image of the real line under $F = (x^2 - 2, x/2)$ in the box. The two intervals become two arcs, which run from side to side.
:::

::: proof
*Step 1. An exhaustion by hulls.* The case $X = \emptyset$ is clear. Else the smooth manifold $X$ has compact sets $L_1 \subseteq L_2 \subseteq \dots$ with union $X$ such that each $L_j$ lies in the interior of $L_{j + 1}$ (@lem:pou-compact-exhaustion). We may take $L_1 \ne \emptyset$. Let $H_1$ be the hull of $L_1$. If $H_\nu$ is known, it is compact and lies in the interior of some $L_j$ with $j > \nu$. Let $H_{\nu + 1}$ be the hull of this $L_j$. All $H_\nu$ are compact and equal to their hulls, $H_\nu$ lies in the interior $U_\nu$ of $H_{\nu + 1}$, and $\bigcup_\nu H_\nu = X$. We construct $K_\nu$ and $P_\nu$ with $H_\nu \subseteq P_\nu \subseteq K_\nu \subseteq U_\nu$. Then $K_\nu \subseteq H_{\nu + 1} \subseteq P_{\nu + 1}$, as we want. Fix $\nu$ and write $H = H_\nu$, $U = U_\nu$.

*Step 2. Functions that are large at the edge.* Let $p$ be in the boundary $\partial U$. Then $p \notin H = \hat H_X$, so some $f \in \mathcal{O}(X)$ has $f(p) = 1$ and $|f| < 1$ on $H$. For large $m$ the function $g = 2f^m$ has $g(p) = 2$ and $|g| < \frac12$ on $H$. Near $p$ we have $\operatorname{Re} g > \frac32$. The set $\partial U$ is compact, so there are finitely many functions $f_1, \dots, f_M \in \mathcal{O}(X)$ with $|f_j| < \frac12$ on $H$, and at each point of $\partial U$ some $\operatorname{Re} f_j$ is larger than $\frac32$. For $1 \le s \le \frac32$ let
$$ L^s = \{x \in U : f_j(x) \in sQ \text{ for } j = 1, \dots, M\} . $$
The same conditions on the compact set $\bar U$ have no solution on $\partial U$. So $L^s$ is compact.

*Step 3. Functions that embed.* Let $L = L^{3/2}$. Each $a \in L$ has an open neighborhood $W_a$ on which $n$ functions of $\mathcal{O}(X)$ are a chart. Finitely many $W_a$ cover $L$. Consider the pairs $(x, y) \in L \times L$ that lie in none of the sets $W_a \times W_a$ of this finite cover. They form a compact set, and $x \ne y$ for each of them. So finitely many functions separate all these pairs. Take the functions of the finitely many charts and these functions, and multiply them by a small positive constant, so that their absolute values are less than $\frac12$ on $\bar U$. Call them $f_{M + 1}, \dots, f_N$ and let $F = (f_1, \dots, f_N)$. Two points of $L$ in one $W_a$ are separated by the chart, and all others by the other functions. So $F$ is injective on $L$, and its differential is injective at each point of $L$. The new functions have values in $Q^\circ$ on $U$, so
$$ L^s = \{x \in U : F(x) \in (sQ)^N\} . $$ {#eq:stei-polyhedron}
Let $K_\nu = L^1$ and $P_\nu = \{x \in U : F(x) \in (Q^\circ)^N\}$. Then $H \subseteq P_\nu \subseteq K_\nu \subseteq U$ and part 1 holds.

*Step 4. The image is closed.* We have $P' \subseteq L$. Let $C \subseteq B$ be compact. The set $\{x \in P' : F(x) \in C\} = \{x \in L : F(x) \in C\}$ is closed in $L$, so it is compact. Hence $F : P' \to B$ is a [[proper-map|proper map]]. So it takes closed sets to closed sets, $Y = F(P')$ is closed in $B$, and $F : P' \to Y$ is a homeomorphism.

Let $a \in P'$. After a change of the order the differentials of $f_1, \dots, f_n$ are independent at $a$. By @thm:hsev-inverse there is a neighborhood $W$ of $a$ on which $(f_1, \dots, f_n)$ is a chart. In this chart $F$ is $\zeta \mapsto (\zeta, h(\zeta))$ with a holomorphic $h$. Since $F(W)$ is open in $Y$, near $F(a)$ the set $Y$ is the graph of $h$. A graph is a submanifold, and the first $n$ coordinates are a chart of it. So $Y$ is a closed submanifold and $F$ is biholomorphic onto it.

*Step 5. Neighborhoods.* Let $V$ be an open neighborhood of $K_\nu$. The compact sets $L^s \setminus V$ decrease for $s \to 1$, and their intersection is $L^1 \setminus V = \emptyset$. So $L^s \subseteq V$ for some $s > 1$, and part 3 follows from @eq:stei-polyhedron.
:::

::: check chk:stei-stein
1. Is $\mathbb{C} \times (\mathbb{C} \setminus \{0\})$ a Stein manifold? Is $\{(z, w) \in \mathbb{C}^2 : z \ne 0 \text{ or } w \ne 0\}$?
2. In @ex:stei-conic compute $S$ at the points $[1 : 0 : 0]$ and $[1 : 1 : 0]$, and check $S^2 = S$.
3. Let $X = \mathbb{C}$ and $F = (x^2 - 2, x/2)$ as in @fig:stei-polyhedron. Is $F$ injective? Which of the two functions separates the two intervals?
:::
