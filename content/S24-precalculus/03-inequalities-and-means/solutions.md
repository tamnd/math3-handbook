---
title: Solutions
---

## Check yourself

::: answer chk:ieq-rules
1. Adding gives $2 < x + y < 6$. From $-1 < x < 2$ we get $-2 < -x < 1$, so $1 < y - x < 5$. From $-2 < 2x < 4$ and $-4 < -y < -3$ we get $-6 < 2x - y < 1$.
2. Both numbers are positive, so compare their squares: $\left(\sqrt{5} + \sqrt{7}\right)^2 = 12 + 2\sqrt{35}$ and $\left(\sqrt{3} + 3\right)^2 = 12 + 6\sqrt{3} = 12 + 2\sqrt{27}$. Since $35 > 27$, $\sqrt{35} > \sqrt{27}$, and $\sqrt{5} + \sqrt{7}$ is larger.
3. $\frac{3}{x - 1} - 1 = \frac{4 - x}{x - 1} > 0$. The top is 0 at 4 and the bottom at 1. The fraction is positive exactly for $1 < x < 4$.
4. False: $-3 < 1$, but $9 > 1$. It is true when $0 \le a < b$, by @prop:ieq-squares.
:::

::: answer chk:ieq-absolute
1. $-7 < 3x + 2 < 7$ gives $-9 < 3x < 5$, so $-3 < x < \frac{5}{3}$. This is the open interval from $-3$ to $\frac{5}{3}$.
2. The centre is the midpoint 3 and the radius is half the length 14, so the interval is $|x - 3| \le 7$.
3. $x - 2 \le -5$ or $x - 2 \ge 5$, so $x \le -3$ or $x \ge 7$.
4. Both sides are not negative, so square: $x^2 - 8x + 16 \le x^2$, that is, $x \ge 2$. In words, $x$ is at least as close to 4 as to 0.
:::

::: answer chk:ieq-triangle
1. For $a = 1$ and $b = -1$: $|a + b| = 0 < 2$. For $a = 2$ and $b = 3$: $|a + b| = 5 = |a| + |b|$.
2. $|x^2 - 9| = |x - 3|\,|x + 3|$, and $|x + 3| \le |x - 3| + 6 < 6.01$. So $|x^2 - 9| < 0.01 \cdot 6.01 = 0.0601$.
3. By the triangle inequality, $|x^2 + x - 1| \le |x|^2 + |x| + 1 \le 4 + 2 + 1 = 7$.
4. By @cor:ieq-reverse, $\big||x| - 5\big| \le |x - 5| < 1$, so $|x| - 5 > -1$, and $|x| > 4$.
:::

::: answer chk:ieq-am-gm
1. For 2 and 18: the average is 10 and the geometric mean is $\sqrt{36} = 6$. For 3, 9 and 27: the average is 13 and the geometric mean is $\sqrt[3]{729} = 9$.
2. $a^2 + b^2 - 2ab = (a - b)^2 \ge 0$.
3. The harmonic mean of 10 and 30: $\frac{2 \cdot 10 \cdot 30}{40} = 15$ km/h.
4. By @thm:ieq-mean-three, the product is at most $\left(\frac{12}{3}\right)^3 = 64$, reached for $4, 4, 4$.
:::

::: answer chk:ieq-optimize
1. By @prop:ieq-fixed, the product is at most $\frac{14^2}{4} = 49$, reached for $7$ and $7$.
2. $4x + \frac{9}{x} \ge 2\sqrt{36} = 12$, with equality when $4x = \frac{9}{x}$, that is, $x = \frac{3}{2}$.
3. Let the two sides across the river be $x$ and the side along it $y$, with $xy = 800$. The fence $2x + y \ge 2\sqrt{2xy} = 2\sqrt{1600} = 80$. Equality needs $2x = y$, so $x = 20$ and $y = 40$. The shortest fence is 80 m.
4. Split: $x + \frac{4}{x^2} = \frac{x}{2} + \frac{x}{2} + \frac{4}{x^2} \ge 3\sqrt[3]{\frac{x^2}{4} \cdot \frac{4}{x^2}} = 3$. Equality needs $\frac{x}{2} = \frac{4}{x^2}$, so $x = 2$. The smallest value is 3.
:::

