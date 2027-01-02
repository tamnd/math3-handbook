---
title: Indivisibles and quadratures
---

A quadrature finds the area of a figure as a sum of squares, or as a ratio to a known figure. Archimedes found the area of a segment of a parabola. In the 1630s and 1650s three authors found many such areas by new means. This section reads Cavalieri in 1635, Fermat in the Varia opera and Wallis in 1656.

## All the squares

Bonaventura Cavalieri printed his Geometria at Bologna in 1635. Theorem XXIV of Book II compares a parallelogram with the triangles that its diagonal cuts off [@cavalieri1635, p. 78]. On p. 79 he sets it up: "Sit parallelogrammum, AG, in eo ducta diameter, CE, regula vtcunq; latus, EG" [@cavalieri1635, p. 79]. Let $AG$ be a parallelogram, with the diagonal $CE$ drawn in it, and with any side, say $EG$, as the rule. Then he states the claim.

"Dico omnia quadrata, AG, esse tripla omnium quadratorum trianguli cuiusuis, AEC, siue, CEG." [@cavalieri1635, p. 79] In our English: I say that all the squares of $AG$ are three times all the squares of either triangle, $AEC$ or $CEG$.

The rule is a fixed direction. Cavalieri draws through the figure every line parallel to the rule. Each such line cuts the figure in a segment, and he takes the square on that segment. "All the squares" of the figure is the collection of these squares, one for each parallel line. Cavalieri treats such collections as magnitudes that have ratios, and he compares them. We call this way of comparing two figures through all their parallel sections the **method of indivisibles**.

The statement has a solid meaning. Stand each square up over its line, at right angles to the plane. The squares of the parallelogram then fill a prism, and those of the triangle fill a pyramid with the same base and height. So Theorem XXIV says that a pyramid is one third of the prism. S12 takes the same idea as a basic fact, the [[cavalieri-principle|principle of Cavalieri]] (@prop:cyl-cavalieri). It says that two solids whose sections at each height have equal areas have equal volumes.

