---
title: The axioms of an ordered field
---

School algebra works with a short list of rules, such as $a + b = b + a$ and "if $a < b$ then $a + c < b + c$". We write the list down in full, because each proof of this volume rests on it. The list has three groups: the rules of the two operations, the rules of the order, and in @sec:completeness-axiom one more rule for the gaps.

::: definition def:reals-ordered-field (Ordered field)
An **ordered field** is a set $F$ with two elements $0 \neq 1$, two operations $+$ and $\cdot$, and a relation $<$, such that the following rules hold for all $x, y, z$ in $F$.

- (A1) $x + y = y + x$ and $(x + y) + z = x + (y + z)$.
- (A2) $x + 0 = x$.
- (A3) Each $x$ has a negative $-x$ with $x + (-x) = 0$.
- (M1) $xy = yx$ and $(xy)z = x(yz)$.
- (M2) $x \cdot 1 = x$.
- (M3) Each $x \neq 0$ has an inverse $x^{-1}$ with $x x^{-1} = 1$.
- (D) $x(y + z) = xy + xz$.
- (O1) Exactly one of $x < y$, $x = y$, $y < x$ holds.
- (O2) If $x < y$ and $y < z$, then $x < z$.
- (O3) If $x < y$, then $x + z < y + z$.
- (O4) If $x < y$ and $0 < z$, then $xz < yz$.
:::

::: lean def:reals-ordered-field
:::

The rules A1 to D make $F$ a field: they let you add, subtract, multiply and divide. The rules O1 to O4 make $F$ an ordered field. We write $x - y$ for $x + (-y)$, $x / y$ for $x y^{-1}$, $x > y$ for $y < x$, and $x \le y$ for "$x < y$ or $x = y$". A number $x$ is positive when $x > 0$ and negative when $x < 0$.

The rationals $\mathbb{Q}$ with the usual operations and order form an ordered field. So does the field of real numbers that the next section brings. The set $\{0, 1\}$ with $1 + 1 = 0$ is a field, but it has no order that obeys O1 to O4, as @ex:reals-no-order shows.

## The rules that follow

All the rules of school algebra for equations and inequalities follow from the eleven axioms. We prove some of them here, so that you see the method, and leave others for the exercises.

::: proposition prop:reals-order-rules (Rules of order)
In an ordered field, for all $x, y, z$:

1. $0 \cdot x = 0$ and $(-1)x = -x$.
2. If $x < y$, then $-y < -x$. In particular $x > 0$ if and only if $-x < 0$.
3. $x^2 \ge 0$, with equality only for $x = 0$. In particular $1 > 0$.
4. If $x < y$ and $z < 0$, then $xz > yz$.
5. If $0 < x < y$, then $0 < 1/y < 1/x$.
6. If $x \le y$ and $u \le v$, then $x + u \le y + v$.
:::

::: proof
1. By D and A2, $0 \cdot x = (0 + 0) x = 0 \cdot x + 0 \cdot x$. Add $-(0 \cdot x)$ to both sides to get $0 = 0 \cdot x$. Then $x + (-1)x = (1 + (-1))x = 0 \cdot x = 0$, so $(-1)x$ is the negative of $x$. (The negative is unique: if $x + a = 0$ and $x + b = 0$, then $a = a + (x + b) = (a + x) + b = b$.)
2. Add $-x - y$ to both sides of $x < y$ by O3. This gives $-y < -x$.
3. If $x > 0$, then O4 with $z = x$ gives $x \cdot x > 0 \cdot x = 0$. If $x < 0$, then $-x > 0$ by part 2, and $x^2 = (-x)^2 > 0$, because $(-x)(-x) = (-1)(-1)x^2$ and $(-1)(-1) = -(-1) = 1$. If $x = 0$, then $x^2 = 0$. Now $1 = 1^2$ and $1 \neq 0$, so $1 > 0$.
4. By part 2, $-z > 0$. O4 gives $x(-z) < y(-z)$, that is $-xz < -yz$, and part 2 turns this into $yz < xz$.
5. First $1/x > 0$: if $1/x < 0$, then part 4 gives $1 = x \cdot (1/x) < 0$, which contradicts part 3. In the same way $1/y > 0$. Multiply $x < y$ by the positive number $1/(xy)$ with O4. This gives $1/y < 1/x$.
6. O3 gives $x + u \le y + u$ and $y + u \le y + v$, and O2 joins the two.
:::

::: lean prop:reals-order-rules
:::

::: example ex:reals-no-order (A field with no order)
Let $F = \{0, 1\}$ with $1 + 1 = 0$. Suppose that $F$ has an order with O1 to O4. Part 3 of @prop:reals-order-rules gives $1 > 0$. Then O3 gives $1 + 1 > 0 + 1 = 1 > 0$, so $1 + 1 > 0$ by O2. But $1 + 1 = 0$, and O1 does not allow $0 > 0$. So no such order exists. The same argument shows that in an ordered field the numbers $1$, $1 + 1$, $1 + 1 + 1$, and so on, are all different and positive. So an ordered field contains a copy of $\mathbb{N}$, of $\mathbb{Z}$ and of $\mathbb{Q}$.
:::

## Absolute value

On the number line a number has a size and a side. The absolute value forgets the side.

::: definition def:reals-absolute-value (Absolute value)
The **absolute value** of $x$ in an ordered field is
$$ \lvert x \rvert = \begin{cases} x & \text{if } x \ge 0, \\ -x & \text{if } x < 0 . \end{cases} $$
The distance between $x$ and $y$ is $\lvert x - y \rvert$.
:::

