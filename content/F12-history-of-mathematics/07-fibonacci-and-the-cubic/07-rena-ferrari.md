---
title: Ferrari and the quartic
---

Chapter XXXIX of the Ars Magna turns to the equation of degree four. Its second rule has this heading: "Alia est regula nobilior praecedente, & est Ludouici de Ferrarijs, qui eam me rogante inuenit" [@cardano1545, fol. 72v]. There is another rule, nobler than the one before, and it is Lodovico Ferrari's, who found it at my request.

## Colla's problem

The rule comes with a problem: "Fac ex 10 tres partes proportionales, ex quarum ductu primae in secundam, producantur 6" [@cardano1545, fol. 73v]. Make three parts of 10 in continued proportion, such that the first times the second makes 6. Cardano adds "Hanc proponebat Ioannes Colla, & dicebat solui non posse". Ioannes Colla proposed it and said that it could not be solved. Cardano goes on: "ego uero dicebam, eam posse solui, modum tamen ignorabam, donec Ferrarius eum inuenit". But I said that it could be solved, although I did not know the way until Ferrari found it.

Call the middle part $x$. The first part is $6/x$, and the proportion $\frac6x : x = x : c$ gives the third part $c = x^3/6$. The sum is 10:
$$ \frac 6x + x + \frac{x^3}{6} = 10, \qquad x^4 + 6x^2 + 36 = 60x . $$ {#eq:rena-colla}
Cardano writes the second form as "60 positiones, aequales 1 qd'qdrato p: 6 quadratis p: 36" [@cardano1545, fol. 73v]: sixty things equal to one square-square plus six squares plus 36. @fig:rena-ferrari shows the graph of the difference of the two sides.

::: figure fig:rena-ferrari {fig=f12-rena-ferrari width=0.85}
The graph of $x^4 + 6x^2 + 36 - 60x$. It crosses the axis at $x = 0.6443988642$ and at $x = 3.0998744240$, the two real roots of @eq:rena-colla. Its two other roots are not real.
:::

## Ferrari's square

Ferrari's idea is to make both sides squares. Add $6x^2$ to both sides of @eq:rena-colla. The left side becomes $(x^2 + 6)^2$, so $(x^2 + 6)^2 = 6x^2 + 60x$. The right side is not a square. Add a new unknown $y$ inside the square on the left. Since $(x^2 + 6 + y)^2 = (x^2 + 6)^2 + 2y(x^2 + 6) + y^2$, the equation becomes
$$ (x^2 + 6 + y)^2 = (2y + 6)x^2 + 60x + y^2 + 12y . $$ {#eq:rena-ferrari-square}
The left side is a square for every $y$. Now choose $y$ so that the right side is a square too.

::: proposition prop:rena-ferrari-resolvent (Ferrari's cubic for Colla's problem) {lean="none: a computation with one quartic, proved here by comparing coefficients"}
Let $R_y(x) = (2y + 6)x^2 + 60x + y^2 + 12y$.

1. $R_y$ is the square of a polynomial in $x$ with complex coefficients if and only if $y^3 + 15y^2 + 36y = 450$.
2. This cubic has exactly one real root $y_0$, and $4 < y_0 < 5$.
3. With $\lambda = \sqrt{2y_0 + 6}$ and $\mu = 30/\lambda$, both real,
$$ x^4 + 6x^2 + 36 - 60x = (x^2 - \lambda x + 6 + y_0 - \mu)(x^2 + \lambda x + 6 + y_0 + \mu) . $$
:::

::: proof
For part 1, a square of a polynomial of degree at most 1 has the form $(ax + b)^2 = a^2x^2 + 2abx + b^2$. Its coefficients satisfy $(2ab)^2 = 4a^2b^2$. So if $R_y$ is such a square, then $3600 = 4(2y + 6)(y^2 + 12y)$, that is $900 = 2y^3 + 30y^2 + 72y$, and division by 2 gives the cubic. Conversely, let $y$ satisfy the cubic. Then $y \ne -3$, since $-27 + 135 - 108 = 0 \ne 450$. Take a complex $a$ with $a^2 = 2y + 6 \ne 0$, and put $b = 30/a$. Then $2ab = 60$, and $b^2 = 900/(2y + 6) = y^2 + 12y$ by the cubic. So $R_y = (ax + b)^2$.

For part 2, let $g(y) = y^3 + 15y^2 + 36y - 450$. Then $g(4) = -2$ and $g(5) = 230$, so a root lies between 4 and 5 (@thm:intermediate-value). The derivative $g^{\prime}(y) = 3y^2 + 30y + 36$ vanishes at $y = -5 \pm \sqrt{13}$. So $g$ increases up to $-5 - \sqrt{13}$, decreases to $-5 + \sqrt{13}$, and increases after it. At its local maximum $g(-5 - \sqrt{13}) = 26\sqrt{13} - 380 < 0$. So $g < 0$ for all $y \le -5 + \sqrt{13}$, and $g$ has one zero after that point.

For part 3, $y_0 > 0$ gives $2y_0 + 6 > 0$, so $\lambda$ and $\mu$ are real, and part 1 gives $R_{y_0} = (\lambda x + \mu)^2$. By @eq:rena-ferrari-square the quartic $x^4 + 6x^2 + 36 - 60x$ equals $(x^2 + 6 + y_0)^2 - (\lambda x + \mu)^2$. The difference of two squares factors as stated.
:::

The cubic is the one that Cardano prints. He writes "2 cu. p: 30 quadratis p: 72 positionibus aequantur 900, quare 1 cubus p: 15 quadratis p: 36 positionibus aequantur 450" [@cardano1545, fol. 74r]. Two cubes and 30 squares and 72 things equal 900, so one cube and 15 squares and 36 things equal 450. This is the equation $900 = 2y^3 + 30y^2 + 72y$ of the proof of part 1, and its half.

## Solving the cubic

The cubic has a square term, so shift it. With $y = z - 5$ the terms in $z^2$ cancel, and $z^3 = 39z + 380$. This is chapter XII of @sec:rena-cardano, a cube equal to things and a number. Here $(q/2)^2 - (p/3)^3 = 190^2 - 13^3 = 33903 > 0$, so the rule needs only real roots, and
$$ y_0 = \sqrt[3]{190 + \sqrt{33903}} + \sqrt[3]{190 - \sqrt{33903}} - 5 = 4.009791228535 . $$ {#eq:rena-resolvent-root}
The two cube roots are $7.2056518964$ and $1.8041393321$. Then $\lambda = 3.7442732882$ and $\mu = 8.0122356705$. The first factor of part 3 has the discriminant $\lambda^2 - 4(6 + y_0 - \mu) = 6.0293602247 > 0$, and its roots are $x = 3.0998744240$ and $x = 0.6443988642$. The second factor has the discriminant $-58.0685251389$, so its roots are not real. Both real roots solve Colla's problem. For $x = 3.0998744240$ the parts $6/x$, $x$ and $x^3/6$ are $1.9355622775$, $3.0998744240$ and $4.9645632985$. For $x = 0.6443988642$ they are $9.3110033755$, $0.6443988642$ and $0.0445977602$. Each triple has the sum 10, and in each the first two parts have the product 6.

## The value printed on fol. 74r

The Ars Magna then gives the value of the unknown of the cubic. We read on fol. 74r "R v: cubica 287½ p: R 80449¼, p: R v: cubica 287½, m: R 80449¼ m: 5" [@cardano1545, fol. 74r]. In our signs this is
$$ \sqrt[3]{287\tfrac12 + \sqrt{80449\tfrac14}} + \sqrt[3]{287\tfrac12 - \sqrt{80449\tfrac14}} - 5 = 4.866081554 . $$
This value does not satisfy the cubic: it gives $y^3 + 15y^2 + 36y = 645.58$ in place of 450. The numbers do not fit together inside the expression either, since $287\frac12^2 - 13^3 = 80459\frac14$ and not $80449\frac14$. We read the same words in a second scan of the edition of 1545, the copy of the Biblioteca Nazionale Centrale of Rome, on the same folio. The list of errata on fol. 2v names only fol. 5, 8 and 9. The next page, fol. 74v, repeats the values doubled. We did not open Witmer's English translation of 1968, so we do not know how it treats this place. We do not guess the cause of the difference.

## The general quartic

The same move works for every quartic $x^4 + px^2 + qx + r = 0$ with $q \ne 0$. Write it as $(x^2 + y)^2 = (2y - p)x^2 - qx + y^2 - r$. The right side is a square of the form $(mx - k)^2$ when $q^2 = 4(2y - p)(y^2 - r)$, a cubic in $y$. For Colla's problem $p = 6$, $q = -60$ and $r = 36$, and this $y$ is our $y + 6$. The program takes a root $y$ with $2y > p$ and solves the two quadratics.

```go file=examples/F12/cubic/cubic.go region=ferrari
m := math.Sqrt(2*y - p) // (x^2 + y)^2 = (m x - q/(2m))^2
k := q / (2 * m)
for _, s := range []float64{1, -1} { // x^2 + y = s (m x - k)
    b, c := -s*m, y+s*k // x^2 + bx + c = 0
    if d := b*b - 4*c; d >= 0 {
        roots = append(roots, (-b+math.Sqrt(d))/2, (-b-math.Sqrt(d))/2)
    }
}
```

For Colla's problem it returns $y = 10.009791228535$ and the two real roots above. A5 states the method as @alg:kumm-ferrari, proves it with the cubic of @thm:kumm-quartic, and works one quartic as @ex:kumm-ferrari. Its @exr:kumm-ars-magna is Colla's problem.

*What the restatement loses.* Ferrari works with one problem, with positive terms on each side of the equation. The modern form treats every quartic at once with a cubic whose roots may be complex. It also hides a step that Cardano names: he solves the cubic "per 17m capitulum", by the rule of chapter XVII, and prints only its value [@cardano1545, fol. 74r].

::: check chk:rena-ferrari

1. Check that $\frac6x + x + \frac{x^3}{6} = 10$ gives @eq:rena-colla.
2. Expand $(x^2 + 6 + y)^2 - (x^4 + 6x^2 + 36 - 60x)$ and compare with @eq:rena-ferrari-square.
3. Put $y = z - 5$ in $y^3 + 15y^2 + 36y = 450$, and check that you get $z^3 = 39z + 380$.
:::
