---
title: Solutions
---

## Check yourself

::: answer chk:meso-opening

1. 45′ is $3/4$, 30′ is $1/2$ and 15′ is $1/4$. To "make hold" 30′ and 30′ is to form the square of side $1/2$, and $(1/2)^2 = 1/4$, which is 15′.
2. $(1/2)^2 + 1/2 = 1/4 + 1/2 = 3/4$, so $1/2$ fits. A check tests one number. It says nothing about the other numbers, so it cannot show that no other positive number fits.
3. The Rhind papyrus, dated to the 33rd year of King Apophis. The other four have dates from a period, a style of writing or the history of a city, with no year of a reign.
:::

::: answer chk:meso-sexagesimal

1. $1;30 = 3/2$ and $0;0,30 = 30/3600 = 1/120$. A tablet marks neither the semicolon nor the size of the places, so only the context decides.
2. $45 = 3^2 \cdot 5$, so $k = \max(0, 2, 1) = 2$. Then $1/45 = 80/3600 = 0;1,20$.
3. $1/4 = 0;15$ and $1/16 = 0;3,45$. Their product is $15 \cdot 225/60^4 = 3375/216000$, and $3375 = 56 \cdot 60 + 15$, so $1/1\,04 = 0;0,56,15$.
:::

::: answer chk:meso-ybc7289

1. $30 \cdot 305470/60^3 = 152735/60^2$, and $42;25,35 = (42 \cdot 3600 + 25 \cdot 60 + 35)/60^2 = 152735/60^2$.
2. $0;42,25,35$ is half of $1;24,51,10$, so the product is $(1;24,51,10)^2/2 = 0;59,59,59,49,0,50$. The second factor approximates $1/\sqrt 2$, and $\sqrt 2 \cdot (1/\sqrt 2) = 1$.
3. $x_{n+1} - \sqrt 2 = (x_n - \sqrt 2)^2/(2 x_n) \ge 0$. So every value after the first lies above $\sqrt 2$. For example, $577/408 = 1;24,51,10,35,\dots$, and rounding to the nearest third place gives $1;24,51,11$, which is farther from $\sqrt 2$ than $1;24,51,10$.
:::

::: answer chk:meso-cut-and-paste

1. Break 2: 1. Make hold: 1. Join 3: 4. Take the side: 2. Tear out 1: the answer is 1. Check: $1 + 2 = 3$.
2. The discriminant $b^2 + 4c$ is positive, so there are two real roots. Their product $-c$ is negative, so one root is positive and one is negative.
3. The roots are 1 and 2. The equation is $x^2 - 3x = -2$, so $b = -3$ and $c = -2$, and the proposition needs $b, c > 0$.
:::

::: answer chk:meso-plimpton-numbers

1. $1;52,30 = 15/8$, so $p = 15$ and $q = 8$. The triple is $(225 - 64, 240, 289) = (161, 240, 289)$, that is, $(2\,41, 4\,00, 4\,49)$.
2. $125 = 5^3$ and $54 = 2 \cdot 3^3$ are regular. By @eq:meso-places, $1/54$ has $\max(1, 3, 0) = 3$ places and $1/125$ has $\max(0, 0, 3) = 3$ places.
3. The two readings are $(d/l)^2$ and $(b/l)^2 = (d/l)^2 - 1$. They differ by the constant 1, and adding a constant keeps the order.
:::

::: answer chk:meso-plimpton-readings

1. $1;33,45 = 25/16 = (5/4)^2$, so the root is $1;15$. Row 11 is 15 times $(3, 4, 5)$, so the root is a ratio of small numbers.
2. Robson: nothing in Old Babylonian mathematics measured an angle. Mansfield and Wildberger: every ratio of the table is exact, so the table gives exact values for every triangle in it.
3. A new find can supply the lost left part, a sister tablet and a problem text that uses the rows. More errors of method can come from a new reading of the known tablet.
:::

::: answer chk:meso-unit-fractions

1. $13/104 + 2/104 + 1/104 = 16/104 = 2/13$.
2. $2/9 = 1/5 + 1/45$ and $2/15 = 1/8 + 1/120$, by the formula for odd $n$.
3. It gives $n \ge 2$. Then $n - 1 > 0$, and $1/(n(n-1)) \le 1/n$.
:::

::: answer chk:meso-false-position

1. The guess 2 gives $2 + 1 = 3$. Then $16/3 \cdot 2 = 32/3 = 10 + 2/3$. Check: $10 + 2/3$ plus its half $5 + 1/3$ is 16.
2. $b = 0$ gives $a^2 h/3$, the volume of a pyramid. $b = a$ gives $a^2 h$, the volume of a box.
3. The rule gives $(9d/10)^2 = 81 d^2/100$. Set this equal to $\pi d^2/4$, and you get $\pi = 3.24$.
:::

