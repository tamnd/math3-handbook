---
title: "Viète: letters and the trigonometric cubic"
---

François Viète printed his In artem analyticen isagoge at Tours in 1591. Its chapter V gives rules for the search of an unknown. One of them asks that the given magnitudes be told apart from the sought ones by a constant and visible sign. Viète marks "magnitudines quaesititias elemento A aliaue litera vocali, E, I, O, V, Y" [@viete1591, fol. 7r]. The sought magnitudes get the letter A or another vowel, E, I, O, V, Y. The given ones get "elementis B, G, D, aliisue consonis", the letters B, G, D or other consonants.

This is the step that the earlier sections lack. Cardano writes "cubus & 6 positiones, aequantur 20" with a number in each place. His rule speaks of "the number of things" in words, and he shows it on examples with numbers. With a consonant for the given number Viète can write one statement for all cubics of a type. Our letters $p$ and $q$ in @thm:rena-cardano are given magnitudes in his sense, and $x$ is a sought one.

## The cubic by angles

A modern rule for three real roots uses the cosine of a triple angle, @prop:dha-triple: $\cos 3\varphi = 4\cos^3\varphi - 3\cos\varphi$. Put $x = 2m\cos\varphi$ in $x^3 = px + q$ with $p = 3m^2$. Then
$$ x^3 - px - q = 8m^3\cos^3\varphi - 6m^3\cos\varphi - q = 2m^3\cos 3\varphi - q . $$
So $x$ is a root when $\cos 3\varphi = q/(2m^3)$. A cosine lies between $-1$ and 1, so the method needs $|q| \le 2m^3$, that is $(q/2)^2 \le (p/3)^3$. This is the case of @sec:rena-imaginary, where Cardano's rule needs the root of a negative number. The angles avoid it.

::: proposition prop:rena-trig-cubic (The cubic by the triple angle) {lean="none: proved here from the triple-angle formula and the bound on the number of roots"}
Let $p > 0$ and $|q| \le 2(p/3)^{3/2}$. Put $m = \sqrt{p/3}$, and let $0 \le \theta \le \pi$ with $\cos\theta = q/(2m^3)$. Then the roots of $x^3 = px + q$, with multiplicity, are
$$ x_k = 2m\cos\frac{\theta - 2\pi k}{3}, \qquad k = 0, 1, 2 . $$
:::

::: proof
The plan is to check that each $x_k$ is a root, and then to count.

Let $\varphi_k = (\theta - 2\pi k)/3$. Then $3\varphi_k = \theta - 2\pi k$, so $\cos 3\varphi_k = \cos\theta = q/(2m^3)$. The computation above gives $x_k^3 - px_k - q = 2m^3\cos 3\varphi_k - q = 0$.

First let $0 < \theta < \pi$. Then $\varphi_0$ lies in $(0, \pi/3)$, $\varphi_1$ in $(-2\pi/3, -\pi/3)$ and $\varphi_2$ in $(-4\pi/3, -\pi)$. So $\cos\varphi_0$ lies in $(\frac12, 1)$, $\cos\varphi_1$ in $(-\frac12, \frac12)$ and $\cos\varphi_2$ in $(-1, -\frac12)$. The three roots are distinct. A cubic has at most three roots, so these are all of them, each with multiplicity 1.

Now let $\theta = 0$, so $q = 2m^3$. Then $x_0 = 2m$ and $x_1 = x_2 = 2m\cos\frac{2\pi}{3} = -m$. And $(x - 2m)(x + m)^2 = x^3 - 3m^2x - 2m^3 = x^3 - px - q$. Last let $\theta = \pi$, so $q = -2m^3$. Then $x_0 = x_1 = 2m\cos\frac{\pi}{3} = m$ and $x_2 = 2m\cos(-\pi) = -2m$. And $(x - m)^2(x + 2m) = x^3 - 3m^2x + 2m^3 = x^3 - px - q$. In both end cases the list gives the roots with their multiplicities.
:::

@fig:rena-viete shows the method as a picture. The three angles $\varphi_k$ differ by $2\pi/3$. Their points on the circle of radius $2m$ are the corners of an equilateral triangle, and the roots are the first coordinates of the corners.

::: figure fig:rena-viete {fig=f12-rena-viete width=0.7}
The circle of radius $2m = 2\sqrt 5$ for $x^3 = 15x + 4$. The three points at the angles $\varphi_0$, $\varphi_1$ and $\varphi_2$ form an equilateral triangle. Their first coordinates are the roots $4$, $-2 + \sqrt 3$ and $-2 - \sqrt 3$, marked on the axis.
:::

## Bombelli's cubic by angles

Take $x^3 = 15x + 4$ again. Here $m = \sqrt 5 = 2.2360679775$ and $\cos\theta = 4/(2 \cdot 5\sqrt 5) = 0.1788854382$ and $\theta = 1.3909428270$. The three roots are $2\sqrt 5\cos(\theta/3) = 4$, $2\sqrt 5\cos((\theta - 2\pi)/3) = -0.2679491924$ and $2\sqrt 5\cos((\theta - 4\pi)/3) = -3.7320508076$. These are $4$, $-2 + \sqrt 3$ and $-2 - \sqrt 3$. The first is exact: $\cos(\theta/3) = 2/\sqrt 5$, since $4(2/\sqrt 5)^3 - 3(2/\sqrt 5) = 2/(5\sqrt 5)$. No complex number appears. The program follows the proposition.

```go file=examples/F12/cubic/cubic.go region=viete
m := math.Sqrt(p / 3)                   // the half side: x = 2m cos(phi)
theta := math.Acos(q / (2 * m * m * m)) // cos(3 phi) = q/(2 m^3)
var r [3]float64
for k := 0; k < 3; k++ {
    r[k] = 2 * m * math.Cos((theta-2*math.Pi*float64(k))/3)
}
return r
```

The angles do not give the roots in radicals. They give them through the cosine of a third of an angle, and a table of sines or a program computes that. By @thm:rena-holder, for an irreducible cubic with three real roots no form with real radicals exists, so this exchange cannot be avoided.

## What we did not open

The pages of the Isagoge that we read do not contain this method, and no other opened source of this chapter has it. We did not open the challenge that Adriaan van Roomen set in 1593 or Viète's answer of 1595. So this chapter says nothing about their content, and it does not confirm that the method of angles is Viète's.

*What the restatement loses.* Viète gives his letters to magnitudes, and the chapter that we opened speaks of magnitudes, not of numbers. Our $p$ and $q$ are numbers. The proposition also needs the cosine of a real number, and a table or a program to compute it.

::: check chk:rena-viete

1. For $x^3 = 3x + 2$, find $m$ and $\theta$, and read off the roots with their multiplicities.
2. Why does the method fail for $x^3 = 6x + 20$?
3. In Viète's letters, which of $A$, $B$ and $E$ stand for given magnitudes?
:::
