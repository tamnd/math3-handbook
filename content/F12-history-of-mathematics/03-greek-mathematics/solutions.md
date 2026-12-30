---
title: Solutions
---

## Check yourself

::: answer chk:eucl-opening

1. $41^2 = 1681$ and $2 \cdot 29^2 = 1682$, so the difference is $-1$. A side and a diagonal need $d^2 = 2s^2$ exactly, and here it fails by 1. So 29 and 41 are only near to a side and a diagonal.
2. If $m$ and $n$ are both even, replace $u$ by $2u$, and $n$ becomes $n/2$. A positive whole number cannot be halved forever, so after some steps $m$ and $n$ are not both even.
3. The step $m^2 u^2 = 2n^2 u^2$, that is $d^2 = 2s^2$. It applies I.47 to the right triangle with two sides of the square as legs and the diagonal as hypotenuse.
:::

::: answer chk:eucl-elements

1. S16: through a point outside a line there is at most one parallel to it. Euclid: if a line falls on two lines and makes the interior angles on one side less than two right angles, the two lines meet on that side. The fifth postulate speaks of angles.
2. Theon says that he proved a part of VI.33 in his edition. A manuscript with this part comes from Theon's edition. Vat. 190 lacks it, so it comes from an older edition.
3. Euclid's text, Theon's edition of the fourth century, manuscript P and the manuscripts of Theon's edition, Peyrard's edition, Heiberg's Greek text and Heath's English. Notes of copyists can enter at each copy.
:::

::: answer chk:eucl-incommensurable

1. With $m = 7$ and $n = 5$, the new side is $m - n = 2$ and the new diagonal is $2n - m = 3$. The proof needs 7 to be the diagonal of the square of side 5, that is $49 = 50$, which is false. So 5 and 7 are not a side and a diagonal.
2. The diagonal is longer than the side and shorter than two sides, so $s < d < 2s$. With $d = mu$ and $s = nu$ this gives $n < m < 2n$.
3. $\sqrt 8 = 2\sqrt 2$. So $2 : \sqrt 8$ is $1 : \sqrt 2$, and 2 and $\sqrt 8$ are incommensurable. But $\sqrt 8 = 2 \cdot \sqrt 2$, so $\sqrt 2$ measures $\sqrt 8$, and they are commensurable.
:::

::: answer chk:eucl-anthyphairesis

1. $12 = 2 \cdot 5 + 2$, $5 = 2 \cdot 2 + 1$ and $2 = 2 \cdot 1$. The list is $2, 2, 2$, and the last rest is 1.
2. $(\sqrt 2 - 1)^2 = 2 - 2\sqrt 2 + 1 = 3 - 2\sqrt 2$, and $1 - 2(\sqrt 2 - 1) = 3 - 2\sqrt 2$.
3. From $a_6 = 70$ and $d_6 = 99$ we get $a_7 = 169$ and $d_7 = 239$. Then $239^2 - 2 \cdot 169^2 = 57121 - 57122 = -1$.
:::

::: answer chk:eucl-eudoxus

1. With $n = m = 1$, the condition says that $a > b$ if and only if $c > d$.
2. $7/5$ is in $L(a, b)$ when $7b < 5a$, that is $7/5 < \sqrt 2$. This holds, since $49/25 < 2$. But $9/4 > 2$, so $3/2 > \sqrt 2$, and $3/2$ is not in $L(a, b)$.
3. Its numerator $km$ and denominator $kn + 1$ are whole numbers at least 1.
:::

::: answer chk:eucl-geometric-algebra

1. Here $a = 6$, so $CB = 3$ and $CD^2 = 9 - 5 = 4$, $CD = 2$. The roots are $3 + 2 = 5$ and $3 - 2 = 1$.
2. $c = a/2 = 2$. Then $CD = 0$, so $D = C$, and the rectangle is the square on half the line.
3. The division of the product of two quantities by a third.
:::

::: answer chk:eucl-exhaustion

1. $a_n = 3^{-n}$, and $3^4 = 81 < 100 < 243 = 3^5$, so the least $n$ is 5. The proof takes $n$ with $n/100 > 1$, so $n = 101$.
2. The inscribed square has side $r\sqrt 2$, so $P_1(r) = 2r^2 = r^2 P_1(1)$.
3. In both cases: the contradiction is $P_k(r) > C(r)$, against $P_k(r) < C(r)$.
:::

::: answer chk:eucl-numbers