## Exercises

::: solution exr:meso-reciprocals
$1/8 = 450/3600 = 0;7,30$, $1/9 = 400/3600 = 0;6,40$ and $1/16 = 225/3600 = 0;3,45$. Next, $1/27 = 8000/216000 = 0;2,13,20$, since $8000 = 2 \cdot 3600 + 13 \cdot 60 + 20$. By @eq:meso-places, $8 = 2^3$ needs $\lceil 3/2 \rceil = 2$ places, $9 = 3^2$ needs 2, $16 = 2^4$ needs 2 and $27 = 3^3$ needs 3. These agree.
:::

::: solution exr:meso-twenty-six
1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 15, 16, 18, 20, 24, 25, 27, 30, 32, 36, 40, 45, 48, 50, 54, 60. Three places need $\lceil a/2 \rceil = 3$, $b = 3$ or $c = 3$, and none of the exponents may exceed these. Up to 60 this gives $32 = 2^5$, $27 = 3^3$ and $54 = 2 \cdot 3^3$. Their reciprocals are $0;1,52,30$, $0;2,13,20$ and $0;1,6,40$.
:::

::: solution exr:meso-scribe-steps
Break 1: $0;30$. Make hold: $0;15$. Join $1;6,40$: $1;21,40$. Take the side: $1;10$, since $(7/6)^2 = 49/36 = 1;21,40$. Tear out $0;30$: the answer is $0;40$. Check: $0;40^2 + 0;40 = 0;26,40 + 0;40 = 1;6,40$.
:::

::: solution exr:meso-bm13901-two
By the identity, $x^2 - x = 14,30$ holds if and only if $(x - 1/2)^2 = 14,30;15$. The steps: break 1, which gives $0;30$; make hold, $0;15$; join to $14,30$, which gives $14,30;15$; take the side, $29;30$; and add $0;30$, which gives 30. The side is right because $(59/2)^2 = 3481/4 = 870.25$. Check: $30^2 - 30 = 870 = 14,30$. The other root of $x - 1/2 = \pm 29;30$ is $-29$, which is not a side.
:::

::: solution exr:meso-rhind24-guess
Guess 14: $14 + 2 = 16$, and $14 \cdot 19/16 = 133/8 = 16 + 1/2 + 1/8$. Guess 1: $1 + 1/7 = 8/7$, and $1 \cdot 19/(8/7) = 133/8$ again. Here $f(x) = (8/7) x$ has $m = 0$, so by @prop:meso-false-position every guess gives the solution.
:::

::: solution exr:meso-moscow
First: $16 + 8 + 4 = 28$, a third of 6 is 2, and $2 \cdot 28 = 56$. Second: $36 + 12 + 4 = 52$, a third of 9 is 3, and $3 \cdot 52 = 156$. @eq:meso-frustum gives $(6/3) \cdot 28 = 56$ and $(9/3) \cdot 52 = 156$.
:::

::: solution exr:meso-square-value
$1;24,51,10 = (60^3 + 24 \cdot 60^2 + 51 \cdot 60 + 10)/60^3 = 305470/216000 = 30547/21600$. Now $30547^2 = 933119209$ and $2 \cdot 21600^2 = 933120000$, so the square is $2 - 791/466560000$. Multiply numerator and denominator by 100: $791/466560000 = 79100/60^6$, and $79100 = 21 \cdot 60^2 + 58 \cdot 60 + 20$. So the square is $2 - 0;0,0,0,21,58,20 = 1;59,59,59,38,1,40$. Next, $30548^2 = 933119209 + 2 \cdot 30547 + 1 = 933180304 > 933120000$, so $(1;24,51,11)^2 > 2$.
:::

::: solution exr:meso-577
$x_1 = (3/2 + 4/3)/2 = 17/12$ and $x_2 = (17/12 + 24/17)/2 = 577/408$. Then
$$ \frac{577}{408} - \frac{30547}{21600} = \frac{577 \cdot 21600 - 30547 \cdot 408}{408 \cdot 21600} = \frac{24}{8812800} = \frac{1}{367200}. $$
This is positive and less than $1/60^3 = 1/216000$, so the cut after three places is $1;24,51,10$. The fourth place is the integer part of $60^4/367200 = 35.29$, which is 35.
:::

::: solution exr:meso-row-twelve
$x = 1;55,12 = 48/25$. Then $(x + 1/x)/2 = (2304 + 625)/2400 = 2929/2400 = 1;13,13,30$ and $(x - 1/x)/2 = 1679/2400 = 0;41,58,30$. Multiplied by $40,00 = 2400$ they give $2929 = 48\,49$ and $1679 = 27\,59$, as in the table, with $l = 40\,00$. Column I is $(2929/2400)^2 = 1;29,21,54,2,15$.
:::

