---
title: The diagonal of a square
---

YBC 7289 is a small round tablet in the Yale Babylonian Collection. Its place of finding and its date are unknown, and Fowler and Robson put it in the first third of the second millennium BCE [@fowlerrobson1998, p. 366]. It shows a square with its two diagonals. The number 30 stands on one side, and the numbers 1 24 51 10 and 42 25 35 stand on a diagonal (p. 367). @fig:meso-ybc7289 shows the layout.

::: figure fig:meso-ybc7289 {fig=f12-meso-ybc7289 width=0.55}
YBC 7289: a square with its diagonals, the number 30 on a side, and 1 24 51 10 and 42 25 35 on a diagonal. A schematic drawing after Fowler and Robson 1998, not to scale.
:::

## Reading the numbers

The tablet does not fix the size of its numbers (@sec:meso-sexagesimal), so a reading is a choice. Read the first number as $1;24,51,10$. Then
$$ 1;24,51,10 = 1 + \frac{24}{60} + \frac{51}{60^2} + \frac{10}{60^3} = \frac{305470}{216000} = 1.41421296\ldots, $$
while $\sqrt 2 = 1.41421356\ldots$. The difference is $1;24,51,10 - \sqrt 2 = -6.0 \cdot 10^{-7}$. The second number is the product with the side: $30 \cdot 1;24,51,10 = 42;25,35$. So the tablet multiplies the side 30 by an approximation of $\sqrt 2$ to get the diagonal. If the side is read as $0;30$, then $0;42,25,35$ approximates $1/\sqrt 2$, and the two numbers on the diagonal form a reciprocal pair; Fowler and Robson report this reading of Friberg (p. 368).

The value has a name in another text. A list of coefficients, YBC 7243, gives $1;24,51,10$ as the coefficient of the diagonal of a square (p. 370). Fowler and Robson read YBC 7289 as a school exercise: a trainee scribe took the coefficient from such a list and multiplied (p. 366).

## How good is the value?

The square of the value is $1;59,59,59,38,1,40$ (@exr:meso-square-value), a little less than 2. Fowler and Robson square the neighbors of the value in a note. They conclude that $1;24,51,10$ is the best four-place approximation of $\sqrt 2$ (p. 375). They count the place of the units, so in our count the value has three places. Here is the reason in our terms. From $(1;24,51,10)^2 < 2 < (1;24,51,11)^2$ we get $1;24,51,10 < \sqrt 2 < 1;24,51,11$. The gap between the two ends is $1/60^3 \approx 4.6 \cdot 10^{-6}$, and $\sqrt 2$ lies $6.0 \cdot 10^{-7}$ above the lower end. So the lower end is the nearer one.

## A reconstruction of the method

No Old Babylonian text that we opened says how the value was found. Fowler and Robson offer a reconstruction (pp. 374-375). Start from $1;30$, whose square $2;15$ is too large by $0;15$. A first correction gives $1;25$, which the coefficient list TMS 3 gives for the diagonal of a square (p. 374). A second step uses the reciprocal of $1;25$ and gives $1;24,51,10,35,\dots$. This is too large, and cutting it after three places gives $1;24,51,10$ (p. 375).

The same numbers come out of the iteration of Heron (@prop:cpl-heron),
$$ x_{n+1} = \frac{1}{2}\left( x_n + \frac{2}{x_n} \right). $$ {#eq:meso-heron}
It replaces $x_n$ by the mean of $x_n$ and $2/x_n$, two numbers on either side of $\sqrt 2$.

::: example ex:meso-heron (Three steps toward the diagonal)
Start from $x_0 = 3/2 = 1;30$. Then $2/x_0 = 4/3$, and the mean is $x_1 = 17/12 = 1;25$. Next $2/x_1 = 24/17 = 1;24,42,21,10,35,\dots$, and the mean is $x_2 = 577/408$.

| $n$ | $x_n$ | base sixty | $x_n - \sqrt 2$ |
| --- | --- | --- | --- |
| 0 | $3/2$ | $1;30$ | $8.6 \cdot 10^{-2}$ |
| 1 | $17/12$ | $1;25$ | $2.5 \cdot 10^{-3}$ |
| 2 | $577/408$ | $1;24,51,10,35,17,38,\dots$ | $2.1 \cdot 10^{-6}$ |

By @prop:cpl-heron the error after a step is $(x_n - \sqrt 2)^2/(2 x_n)$. For $n = 1$ this is $(2.45 \cdot 10^{-3})^2/(17/6) = 2.1 \cdot 10^{-6}$, as in the table. Cut $577/408$ after three places, and you get the value of the tablet (@exr:meso-577).
:::

The agreement of numbers does not prove that a scribe used this method. The fractions $17/12$ and $577/408$ are also convergents of the continued fraction of $\sqrt 2$, so other routes reach them. The reconstruction shows only that a method within reach of the scribes gives the number on the tablet.

::: check chk:meso-ybc7289

1. Check $30 \cdot 1;24,51,10 = 42;25,35$ by writing both sides as fractions with denominator $60^2$.
2. Show that $1;24,51,10 \cdot 0;42,25,35$ is close to $1$, and say why it should be.
3. Prove that $x_{n+1} \ge \sqrt 2$ in @eq:meso-heron for every $x_n > 0$. Why must a scribe who uses the method cut the result downward?
:::