In modern terms, let the parallelogram be a rectangle of width $a$ and height $b$. The section of the triangle at the distance $x$ from the vertex has the length $bx/a$. So the claim is
$$ \int_0^a \left(\frac{bx}{a}\right)^2 dx = \frac13 \int_0^a b^2 \, dx = \frac{ab^2}{3} . $$
A sum over $n$ equal steps shows the ratio without the integral. If the triangle has the sections $k$ for $k = 1, 2, \dots, n$ and the rectangle has $n$ sections of length $n$, the ratio of the squares is
$$ \frac{1^2 + 2^2 + \dots + n^2}{n \cdot n^2} = \frac{n(n+1)(2n+1)}{6n^3} = \frac13 + \frac{1}{2n} + \frac{1}{6n^2} . $$ {#eq:ancl-square-sums}
For $n = 10$, $100$ and $1000$ this is $0.385$, $0.33835$ and $0.3338335$, and the tests of `examples/F12/calculus` compute these fractions exactly. The ratio tends to $1/3$, but it is never $1/3$. Cavalieri's "all the squares" is not this limit. It is a collection of squares, one for each line, and the pages that we opened give no count of the lines. The modern integral replaces the collection by a limit of sums.

## Fermat's geometric division

Fermat's work on quadratures in the Varia opera starts from one theorem on series [@fermat1679, p. 44]. "Theorema hoc est: Datâ quavis proportione geometricâ cujus termini decrescant in infinitum" [@fermat1679, p. 44]. It goes on: "est ut differentia terminorum progressionem constituentium, ad minorem terminum, ita maximus progressionis terminus ad reliquos omnes in infinitum sumptos" [@fermat1679, p. 44]. In our English: take any geometric progression whose terms decrease without end. As the difference of two neighbor terms is to the smaller one, so the largest term is to all the others together.

In modern form, let the terms be $a, ar, ar^2, \dots$ with $0 < r < 1$. The theorem says $(a - ar) : ar = a : (ar + ar^2 + \dots)$. This is the [[geometric-series|geometric series]], $ar + ar^2 + \dots = ar/(1 - r)$.

Fermat uses it to square a parabola. Let a semiparabola have the diameter $CB$, with the vertex $C$, and the half base $AB$. He takes points $B, E, N, M, \dots$ on the diameter, with $BC, EC, NC, MC, \dots$ in continued proportion [@fermat1679, p. 47]. Over each piece of the diameter he draws a parallelogram up to the curve. These parallelograms are again in continued proportion, so the theorem of p. 44 adds them all. He then treats the small pieces of the diameter as equal, "propter adæqualitatem & sectiones minutissimas", because of the adequality and the smallest sections [@fermat1679, p. 47]. The result is "Ergo parallelogrammum BD, ad figuram est ut 3. ad 2." [@fermat1679, p. 48]. So the parallelogram $BD$ is to the semiparabola as 3 to 2. He adds that this ratio agrees with the quadrature of the parabola by Archimedes [@fermat1679, p. 48].

In our terms, Fermat's parabola is $y = c\sqrt{x}$, with $x$ measured from the vertex along the diameter. He finds $\int_0^a c\sqrt{x}\,dx = \tfrac23 \, a \cdot c\sqrt{a}$. His method works for every power, and @fig:ancl-fermat-steps shows it for $y = x^2$.

::: figure fig:ancl-fermat-steps {fig=f12-ancl-fermat-steps width=0.8}
Fermat's geometric division for $y = x^2$ on $[0, 1]$ with the ratio $r = 0.7$. The points are $1, 0.7, 0.49, \dots$, and over each piece $[r^{k+1}, r^k]$ stands a rectangle with the height of the curve at the right end. The rectangles add up to $1/(1 + r + r^2) = 0.45662$. As $r$ tends to 1, the sum tends to $1/3$.
:::

::: theorem thm:ancl-fermat-quadrature (Fermat's quadrature of the powers) {lean="none: the statement is a standard integral, and the proof here is by Fermat's division, which Mathlib does not have"}
Let $n \ge 0$ be a real number, let $a > 0$, and let $0 < r < 1$. Over the points $a, ar, ar^2, \dots$ put the rectangles with the heights $(ar^k)^n$ on the pieces $[ar^{k+1}, ar^k]$. Their total area is
$$ U(r) = \sum_{k=0}^{\infty} (ar^k)^n \,(ar^k - ar^{k+1}) = a^{n+1} \, \frac{1 - r}{1 - r^{n+1}} . $$
As $r$ tends to 1 from below, $U(r)$ tends to $a^{n+1}/(n+1)$, and
$$ \int_0^a x^n \, dx = \frac{a^{n+1}}{n+1} . $$ {#eq:ancl-power-area}
:::

::: proof
The plan is to add the rectangles by the geometric series, to trap the integral between two such sums, and to let $r$ tend to 1.

The $k$-th rectangle has the area $a^n r^{kn} \cdot a r^k (1 - r) = a^{n+1} (1 - r) \left(r^{n+1}\right)^k$. Since $0 < r^{n+1} < 1$, the geometric series gives
$$ U(r) = a^{n+1} (1 - r) \sum_{k=0}^{\infty} \left(r^{n+1}\right)^k = a^{n+1} \, \frac{1 - r}{1 - r^{n+1}} . $$
Put the height at the left end instead. The $k$-th rectangle then has the height $(ar^{k+1})^n = r^n (ar^k)^n$, so the total is $L(r) = r^n U(r)$.

The function $f(x) = x^n$ is continuous on $[0, a]$ and does not decrease. So it has a [[riemann-integral|Riemann integral]] on $[0, a]$, and on each piece
$$ (ar^{k+1})^n (ar^k - ar^{k+1}) \le \int_{ar^{k+1}}^{ar^k} x^n \, dx \le (ar^k)^n (ar^k - ar^{k+1}) . $$
Add these for $k = 0, 1, \dots, N - 1$. The middle terms add up to the integral over $[ar^N, a]$. The integral over $[0, ar^N]$ lies between 0 and $a^n \cdot ar^N$, which tends to 0 as $N$ grows. So, as $N \to \infty$, we get
$$ L(r) \le \int_0^a x^n \, dx \le U(r) . $$
Now let $r$ tend to 1 from below. We have
$$ \frac{1 - r^{n+1}}{1 - r} = \frac{g(1) - g(r)}{1 - r} , \qquad g(t) = t^{n+1} , $$
and this tends to $g^{\prime}(1) = n + 1$, by the definition of the [[derivative]]. So $U(r)$ tends to $a^{n+1}/(n+1)$. Since $r^n \to 1$, the lower sum $L(r)$ tends to the same number. The integral lies between the two for every $r$, so it equals $a^{n+1}/(n+1)$.
:::

The result agrees with the fundamental theorem (@thm:ftc-second), since $x^{n+1}/(n+1)$ is an [[antiderivative|antiderivative]] of $x^n$. Fermat has no derivative to take the last limit. For a fraction $n = p/q$ he needs none. Put $r = s^q$. Then
$$ \frac{1 - r}{1 - r^{n+1}} = \frac{1 - s^q}{1 - s^{p+q}} = \frac{1 + s + \dots + s^{q-1}}{1 + s + \dots + s^{p+q-1}} , $$
and at $s = 1$ this is $q/(p+q) = 1/(n+1)$. Fermat's mean proportionals between $BC$ and $EC$ play the part of the powers of $s$ [@fermat1679, p. 47]. For the semiparabola, $n = 1/2$ and $q = 2$. The ratio of the parallelogram $BD$ to the sum of the rectangles is then $(1 - s^3) : (1 - s^2)$, which tends to $3 : 2$.

The package adds Fermat's rectangles one by one.

```go file=examples/F12/calculus/calculus.go region=fermat
sum, x := 0.0, a
for j := 0; j < m; j++ {
    w := x - r*x              // the width x - rx of the strip [rx, x]
    sum += w * math.Pow(x, k) // the height x^k at its right end
    x *= r                    // the next point to the left
}
return sum
```

With 20000 rectangles for $y = x^2$ on $[0, 1]$, the tests get $1/(1 + r + r^2)$ to twelve places, for $r = 0.5$, $0.9$ and $0.99$. For $r = 0.5$ the sum is $4/7$, and for $r = 0.9$ it is $100/271$. The closed form $U(r)$ with $r = 0.99999$ gives $0.4$ for $n = 3/2$, and the ratio $1.5$ of the semiparabola, to five places.

## What the restatement loses

Fermat's sum of infinitely many rectangles is a true sum, by the theorem of p. 44. His last step is not. He sets the small pieces equal "propter adæqualitatem", in the same way as he deletes $E$ in the method of maxima (@sec:ancl-fermat). The proof above replaces this step by two bounds and a limit. Fermat also squares only one figure at a time. He does not speak of a function $x^n$ or of a number $n$ that can vary.

## Wallis and the circle

John Wallis printed his Arithmetica infinitorum at Oxford in 1656. We opened it in the volume of his Operum mathematicorum of the same year [@wallis1656]. Wallis studies ratios of sums such as @eq:ancl-square-sums, and he extends them from whole powers to fractions by interpolation. His aim is the circle.

The index at the end of the book states the aim under Prop. 168: "Circulus ad Quadratum Diametri, ut 1 ad quantitatem nota □" [@wallis1656]. The circle is to the square on its diameter as 1 to the quantity marked □. So in our terms □ $= 4/\pi$. The same index names Prop. 191 "Quantitatis □, in numeris absolutis quam proxime designatio" [@wallis1656]. This is the statement of □ in plain numbers, as closely as possible.

On p. 179 Wallis gives two bounds for □ [@wallis1656, p. 179]. For six steps, put
$$ Q = \frac{3 \cdot 3 \cdot 5 \cdot 5 \cdots 13 \cdot 13}{2 \cdot 4 \cdot 4 \cdot 6 \cdot 6 \cdots 12 \cdot 12 \cdot 14} . $$
Then his bounds are
$$ Q \sqrt{1 + \tfrac{1}{14}} \;<\; \square \;<\; Q \sqrt{1 + \tfrac{1}{13}} . $$
The text then says how to go on. The numerator multiplies the odd "numeros impares 3, 5, 7, &c. bis positos", each put twice [@wallis1656, p. 179]. In the denominator, each even number from 2 to 14 comes twice, except the first and the last.

For $n$ steps, let
$$ P_n = \frac{3 \cdot 3 \cdot 5 \cdot 5 \cdots (2n+1)(2n+1)}{2 \cdot 4 \cdot 4 \cdot 6 \cdot 6 \cdots (2n)(2n) \cdot (2n+2)} = \prod_{k=1}^{n} \frac{(2k+1)^2}{2k\,(2k+2)} . $$
Wallis's bounds are $P_n \sqrt{1 + \frac{1}{2n+2}} < \square < P_n \sqrt{1 + \frac{1}{2n+1}}$. For $n = 6$ the package gives $1.27172826$ and $1.27498493$, and $4/\pi = 1.2732395$ lies between them. It checks the two bounds for $n = 1$ to $30$. We do not prove the bounds here.

The limit of $P_n$ is a theorem of N1. Let $W_n = \prod_{k=1}^{n} \frac{(2k)^2}{(2k-1)(2k+1)}$ be the partial product of Wallis's product (@thm:wallis-product), which tends to $\pi/2$. Write out both products and cancel. This gives
$$ \frac{1}{P_n} = W_n \cdot \frac{n + 1}{2n + 1} , $$
so $1/P_n$ tends to $\frac{\pi}{2} \cdot \frac12 = \frac{\pi}{4}$, and $P_n$ tends to $4/\pi$. The bounds of p. 179 are thus the partial products of Wallis's product, with a correction by a square root. The package computes $W_n$.

```go file=examples/F12/calculus/calculus.go region=wallis
p := 1.0
for k := 1; k <= n; k++ {
    e := float64(2 * k)
    p *= e * e / ((e - 1) * (e + 1)) // (2k)^2 / ((2k - 1)(2k + 1))
}
return p
```

For $n = 10$ it gives $W_{10} = 1.5338519$, against $\pi/2 = 1.5707963$. The product converges slowly, and the error of $W_n$ is about $\pi/(8n)$. The square roots of Wallis make his bounds much closer than the plain product.

::: check chk:ancl-quadrature

1. Use @eq:ancl-square-sums to find the smallest $n$ for which the ratio of the squares is within $0.001$ of $1/3$.
2. Compute Fermat's sum $U(r)$ for $y = x$ on $[0, 1]$, and check that it tends to $1/2$.
3. Compute $P_1$ and Wallis's two bounds for $n = 1$. Is $4/\pi$ between them?
:::