1. $496 = 2^4 \cdot 31$. The proper divisors are $1, 2, 4, 8, 16, 31, 62, 124, 248$, and $31 + 465 = 496$.
2. The least number that 2, 3 and 7 measure is 42, so $EF = 43$. It is prime.
3. For $n = 1$ we get $p = 1$, which is not prime, so the hypothesis never holds. The bound $n \ge 2$ makes this plain.
:::

::: answer chk:eucl-problems

1. $x^3 = 8$, so $x = 2$ and $y = 4$. The means are 2 and 4, and $1 : 2 = 2 : 4 = 4 : 8$.
2. $r^2/2 = 2$.
3. At the origin $x = 0$, and $a : 0$ is no ratio. The means must be magnitudes, so $x > 0$.
:::

## Exercises

::: solution exr:eucl-21-13
$21 = 1 \cdot 13 + 8$, $13 = 1 \cdot 8 + 5$, $8 = 1 \cdot 5 + 3$, $5 = 1 \cdot 3 + 2$, $3 = 1 \cdot 2 + 1$ and $2 = 2 \cdot 1$. The list is $1, 1, 1, 1, 1, 2$, and the last rest is 1.
:::

::: solution exr:eucl-golden
Since $1 < g < 2$, the first step gives $g = 1 \cdot 1 + (g - 1)$. From $g^2 = g + 1$ we get $g(g - 1) = 1$, so the next pair $1, g - 1$ is the pair $g, 1$ divided by $g$. So every step repeats the first one with all lengths divided by $g$. Each quotient is 1, and each rest is positive, so the process never ends.
:::

::: solution exr:eucl-sd-numbers
From $a_1 = d_1 = 1$ the rule gives $(2, 3)$, $(5, 7)$, $(12, 17)$, $(29, 41)$ and $(70, 99)$. Then $49 - 50 = -1$, $289 - 288 = 1$, $1681 - 1682 = -1$ and $9801 - 9800 = 1$.
:::

::: solution exr:eucl-ii5-identity
$(a + b)(a - b) + b^2 = a^2 - b^2 + b^2 = a^2$. With $D$ between $C$ and $B$, $AD = AC + CD = a + b$ and $DB = CB - CD = a - b$. So II.5 says $AD \cdot DB + CD^2 = CB^2$.
:::

::: solution exr:eucl-perfect-numbers
For $n = 2, 3, 5, 7$ the numbers $2^n - 1 = 3, 7, 31, 127$ are prime. So $2 \cdot 3 = 6$, $4 \cdot 7 = 28$, $16 \cdot 31 = 496$ and $64 \cdot 127 = 8128$ are perfect. Next, $23 \cdot 89 = 2047$. The divisors of $N = 2^{10} \cdot 23 \cdot 89 = 2096128$ have the sum $2047 \cdot 24 \cdot 90 = 4421520$. This is not $2N = 4192256$, so $N$ is not perfect.
:::

::: solution exr:eucl-root-n
Suppose $\sqrt n = p/q$ with whole numbers $p, q$. Then $n q^2 = p^2$. In the factorization of $p^2$ and of $q^2$ each prime has an even exponent. So each prime has an even exponent in $n$, and $n$ is a square. The numbers from 2 to 17 that are not squares are $2, 3, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 17$, so their roots are irrational.
:::

::: solution exr:eucl-sharper
$$ \frac{d_n}{a_n} - \sqrt 2 = \frac{d_n^2 - 2a_n^2}{a_n (d_n + a_n \sqrt 2)} = \frac{(-1)^n}{a_n (d_n + a_n \sqrt 2)}. $$
Since $d_n \ge 1$ and $\sqrt 2 > 1$, the denominator is greater than $a_n^2$. So $|d_n/a_n - \sqrt 2| < 1/a_n^2$.
:::

::: solution exr:eucl-last-rest
Write $r_{-1} = a$, $r_0 = b$ and $r_{i-1} = q_{i+1} r_i + r_{i+1}$, and let $r_k$ be the last rest, so that $r_k$ measures $r_{k-1}$. If $r_k$ measures $r_i$ and $r_{i+1}$, it measures $r_{i-1}$. Going back, it measures $b$ and $a$. If $c$ measures $a$ and $b$, then it measures $r_1 = a - q_1 b$, and going forward it measures $r_k$. So $r_k$ is the greatest common divisor. @thm:euclid-algorithm has the same proof.
:::

::: solution exr:eucl-ratio-tests
For $2 : 1$ and $6 : 3$: $n \cdot 6 = 3(2n)$ and $m \cdot 3 = 3m$, so $6n$ is greater than, equal to or less than $3m$ exactly when $2n$ is so compared with $m$.

