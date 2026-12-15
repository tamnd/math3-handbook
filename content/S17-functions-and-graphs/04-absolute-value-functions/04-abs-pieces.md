---
title: "Functions in pieces"
---

A phone plan costs 10 a month for up to 100 minutes of calls. Each minute above 100 costs 0.2. The monthly cost $C(m)$ for $m$ minutes has two formulas:
$$C(m) = \begin{cases} 10 & \text{if } 0 \le m \le 100, \\ 10 + 0.2(m - 100) & \text{if } m > 100. \end{cases}$$
For 80 minutes the first line applies, and $C(80) = 10$. For 150 minutes the second line applies, and $C(150) = 10 + 0.2 \cdot 50 = 20$. The absolute value of @prop:abs-cases has the same form. In this section we study such functions in general.

## The definition

::: definition def:abs-piecewise (Function in pieces)
A function is given in pieces when its domain is split into parts that do not overlap, and the function has a separate formula on each part.
:::

Functions of this kind are **functions in pieces**, also called **piecewise functions**. To evaluate one at a number $a$, we first find the part that contains $a$, and then we use the formula of that part. To draw its graph, we draw each formula on its own part only.

The parts must not overlap. If two lines of the formula both apply to the same input, the input can get two outputs, and the rule is not a function. When the parts touch at a point, we write $\le$ on one side and $<$ on the other, so that the point belongs to exactly one part.

::: example ex:abs-pieces-draw (A join and a jump)
(a) Let
$$f(x) = \begin{cases} x^2 & \text{if } x < 1, \\ 2 - x & \text{if } x \ge 1. \end{cases}$$
Then $f(-2) = 4$, $f(1) = 2 - 1 = 1$ and $f(3) = -1$. For $x < 1$ the graph is the part of the parabola $y = x^2$ to the left of $x = 1$. It comes close to the point $(1, 1)$. For $x \ge 1$ it is the half-line $y = 2 - x$, which starts at $(1, 1)$. The two pieces join at $(1, 1)$.

(b) Let
$$g(x) = \begin{cases} x + 1 & \text{if } x < 0, \\ x^2 & \text{if } x \ge 0. \end{cases}$$
Then $g(0) = 0$, by the second line. The left piece comes close to $(0, 1)$, but $(0, 1)$ is not on the graph, since $g(0) = 0$. We draw an open dot at $(0, 1)$ and a filled dot at $(0, 0)$. The graph has a jump at $x = 0$. @fig:abs-pieces shows both graphs.
:::

::: figure fig:abs-pieces {fig=s17-abs-pieces width=1}
(a) The pieces of $f$ join at $(1, 1)$. (b) The graph of $g$ jumps at $x = 0$: the open dot $(0, 1)$ is not on the graph, and the filled dot $(0, 0)$ is.
:::

An open dot marks a point that the piece comes close to but does not contain. A filled dot marks a point of the graph. With these two marks, the vertical line test of Chapter 1 (@thm:dom-vertical-line) can be read from the picture: above $x = 0$ in panel (b) there is exactly one filled dot.

## Sums of absolute values in pieces

In @ex:abs-sum-eq we removed the bars of $|x - 1| + |x + 2|$ on three parts. The result is a function in pieces:
$$|x - 1| + |x + 2| = \begin{cases} -2x - 1 & \text{if } x < -2, \\ 3 & \text{if } -2 \le x \le 1, \\ 2x + 1 & \text{if } x > 1. \end{cases}$$
The same method works for every sum of this kind.

::: proposition prop:abs-sum-pieces (Sums of absolute values)
Let $f(x) = c_1|x - a_1| + c_2|x - a_2| + \dots + c_n|x - a_n| + mx + b$, with $a_1 < a_2 < \dots < a_n$. Then $f$ is a function in pieces. On each of the parts $x \le a_1$, $a_1 \le x \le a_2$, up to $x \ge a_n$, its formula is $px + q$ for some numbers $p$ and $q$. Neighbouring pieces give the same value at the break point between them.
:::

::: proof
On one part, each $x - a_i$ keeps one sign. So by @prop:abs-cases each term $c_i|x - a_i|$ equals $c_i(x - a_i)$ on the whole part, or $-c_i(x - a_i)$ on the whole part. The sum of these terms and $mx + b$ has the form $px + q$. At a break point $a_i$, both neighbouring formulas give the value $f(a_i)$, because each of them equals $f(x)$ on its part, and $a_i$ lies in both closed parts.
:::

::: example ex:abs-difference (A difference of distances)
Write $f(x) = |x| - |x - 2|$ in pieces and find its range.

For $x < 0$: $f(x) = -x - (2 - x) = -2$. For $0 \le x \le 2$: $f(x) = x - (2 - x) = 2x - 2$. For $x > 2$: $f(x) = x - (x - 2) = 2$. The graph is flat at $-2$, rises from $(0, -2)$ to $(2, 2)$, and is flat at 2 after that. The range is $[-2, 2]$, as the triangle inequality predicts: $\big||x| - |x - 2|\big| \le 2$ is the statement of @exr:abs-reverse.
:::

## The larger and the smaller of two numbers

We write $\max(a, b)$ for the larger of the two numbers $a$ and $b$, and $\min(a, b)$ for the smaller. If $a = b$, both are $a$. These are functions in pieces of two variables. The absolute value gives one formula for each.

::: proposition prop:abs-max-min (Maximum and minimum)
For all real numbers $a$ and $b$,
$$\max(a, b) = \frac{a + b + |a - b|}{2}, \qquad \min(a, b) = \frac{a + b - |a - b|}{2}.$$
:::

::: proof
If $a \ge b$, then $|a - b| = a - b$. The first fraction is $\frac{2a}{2} = a = \max(a, b)$, and the second is $\frac{2b}{2} = b = \min(a, b)$. If $a < b$, then $|a - b| = b - a$, and the fractions are $b = \max(a, b)$ and $a = \min(a, b)$.
:::

The formula has a picture. The midpoint of $a$ and $b$ is $\frac{a + b}{2}$, and half the distance between them is $\frac{|a - b|}{2}$. From the midpoint, half the distance to the right gives the larger number, and to the left the smaller.

::: example ex:abs-max-lines (The higher of two lines)
Let $h(x) = \max(x, 2 - x)$. By @prop:abs-max-min,
$$h(x) = \frac{x + (2 - x) + |x - (2 - x)|}{2} = \frac{2 + |2x - 2|}{2} = 1 + |x - 1|.$$
So the graph of $h$ is a V with the corner $(1, 1)$, where the two lines cross. This agrees with the picture: to the right of 1 the line $y = x$ is higher, and to the left the line $y = 2 - x$ is higher.
:::

::: pitfall pit:abs-overlap (Overlapping pieces)
The rule "$f(x) = x$ if $x \le 2$, and $f(x) = 3$ if $x \ge 2$" gives two outputs for $x = 2$: the values 2 and 3. It is not a function. The rule "$f(x) = x$ if $x \le 2$, and $f(x) = 4 - x$ if $x \ge 2$" is a function, because both lines give 2 at $x = 2$. To avoid the question, give each break point to one part only.
:::

::: check chk:abs-pieces
1. Let $f(x) = 3 - x$ for $x \le 1$ and $f(x) = x^2 + 1$ for $x > 1$. Find $f(-1)$, $f(1)$ and $f(2)$. Do the pieces join?
2. In the phone plan, how many minutes give a cost of 25?
3. Write $|x + 1| - 2|x - 1|$ in pieces.
4. Use @prop:abs-max-min to write $\min(x, 4)$ with an absolute value.
:::
