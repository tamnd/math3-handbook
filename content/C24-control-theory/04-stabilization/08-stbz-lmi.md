---
title: Matrix inequalities
---

Pole placement chooses the roots first and computes the gain from them. This section describes the stabilizing gains by an inequality instead. The inequality has one advantage over a list of roots: one solution can serve several systems at once. We first look at the set of stabilizing gains.

## The set of stabilizing gains

Let $A$ have the rows $(1, 1)$ and $(0, 2)$, let $b = e_2$ and $K = (k_1, k_2)$. Then $A + bK$ has the rows $(1, 1)$ and $(k_1, 2 + k_2)$, and
$$ \det(sI - A - bK) = s^2 - (3 + k_2) s + 2 + k_2 - k_1 . $$
By the test of Section 1.6 for the degree $2$, both coefficients must be positive. So $A + bK$ is Hurwitz if and only if $k_2 < -3$ and $k_1 < 2 + k_2$. @fig:stbz-regions shows this set. Its edges are the lines where one coefficient is $0$. The gain $K = (-6, -6)$ gives $s^2 + 3s + 2 = (s + 1)(s + 2)$.

::: figure fig:stbz-regions {fig=c24-stbz-regions width=0.62}
The gains $(k_1, k_2)$ that make $A + bK$ a Hurwitz matrix, for $A$ with the rows $(1, 1)$ and $(0, 2)$ and $b = e_2$. The edges are the lines $k_2 = -3$ and $k_1 = 2 + k_2$, where a coefficient of the characteristic polynomial vanishes. The dot marks the gain with the polynomial $(s + 1)(s + 2)$.
:::

Take a controllable pair with one input and $n = 2$, and write the polynomial of the closed loop as $s^2 + p_1 s + p_2$. By @thm:stbz-ackermann the gain $K$ is an affine function of $(p_1, p_2)$, and this function is one to one and onto. So $p_1$ and $p_2$ are affine functions of $K$, and neither is constant. The matrix $A + bK$ is Hurwitz if and only if both are positive. So the set of the stabilizing gains is the intersection of two open half planes, and it is convex. For $n = 3$ it need not be convex. Let $A$ be the companion matrix with $\chi_A = s^3$, that is, ones above the diagonal and zeros elsewhere, and let $b = e_3$. Then $A + bK$ has the last row $(k_1, k_2, k_3)$, and $\det(sI - A - bK) = s^3 - k_3 s^2 - k_2 s - k_1$. By the test of Section 1.6 for the degree $3$, the gains

- $K_1 = (-\tfrac{9}{10}, -1, -1)$, with $s^3 + s^2 + s + \tfrac{9}{10}$ and $1 \cdot 1 > \tfrac{9}{10}$, and
- $K_2 = (-\tfrac{89}{10}, -3, -3)$, with $s^3 + 3 s^2 + 3 s + \tfrac{89}{10}$ and $3 \cdot 3 > \tfrac{89}{10}$,

both stabilize. Their mean $(-\tfrac{49}{10}, -2, -2)$ gives $s^3 + 2 s^2 + 2 s + \tfrac{49}{10}$, and $2 \cdot 2 < \tfrac{49}{10}$, so it does not. A search for a good gain therefore cannot rely on convexity in $K$. A change of the unknowns restores it.

## A convex description

For symmetric matrices, $X < 0$ means that $X$ is negative definite, and $X > 0$ that it is positive definite.

