---
title: Sums of sets
---

For sets $A$ and $B$ in $\mathbb{R}^n$ let $A + B = \{ a + b : a \in A, \ b \in B \}$. The set $E + B(0, r)$ is the set of all points whose distance from $E$ is less than $r$. For small $r$ it adds a layer of thickness $r$ to $E$, so its volume knows the perimeter.

::: example ex:isop-sum (A square and a disc)
Let $Q$ be the closed unit square and $B$ the closed disc of radius $r$. Then $Q + B$ consists of $Q$, four rectangles with the sides $1$ and $r$, and four quarters of the disc, see @fig:isop-sum. So
$$ |Q + B| = 1 + 4r + \pi r^2 . $$ {#eq:isop-square-disc}
The first term is the area of $Q$, the coefficient of $r$ is its perimeter, and the last term is the area of $B$. On the other hand $(|Q|^{1/2} + |B|^{1/2})^2 = 1 + 2 \sqrt\pi \, r + \pi r^2$. Since $2 \sqrt\pi = 3.545 < 4$, the sum is larger than this number. The two numbers $4$ and $3.545$ are the perimeters of the square and of the disc of area $1$.
:::

::: figure fig:isop-sum {fig=n20-isop-sum width=0.95}
The sum of the unit square and a disc of radius $r = 0.4$. The rectangles have the total area $4r$, and the four corners make one disc of area $\pi r^2$.
:::

## The inequality of Brunn and Minkowski

The sum of two compact sets is compact, and the sum of two open sets is open. For measurable sets the sum need not be measurable. So we speak of a measurable set that contains it.

::: theorem thm:isop-brunn-minkowski (Brunn and Minkowski)
Let $n \ge 1$, let $A, B \subset \mathbb{R}^n$ be measurable and not empty, and let $C$ be measurable with $A + B \subset C$. Then
$$ |C|^{1/n} \ge |A|^{1/n} + |B|^{1/n} . $$ {#eq:isop-brunn-minkowski}
:::

This is the **Brunn-Minkowski inequality**. In dimension $1$ it says $|C| \ge |A| + |B|$.

::: proof
*Step 1: boxes.* Let $A$ and $B$ be open boxes with the sides $a_i$ and $b_i$ parallel to the axes. Then $A + B$ is a box with the sides $a_i + b_i$. By @prop:lag-am-gm
$$ \frac{|A|^{1/n} + |B|^{1/n}}{|A + B|^{1/n}} = \prod_i \Big( \frac{a_i}{a_i + b_i} \Big)^{1/n} + \prod_i \Big( \frac{b_i}{a_i + b_i} \Big)^{1/n} \le \frac1n \sum_i \frac{a_i + b_i}{a_i + b_i} = 1 . $$

*Step 2: finite unions of disjoint open boxes.* We use induction on the total number of boxes in $A$ and $B$. We may assume that $A$ has at least two. Two disjoint open boxes have disjoint intervals in some coordinate $i$. So there is a number $c$ such that $A^+ = A \cap \{x_i > c\}$ and $A^- = A \cap \{x_i < c\}$ are not empty, and each has fewer boxes than $A$. Let $\theta^\pm = \frac{|A^\pm|}{|A|}$, so $\theta^+ + \theta^- = 1$. We translate $B$ such that the sets $B^+$ and $B^-$ on the two sides of the same hyperplane $\{x_i = c\}$ have $|B^\pm| = \theta^\pm |B|$. They have at most as many boxes as $B$. The sets $A^+ + B^+$ and $A^- + B^-$ lie on different sides of $\{x_i = 2c\}$. So by induction
$$ |A + B| \ge \sum_\pm \big( |A^\pm|^{1/n} + |B^\pm|^{1/n} \big)^n = \sum_\pm \theta^\pm \big( |A|^{1/n} + |B|^{1/n} \big)^n = \big( |A|^{1/n} + |B|^{1/n} \big)^n . $$

*Step 3: compact sets.* Let $A_j$ be the union of the open dyadic cubes of side $2^{-j}$ whose closures meet $A$, and define $B_j$ in the same way. Then $|A_j| \ge |A|$ and $|B_j| \ge |B|$. Each point of $A_j + B_j$ has in each coordinate at most the distance $2^{1-j}$ from a point of $A + B$. These neighborhoods of the compact set $A + B$ decrease to it, so $\limsup_j |A_j + B_j| \le |A + B|$. Now use Step 2.

*Step 4: measurable sets.* Take nonempty compact sets $A' \subset A$ and $B' \subset B$. Then $|C|^{1/n} \ge |A'|^{1/n} + |B'|^{1/n}$ by Step 3. The supremum over $A'$ and $B'$ gives the claim.
:::

## The isoperimetric inequality as a derivative

We get a second proof of @thm:isop-inequality. Let $E$ be a nonempty bounded open set with boundary of class $C^\infty$. By @eq:isop-brunn-minkowski
$$ |E + B(0, r)| \ge \big( |E|^{1/n} + r \omega_n^{1/n} \big)^n \ge |E| + n r \, \omega_n^{1/n} |E|^{(n-1)/n} . $$ {#eq:isop-minkowski-lower}
For an upper bound let $F = \overline{E}$ and $d(x) = d(x, F)$. The outer normal $\nu$ is Lipschitz on the compact set $\partial E$, with a constant $C$. A point $x$ with $d(x) = t > 0$ has a nearest point $y \in \partial E$. The vector $x - y$ is orthogonal to $\partial E$ at $y$ and points out of $E$, so $x = y + t \nu(y)$. Hence $\{d = t\}$ is in the image of $\partial E$ under a map with the Lipschitz constant $1 + Ct$. So $\mathcal{H}^{n-1}(\{d = t\}) \le (1 + Ct)^{n-1} P(E)$. By @prop:arco-tubes
$$ |E + B(0, r)| \le |F| + \int_0^r \mathcal{H}^{n-1}(\{d = t\}) \, dt \le |E| + r (1 + Cr)^{n-1} P(E) . $$
Subtract $|E|$ in both bounds, divide by $r$ and let $r \to 0$. This gives $P(E) \ge n \omega_n^{1/n} |E|^{(n-1)/n}$. For a measurable set $E$ with $|E|$ and $P(E)$ finite use the sets of @cor:fper-smooth-sets.

This proof is short. It says little about the sets with equality.

## A form for functions

For $0 < \lambda < 1$ the sets $(1 - \lambda) A$ and $\lambda B$ have the volumes $(1 - \lambda)^n |A|$ and $\lambda^n |B|$. So @eq:isop-brunn-minkowski gives $|C|^{1/n} \ge (1 - \lambda) |A|^{1/n} + \lambda |B|^{1/n}$ for a measurable set $C$ that contains $(1 - \lambda) A + \lambda B$. By the weighted inequality of the means the right side is at least $|A|^{(1 - \lambda)/n} |B|^{\lambda/n}$. In the weaker form $|C| \ge |A|^{1 - \lambda} |B|^\lambda$ the dimension has gone. This form has a version for functions.

::: theorem thm:isop-prekopa-leindler (Prékopa and Leindler)
Let $n \ge 1$ and $0 < \lambda < 1$. Let $f, g, h \colon \mathbb{R}^n \to [0, \infty]$ be measurable with
$$ h \big( (1 - \lambda) x + \lambda y \big) \ge f(x)^{1 - \lambda} g(y)^\lambda \qquad \text{for all } x, y \in \mathbb{R}^n , $$ {#eq:isop-pl-condition}
where $0 \cdot \infty = 0$. Then
$$ \int h \, dx \ge \Big( \int f \, dx \Big)^{1 - \lambda} \Big( \int g \, dx \Big)^\lambda . $$ {#eq:isop-prekopa-leindler}
:::

This is the **Prékopa-Leindler inequality**. The functions $1_A$, $1_B$ and $1_C$ give back $|C| \ge |A|^{1 - \lambda} |B|^\lambda$.

::: proof
*Dimension 1.* If $f = 0$ or $g = 0$ everywhere, then the right side is $0$. Otherwise replace $f$ and $g$ by $\min(f, m)$ and $\min(g, m)$. The condition still holds, and by monotone convergence it is enough to treat these functions. Now divide $f$ and $g$ by their suprema $\alpha$ and $\beta$, and $h$ by $\alpha^{1 - \lambda} \beta^\lambda$. The condition and the claim do not change. So let $\sup f = \sup g = 1$. For $0 < t < 1$ the sets $\{f > t\}$ and $\{g > t\}$ are not empty, and by @eq:isop-pl-condition
$$ (1 - \lambda) \{f > t\} + \lambda \{g > t\} \subset \{h > t\} . $$
We use @thm:isop-brunn-minkowski in dimension $1$ and integrate over $t$. The layer-cake formula gives
$$ \int h \ge \int_0^1 |\{h > t\}| \, dt \ge (1 - \lambda) \int f + \lambda \int g \ge \Big( \int f \Big)^{1 - \lambda} \Big( \int g \Big)^\lambda . $$

*Dimension $n \ge 2$.* We change $f$ and $g$ on null sets to smaller Borel functions, and $h$ to a larger one. The condition still holds. Write $x = (y, s)$ with $y \in \mathbb{R}^{n-1}$ and $s \in \mathbb{R}$. Let $f_1(y) = \int f(y, s) \, ds$, and define $g_1$ and $h_1$ in the same way. They are Borel functions by Tonelli's theorem. Let $y = (1 - \lambda) y_0 + \lambda y_1$. The functions $f(y_0, \cdot)$, $g(y_1, \cdot)$ and $h(y, \cdot)$ satisfy the condition in dimension $1$, so $h_1(y) \ge f_1(y_0)^{1 - \lambda} g_1(y_1)^\lambda$. This is the condition for $f_1, g_1, h_1$ in dimension $n - 1$, and induction gives the claim.
:::

A function $f \ge 0$ with $f((1 - \lambda) x + \lambda y) \ge f(x)^{1 - \lambda} f(y)^\lambda$ for all $\lambda$ is called *log-concave*. The induction step shows that the integral of a log-concave function over some of the variables is a log-concave function of the others.

::: check chk:isop-brunn-minkowski
1. Find $|A + B|$ for the unit square $A$ and the square $B$ with side $b$ in the same position. Compare with @eq:isop-brunn-minkowski.
2. Why must $A$ and $B$ be not empty in @thm:isop-brunn-minkowski?
3. Where does Step 2 of the proof use that the volume of $B \cap \{x_i > c\}$ depends continuously on the position of $B$?
:::
