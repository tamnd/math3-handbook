---
title: Extension
---

You know a function at some points only, and you know a bound for its slope. What can its values be at the other points? For real functions there is a largest and a smallest answer, and both have a formula.

## Real functions

::: theorem thm:lipf-mcshane (Extension of real Lipschitz functions)
Let $X$ be a metric space with the distance $d$, let $A \subseteq X$ be nonempty, and let $f \colon A \to \mathbb{R}$ have the constant $L \ge 0$. Then
$$ F^+(x) = \inf_{a \in A} \big( f(a) + L \, d(x, a) \big) , \qquad F^-(x) = \sup_{a \in A} \big( f(a) - L \, d(x, a) \big) $$ {#eq:lipf-mcshane}
are real functions on $X$ with the constant $L$, and both are equal to $f$ on $A$. Every function $F$ on $X$ with the constant $L$ and with $F = f$ on $A$ satisfies $F^- \le F \le F^+$.
:::

::: proof
Fix $a_0 \in A$. For $a \in A$ and $x \in X$ we have $f(a) \ge f(a_0) - L \, d(a, a_0)$ and $d(x, a) \ge d(a, a_0) - d(x, a_0)$. So
$$ f(a) + L \, d(x, a) \ge f(a_0) - L \, d(x, a_0) . $$
The right side does not depend on $a$, so the infimum $F^+(x)$ is a real number.

For each $a$ the function $x \mapsto f(a) + L \, d(x, a)$ has the constant $L$, by the triangle inequality. So $F^+(x) \le f(a) + L \, d(x, a) \le f(a) + L \, d(y, a) + L \, d(x, y)$ for all $a$. The infimum over $a$ on the right gives $F^+(x) \le F^+(y) + L \, d(x, y)$. The same holds with $x$ and $y$ exchanged.

Let $x \in A$. The choice $a = x$ gives $F^+(x) \le f(x)$, and $f(a) + L \, d(x, a) \ge f(x)$ for all $a \in A$ gives the other inequality. If $F$ is an extension with the constant $L$, then $F(x) \le F(a) + L \, d(x, a) = f(a) + L \, d(x, a)$ for all $a$, so $F \le F^+$.

The statements on $F^-$ follow from those on $F^+$ for the function $-f$.
:::

An extension with the same constant is a **McShane extension** of $f$. The formula also shows which values are possible at one point $x \notin A$. If $F^-(x) \le s \le F^+(x)$, then $f$ together with the value $s$ at $x$ has the constant $L$ on $A \cup \{x\}$, and the theorem extends it to $X$.

::: example ex:lipf-three-points (Three points of the line)
Let $A = \{0, 1, 3\}$ with the values $0$, $1$, $0$. The slopes between the points are $1$, $-\frac12$ and $0$, so $\operatorname{Lip}(f) = 1$. With $L = 1$ we get
$$ F^+(x) = \min \big( |x|, \; 1 + |x - 1|, \; |x - 3| \big) . $$
On $[0, 1]$ the two extensions are equal, because the data have the slope $1$ there. On $[1, 3]$ the largest extension goes on with the slope $1$ up to the value $\frac32$ at $x = \frac32$, and then it falls. The smallest one falls to $-\frac12$ at $x = \frac52$. At $x = 2$ every number from $0$ to $1$ is possible. @fig:lipf-mcshane shows both.
:::

::: figure fig:lipf-mcshane {fig=n20-lipf-mcshane width=0.8}
The data of @ex:lipf-three-points (dots), the largest extension $F^+$ (upper line) and the smallest extension $F^-$ (lower line) with the constant $1$. The graph of every extension with the constant $1$ lies in the shaded region.
:::

## Maps into a Euclidean space

Now let $f \colon A \to \mathbb{R}^N$. You can extend each coordinate. If $f$ has the constant $L$, so has each coordinate, and the extended map $F$ satisfies
$$ |F(x) - F(y)| \le \Big( \sum_{i=1}^{N} L^2 d(x, y)^2 \Big)^{1/2} = \sqrt N \, L \, d(x, y) . $$
Often this is enough. But the constant has become larger, and this is a fault of the method, not of the estimate.

::: example ex:lipf-coordinates (Coordinates lose a factor)
Let $A = \{0, e_1, e_2\} \subset \mathbb{R}^2$ with the unit vectors $e_1$ and $e_2$, and let $f(a) = a$. The coordinates $f_1$ and $f_2$ have the constant $1$. Their largest extensions are
$$ F_1^+(x) = \min \big( |x|, \, 1 + |x - e_1|, \, |x - e_2| \big) , \qquad F_2^+(x) = \min \big( |x|, \, |x - e_1|, \, 1 + |x - e_2| \big) . $$
For $|x| \le \frac12$ we have $|x - e_i| \ge \frac12 \ge |x|$, so both are equal to $|x|$. The map $(F_1^+, F_2^+)$ sends $x$ to $(|x|, |x|)$ there, and its constant is $\sqrt2$. The identity of the plane is an extension with the constant $1$.
:::

To keep the constant we must choose the coordinates together. Start with one new point $x$. We look for $y \in \mathbb{R}^N$ with $|y - f(a)| \le L|x - a|$ for all $a \in A$. This asks for a common point of closed balls in the target. The balls around the points $a$ with the same radii, up to the factor $L$, have the common point $x$.

::: lemma lem:lipf-balls (Balls that move together)
Let $x_i \in \mathbb{R}^n$, $y_i \in \mathbb{R}^N$ and $r_i \ge 0$ for the indices $i$ of a nonempty set $I$, finite or infinite. Suppose that
$$ |y_i - y_j| \le |x_i - x_j| \qquad \text{for all } i, j \in I . $$ {#eq:lipf-balls}
If the closed balls $\overline{B}(x_i, r_i)$ have a common point, then the closed balls $\overline{B}(y_i, r_i)$ have a common point.
:::

::: proof
*Finite $I$.* Move the points $x_i$ so that $0$ is a common point of the first balls. Then $|x_i| \le r_i$ for all $i$.

If $x_i = 0$ for some $i$, take $y = y_i$. Then $|y - y_j| \le |x_i - x_j| = |x_j| \le r_j$ for all $j$.

If all $x_i \ne 0$, consider the function
$$ M(y) = \max_{i \in I} \frac{|y - y_i|}{|x_i|} , \qquad y \in \mathbb{R}^N . $$ {#eq:lipf-ball-function}
It is continuous and tends to infinity for $|y| \to \infty$, so it has a smallest value $\lambda$. Move the points $y_i$ so that the minimum is at $y = 0$. We show $\lambda \le 1$. Then $|0 - y_i| \le \lambda |x_i| \le r_i$ for all $i$, and $0$ is a common point of the second balls.

Let $J$ be the set of the indices with $|y_i| = \lambda |x_i|$. The convex hull $H$ of the points $y_i$, $i \in J$, contains $0$. To see this, assume the contrary, and let $v$ be the point of the compact convex set $H$ nearest to $0$. Then $\langle v, y_i \rangle \ge |v|^2 > 0$ for $i \in J$. For small $t > 0$ we have $|tv - y_i|^2 = |y_i|^2 - 2t \langle v, y_i \rangle + t^2 |v|^2 < |y_i|^2$ for $i \in J$. For the other indices $|tv - y_i| < \lambda |x_i|$ still holds. So $M(tv) < \lambda$, which is impossible.

Hence $0 = \sum_{i \in J} t_i y_i$ with $t_i \ge 0$ and $\sum_{i \in J} t_i = 1$. For $i, j \in J$ the hypothesis gives
$$ 2 \langle y_i, y_j \rangle = |y_i|^2 + |y_j|^2 - |y_i - y_j|^2 \ge \lambda^2 |x_i|^2 + \lambda^2 |x_j|^2 - |x_i - x_j|^2 = (\lambda^2 - 1) \big( |x_i|^2 + |x_j|^2 \big) + 2 \langle x_i, x_j \rangle . $$
Multiply by $t_i t_j$ and add over $i, j \in J$:
$$ 0 = 2 \Big| \sum_{i \in J} t_i y_i \Big|^2 \ge 2 (\lambda^2 - 1) \sum_{i \in J} t_i |x_i|^2 + 2 \Big| \sum_{i \in J} t_i x_i \Big|^2 \ge 2 (\lambda^2 - 1) \sum_{i \in J} t_i |x_i|^2 . $$ {#eq:lipf-balls-sum}
The last sum is positive, so $\lambda^2 \le 1$.

*Infinite $I$.* The balls $\overline{B}(y_i, r_i)$ are compact, and by the first part each finite number of them has a common point. So all of them have a common point.
:::

The proof uses the inner product to turn distances into the numbers $\langle y_i, y_j \rangle$. For other norms the lemma can fail. @exr:lipf-maxnorm has a counterexample with the maximum norm on the plane of the $x_i$.

::: theorem thm:lipf-kirszbraun (Extension with the same constant)
Let $A \subseteq \mathbb{R}^n$ be any set, and let $f \colon A \to \mathbb{R}^N$ have the constant $L \ge 0$ for the Euclidean norms of $\mathbb{R}^n$ and $\mathbb{R}^N$. Then there is a map $F \colon \mathbb{R}^n \to \mathbb{R}^N$ with the constant $L$ and with $F = f$ on $A$.
:::

::: proof
If $A$ is empty, take $F = 0$. If $L = 0$, then $f$ is constant, and so is $F$. Otherwise we replace $f$ by $\frac1L f$ and assume $L = 1$.

*One point.* Let $x \notin A$. The balls $\overline{B}(a, |x - a|)$, $a \in A$, have the common point $x$. By @lem:lipf-balls there is a point $y$ with $|y - f(a)| \le |x - a|$ for all $a \in A$. With the value $y$ at $x$ the map $f$ has the constant $1$ on $A \cup \{x\}$.

*A dense set.* Let $x_1, x_2, \dots$ be the points of $\mathbb{R}^n$ with rational coordinates. We add them one after the other, and we skip those that are in $A$. This gives a map with the constant $1$ on $A' = A \cup \{x_1, x_2, \dots\}$, because each pair of points is in the domain after finitely many steps.

*All points.* Let $x \in \mathbb{R}^n$, and let $z_k \in A'$ tend to $x$. Then $|F(z_k) - F(z_l)| \le |z_k - z_l|$, so $F(z_k)$ has a limit. The limit is the same for every such sequence, since two sequences can be mixed. We call it $F(x)$. For $x \in A'$ it is the old value. The inequality $|F(x) - F(y)| \le |x - y|$ holds as a limit of the same inequality on $A'$.
:::

This is **Kirszbraun's theorem**.

::: example ex:lipf-triangle (The image of the center)
Let $x_1, x_2, x_3$ be the corners of an equilateral triangle whose center $0$ has the distance $1$ from each. Its sides are $\sqrt3 = 1.732\ldots$ long. Let $y_1 = (0, 0)$, $y_2 = (1.5, \, 0)$ and $y_3 = (0, \, 0.8)$, with the distances $1.5$, $0.8$ and $1.7$. The map $x_i \mapsto y_i$ has a constant below $1$, so it extends with the constant $1$.

Where can $0$ go? Every common point of the unit discs around the $y_i$ is allowed. The proof chooses the point that is best for the largest distance. Here it is the midpoint $(0.75, \, 0.4)$ of the longest side, which has the distance $0.85$ from all three points. So $\lambda = 0.85$. @fig:lipf-balls shows the discs.
:::

::: figure fig:lipf-balls {fig=n20-lipf-balls width=0.95}
(a) Three unit discs around the corners of an equilateral triangle with a common point, its center. (b) The centers have moved closer to each other. The discs still have a common point: the shaded region, with the point $(0.75, \, 0.4)$ of the proof.
:::

::: check chk:lipf-extension
1. Where does the proof of @thm:lipf-mcshane use that $A$ is not empty?
2. Let $f$ be the restriction to $A = \{0, 1\}$ of a function with the constant $1$ on $\mathbb{R}$, and let $f(0) = 0$, $f(1) = 1$. For which $x$ is the extension with the constant $1$ unique?
3. In @lem:lipf-balls let $y_i = y_j$ for all $i$ and $j$. Which common point do you see at once?
:::
