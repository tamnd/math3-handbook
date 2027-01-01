---
title: Al-Kashi and the circumference
---

Jamshid al-Kashi's treatise on the circumference of the circle has a colophon dated to July 1424 (Section 6.2). Our source for its content is Hogendijk's study of 2007. We did not open the Arabic text. Al-Kashi asks that the circumference of a circle of radius 600,000 earth radii be exact to the breadth of a hair [@hogendijk2007, p. 192]. For this he uses regular polygons with $3 \cdot 2^{28}$ sides.

## Doubling the polygons

Al-Kashi takes a circle of radius 60, so the diameter is 120. For the regular $n$-gon inscribed in it, let $k_n$ be the chord of the rest of the half circle, so $k_n = 120 \cos(180^\circ/n)$. Then $k_3 = 60$, and [@hogendijk2007, p. 193]
$$ k_{2n} = \sqrt{60\,(120 + k_n)} . $$ {#eq:arab-kashi-double}
This follows from $1 + \cos\theta = 2\cos^2(\theta/2)$, which gives $60(120 + k_n) = 120^2 \cos^2(90^\circ/n)$. He computes each root to twenty places in base sixty, and he writes the digits in abjad numerals, with letters of the alphabet [@hogendijk2007, p. 193]. The side of the $n$-gon and $k_n$ are the legs of a right triangle on the diameter. So the inner perimeter, the perimeter of the inscribed polygon, is $n\sqrt{120^2 - k_n^2}$ [@hogendijk2007, p. 194]. Archimedes stopped at 96 sides (@sec:arch-circle).

## How many sides are enough

::: proposition prop:arab-kashi-error (The error of the inner polygon) {lean="none: two inequalities for the sine of one real number, which the text proves from the sign of a derivative"}
For every integer $n \ge 2$,
$$ 0 < \pi - n \sin\frac{\pi}{n} < \frac{\pi^3}{6n^2} . $$
:::

::: proof
Let $0 < t \le \pi/2$. The function $t - \sin t$ has the derivative $1 - \cos t > 0$ on this interval and is $0$ at $t = 0$. So $\sin t < t$ by @prop:derivative-sign-monotone. Next, $h(t) = \cos t - 1 + t^2/2$ has $h(0) = 0$ and $h'(t) = t - \sin t > 0$, so $h(t) > 0$. Then $g(t) = \sin t - t + t^3/6$ has $g(0) = 0$ and $g'(t) = h(t) > 0$, so $\sin t > t - t^3/6$. Put $t = \pi/n$ and multiply $t - t^3/6 < \sin t < t$ by $n$.
:::

The inner perimeter in a circle of radius 1 is $2n\sin(\pi/n)$, so it falls short of $2\pi$ by less than $\pi^3/(3n^2)$. For $n = 3 \cdot 2^{28} = 805{,}306{,}368$ this bound is $1.59 \cdot 10^{-17}$. One unit of the ninth place in base sixty is $60^{-9} \approx 9.92 \cdot 10^{-17}$. The Go program gives $\pi - n\sin(\pi/n) = 7.968491 \cdot 10^{-18}$, and the bound $\pi^3/(6n^2)$ agrees with it in the first sixteen digits. @fig:arab-kashi shows the error after each doubling.

::: figure fig:arab-kashi {fig=f12-arab-kashi width=0.6}
The error $\pi - n\sin(\pi/n)$ for $n = 6 \cdot 2^k$, $k = 0, \dots, 27$, on a logarithmic scale, with the bound of @prop:arab-kashi-error. Archimedes stops at $k = 4$, and al-Kashi goes to $k = 27$.
:::

## The result

Al-Kashi finds the bounds [@hogendijk2007, p. 195]
$$ 6;16,59,28,1,34,51,46,14,49,45 < 2\pi < 6;16,59,28,1,34,51,46,14,50,15 . $$
Al-Kashi first found 46 as the last place of the lower bound, and he corrected it to 45. He takes $6;16,59,28,1,34,51,46,14,50$ as the value, and he converts it to the decimal fraction $6.28318\,53071\,79586\,5$ [@hogendijk2007, p. 195].

The program recomputes both perimeters of the $3 \cdot 2^{28}$-gon with numbers of 320 bits. It doubles from the hexagon, which is @eq:arab-kashi-double with $c = k_n/60$.

```go file=examples/F12/arabic/arabic.go region=polygon
for i := 0; i < k; i++ {
    c = newF().Sqrt(newF().Add(two, c)) // c' = sqrt(2 + c)
    s = newF().Quo(s, c)                // s' = s/c'
    n *= 2
}
inner = newF().Mul(newF().SetInt64(n), s)
outer = newF().Quo(newF().Mul(two, inner), c) // C/I = 2/c
```

Cut off at the tenth place, the inner perimeter is $6;16,59,28,1,34,51,46,14,49,45$, which is al-Kashi's corrected lower bound. The outer perimeter, the perimeter of the circumscribed polygon, is $\dots,14,50,14$, and al-Kashi's $50,15$ is a safe upper bound. The value $2\pi$ itself is $\dots,14,49,55$. Al-Kashi's value exceeds $2\pi$ by $7.92 \cdot 10^{-18}$, less than a tenth of a unit of the ninth place.

One slip shows how he worked. The manuscript gives the number of sides in words as 800,335,168, but $3 \cdot 2^{28} = 805{,}306{,}368$. Its form in base sixty, $1,2,8,16,12,48$, is correct. Hogendijk reads the slip as a sign that al-Kashi was not at home with computation in base ten [@hogendijk2007, p. 200].

## One degree from three degrees

A table of sines needs $\sin 1^\circ$. The value $s = \sin 3^\circ$ comes from square roots, since $3^\circ = 18^\circ - 15^\circ$. By @prop:dha-triple, $x = \sin 1^\circ$ satisfies $s = 3x - 4x^3$. This is the kind $x^3 + c = bx$ of Section 6.6 with $b = \frac34$ and $c = s/4$. Since $s/4 < \frac14 = 2(b/3)^{3/2}$, @thm:arab-tusi gives two positive roots, and they are $\sin 1^\circ$ and $\sin 59^\circ$. Hogendijk notes that a sine in al-Kashi's work cannot be computed by square roots only, but is a root of a cubic whose coefficients can be [@hogendijk2007, p. 201, note 20]. We give the iteration below as mathematics. We opened no source that ascribes it to al-Kashi, so this book makes no such claim.

::: proposition prop:arab-kashi-iteration (An iteration for the sine of one degree) {lean="none: one real map on one interval, and the text proves the bound in three lines and then applies the fixed point theorem of N1"}
Let $s = \sin 3^\circ$ and $g(x) = (s + 4x^3)/3$. Then $g$ maps $[0, 0.02]$ into itself, and $|g(x) - g(y)| \le L|x - y|$ there with $L = 0.0016$. Its one fixed point in $[0, 0.02]$ is $\sin 1^\circ$. The iterates $x_{k+1} = g(x_k)$ with $x_0 = s/3$ satisfy $|x_k - \sin 1^\circ| \le L^k |x_1 - x_0|/(1 - L)$.
:::

::: proof
Since $\sin t < t$, we have $0 < s < \pi/60 < 0.0524$. For $0 \le x \le 0.02$ this gives $0 < g(x) < (0.0524 + 0.000032)/3 < 0.02$. Also $g(x) - g(y) = \frac43(x - y)(x^2 + xy + y^2)$, and $x^2 + xy + y^2 \le 0.0012$. So $g$ is a [[contraction|contraction]] with $L = 0.0016$ (@def:contraction). By @thm:contraction-fixed-point it has one [[fixed-point|fixed point]] in $[0, 0.02]$, the iterates converge to it, and the bound holds. Finally $0 < \sin 1^\circ < \pi/180 < 0.02$, and $g(\sin 1^\circ) = \sin 1^\circ$ by @eq:dha-triple. So the fixed point is $\sin 1^\circ$.
:::

Each step multiplies the error by about $4\sin^2 1^\circ \approx 0.0012$, so it gains almost three decimal places. The program runs the iteration in float64 and in exact fractions.

```go file=examples/F12/arabic/arabic.go region=iteration
xs := []float64{s / 3} // x_0 = s/3
for i := 0; i < steps; i++ {
    xs = append(xs, KashiStep(s, xs[i])) // (s + 4x^3)/3
}
```

In exact fractions, from $\sin 3^\circ$ cut to 40 decimals, the errors of $x_1, \dots, x_5$ are about $-8.6 \cdot 10^{-9}$, $-1.1 \cdot 10^{-11}$, $-1.3 \cdot 10^{-14}$, $-1.6 \cdot 10^{-17}$ and $-1.9 \cdot 10^{-20}$. So four steps give nine places in base sixty. The denominator of $x_5$ has 9578 digits, so a computation by hand must round at each step.

::: check chk:arab-kashi

1. Compute $k_6$ and $k_{12}$ from $k_3 = 60$ by @eq:arab-kashi-double.
2. For which $n$ does @prop:arab-kashi-error guarantee $\pi - n\sin(\pi/n) < 10^{-6}$?
3. Write $805{,}306{,}368$ in base sixty.
:::
