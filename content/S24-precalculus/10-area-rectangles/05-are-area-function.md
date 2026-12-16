---
title: "The area as a function"
---

So far the interval $[a, b]$ was fixed, and the area was a number. Now keep the left end $a$ fixed and let the right end move. The area then depends on the right end, and it becomes a function. This function hides the deepest fact of the chapter: its slope is the height of the curve.

## The area function

::: definition def:are-area-function (Area function)
Let $f$ be a function on an interval that contains $a$. The **area function** of $f$ from $a$ is the function $A$ whose value $A(x)$, for $x \ge a$, is the signed area between the graph of $f$ and the $x$-axis from $a$ to $x$. We set $A(a) = 0$.
:::

We write the variable of $f$ as $t$ when we draw it, and keep the letter $x$ for the moving right end, as in @fig:are-area-function. The earlier sections give the area functions of several functions at once.

| $f(t)$ | start $a$ | $A(x)$ | reason |
|---|---|---|---|
| $c$ (a constant $\ge 0$) | 0 | $cx$ | a rectangle |
| $t$ | 0 | $\frac{x^2}{2}$ | a triangle |
| $t^2$ | 0 | $\frac{x^3}{3}$ | @thm:are-powers |
| $t^3$ | 0 | $\frac{x^4}{4}$ | @thm:are-powers |
| $\frac1t$ | 1 | $\ln x$ | @sec:are-sums |
| $9.8\,t$ | 0 | $4.9\,x^2$ | @ex:are-galileo |

For a velocity, the area function from the start is the change in position up to time $x$. So the area function of a velocity is the position, measured from the start. For a rate of flow, it is the volume in the tank. An area function is an accumulated total, like the reading of a trip counter.

::: figure fig:are-area-function {fig=s24-are-area-function width=0.8}
On the left, the region under $f(t) = t^2$ from 0 to $x$, whose area is $A(x) = \frac{x^3}{3}$. On the right, the graph of $A$ with the line that touches it at $x = 1$. That line has slope 1, which is $f(1)$.
:::

## The slope of the area function

Look at the table again: the area function of $t^2$ is $\frac{x^3}{3}$, and that of $t^3$ is $\frac{x^4}{4}$. Where $f$ is large, $A$ grows fast, and where $f$ is small, $A$ grows slowly. Where $f$ is negative, $A$ goes down. How fast does $A$ grow at $x$? Move the right end from $x$ to $x + h$, for a small $h > 0$. The area grows by the thin strip of the region from $x$ to $x + h$, and this strip is almost a rectangle of height $f(x)$ and width $h$:
$$ A(x + h) - A(x) \approx f(x)\,h, \qquad \text{so} \qquad \frac{A(x + h) - A(x)}{h} \approx f(x). $$
The left side is the slope of the chord of the graph of $A$ from $x$ to $x + h$, as in @sec:sec-average-rate. The next theorem makes the "almost" precise for an increasing $f$.

::: theorem thm:are-slope-height (The slope of the area is the height)
Let $f \ge 0$ be increasing on an interval, let $A$ be its area function from $a$, and let $x$ and $x + h$ lie in the interval, with $h > 0$. Then
$$ f(x) \le \frac{A(x + h) - A(x)}{h} \le f(x + h). $$
So if $f(x + h)$ comes as close as we like to $f(x)$ as $h$ shrinks, the slope of the chord of $A$ from $x$ to $x + h$ tends to $f(x)$.
:::

::: proof
The difference $A(x + h) - A(x)$ is the area of the strip of the region from $x$ to $x + h$. This is @prop:are-between with one strip: the strip lies between the rectangle of height $f(x)$ and the rectangle of height $f(x + h)$, both of width $h$. So $f(x)\,h \le A(x + h) - A(x) \le f(x + h)\,h$. Divide by $h > 0$. For the second claim, take $h = \frac1n$. The quotient is squeezed between $f(x)$ and $f\big(x + \frac1n\big)$, so it tends to $f(x)$ by @thm:sql-squeeze whenever $f\big(x + \frac1n\big) \to f(x)$.
:::

The same holds for a decreasing $f$, with the inequalities turned round, and for $h < 0$. For the functions of this book, the condition on $f(x + h)$ holds. A function with a jump in its graph breaks it, and N1 studies it under the name of continuity.

::: example ex:are-cube-slope (The slope of x cubed over 3)
For $A(x) = \frac{x^3}{3}$, the area function of $t^2$, the slope of the chord is
$$ \frac{A(x + h) - A(x)}{h} = \frac{(x + h)^3 - x^3}{3h} = \frac{3x^2 h + 3x h^2 + h^3}{3h} = x^2 + xh + \frac{h^2}{3}. $$
As $h = \frac1n \to 0$, this tends to $x^2 = f(x)$, as @thm:sec-power predicts. At $x = 1$ the slope is 1, which @fig:are-area-function shows as the line that touches the graph of $A$ at $\left(1, \frac13\right)$.
:::

## Areas from slopes

The theorem works in both directions. It computes slopes from areas, and it also computes areas from slopes. Suppose that we look for the area function of some $f$, and that we guess a function $G$ whose slope at every $x$ is $f(x)$. Then the area function $A$ and the guess $G$ have the same slope everywhere. Two functions with the same slope everywhere differ by a constant, a fact that N1 proves. Since $A(a) = 0$,
$$ A(x) = G(x) - G(a), \qquad \text{and the area from } a \text{ to } b \text{ is } G(b) - G(a). $$

::: example ex:are-fourth-power (The area under t to the fourth)
Guess $G(x) = \frac{x^5}{5}$ for $f(t) = t^4$. The slope of its chord is
$$ \frac{(x + h)^5 - x^5}{5h} = x^4 + 2x^3 h + 2x^2 h^2 + x h^3 + \frac{h^4}{5}, $$
by the binomial theorem, and this tends to $x^4$ as $h \to 0$. So the area under $t^4$ from 1 to 2 is $\frac{32}{5} - \frac15 = \frac{31}{5} = 6.2$. A midpoint sum with ten strips gives $6.1883$, which agrees.
:::

This is the link between the two questions of Chapter 9 and this chapter. Chapter 9 asks for the slope of a curve, and this chapter for the area under it. The theorem says that the two questions undo each other: the slope of the area function is the original function. Calculus is built on this link, and N1 proves it in full generality.

::: pitfall pit:are-start (The start matters)
The area function depends on its start. The area function of $t$ from 0 is $\frac{x^2}{2}$, and from 2 it is $\frac{x^2}{2} - 2$. Both have the slope $x$ at $x$. Different starts give functions that differ by a constant, and the difference is the area between the two starts. When you compute an area as $G(b) - G(a)$, any guess $G$ with the right slope works, since the constant cancels.
:::

::: check chk:are-area-function
1. Write the area function of $f(t) = 3$ from $a = 1$, and of $f(t) = 2t$ from $a = 0$.
2. Use the table to find the area under $t^3$ from 2 to 3.
3. Compute the slope of the chord of $A(x) = \frac{x^2}{2}$ from $x$ to $x + h$, and its limit as $h \to 0$.
4. The area function of a velocity $v$ from 0 is $A(x) = 3x^2 - x^3$ for $0 \le x \le 3$. Where is the object at $x = 2$? Is it moving forwards at $x = 2$?
:::