## Exercises

::: solution exr:ieq-bounds
$-1 < x + y < 7$. From $-3 < -y < 2$: $-2 < x - y < 6$. From $3 < 3x < 12$ and $-6 < -2y < 4$: $-3 < 3x - 2y < 16$.
:::

::: solution exr:ieq-compare-roots
Note $\sqrt{3} + \sqrt{12} = 3\sqrt{3}$, with the square 27. And $\left(\sqrt{6} + \sqrt{8}\right)^2 = 14 + 2\sqrt{48} = 14 + 8\sqrt{3}$. Compare $8\sqrt{3}$ with 13: the squares are 192 and 169. So $8\sqrt{3} > 13$, $14 + 8\sqrt{3} > 27$, and $\sqrt{6} + \sqrt{8}$ is larger.
:::

::: solution exr:ieq-abs-solve
(a) $1 < x < 7$. (b) $-1 \le 5 - 2x \le 1$ gives $2 \le x \le 3$. (c) $x \le -6$ or $x \ge 2$. (d) $x < -2$ or $x > 2$.
:::

::: solution exr:ieq-intervals
(a) $|x - 5| < 4$. (b) $|x + 4| < 3$. (c) $|x - 1| < 0.02$.
:::

::: solution exr:ieq-means-compute
The harmonic mean is $\frac{2 \cdot 16}{10} = 3.2$, the geometric mean $\sqrt{16} = 4$, the average 5, and the quadratic mean $\sqrt{34} \approx 5.83$. They increase in this order.
:::

::: solution exr:ieq-fraction
$\frac{x + 1}{x - 2} - 2 = \frac{5 - x}{x - 2} \le 0$. The top is 0 at 5 and the bottom at 2. For $x < 2$ the fraction is negative, for $2 < x < 5$ positive, and for $x > 5$ negative. It is 0 at $x = 5$. The answer is $x < 2$ or $x \ge 5$.
:::

::: solution exr:ieq-two-abs
Square: $4x^2 - 4x + 1 < x^2 + 8x + 16$, that is, $3x^2 - 12x - 15 < 0$, or $(x - 5)(x + 1) < 0$. The answer is $-1 < x < 5$.
:::

::: solution exr:ieq-sum-abs
For $0 \le x \le 4$ the sum is 4. For $x < 0$ it is $4 - 2x \le 10$, so $x \ge -3$. For $x > 4$ it is $2x - 4 \le 10$, so $x \le 7$. The answer is $-3 \le x \le 7$. By @cor:ieq-distances, $|0 - 4| \le |0 - x| + |x - 4|$, so the sum is always at least 4, and it is never less than 4.
:::

::: solution exr:ieq-triangle-three
(a) Exactly when $a$, $b$ and $c$ are all $\ge 0$ or all $\le 0$. If they are, the claim is clear. If two of them, say $a$ and $b$, have opposite signs, then $|a + b + c| \le |a + b| + |c| < |a| + |b| + |c|$ by @thm:ieq-triangle. (b) $|2x^2 - 3x + 5| \le 2 \cdot 9 + 3 \cdot 3 + 5 = 32$.
:::

::: solution exr:ieq-close-cube
From $|x - 1| < 0.05$ we get $|x| < 1.05$. Then $|x^2 + x + 1| \le 1.05^2 + 1.05 + 1 = 3.1525$. So $|x^3 - 1| < 0.05 \cdot 3.1525 \approx 0.158 < 0.16$.
:::

::: solution exr:ieq-min-sum
(a) $9x + \frac{1}{x} \ge 2\sqrt{9} = 6$, with equality when $9x = \frac{1}{x}$, at $x = \frac{1}{3}$. (b) The factors $x$ and $8 - x$ have the sum 8, so the product is at most 16, reached at $x = 4$.
:::

::: solution exr:ieq-fence-river
Let the two sides across the river be $x$ and the side along it $y$, with $2x + y = 120$. The area is $xy = \frac{1}{2}(2x)y \le \frac{1}{2} \cdot \frac{120^2}{4} = 1800$ m$^2$, by @prop:ieq-fixed. Equality needs $2x = y = 60$, so the field is 30 m by 60 m.
:::

::: hint exr:ieq-reciprocal-sum
Use the mean inequality on each factor, and multiply the two results.
:::

