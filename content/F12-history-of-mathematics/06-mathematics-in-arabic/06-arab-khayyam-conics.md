---
title: Cubics from conic sections
---

Khayyam solves each of the cubic kinds of Section 6.5 with two conic sections. The lines that fix the curves come from the coefficients, and one coordinate of a common point is the root. He needs only the first two books of the Conics of Apollonius [@woepcke1851, pp. 7-9], which reached him in Arabic (@sec:arch-transmission).

::: definition def:arab-khayyam-construction (Khayyam's construction of a cubic) {lean="none: the name of a method of construction, not a mathematical object"}
**Khayyam's construction of a cubic** finds a positive root of a cubic kind as a length in a figure. It builds two conic sections from lines made from the coefficients, takes a point where they meet, and drops perpendiculars from that point. One perpendicular, or the segment it cuts off, is the root.
:::

## The first kind: a cube and roots equal a number

The first of the six new trinomials is $x^3 + bx = c$ [@woepcke1851, p. 32]. Its construction runs as follows [@woepcke1851, pp. 32-33]. Let $AB$ be the side of a square equal to the number of roots, so $AB^2 = b$. Let $BC$ be perpendicular to $AB$, with the solid on the base $AB^2$ and the height $BC$ equal to the number, so $AB^2 \cdot BC = c$. Extend $AB$ beyond $B$ to $Z$. Draw the parabola with vertex $B$, axis $BZ$ and parameter $AB$, and draw a half circle on $BC$. Let $D$ be the point where they meet, and drop the perpendiculars $DZ$ to $BZ$ and $DE$ to $BC$. Then $BE$ is the root.

The parameter is the [[latus-rectum|latus rectum]] of Chapter 4, the $\ell$ of the symptom @eq:arch-symptom. The scan of Woepcke's book that we opened lacks the plate with this figure, so @fig:arab-conics follows the text. It draws the example $x^3 + 6x = 20$, the third row of the table at the start of this volume.

::: figure fig:arab-conics {fig=f12-arab-conics width=0.5}
Khayyam's construction for $x^3 + 6x = 20$. Here $AB = \sqrt6$ and $BC = \frac{10}{3}$. The parabola with vertex $B$ and parameter $AB$ meets the half circle on $BC$ at $D$, and $BE = 2$ is the root. After the text of [@woepcke1851, pp. 32-34].
:::

Put $B$ at the origin, $BC$ on the first axis and $BZ$ on the second. With $p = AB = \sqrt b$ and $q = BC = c/b$, the parabola is $x^2 = py$ and the circle on $BC$ is $x^2 + y^2 = qx$.

::: theorem thm:arab-khayyam (Khayyam's first construction) {lean="none: the statement is about two curves in coordinates, and the text reduces it to one cubic in a few lines"}
Let $b, c > 0$, and put $p = \sqrt b$ and $q = c/b$. The parabola $x^2 = py$ and the circle $x^2 + y^2 = qx$ meet in exactly one point $D = (x_0, y_0)$ with $x_0 > 0$. The number $x_0$ is the one positive root of $x^3 + bx = c$, and $0 < x_0 < q$.
:::

::: proof
Let $(x, y)$ be a common point with $x \ne 0$. The parabola gives $y = x^2/p$, so the circle gives $x^2 + x^4/p^2 = qx$. Multiply by $p^2/x$, and use $p^2 = b$ and $p^2 q = c$:
$$ x^3 + bx = c . $$ {#eq:arab-khayyam}
Conversely, let $x_0 > 0$ satisfy @eq:arab-khayyam and put $y_0 = x_0^2/p$. Then $D$ is on the parabola, and $x_0^2 + y_0^2 = x_0 (bx_0 + x_0^3)/b = x_0 c/b = qx_0$. So $D$ is on the circle too.

It remains to show that @eq:arab-khayyam has exactly one positive root. Put $f(x) = x^3 + bx - c$. If $0 < u < v$, then $u^3 < v^3$ and $bu < bv$, so $f(u) < f(v)$. So $f$ has at most one root. Since $f(0) = -c < 0$ and $f(q) = q^3 > 0$, the intermediate value theorem (@thm:intermediate-value) gives a root in $(0, q)$.
:::

Khayyam's proof uses proportions in place of coordinates [@woepcke1851, pp. 33-34]. Since $D$ is on the parabola, $DZ^2 = AB \cdot BZ$, and $DZ = BE$ and $BZ = ED$. So $AB : BE = BE : ED$. Since $D$ is on the circle on $BC$, $ED^2 = BE \cdot EC$, which is the power of $E$ in @prop:rax-power. So $BE : ED = ED : EC$. Then the four lines $AB$, $BE$, $ED$ and $EC$ are in continued proportion, and
$$ BE^3 = AB^2 \cdot EC . $$
Add the solid $AB^2 \cdot EB$ to both sides. Since $EC + EB = BC$, this gives $BE^3 + AB^2 \cdot BE = AB^2 \cdot BC$, that is, $BE^3 + b \cdot BE = c$. Khayyam ends: "Cette espèce ne présente ni variété de cas, ni problèmes impossibles" [@woepcke1851, p. 34]. This kind has no variety of cases and no impossible problems, as the theorem says.

For $x^3 + 6x = 20$ we have $p = \sqrt 6$ and $q = \frac{10}{3}$. The point is $D = (2, 4/\sqrt6) \approx (2, 1.633)$, and $8 + 12 = 20$. The program in examples/F12/arabic finds $D$ by halving the interval $(0, q)$ of the proof. It returns $x = 2$ with an error below $10^{-12}$.

```go file=examples/F12/arabic/arabic.go region=khayyam
f := func(t float64) float64 { return t*t*t + p*p*t - p*p*q }
lo, hi := 0.0, q // f(0) < 0 < f(q)
for i := 0; i < 200 && hi-lo > 1e-16*q; i++ {
    mid := (lo + hi) / 2
    if f(mid) < 0 {
        lo = mid
    } else {
        hi = mid
    }
}
x = (lo + hi) / 2
return x, x * x / p // D lies on the parabola x^2 = py
```

The construction gives a length, not a number. To get the digits of a root, one must still measure the figure or compute as the program does.

## The second kind: a cube and a number equal roots

The second trinomial is $x^3 + c = bx$ [@woepcke1851, p. 34]. Again $AB^2 = b$ and $AB^2 \cdot BC = c$. The [[parabola|parabola]] has vertex $B$ and parameter $AB$. The second curve is a [[hyperbola|hyperbola]] with vertex $C$ and axis along $BC$, whose parameter and transverse axis both equal $BC$ [@woepcke1851, p. 35]. For it Khayyam cites the first book of the Conics by number of proposition.

In the coordinates above the hyperbola is $y^2 = x(x - q)$. Measured from its vertex $C$, with $x = q + X$, this is $y^2 = qX + X^2$. It is the symptom @eq:arch-symptom with $\ell = q$ and the coefficient of $X^2$ equal to 1.

::: proposition prop:arab-khayyam-second (Khayyam's second construction) {lean="none: two curves in coordinates, and the text reduces the statement to one cubic in three lines"}
Let $b, c > 0$, and put $p = \sqrt b$ and $q = c/b$. The positive roots of $x^3 + c = bx$ are the numbers $x$ with $x > 0$ such that $(x, x^2/p)$ lies on the hyperbola $y^2 = x(x - q)$.
:::

::: proof
For $x > 0$ and $y = x^2/p$, the equation $y^2 = x(x - q)$ reads $x^4/b = x^2 - qx$. Multiply by $b/x$ to get $x^3 = bx - c$, which is $x^3 + c = bx$.
:::

Here the two curves need not meet. Khayyam says: "Si elles ne se rencontrent pas, le problème est impossible" [@woepcke1851, p. 35]. If they do not meet, the problem is impossible. If they meet, they touch at one point or cut at two. He concludes [@woepcke1851, p. 36]:

> Il est évident que cette espèce comprend différents cas, et que certains, parmi les problèmes qui dépendent de cette espèce, sont impossibles.

That is, this kind has different cases, and some of its problems are impossible. Woepcke judges that Khayyam counts the positive roots of each kind correctly, apart from two errors [@woepcke1851, p. xvi]. But he does not turn the touching of the curves into a condition on the coefficients. He sometimes separates cases. Of the exact condition Woepcke says, "C'est ce qu'il ne fait réellement pas" [@woepcke1851, p. xvii]. Section 6.7 gives that condition.

::: check chk:arab-khayyam-conics

1. Find $p$, $q$ and the point $D$ of @thm:arab-khayyam for $x^3 + 3x = 14$.
2. For $x^3 + 11 = 12x$, check that the root $x = 1$ gives a point of the hyperbola of @prop:arab-khayyam-second.
3. Why does the half circle on $BC$ contain no point with $x > q$?
:::