Suppose that $s : d = m : n$ for numbers $m, n$. Use the multiple $n$ for $s$ and $m$, and the multiple $m$ for $d$ and $n$. Since $nm = mn$, Definition 5 gives $ns = md$. Divide $s$ into $m$ equal parts (VI.9). One part measures $s$ $m$ times and $d$ $n$ times. This contradicts @thm:eucl-side-diagonal.
:::

::: solution exr:eucl-ii5-solution
Let $C$ be the midpoint of $AB$, so $CB = a/2$. Draw a right triangle with hypotenuse $a/2$ and leg $c$, and let $CD$ be its other leg, so $CD^2 = a^2/4 - c^2$. II.5 gives $AD \cdot DB = CB^2 - CD^2 = c^2$. So $x = a/2 + CD$ and $x = a/2 - CD$ are the roots. A leg is shorter than the hypotenuse, so the triangle exists only for $c \le a/2$. For $c > a/2$ the roots are not real.
:::

::: solution exr:eucl-halves
Now $2a_{k+1} = a_k$, so $2^n a_n = a_0$ for every $n$. Take $n \ge 1$ with $ne > a_0$. Then $2^n e > ne > a_0 = 2^n a_n$, so $e > a_n$.
:::

::: solution exr:eucl-hyperbola
For $x > 0$ the hyperbola gives $y = ab/x$. Then $y^2 = bx$ becomes $a^2 b^2/x^2 = bx$, that is $x^3 = a^2 b$. By @thm:reals-nth-root there is exactly one such $x > 0$. Put $y = ab/x$. Then $y^2 = a^2 b^2 x/x^3 = bx$, so the point lies on both curves. Also $ay = a^2 b/x = x^2$, so $a : x = x : y$, and $y^2 = bx$ gives $x : y = y : b$.
:::

::: solution exr:eucl-def5-equivalence
The relation holds when, for all $m, n$, the comparison of $na$ with $mb$ has the same result as that of $nc$ with $md$. "The same result" is reflexive, symmetric and transitive, so the relation is an equivalence.

For positive reals, $na > mb$ means $a/b > m/n$. If $a/b = c/d$, the two comparisons agree for all $m, n$. If $a/b < c/d$, choose a rational $m/n$ with $a/b < m/n < c/d$. Then $na < mb$ but $nc > md$, so the ratios are not equal in the sense of Definition 5. If $a/b > c/d$, the same argument with the two ratios exchanged gives $m, n$ with $na > mb$ but $nc < md$.
:::

::: solution exr:eucl-pentagon
Let $ABCDE$ be a regular pentagon with side $s$ and diagonal $d$. Each angle is 108 degrees, so the triangle $ABC$ has the angles 36, 36 and 108 degrees. Let the diagonals $AC$ and $BD$ meet at $P$. In the triangle $CDP$ the angle at $C$ is $108 - 36 = 72$ degrees and the angle at $D$ is 36 degrees, so the angle at $P$ is 72 degrees and $DP = DC = s$. So $BP = d - s$. The triangle $BCP$ has the angles 36, 36 and 108 degrees, so $CP = BP = d - s$, and it is similar to $ABC$. Hence $d : s = s : (d - s)$.

So $s$ and $d - s$ are the diagonal and the side of a smaller regular pentagon. The anthyphairesis of $d$ and $s$ starts with $d = 1 \cdot s + (d - s)$, and $d - s < s$ since $d < 2s$. The next pair $s, d - s$ has the ratio of the first pair, so the process repeats with smaller pentagons and never ends. By @prop:eucl-x2, $d$ and $s$ are incommensurable.
:::

::: solution exr:eucl-theodorus
One proof works with odd and even, and a remainder on division by 8. Write $n = 4^j m$ with $4$ not dividing $m$; then $\sqrt n$ is rational exactly when $\sqrt m$ is. Suppose $m q^2 = p^2$ with $p, q$ not both even. If $m = 2 \cdot$ odd, then $p$ is even, then $q$ is even, which is impossible. If $m$ is odd, then $p$ and $q$ are odd, so $p^2$ and $q^2$ leave the remainder 1 on division by 8, and $m$ leaves the remainder 1.

For the non-square $n$ from 2 to 15, $m$ is 2, 3, 5, 6, 7, 10, 11, 13, 14 or 15. None of the odd ones leaves the remainder 1, so the proof works. For $n = 17$, $m = 17 = 2 \cdot 8 + 1$, and the proof gives no contradiction.

This is only a hypothesis. Plato reports no proof, and he does not say whether 17 was the last case shown or the first case left open. Other proofs, such as the one by anthyphairesis that Zeuthen proposed, also fit the text. Heath objects to some proofs by odd and even that they are too easy to explain a halt at 17.
:::
