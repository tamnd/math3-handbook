---
title: Quantizers for one number
---

The codes of the theorem work on long words, and their tables are too large for any machine. A sensor does something much simpler. It rounds each number by itself. How much does this cost?

::: definition def:ratd-quantizer (Scalar quantizer) {lean="none: not in Mathlib"}
A **scalar quantizer** cuts $\mathbb{R}$ into finitely or countably many intervals, the *cells*, and gives each cell a point. The map $Q$ sends each number to the point of its cell. For a random number $X$ the mean squared error is $\mathbb{E} (X - Q(X))^2$.
:::

We count the bits in one of two ways. If there are $k$ cells and each cell number gets the same length, the rate is $\log k$. If a code of Chapter 5 for long words of cell numbers follows, the rate is close to the entropy of the cell number. We call this second way an *ideal code*.

## A grid with an ideal code

The simplest quantizer is a grid. All cells have the width $\Delta$, and the point of a cell is its middle. @fig:ratd-grid shows what this costs for a normal variable.

::: figure fig:ratd-grid {fig=p5-ratd-grid width=0.9}
The loss of a grid with an ideal code, for a normal variable with $\sigma = 1$. It is the entropy of the cell number minus the bound $\frac12 \log \frac1D$ at the same squared error $D$. To the left, for finer grids, the loss goes to 0.2546 bits.
:::

