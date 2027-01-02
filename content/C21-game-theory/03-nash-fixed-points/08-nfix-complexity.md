---
title: Computing fixed points
---

The proof of @thm:nfix-sperner counts doors, and the count leaves a path of cells that ends at a fully labeled cell. If we can find one end of the path, we can walk along it. A program can do this for a map $f$ that it can only evaluate.

::: definition def:nfix-approximate-fixed-point (Approximate fixed point) {lean="none: no Lean tie is planned"}
Let $f \colon K \to K$ and $\delta > 0$. A point $x \in K$ is a **$\delta$-approximate fixed point** of $f$ if $|f(x) - x|_\infty \le \delta$, where $|z|_\infty = \max_i |z_i|$.
:::

## A start for the walk

A path of doors starts at a door on the face $v_n = 0$. There may be several such doors, and to find one we might have to label the whole face. Kuhn's way out is to add one layer of points with fixed labels [@kuhn1968]. We use a form of this that suits our grid. Let $n \ge 1$ and $k \ge 1$, and let $\lambda$ be the labeling of Step 1 of @thm:nfix-brouwer on $V_k$. On $V_{k + 1}$ put
$$ \mu(w) = \lambda(w - e_n) \ \text{ if } w_n \ge 1 , \qquad \mu(w) = \max \operatorname{supp} w \ \text{ if } w_n = 0 . $$
In both cases $\mu(w) \in \operatorname{supp} w$, so $\mu$ is a Sperner labeling of $V_{k + 1}$. It has three useful properties.

1. The face $w_n = 0$ has exactly one door. A fully labeled cell of the face has a point with the label $0$, which is the corner $(k + 1) e_0$. By @eq:nfix-near its other points have $w_0 \ge k$, so they are among the points $k e_0 + e_j$, $j = 1, \dots, n - 1$, with the labels $j$. These $n$ points form one Kuhn cell of the face, with the base $(k, \dots, k)$ and the permutation $(n - 1, \dots, 1)$, and it is fully labeled. By @lem:nfix-doors, part 2, it is the only door on the face, and it lies in exactly one Kuhn cell of $V_{k + 1}$. By @lem:nfix-kuhn-cells, part 3, this is the cell with $z = (k, \dots, k)$ and $\pi = (n, n - 1, \dots, 1)$.
2. A fully labeled cell of $\mu$ has no point with $w_n = 0$. Its point with the label $n$ has $n \in \operatorname{supp}(w - e_n)$, so $w_n \ge 2$. By @eq:nfix-near all its points have $w_n \ge 1$.
3. A fully labeled cell of $\mu$ is a fully labeled cell of $\lambda$. The map $w \mapsto w - e_n$ does not change the partial sums $y_1, \dots, y_n$, and $w_n \ge 1$ means $y_n \le k$. So the chain of the cell lies in $Y_k$, and it carries the labels of $\lambda$.

::: algorithm alg:nfix-door-walk (Door walk) {lean="none: the routine evaluates a real map in floating point numbers, and Mathlib has no specification for its output"}
Input: a map $f \colon \Delta_{n + 1} \to \Delta_{n + 1}$ that we can evaluate, with $n \ge 1$, and a grid size $k \ge 1$.
1. let $C$ be the Kuhn cell of $V_{k + 1}$ with $z = (k, \dots, k)$ and $\pi = (n, n - 1, \dots, 1)$, and let $F$ be its door on the face $w_n = 0$
2. while the labels $\mu$ of $C$ are not $0, 1, \dots, n$:
3. | let $F'$ be the door of $C$ other than $F$
4. | let $C'$ be the other Kuhn cell through $F'$, by the rules in the proof of @lem:nfix-kuhn-cells; compute $\mu$ at its new point
5. | set $C = C'$ and $F = F'$
6. return the points $(w - e_n) / k$, $w \in C$
:::