::: proposition prop:stbz-lmi (Stabilizability as a matrix inequality) {lean="none: no Lean tie is planned"}
The pair $(A, B)$ is stabilizable if and only if there are a symmetric $P > 0$ in $\mathbb{R}^{n \times n}$ and a $Y \in \mathbb{R}^{m \times n}$ with
$$ AP + PA^{\mathsf T} + BY + Y^{\mathsf T} B^{\mathsf T} < 0 . $$ {#eq:stbz-lmi}
For each such pair, $K = Y P^{-1}$ makes $A + BK$ a Hurwitz matrix.
:::

::: proof
Let $P$ and $Y$ satisfy @eq:stbz-lmi, and put $K = Y P^{-1}$ and $F = A + BK$. Then $Y = KP$, and
$$ F P + P F^{\mathsf T} = AP + PA^{\mathsf T} + BKP + PK^{\mathsf T} B^{\mathsf T} = AP + PA^{\mathsf T} + BY + Y^{\mathsf T} B^{\mathsf T} . $$
Call the negative of this matrix $Q$, so $Q > 0$. The equation $(F^{\mathsf T})^{\mathsf T} P + P F^{\mathsf T} = -Q$ is @eq:lyap-equation for the matrix $F^{\mathsf T}$, with a positive definite solution $P$. By condition 3 of @thm:lyap-equation, $F^{\mathsf T}$ is Hurwitz. The matrices $F$ and $F^{\mathsf T}$ have the same eigenvalues, so $F$ is Hurwitz.

Conversely, let $F = A + BK$ be Hurwitz for some $K$. Then $F^{\mathsf T}$ is Hurwitz, and condition 2 of @thm:lyap-equation with $Q = I$ gives a symmetric $P > 0$ with $F P + P F^{\mathsf T} = -I$. With $Y = KP$ the computation above turns this into @eq:stbz-lmi.
:::

The left side of @eq:stbz-lmi is affine in the pair $(P, Y)$. So the set of pairs that satisfy @eq:stbz-lmi with $P > 0$ is convex. Indeed, let $(P_1, Y_1)$ and $(P_2, Y_2)$ satisfy it, and let $0 \le \theta \le 1$. At $(\theta P_1 + (1 - \theta) P_2, \theta Y_1 + (1 - \theta) Y_2)$ the left side equals $\theta$ times its value at the first pair plus $1 - \theta$ times its value at the second. For each $x \ne 0$ the number $x^{\mathsf T} (\cdot) x$ is then a sum of two terms that are not positive, and one of them is negative. The same argument shows that the mixed $P$ is positive definite. The condition @eq:stbz-lmi is a linear matrix inequality. A pair exists if and only if some $t > 0$ has $P \succeq tI$ and $-(AP + PA^{\mathsf T} + BY + Y^{\mathsf T} B^{\mathsf T}) \succeq tI$. If $(P, Y, t)$ satisfies them, so does $(cP, cY, ct)$ for each $c > 0$. So a pair exists if and only if the maximum of $t$ under these conditions and $t \le 1$ is $1$. This maximum is a semidefinite program in the dual form of @def:ipm-sdp, with one block for each condition, and the interior point methods of C4, Chapter 9 solve such programs.

::: example ex:stbz-lmi-cart
Take the cart without a load, $x = (z, z')$ with $z'' = u$, so $A$ has the rows $(0, 1)$ and $(0, 0)$ and $B = e_2$. Let $P$ have the rows $(1, -\tfrac12)$ and $(-\tfrac12, 1)$, so $\det P = \tfrac34$, and let $Y = (-\tfrac12, -2)$. Then $AP$ has the rows $(-\tfrac12, 1)$ and $(0, 0)$, $BY$ has the rows $(0, 0)$ and $(-\tfrac12, -2)$, and
$$ AP + PA^{\mathsf T} + BY + Y^{\mathsf T} B^{\mathsf T} = \begin{bmatrix} -1 & \tfrac12 \\ \tfrac12 & -4 \end{bmatrix} , $$
with the determinant $\tfrac{15}{4} > 0$ and a negative first entry, so it is negative definite. The inverse $P^{-1}$ has the rows $(\tfrac43, \tfrac23)$ and $(\tfrac23, \tfrac43)$, so $K = Y P^{-1} = (-2, -3)$, and $\det(sI - A - BK) = s^2 + 3s + 2$.
:::

## One gain for many systems

Suppose that the matrices of the system are not known exactly, or that they change in time. If they always lie in the convex hull of finitely many pairs $(A_i, B_i)$, and one pair $(P, Y)$ satisfies @eq:stbz-lmi for each $i$, then one gain serves them all. The hull is taken of the pairs: $(A, B) = \sum_i \theta_i (A_i, B_i)$ with the same weights $\theta_i \ge 0$, $\sum_i \theta_i = 1$, for both matrices.

::: proposition prop:stbz-polytope (One gain for a convex hull of systems) {lean="none: no Lean tie is planned"}
Let $(A_1, B_1), \dots, (A_N, B_N)$ be pairs of the same sizes, and let a symmetric $P > 0$ and a $Y$ satisfy @eq:stbz-lmi with $(A_i, B_i)$ in place of $(A, B)$ for each $i$. Put $K = Y P^{-1}$. Then there are constants $c \ge 1$ and $\beta > 0$ with this property. Let $(A(t), B(t))$ be measurable on $[0, \infty)$ with values in the convex hull of the pairs $(A_i, B_i)$. Then each solution of
$$ x' = (A(t) + B(t) K) x $$ {#eq:stbz-polytope-loop}
satisfies $|x(t)| \le c \, e^{-\beta t} |x(0)|$ for all $t \ge 0$. The constants depend only on $P$, $Y$ and the pairs $(A_i, B_i)$, and not on the functions $A(t)$ and $B(t)$.
:::

The values of $A(t)$ and $B(t)$ lie in a compact set, so they are bounded. By @prop:fbck-linear each start has exactly one solution on $[0, \infty)$, and it is absolutely continuous.

::: proof
*One inequality for the hull.* Let $Q_i > 0$ be the negative of the left side of @eq:stbz-lmi for $(A_i, B_i)$, and let $\varepsilon > 0$ be the smallest of the eigenvalues of all the $Q_i$. Then $x^{\mathsf T} Q_i x \ge \varepsilon |x|^2$ for all $i$ and $x$. Let $(A, B) = \sum_i \theta_i (A_i, B_i)$ be a point of the hull and $F = A + BK$. As in the proof of @prop:stbz-lmi, and since the left side of @eq:stbz-lmi is affine in $(A, B)$,
$$ F P + P F^{\mathsf T} = -\sum_i \theta_i Q_i , \qquad x^{\mathsf T} (F P + P F^{\mathsf T}) x \le -\varepsilon |x|^2 . $$

*The function $V$.* Put $V(x) = x^{\mathsf T} P^{-1} x$. Multiply $F P + P F^{\mathsf T}$ by $P^{-1}$ on both sides:
$$ P^{-1} F + F^{\mathsf T} P^{-1} = P^{-1} (F P + P F^{\mathsf T}) P^{-1} . $$
With $w = P^{-1} x$ this gives $x^{\mathsf T} (P^{-1} F + F^{\mathsf T} P^{-1}) x \le -\varepsilon |w|^2$. Also $V(x) = w^{\mathsf T} P w \le \lVert P \rVert \, |w|^2$. Hence
$$ x^{\mathsf T} (P^{-1} F + F^{\mathsf T} P^{-1}) x \le -\beta_0 V(x) , \qquad \beta_0 = \varepsilon / \lVert P \rVert . $$ {#eq:stbz-polytope-decay}

*Along a solution.* Let $x$ solve @eq:stbz-polytope-loop. The function $v(t) = V(x(t))$ is absolutely continuous on each interval $[0, T]$, since $x$ is absolutely continuous and bounded there and $V$ is a polynomial. For almost every $t$, $x'(t) = F(t) x(t)$ with $F(t) = A(t) + B(t) K$, and @eq:stbz-polytope-decay at the point $(A(t), B(t))$ of the hull gives
$$ v'(t) = x(t)^{\mathsf T} (P^{-1} F(t) + F(t)^{\mathsf T} P^{-1}) x(t) \le -\beta_0 v(t) . $$
So $e^{\beta_0 t} v(t)$ is absolutely continuous with a derivative $\le 0$ almost everywhere, and it does not increase. Thus $v(t) \le e^{-\beta_0 t} v(0)$.

*Back to $|x|$.* The eigenvalues of $P^{-1}$ lie between $1 / \lVert P \rVert$ and $\lVert P^{-1} \rVert$. So $|x|^2 / \lVert P \rVert \le V(x) \le \lVert P^{-1} \rVert \, |x|^2$, and
$$ |x(t)|^2 \le \lVert P \rVert \, v(t) \le \lVert P \rVert \, \lVert P^{-1} \rVert \, e^{-\beta_0 t} |x(0)|^2 . $$
The claim holds with $c = (\lVert P \rVert \, \lVert P^{-1} \rVert)^{1/2}$ and $\beta = \beta_0 / 2$.
:::

::: example ex:stbz-cart-load
A load of $M$ kilograms, between $1$ and $3$, sits on the cart, and the force $u$ moves it: $z'' = u / M$. With $\beta_M = 1 / M$ the pair is $A$ as in @ex:stbz-lmi-cart and $B = \beta_M e_2$, with $\beta_M \in [\tfrac13, 1]$. This is the hull of the two pairs with $\beta_M = \tfrac13$ and $\beta_M = 1$. Keep $P$ and $Y$ from @ex:stbz-lmi-cart. Then
$$ AP + PA^{\mathsf T} + BY + Y^{\mathsf T} B^{\mathsf T} = \begin{bmatrix} -1 & 1 - \beta_M / 2 \\ 1 - \beta_M / 2 & -4 \beta_M \end{bmatrix} . $$
At $\beta_M = 1$ the determinant is $4 - \tfrac14 = \tfrac{15}{4}$. At $\beta_M = \tfrac13$ it is $\tfrac43 - \tfrac{25}{36} = \tfrac{23}{36}$. Both are positive, and the first entry is $-1$, so the inequality holds at both ends. By @prop:stbz-polytope the one gain $K = (-2, -3)$ brings the cart to rest for every load in $[1, 3]$, even for a load that changes in time. For a constant load the polynomial is $s^2 + 3 \beta_M s + 2 \beta_M$. @fig:stbz-polytope shows motions for constant loads and for a load that changes.

The constants of the proof are explicit here. The matrices $Q_i$ have the smallest eigenvalues $(5 - \sqrt{10})/2$ for $\beta_M = 1$ and $(7 - \sqrt{26})/6 \approx 0.317$ for $\beta_M = \tfrac13$, so $\varepsilon = (7 - \sqrt{26})/6$. The eigenvalues of $P$ are $\tfrac12$ and $\tfrac32$, so $\lVert P \rVert = \tfrac32$ and $\lVert P^{-1} \rVert = 2$. This gives $c = \sqrt 3$ and $\beta = (7 - \sqrt{26})/18$.
:::

::: figure fig:stbz-polytope {fig=c24-stbz-polytope width=0.95}
The cart with the gain $K = (-2, -3)$ from $z(0) = 1$, $z'(0) = 0$. (a) Constant loads of $1$, $2$ and $3$ kg; the dashed curve is the load of $2$ kg. (b) A load that jumps between $1$ kg and $3$ kg every second, with the bounds $\pm \sqrt 3 \, e^{-\beta t}$ of @prop:stbz-polytope, where $\beta = (7 - \sqrt{26})/18$.
:::

The bound in @fig:stbz-polytope is far from sharp. Its value lies in its proof: one function $V$ decreases along every motion, whatever the load does.

## When a hypothesis is missing

The hull must be taken of the pairs. Take $n = m = 1$, the two pairs $(A_1, B_1) = (0, 1)$ and $(A_2, B_2) = (2, 3)$, and $P = 1$, $Y = -1$, so $K = -1$. The left side of @eq:stbz-lmi is $2 A_i + 2 B_i Y$, which is $-2$ for both pairs. On the hull of the pairs, $A = 2\theta$ and $B = 1 + 2\theta$ with $0 \le \theta \le 1$, so $A + BK = -1$. But $A = 2$ lies between $0$ and $2$, and $B = 1$ lies between $1$ and $3$. For this pair, which is not in the hull of the pairs, $A + BK = 1$, and the loop is unstable.

::: check chk:stbz-lmi
1. For the double integrator with $K = (-1, -2)$, find $P$ with $(A + BK) P + P (A + BK)^{\mathsf T} = -I$, and the matching $Y$.
2. For the double integrator, is the set of stabilizing $K = (k_1, k_2)$ convex?
3. In @ex:stbz-cart-load, why is it enough to check the two ends $\beta_M = \tfrac13$ and $\beta_M = 1$?
:::
