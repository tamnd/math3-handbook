---
title: Quadratic equations
---

The chapter opening solved $x(x + 2) = 24$ in three moves: it moved every term to the left side, it factored, and it used the zero-product property. This section gives names to the objects of this method and proves that it finds every solution.

## Quadratic equations and their roots

The equation $x^2 + 2x - 24 = 0$ is an example of the kind of equation that the rest of this volume studies.

::: definition def:zp-quadratic-equation (Quadratic equation)
A **quadratic equation** in the unknown $x$ is an equation that we can write in the form
$$ ax^2 + bx + c = 0, $$ {#eq:zp-standard}
where $a$, $b$ and $c$ are numbers and $a \ne 0$. The numbers $a$, $b$ and $c$ are the coefficients of the equation, and @eq:zp-standard is its standard form.
:::

The left side of @eq:zp-standard is a quadratic polynomial, as in Chapter 3. The condition $a \ne 0$ is important. If $a = 0$, the equation is $bx + c = 0$, which is linear, and S11 has solved it.

::: definition def:zp-root (Root)
A number $r$ is a **root** of a polynomial $p$ when $p(r) = 0$. The roots of $p$ are the solutions of the equation $p(x) = 0$, and we also call them the **roots** of this equation.
:::

So "root" and "solution" mean the same thing for an equation of the form $p(x) = 0$. For example, 4 and $-6$ are the roots of $x^2 + 2x - 24$, because $16 + 8 - 24 = 0$ and $36 - 12 - 24 = 0$. The number 1 is not a root, because $1 + 2 - 24 = -21$. The word comes from old books of algebra, where the unknown was the "root" of its square (see the Notes).

::: example ex:zp-which
Which of these equations are quadratic? For each quadratic one, give the standard form and the coefficients.

(a) $3x^2 - 5x + 2 = 0$. This is already in standard form, with $a = 3$, $b = -5$ and $c = 2$.

(b) $x^2 = 7x$. Subtract $7x$ from both sides: $x^2 - 7x = 0$. It is quadratic, with $a = 1$, $b = -7$ and $c = 0$.

(c) $(x - 1)(x + 3) = 5$. Expand and subtract 5: $x^2 + 2x - 8 = 0$. It is quadratic, with $a = 1$, $b = 2$ and $c = -8$.

(d) $(x + 1)^2 = x^2 + 4$. Expand: $x^2 + 2x + 1 = x^2 + 4$. When we subtract $x^2$ from both sides, the square goes away and we get $2x - 3 = 0$. This equation is linear, not quadratic, although it has $x^2$ in it at first. Its only solution is $x = \frac{3}{2}$.

(e) $x^3 - x = 0$ is not quadratic: it has the cube of the unknown. Section 5 solves it.
:::

## Solving by factoring

The opening example shows a method. We write it as a list of steps.

1. Move every term to one side, so that the other side is 0. Write the equation in standard form.
2. Factor the left side into factors of degree 1.
3. Use the zero-product property: one of the factors is 0.
4. Solve each of the linear equations.
5. Check each root in the first equation.

Step 5 is not needed for the logic, because each step gives an equivalent equation. But it finds errors of computation, and it costs little.

::: example ex:zp-factor-1
Solve $x^2 - x - 6 = 0$.

We need two numbers with the product $-6$ and the sum $-1$: they are $-3$ and 2. So
$$ x^2 - x - 6 = (x - 3)(x + 2) = 0, $$
and $x = 3$ or $x = -2$. Check: $9 - 3 - 6 = 0$ and $4 + 2 - 6 = 0$.
:::

The roots have a picture. The graph of the function $y = x^2 - x - 6$ is the set of points $(x, y)$ with $y = x^2 - x - 6$. A root is a number $x$ where $y = 0$, so it is a point where the graph meets the $x$-axis (@fig:zp-roots-graph). Chapter 9 studies such graphs, the parabolas.

::: figure fig:zp-roots-graph {fig=s15-zp-roots-graph width=0.5}
The graph of $y = x^2 - x - 6$ meets the $x$-axis at the two roots, $-2$ and 3. It meets the $y$-axis at the constant term, $-6$.
:::

::: example ex:zp-factor-2
Solve $2x^2 + 5x = 3$.

Step 1: $2x^2 + 5x - 3 = 0$. Step 2: by the method of Chapter 5, we look for two numbers with the product $2 \cdot (-3) = -6$ and the sum 5. They are 6 and $-1$, so
$$ 2x^2 + 5x - 3 = 2x^2 + 6x - x - 3 = 2x(x + 3) - (x + 3) = (2x - 1)(x + 3). $$
Steps 3 and 4: $2x - 1 = 0$ or $x + 3 = 0$, so $x = \frac{1}{2}$ or $x = -3$.

Step 5: $2 \cdot \frac{1}{4} + \frac{5}{2} = \frac{1}{2} + \frac{5}{2} = 3$, and $2 \cdot 9 - 15 = 3$.
:::

::: example ex:zp-factor-3
Solve $x^2 = 16$ and $9x^2 - 4 = 0$.

Both left sides are differences of two squares (Chapter 4). First, $x^2 - 16 = (x - 4)(x + 4) = 0$, so $x = 4$ or $x = -4$. Second, $9x^2 - 4 = (3x - 2)(3x + 2) = 0$, so $x = \frac{2}{3}$ or $x = -\frac{2}{3}$.
:::

::: example ex:zp-factor-4
Solve $x^2 - 10x + 25 = 0$.

The left side is a perfect square: $(x - 5)^2 = 0$. Both factors give $x = 5$, so 5 is the only root. We say that 5 is a double root, because the factor $x - 5$ appears twice. Chapter 8 returns to double roots.
:::

::: example ex:zp-factor-5
Solve $6x^2 = 15x$.

Move the terms to one side: $6x^2 - 15x = 0$. The common factor is $3x$, so $3x(2x - 5) = 0$. The factor 3 is never 0. So $x = 0$ or $x = \frac{5}{2}$.
:::

## No more than two roots

Some quadratic equations have two roots, as in @ex:zp-factor-1. Some have one, as in @ex:zp-factor-4. Some have none: for each real number $x$ we have $x^2 \ge 0$, so $x^2 + 1 \ge 1$, and the equation $x^2 + 1 = 0$ has no real root. Can a quadratic equation have three roots? The next proposition says no.

::: proposition prop:zp-at-most-two (At most two roots)
A quadratic equation $ax^2 + bx + c = 0$ with $a \ne 0$ has at most two different roots.
:::

::: proof
Suppose that the equation has two different roots $r$ and $s$. We show that each root $t$ is equal to $r$ or to $s$.

Since $r$ and $s$ are roots,
$$ ar^2 + br + c = 0 \qquad \text{and} \qquad as^2 + bs + c = 0. $$
Subtract the second equation from the first. The terms $c$ cancel:
$$ a(r^2 - s^2) + b(r - s) = 0. $$
By the difference of two squares, $r^2 - s^2 = (r - s)(r + s)$, so we can take out the common factor $r - s$:
$$ (r - s)\bigl(a(r + s) + b\bigr) = 0. $$
Since $r \ne s$, the first factor is not 0. By @thm:zp-zero-product, the second factor is 0: $a(r + s) + b = 0$. Since $a \ne 0$, we can divide by $a$:
$$ r + s = -\frac{b}{a}. $$ {#eq:zp-sum-of-roots}
Now let $t$ be a root, and assume that $t \ne r$. The same computation with the two different roots $r$ and $t$ gives $r + t = -\frac{b}{a}$. So $r + t = r + s$, and $t = s$. Hence each root is $r$ or $s$, and the equation has no third root.
:::

The proof gives more than it promises. Equation @eq:zp-sum-of-roots says that the sum of two different roots is always $-\frac{b}{a}$. For $x^2 - x - 6 = 0$, the roots 3 and $-2$ have the sum $1 = -\frac{-1}{1}$. Chapter 11 is about this sum and about the product of the roots.

So when we have found two different roots of a quadratic equation, we have found all of them. This is why the chapter opening has only one rectangle.

::: pitfall pit:zp-half-answer (Half of the answer)
From $x^2 = 16$, many students write only $x = 4$. But $(-4)^2 = 16$ too. Factor, as in @ex:zp-factor-3, and you get both roots. Chapter 2 wrote the two roots of $x^2 = c$ for $c > 0$ as $\pm\sqrt{c}$.
:::

::: pitfall pit:zp-standard-first (Factor the standard form)
In $x^2 + 2x = 24$, the left side factors as $x(x + 2)$, but this does not help: the right side is 24, not 0. Always reach the form "polynomial $= 0$" before you factor. Section 3 shows what goes wrong otherwise.
:::

::: check chk:zp-quadratic
1. Write $x(2x - 1) = 3$ in standard form, and give $a$, $b$ and $c$.
2. Is $(x - 2)^2 = x^2 + 1$ a quadratic equation? Solve it.
3. Solve $x^2 + 3x - 10 = 0$ and $3x^2 = 12$.
4. Is $-1$ a root of $x^2 + 4x + 3$? Is 1 a root?
:::