::: lean def:reals-absolute-value
:::

So $\lvert 3 \rvert = 3$, $\lvert -3 \rvert = 3$ and $\lvert 0 \rvert = 0$. The distance between $-2$ and $3$ is $\lvert -2 - 3 \rvert = 5$, which is the number of unit steps from one to the other. @fig:reals-abs-distance draws two distances and the set of points within a given distance of a point.

::: figure fig:reals-abs-distance {fig=n1-abs-distance width=1}
Absolute value as distance. (a) $\lvert x - y \rvert$ is the length of the segment from $x$ to $y$, in either order: $\lvert -2 - 3 \rvert = \lvert 3 - (-2) \rvert = 5$. (b) The points $x$ with $\lvert x - 1 \rvert < 2$ fill the open interval from $-1$ to $3$, of radius 2 around 1.
:::

The rules below follow from the definition by a check of the cases $x \ge 0$ and $x < 0$.

::: proposition prop:reals-abs-rules (Rules of absolute value)
For all $x, y$ and each $a \ge 0$:

1. $\lvert x \rvert \ge 0$, with equality only for $x = 0$, and $\lvert -x \rvert = \lvert x \rvert$.
2. $-\lvert x \rvert \le x \le \lvert x \rvert$.
3. $\lvert xy \rvert = \lvert x \rvert \, \lvert y \rvert$.
4. $\lvert x \rvert \le a$ if and only if $-a \le x \le a$. The same holds with $<$ in both places.
:::

::: lean prop:reals-abs-rules
:::

Part 4 turns a statement about distance into two inequalities without absolute values. With $x - c$ in place of $x$ it reads
$$ \lvert x - c \rvert < r \quad \Longleftrightarrow \quad c - r < x < c + r . $$ {#eq:reals-abs-interval}
This form comes back in every chapter of the volume: "$x$ is within $r$ of $c$".

::: example ex:reals-abs-solve (Inequalities with absolute values)
1. $\lvert 2x - 5 \rvert < 3$ means $-3 < 2x - 5 < 3$, so $2 < 2x < 8$ and $1 < x < 4$.
2. $\lvert x - 1 \rvert < \lvert x + 1 \rvert$ says that $x$ is closer to 1 than to $-1$. Both sides are at least 0, so we may square them: $x^2 - 2x + 1 < x^2 + 2x + 1$, that is $x > 0$. The picture agrees: the points closer to 1 than to $-1$ lie to the right of the midpoint 0.
3. $\lvert x^2 - 4 \rvert \le 5$ means $-5 \le x^2 - 4 \le 5$, so $x^2 \le 9$, which is $-3 \le x \le 3$. The left inequality $x^2 \ge -1$ holds for every $x$.
:::

## The triangle inequality

::: theorem thm:reals-triangle (Triangle inequality)
For all $x$ and $y$ in an ordered field, $\lvert x + y \rvert \le \lvert x \rvert + \lvert y \rvert$.
:::

::: proof
By part 2 of @prop:reals-abs-rules, $-\lvert x \rvert \le x \le \lvert x \rvert$ and $-\lvert y \rvert \le y \le \lvert y \rvert$. Add the two lines with part 6 of @prop:reals-order-rules:
$$ -\bigl(\lvert x \rvert + \lvert y \rvert\bigr) \le x + y \le \lvert x \rvert + \lvert y \rvert . $$
Part 4 of @prop:reals-abs-rules, with $a = \lvert x \rvert + \lvert y \rvert$, turns this into $\lvert x + y \rvert \le \lvert x \rvert + \lvert y \rvert$.
:::

::: lean thm:reals-triangle
:::

@fig:reals-triangle-inequality shows when the two sides are equal. If $x$ and $y$ point the same way, the steps add up and there is equality. If they point opposite ways, part of one step cancels the other, and the left side is smaller. For $x = 5$ and $y = -2$ the left side is $3$ and the right side is $7$.

::: figure fig:reals-triangle-inequality {fig=n1-triangle-inequality width=1}
The triangle inequality on a line. Each number is drawn as a step from 0. (a) $x = 3$ and $y = 2$ point the same way: $\lvert x + y \rvert = 5 = \lvert x \rvert + \lvert y \rvert$. (b) $x = 5$ and $y = -2$ point opposite ways: $\lvert x + y \rvert = 3 < 7 = \lvert x \rvert + \lvert y \rvert$.
:::

The name comes from the plane, where the three sides of a triangle obey the same rule (A1 proves it for vectors). On the line we use it most often for distances. With $x - z$ and $z - y$ in place of $x$ and $y$ it gives
$$ \lvert x - y \rvert \le \lvert x - z \rvert + \lvert z - y \rvert , $$ {#eq:reals-triangle-distance}
so a trip from $x$ to $y$ through a stop at $z$ is never shorter than the direct trip. In Chapter 2 this is the step that turns "$a_n$ is close to $L$ and $L$ is close to $M$" into "$a_n$ is close to $M$".

::: check chk:ordered-field
1. Which axiom gives $x + 1 > x$, once you know $1 > 0$?
2. Solve $\lvert x + 2 \rvert \le 1$ and write the answer as two inequalities.
3. Find $x$ and $y$ with $\lvert x + y \rvert = 1$ and $\lvert x \rvert + \lvert y \rvert = 9$.
:::