::: solution exr:ieq-reciprocal-sum
By @thm:ieq-mean, $a + b \ge 2\sqrt{ab}$ and $\frac{1}{a} + \frac{1}{b} \ge \frac{2}{\sqrt{ab}}$. Both sides are positive, so the product is at least $4$. For three numbers, @thm:ieq-mean-three gives $a + b + c \ge 3\sqrt[3]{abc}$ and $\frac{1}{a} + \frac{1}{b} + \frac{1}{c} \ge \frac{3}{\sqrt[3]{abc}}$, and the product is at least 9. Equality holds exactly when the numbers are equal.
:::

::: hint exr:ieq-delta
Start with $d \le 1$, so that $|x + 3| < 7$, as in @ex:ieq-bound-square.
:::

::: solution exr:ieq-delta
Take $d = 0.001$. If $|x - 3| < 0.001$, then $|x + 3| \le |x - 3| + 6 < 6.001$, and $|x^2 - 9| < 0.001 \cdot 6.001 < 0.01$. For a target $t$, take $d$ to be the smaller of 1 and $\frac{t}{7}$. Then $|x + 3| < 7$ and $|x^2 - 9| < 7d \le t$.
:::

::: hint exr:ieq-least-box
With the side $x$ of the bottom and the height $h$, the card has the area $x^2 + 4xh$, and $h = \frac{32}{x^2}$. Split the second term into two equal halves.
:::

::: solution exr:ieq-least-box
The area is $S = x^2 + \frac{128}{x} = x^2 + \frac{64}{x} + \frac{64}{x} \ge 3\sqrt[3]{64^2} = 3 \cdot 16 = 48$. Equality needs $x^2 = \frac{64}{x}$, so $x = 4$ and $h = 2$. The box is 4 cm by 4 cm by 2 cm, and uses 48 cm$^2$ of card.
:::

::: hint exr:ieq-reciprocal-close
Write $\frac{1}{x} - \frac{1}{2}$ as one fraction, and find a lower bound for $x$.
:::

::: solution exr:ieq-reciprocal-close
From $|x - 2| < 1$ we get $1 < x < 3$, so $2x > 2$. Since $|x - 2| > 0$, dividing it by $2x$ instead of 2 makes it smaller:
$$ \left|\frac{1}{x} - \frac{1}{2}\right| = \frac{|2 - x|}{2x} < \frac{|x - 2|}{2}. $$
Without the condition $|x - 2| > 0$ the inequality fails at $x = 2$, where both sides are 0.
:::

::: hint exr:ieq-cauchy-five
For eight numbers, split them into two groups of four. For five numbers $a, \ldots, e$ with the average $m$, use the eight numbers $a, b, c, d, e, m, m, m$.
:::

::: solution exr:ieq-cauchy-five
For eight numbers, the average is the average of the averages of the two groups of four. By @prop:ieq-mean-four and @thm:ieq-mean,
$$ \frac{a_1 + \cdots + a_8}{8} \ge \frac{1}{2}\left(\sqrt[4]{a_1 \cdots a_4} + \sqrt[4]{a_5 \cdots a_8}\right) \ge \sqrt[8]{a_1 \cdots a_8}. $$
Now let $m$ be the average of $a$, $b$, $c$, $d$ and $e$, and let $m > 0$ (if $m = 0$, all five are 0). The eight numbers $a, b, c, d, e, m, m, m$ have the average $\frac{5m + 3m}{8} = m$. So $abcde\, m^3 \le m^8$, and $abcde \le m^5$. Equality holds exactly when all the numbers are equal.
:::

::: hint exr:ieq-two-products
Expand both sides and subtract. The difference is a square.
:::

::: solution exr:ieq-two-products
$(a^2 + b^2)(c^2 + d^2) - (ac + bd)^2 = a^2 d^2 - 2abcd + b^2 c^2 = (ad - bc)^2 \ge 0$. Equality holds exactly when $ad = bc$. With $c = d = 1$ we get $(a + b)^2 \le 2(a^2 + b^2)$. For positive $a$ and $b$, divide by 4 and take square roots: $\frac{a + b}{2} \le \sqrt{\frac{a^2 + b^2}{2}}$.
:::