::: solution exr:meso-row-fifteen
$p = 9$, $q = 5$ give $(56, 90, 106)$, and dividing by 2 gives $(28, 45, 53)$, the row of the table. Now let $p > q$ be odd with no common factor. Then $p^2 - q^2$, $2pq$ and $p^2 + q^2$ are even. Since $pq$ is odd, 4 does not divide $2pq$. Let an odd prime $r$ divide all three. Then $r$ divides the sum $2p^2$ and the difference $2q^2$ of the first and the last, so $r$ divides $p$ and $q$ by @thm:euclid-lemma. This is false. So the greatest common divisor is 2.
:::

::: solution exr:meso-under-45
For $x > 1$, $b/l < 1$ means $x - 1/x < 2$, that is, $x^2 - 2x - 1 < 0$, or $(x - 1)^2 < 2$. Since $x - 1 > 0$, this is $x - 1 < \sqrt 2$. The angle is $45^\circ$ exactly when $b/l = 1$, that is, $x = 1 + \sqrt 2$. This number is irrational, and the rows come from rational $x$, so no row reaches $45^\circ$. The largest $x$ of the tablet is $2;24 = 2.4 < 2.4142$.
:::

::: solution exr:meso-101
$1 + 1/2 + 1/3 + 1/6 = (6 + 3 + 2 + 1)/6 = 2$. Divide by $n$. For $n = 101$ the papyrus ends with $1/606$ and the greedy form with $1/5151$, so the greedy form has the larger last denominator.
:::

::: solution exr:meso-four-thirteenths
$\lceil 13/4 \rceil = 4$ and $4/13 - 1/4 = 3/52$. Then $\lceil 52/3 \rceil = 18$ and $3/52 - 1/18 = 2/936 = 1/468$. So $4/13 = 1/4 + 1/18 + 1/468$. Next, $3/7 - 1/3 = 2/21$ and $2/21 - 1/11 = 1/231$, so $3/7 = 1/3 + 1/11 + 1/231$.

Let $4/13 = 1/u + 1/v$ with $u < v$. Then $4/13 < 2/u$, so $u \le 6$, and $1/u < 4/13$, so $u \ge 4$. The remainders $4/13 - 1/u$ are $3/52$, $7/65$ and $11/78$ for $u = 4, 5, 6$. All are in lowest terms with a numerator greater than 1, so none is a unit fraction.
:::

::: solution exr:meso-frustum-cut
Put $e = (a - b)/2$. Vertical planes through the edges of the top cut the frustum into nine pieces. The box over the middle has volume $b^2 h$. Each of the four pieces along a side is a prism of length $b$ whose cross-section is a right triangle with legs $e$ and $h$, so the four have volume $4 \cdot (eh/2) \cdot b = (a - b) b h$. Each corner piece is a pyramid with apex at a corner of the top and base a square of side $e$, so by @thm:cone-pyramid-volume the four have volume $4 e^2 h/3 = (a - b)^2 h/3$. The sum is
$$ \begin{aligned} V &= b^2 h + (a - b) b h + \frac{(a - b)^2 h}{3} \\ &= \frac{h}{3}\left(3ab + a^2 - 2ab + b^2\right) = \frac{h}{3}\left(a^2 + ab + b^2\right). \end{aligned} $$
Now move the top sideways. At height $t$ each of the two frustums has a square cross-section of side $a - (a - b) t/h$, since each is the solid between its two squares. Only the position of the squares changes. Both solids lie between the same two planes, so by @prop:cyl-cavalieri they have the same volume.
:::

::: solution exr:meso-121
The steps of @thm:meso-greedy give the numerators $5, 4, 3, 2, 1, 0$ and the denominators $25$, $757$, $763309$, $873960180913$ and $1527612795642093418846225$. For example, $5/121 - 1/25 = 4/3025$ and $4/3025 - 1/757 = 3/2289925$. The test TestGreedy in examples/F12/sexagesimal checks the five terms and their sum exactly. A form with three terms is $5/121 = 1/33 + 1/121 + 1/363$, since $(11 + 3 + 1)/363 = 15/363 = 5/121$.
:::

::: solution exr:meso-38
The function Pairs in examples/F12/sexagesimal makes the list, and its test checks the three claims. The list starts $12/5, 64/27, 75/32, 125/54, 9/4, \dots, 15/8, 50/27, 9/5$, which are the 15 values of $x$, and the next pair is $16/9 = 1;46,40$. Mansfield and Wildberger list their pairs as $s : r$ with $r > s$, so their pair $(s, r)$ is our $(q, p)$.

The open part has many answers. One rule is "stop at $x = 1;48$", which keeps $p/q \ge 9/5$; another is "stop when the angle falls below a chosen value". A sister tablet with the same stop, or a problem text that cites the range, would support a rule. The ruled but blank reverse speaks against a planned stop at row 15.
:::