::: proposition prop:nfix-door-walk (The door walk works) {lean="none: no Lean tie is planned"}
Let $f \colon \Delta_{n + 1} \to \Delta_{n + 1}$ be continuous, and let $\omega(t) = \sup \{ |f(x) - f(x')|_\infty : |x - x'|_\infty \le t \}$. Then @alg:nfix-door-walk stops after at most $n! (k + 1)^n$ steps, each with one evaluation of $f$. It returns a fully labeled cell of $\lambda$, and every point $x$ of the cell is a $\delta$-approximate fixed point of $f$ with $\delta = n (1/k + \omega(1/k))$.
:::

::: proof
Form a graph. Its nodes are the Kuhn cells of $V_{k + 1}$ with a door and one more node $O$, the outside. Two cells are joined when they share a door, and a cell is joined to $O$ when it has a door on the face $w_n = 0$. By property 1 the node $O$ has degree $1$, and by @lem:nfix-doors a cell has degree $1$ if it is fully labeled and degree $2$ if not. The algorithm walks from $O$ along this graph and never turns back. It cannot return to a node it has seen: the first node seen again would have three edges in the walk, or would be $O$, which has one edge. A Kuhn cell has $z \in \{ 0, \dots, k \}^n$, since $z$ and $z + (1, \dots, 1)$ lie in $Y_{k + 1}$, so there are at most $n! (k + 1)^n$ cells, and the walk stops. It stops at a node of degree $1$ other than $O$, a fully labeled cell of $\mu$. By properties 2 and 3 it gives a fully labeled cell of $\lambda$.

Let $x^i = u^i / k$ be its points, with $\lambda(u^i) = i$, so that $f_i(x^i) \le x^i_i$, and let $x$ be any point of the cell. By @eq:nfix-near, $|x - x^i|_\infty \le 1/k$, so for each $i$,
$$ f_i(x) - x_i \le f_i(x^i) + \omega(1/k) - x^i_i + 1/k \le \frac1k + \omega(1/k) = \frac{\delta}{n} . $$
Since $\sum_i (f_i(x) - x_i) = 0$, also $f_i(x) - x_i = -\sum_{j \ne i} (f_j(x) - x_j) \ge -n \cdot \delta / n = -\delta$. So $|f(x) - x|_\infty \le \delta$.
:::

By @thm:uniform-continuity-rn, $f$ is uniformly continuous on the compact set $\Delta_{n + 1}$, so $\omega(t) \to 0$ as $t \to 0$, and the walk finds a $\delta$-approximate fixed point for every $\delta > 0$. If $|f(x) - f(x')|_\infty \le L |x - x'|_\infty$, then $\omega(t) \le L t$ and $k = \lceil n (1 + L) / \delta \rceil$ suffices. The package `examples/C21/fixedpoint` has the walk, and @exr:nfix-door-walk-compute runs it.

## How hard is the search?

The bound $n! (k + 1)^n$ grows fast with $n$, and for a fixed $n$ it grows like $k^n$. The walk evaluates $f$ only at grid points, so it works in a query model: an algorithm learns about $f$ only from its values at the points that it asks for. In this model the search is hard in the worst case, as the title of the paper of Hirsch, Papadimitriou and Vavasis says: "Exponential lower bounds for finding Brouwer fix points" [@hirschpapadimitriouvavasis1989]. A later abstract gives nearly tight bounds for a discrete form of the problem.

::: proposition prop:nfix-hpv (Query bounds, stated) {lean="none: stated only"}
For a discrete Brouwer function on the grid $\{ 1, \dots, m \}^d$, the deterministic query complexity of finding a fixed point is $\Theta(m^{d - 1})$, and the randomized query complexity is $\Omega(m)^{d - 1}$ [@chenteng2007].
:::

The two discrete models differ, but the bounds are close. On a grid of side $m$ in dimension $d$ every method may need of the order of $m^{d - 1}$ queries. The walk on $V_k$ uses at most $n! (k + 1)^n$, of the order of $k^n$ for a fixed $n$. For finite games the map has a short description, and the question becomes one of complexity classes. Chapter 4 takes it up for bimatrix games.

## Hex

Hex is a game on a board of hexagons. Take the cells $\{ 1, \dots, m \}^2$, and let $(a, b)$ and $(a', b')$ be neighbors if $(a' - a, b' - b)$ is one of $(\pm 1, 0)$, $(0, \pm 1)$, $(1, 1)$ and $(-1, -1)$. Each cell has at most six neighbors, as on a board of hexagons. Black wants a chain of neighboring black cells from the column $a = 1$ to the column $a = m$, and White wants a chain of white cells from the row $b = 1$ to the row $b = m$. @fig:nfix-hex shows a full board.

::: figure fig:nfix-hex {fig=c21-nfix-hex width=0.6}
A Hex board with $m = 7$, drawn with hexagons. Every cell is black or white. The chain in accent is a chain of black cells that joins the left side to the right side.
:::

::: proposition prop:nfix-gale-hex (Hex and Brouwer's theorem) {lean="none: no Lean tie is planned"}
1. If every cell of the board is black or white, there is a black chain from the column $a = 1$ to the column $a = m$, or a white chain from the row $b = 1$ to the row $b = m$.
2. Part 1, for all $m$, implies @thm:nfix-brouwer for continuous maps of the square $[0, 1]^2$ into itself.
:::

Part 1 says that Hex has no draw. The title of Gale's paper names this link [@gale1979]. Our proofs are in @exr:nfix-hex-no-draw and @exr:nfix-hex-brouwer. The first walks along the border between black and white, much as the door walk follows doors.

::: check chk:nfix-complexity
1. For $n = 2$ and $k = 3$, what is the start cell of @alg:nfix-door-walk, and what are the labels $\mu$ of its points on the face $w_2 = 0$?
2. Why does the bound on $|f_i(x) - x_i|$ from below cost the factor $n$?
:::