::: proposition prop:ratd-quarter-bit (A quarter of a bit) {lean="none: not in Mathlib"}
Let $X$ have the law $\mathcal{N}(0, \sigma^2)$. For $\Delta > 0$ take the cells $[k \Delta, (k + 1) \Delta)$ for all whole numbers $k$, with their midpoints. Let $H_\Delta$ be the entropy of the cell number and $D_\Delta$ the mean squared error. For $\Delta \to 0$
$$ \frac{D_\Delta}{\Delta^2 / 12} \to 1 \qquad \text{and} \qquad H_\Delta - \frac12 \log \frac{\sigma^2}{D_\Delta} \to \frac12 \log \frac{2 \pi e}{12} = 0.2546 . $$ {#eq:ratd-quarter-bit}
:::

::: proof
Let $f$ be the density of $X$ and $p_k$ the chance of the cell $B_k = [k \Delta, (k + 1) \Delta)$. By the mean value theorem for integrals $p_k = \Delta f(\xi_k)$ for some $\xi_k$ in the closed cell.

*The entropy.* We have $- p_k \log p_k = p_k \log \frac1\Delta - \int_{B_k} f(x) \log f(\xi_k) \, dx$. Add over $k$ and subtract $h(X) = - \int f \log f$. This gives
$$ H_\Delta - \log \frac1\Delta - h(X) = \sum_k \int_{B_k} f(x) \log \frac{f(x)}{f(\xi_k)} \, dx . $$ {#eq:ratd-grid-entropy}
Here $\log f$ is a quadratic function. For $x$ in the cell $B_k$
$$ \Big| \log \frac{f(x)}{f(\xi_k)} \Big| = \frac{\log e}{2 \sigma^2} \, \lvert \xi_k - x \rvert \, \lvert \xi_k + x \rvert \le \frac{\log e}{2 \sigma^2} \, \Delta \, (2 \lvert x \rvert + \Delta) . $$
So the right side of @eq:ratd-grid-entropy is at most $\frac{\log e}{2 \sigma^2} \Delta \, (2 \, \mathbb{E} \lvert X \rvert + \Delta)$ in absolute value. All series converge, and the bound goes to 0 with $\Delta$.

*The error.* Let $c_k$ be the middle of $B_k$. Then $\int_{B_k} (x - c_k)^2 \, dx = \frac{\Delta^3}{12}$, and $\sum_k f(\xi_k) \frac{\Delta^3}{12} = \frac{\Delta^2}{12} \sum_k p_k = \frac{\Delta^2}{12}$. On the cell $(x - c_k)^2 \le \frac{\Delta^2}4$, and $\lvert f(x) - f(\xi_k) \rvert$ is at most the integral of $\lvert f' \rvert$ over the cell. So
$$ \Big| D_\Delta - \frac{\Delta^2}{12} \Big| \le \sum_k \frac{\Delta^2}4 \cdot \Delta \int_{B_k} \lvert f'(x) \rvert \, dx = \frac{\Delta^3}4 \cdot 2 f(0) , $$
since $f$ rises to $f(0)$ and falls again. Division by $\frac{\Delta^2}{12}$ gives the first claim.

*Together.* By the two steps
$$ H_\Delta - \frac12 \log \frac{\sigma^2}{D_\Delta} = \Big( H_\Delta - \log \frac1\Delta \Big) + \frac12 \log \frac{D_\Delta}{\sigma^2 \Delta^2} \to h(X) + \frac12 \log \frac1{12 \sigma^2} . $$
Insert $h(X) = \frac12 \log (2 \pi e \sigma^2)$ from @eq:gchn-normal-entropy.
:::

For $D_\Delta \le \sigma^2$ the number $\frac12 \log \frac{\sigma^2}{D_\Delta}$ is $R(D_\Delta)$ by @thm:ratd-gaussian. So the proposition compares two methods with the same error. The limit does not depend on $\sigma$. The limit comes early, as the program shows for $\sigma = 1$. The last column is rounded from the exact difference.

| $\Delta$ | entropy $H_\Delta$ | squared error $D_\Delta$ | bound $R(D_\Delta)$ | loss |
| --- | --- | --- | --- | --- |
| 1 | 2.105 | 0.08333 | 1.792 | 0.312 |
| $\frac12$ | 3.062 | 0.02083 | 2.792 | 0.269 |
| $\frac14$ | 4.051 | 0.00521 | 3.792 | 0.258 |

So for 12 bits and more nobody needs a table of random words. Rounding and a good code for the cell numbers lose about 2 percent. For one or two bits the loss is a large part of the whole.

## Few cells

With few cells the choice of the cells matters. We begin with two.

::: proposition prop:ratd-two-cells (The best two cells) {lean="none: not in Mathlib"}
Let $X$ be normal with the variance 1. A quantizer that cuts $\mathbb{R}$ at one place $t$ has a mean squared error of at least $1 - \frac2\pi = 0.3634$. It reaches this value for $t = 0$ and the points $\pm \sqrt{2 / \pi}$.
:::

::: proof
Let $\varphi$ be the density of $X$ and $\Phi$ its distribution function. We may take $t \ge 0$ by symmetry. For a cell $B$ with the chance $P$ the best point is the mean $m = \frac1P \int_B x \varphi(x) \, dx$, and the error of the cell is $\int_B x^2 \varphi(x) \, dx - P m^2$. Since $\int_t^\infty x \varphi(x) \, dx = \varphi(t)$, the error of the two cells with their best points is
$$ 1 - \frac{\varphi(t)^2}{1 - \Phi(t)} - \frac{\varphi(t)^2}{\Phi(t)} = 1 - \frac{\varphi(t)^2}{\Phi(t) (1 - \Phi(t))} . $$ {#eq:ratd-two-cells}
For $t = 0$ the fraction is $\frac{1/(2 \pi)}{1/4} = \frac2\pi$, and the points are $\pm 2 \varphi(0) = \pm \sqrt{2/\pi}$.

For $t > 0$ let $u = \mathbb{P}(\lvert X \rvert \le t) = 2 \Phi(t) - 1$, so $\Phi(t) (1 - \Phi(t)) = \frac{1 - u^2}4$. Let $Y$ be a second normal variable, independent of $X$. Then $u^2$ is the chance that $(X, Y)$ lies in the square $[-t, t]^2$. The square lies in the disc with the radius $t \sqrt 2$, and by @ex:jd-polar-normal this disc has the chance $1 - e^{-t^2}$. So $1 - u^2 \ge e^{-t^2} = 2 \pi \varphi(t)^2$, and the fraction in @eq:ratd-two-cells is at most $\frac2\pi$.
:::

This proves the number 0.363 of @ex:ratd-one-bit. Both cells have the chance $\frac12$, so an ideal code cannot save anything either.

For more cells there is no such formula. In a memorandum of 1957 Stuart Lloyd described a method that repeats two steps [@lloyd1982].

1. Keep the points, and give each number to a closest point. The new cells are intervals.
2. Keep the cells, and move each point to the mean of $X$ in its cell. A cell with the chance 0 keeps its point.

::: proposition prop:ratd-lloyd (Lloyd's steps) {lean="none: not in Mathlib"}
Let $X$ be a random number with $\mathbb{E} X^2 < \infty$. No step of the method raises the mean squared error, so the errors converge. If the second step moves the points $c_i$ of the cells $B_i$ to the points $m_i$, the error falls by exactly
$$ \sum_i \mathbb{P}(X \in B_i) \, (c_i - m_i)^2 . $$ {#eq:ratd-lloyd}
:::

::: proof
In the first step $(X - Q(X))^2$ becomes $\min_i (X - c_i)^2$, and no choice of cells makes this smaller for any value of $X$. For the second step let $P = \mathbb{P}(X \in B_i) > 0$, and take means under the law of $X$ in the cell $B_i$. There $\mathbb{E}(X - c_i)^2 = \mathbb{E} (X - m_i)^2 + (c_i - m_i)^2$, because $m_i$ is the mean of $X$. Multiply by $P$ and add over the cells. The errors do not increase and are not negative, so they have a limit.
:::

@fig:ratd-lloyd shows how the method starts from bad points.

::: figure fig:ratd-lloyd {fig=p5-ratd-lloyd width=1.0 panels=3}
Lloyd's method for a normal variable and four points. (a) The start with the points 0, 1, 2, 3 and their cells. (b) After one round. (c) After ten rounds. The squared error falls from 0.542 to 0.312 and to 0.136.
:::

After 200 rounds the points are $\pm 0.4528$ and $\pm 1.5104$ in four digits, and the error is 0.1175. For two bits the bound $R(D) = 2$ gives $D = \frac1{16} = 0.0625$.

The proposition does not say that the points converge, and it does not say that the limit is the best quantizer. The method can stop too early.

::: example ex:ratd-lloyd-stuck (Two places to stop)
Let $X$ be uniform on the three numbers 0, 4, 9, and take two points. The points 2 and 9 have the cells $\{0, 4\}$ and $\{9\}$. Each point is the mean of its cell, so nothing moves. The error is $\frac{4 + 4 + 0}3 = 2.67$.

The points 0 and 6.5 have the cells $\{0\}$ and $\{4, 9\}$, since the middle between the points is 3.25. Again nothing moves. But the error is $\frac{2 \cdot 2.5^2}3 = 4.17$. A user tries many starts and keeps the best result.
:::

## A block code as a quantizer

For bits a quantizer of one letter is of no use: it keeps the bit or loses it. So we round a word. A code that corrects errors can do this work with its roles exchanged.

::: example ex:ratd-hamming (Seven bits in four)
The Hamming code of @ex:ccth-hamming has 16 words of 7 bits, and two of them differ in at least 3 places. So the 16 balls with the radius 1 do not meet. Each ball has 8 words, and $16 \cdot 8 = 128$. The balls cover all words, and none twice.

Replace a word by the centre of its ball, and store the number of the centre in 4 bits. For fair bits 7 of 8 words get one wrong bit. So the rate is $\frac47 = 0.571$, and the share of errors is $\frac18 = 0.125$.

For the rate $\frac47$ the equation $1 - h(D) = \frac47$ gives the bound $D = 0.0876$. For the share $\frac18$ the bound asks for only $1 - h(\frac18) = 0.456$ bits. A random table with 16 words of 7 bits has the mean share 0.179 by @eq:ratd-random-table. So the Hamming code is far better than a random table of its length, and it is still not at the bound.
:::

::: check chk:ratd-quantizers
1. A sensor gives normal numbers with $\sigma = 1$, and we round to a grid with $\Delta = 0.1$. About how many bits for each number does an ideal code need?
2. Let $X$ be uniform on $[0, 1]$, and take the points 0 and $\frac12$ with their nearest cells. By how much does the second step of Lloyd's method lower the error?
3. Why does the loss of a grid depend on $\frac\Delta\sigma$ only?
:::
