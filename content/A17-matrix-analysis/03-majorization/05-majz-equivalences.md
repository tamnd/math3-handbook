---
title: The theorem of Hardy, Littlewood and Pólya
---

The relation $x \prec y$ has descriptions by partial sums, by T-transforms, by doubly stochastic matrices and by averages of the lists $Py$. Another one uses [[convex-function|convex functions]]. The convex hull of a finite set of points is the set of all convex combinations of these points.

::: theorem thm:majz-hlp (Hardy, Littlewood and Pólya) {lean="none: Mathlib has no majorization"}
For $x, y \in \mathbb{R}^n$ the following are equivalent.

1. $x \prec y$.
2. $x = T_r \cdots T_1 y$ for some T-transforms $T_1, \dots, T_r$.
3. $x = Dy$ for some doubly stochastic matrix $D$.
4. $x$ lies in the convex hull of the lists $Py$, where $P$ runs over the $n!$ permutation matrices.
5. $\sum_{i = 1}^n \varphi(x_i) \le \sum_{i = 1}^n \varphi(y_i)$ for every convex function $\varphi : \mathbb{R} \to \mathbb{R}$.
6. $\sum_{i = 1}^n |x_i - c| \le \sum_{i = 1}^n |y_i - c|$ for every $c \in \mathbb{R}$.
:::

::: proof
1 implies 2 by @lem:majz-transfers. A product of T-transforms is doubly stochastic, so 2 implies 3. If $D = \sum_k \theta_kP_k$ as in @thm:majz-birkhoff, then $x = \sum_k \theta_k P_ky$, so 3 implies 4.

4 implies 5. Let $x = \sum_k \theta_k z^{(k)}$ with $z^{(k)} = P_ky$, $\theta_k \ge 0$ and $\sum_k \theta_k = 1$. By @prop:jensen-finite, $\varphi(x_i) \le \sum_k \theta_k \varphi(z^{(k)}_i)$ for each $i$. Each $z^{(k)}$ has the entries of $y$ in some order, so $\sum_i \varphi(z^{(k)}_i) = \sum_i \varphi(y_i)$. Add over $i$:
$$ \sum_i \varphi(x_i) \le \sum_k \theta_k \sum_i \varphi(z^{(k)}_i) = \sum_k \theta_k \sum_i \varphi(y_i) = \sum_i \varphi(y_i) . $$

5 implies 6, since $t \mapsto |t - c|$ is convex. Indeed, for $0 \le s \le 1$ the triangle inequality gives $|(1 - s)a + sb - c| \le (1 - s)|a - c| + s|b - c|$.

6 implies 1. First the totals. Take $c$ below all entries of $x$ and $y$. Then $|x_i - c| = x_i - c$, and 6 reads $S_n(x) - nc \le S_n(y) - nc$. Take $c$ above all entries. Then 6 reads $nc - S_n(x) \le nc - S_n(y)$. So $S_n(x) = S_n(y)$, and we call this total $\tau$. Now fix $1 \le k \le n - 1$, and put $b = y^\downarrow$, $a = x^\downarrow$ and $c = b_k$. Then $b_i - c \ge 0$ for $i \le k$ and $b_i - c \le 0$ for $i > k$, so
$$ \sum_i |y_i - c| = \sum_{i \le k} (b_i - c) + \sum_{i > k} (c - b_i) = 2S_k(y) - \tau + (n - 2k)c . $$
For $x$ we use $|u| \ge u$ for the first $k$ entries of $a$ and $|u| \ge -u$ for the others:
$$ \sum_i |x_i - c| \ge \sum_{i \le k} (a_i - c) + \sum_{i > k} (c - a_i) = 2S_k(x) - \tau + (n - 2k)c . $$
With 6 this gives $2S_k(x) \le 2S_k(y)$.
:::

Part 5 is about functions on the whole line. The function $t \log t$ is convex on $[0, \infty)$, but no convex function on $\mathbb{R}$ agrees with it there, since its slope tends to $-\infty$ at $0$. So we also need the form for an interval.

::: corollary cor:majz-convex-interval (Convex functions on an interval) {lean="none: Mathlib has no majorization"}
Let $I$ be an interval, let $x, y \in I^n$ with $x \prec y$, and let $\varphi : I \to \mathbb{R}$ be convex. Then $\sum_i \varphi(x_i) \le \sum_i \varphi(y_i)$.
:::

::: proof
By the theorem, $x = \sum_k \theta_k P_k y$. The entries of each $P_ky$ are entries of $y$, so they lie in $I$, and @prop:jensen-finite on $I$ applies. The rest is the proof of "4 implies 5".
:::

@exr:majz-karamata gives a second proof that goes from part 5 to the corollary without Birkhoff's theorem.

## The hexagon

Let $y = (3, 1, 0)$. Its six permutations lie in the plane $x_1 + x_2 + x_3 = 4$, and their convex hull is a hexagon, as in @fig:majz-hexagon. By part 4 the hexagon is the set of all $x \prec y$. Its six edges come from $x_i \le 3$ and from $x_i + x_j \le 4$, that is $x_l \ge 0$ for the third index $l$. For example, $(2, 1, 1)$ is the average of the four permutations $(3, 1, 0)$, $(3, 0, 1)$, $(1, 3, 0)$ and $(1, 0, 3)$, so it lies in the hexagon. The point $(3, 3/2, -1/2)$ does not, since $S_2 = 9/2 > 4$. The convex hull of the permutations of a list is called a permutahedron. @exr:majz-hull asks for its description by inequalities for each $n$.

::: figure fig:majz-hexagon {fig=a17-majz-hexagon width=0.95}
The six permutations of $y = (3, 1, 0)$ in the plane $x_1 + x_2 + x_3 = 4$, seen from the direction $(1, 1, 1)$. Their convex hull is a hexagon, the set of the lists majorized by $y$. The center is the even list $(4/3, 4/3, 4/3)$. The point $(2, 1, 1)$ is inside, and the point $(3, 3/2, -1/2)$ lies outside.
:::

::: check chk:majz-hlp
1. Check part 6 for $x = (2, 1, 1)$ and $y = (3, 1, 0)$ at $c = 1$. Then find a number $c$ that shows $(3, 3/2, -1/2) \not\prec (3, 1, 0)$.
2. Which two convex functions $\varphi$ in part 5 give the equality of the totals?
3. Let $x \prec y$ in $(0, \infty)^n$. Show that $\prod_i x_i \ge \prod_i y_i$, with $\varphi(t) = -\log t$ on $I = (0, \infty)$.
:::
