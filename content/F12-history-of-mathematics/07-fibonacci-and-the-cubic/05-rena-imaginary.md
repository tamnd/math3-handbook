---
title: Square roots of negative numbers
---

Chapter XXXVII of the Ars Magna treats rules with a negative. One of its problems asks for two parts of 10 whose product is 40. The usual rule for such a problem takes half of 10, squares it to 25, and subtracts 40. The rest is $-15$, and its square root is not a number. Cardano goes on: "imaginaberis R m: 15", you will imagine the root of minus 15 [@cardano1545, fol. 66r]. The parts are then "5 p: R m: 15, & 5 m: R m: 15", that is $5 + \sqrt{-15}$ and $5 - \sqrt{-15}$.

He multiplies them. In his words, "dimissis incruciationibus, fit 25 m: m: 15, quod est p: 15, igitur hoc productum est 40" [@cardano1545, fol. 66r]. With the cross products left out, it makes 25 minus minus 15, which is plus 15, so this product is 40. In modern signs, $(5 + \sqrt{-15})(5 - \sqrt{-15}) = 25 - (-15) = 40$. The cross products $\pm 5\sqrt{-15}$ cancel, and the sum of the parts is 10. Cardano calls this quantity one "quae uere est sophistica", which is truly sophistic. A few lines later he ends: "hucusque progreditur Arithmetica subtilitas, cuius hoc extremum ut dixi, adeo est subtile, ut sit inutile" [@cardano1545, fol. 66r]. This far goes the subtlety of arithmetic, whose last step is so subtle that it is useless.

## The case that the rule cannot avoid

The problem of chapter XXXVII has an easy way out: it has no answer, since two real numbers with the sum 10 have a product of at most 25. The cubic has no such way out. Chapter XII treats a cube equal to things and a number, $x^3 = px + q$, and its rule takes the square root of $(q/2)^2 - (p/3)^3$. For $x^3 = 15x + 4$ this is $4 - 125 = -121$. But $4^3 = 64 = 60 + 4$, so 4 is a root. The rule needs the root of a negative number to reach a root that exists.

To see when this happens, write a real cubic as $t^3 + pt + q = 0$, as in @thm:rrt-cardano, with $p$ and $q$ of any sign. The cubic $x^3 = px + q$ of chapter XII is the case with the coefficients $-p$ and $-q$. In this form the number under the root is always $D = (q/2)^2 + (p/3)^3$. The sign of $D$ decides how many real roots the cubic has. @fig:rena-casus shows the two sides of the question.

::: figure fig:rena-casus {fig=f12-rena-casus width=0.95}
Left: the graph of $t^3 - 3t + 1$, which crosses the axis three times; here $p = -3$, $q = 1$ and $D = -3/4$. Right: the plane of $(p, q)$. In the shaded region $4p^3 + 27q^2 < 0$, so $D < 0$ and the cubic has three distinct real roots. The point marks $(-3, 1)$.
:::

::: proposition prop:rena-casus (The sign of D) {lean="none: a discriminant identity proved here by expanding symmetric functions"}
Let $p$ and $q$ be real, and let $r_1, r_2, r_3$ be the complex roots of $t^3 + pt + q$, with multiplicity. Then
$$ \bigl((r_1 - r_2)(r_1 - r_3)(r_2 - r_3)\bigr)^2 = -4p^3 - 27q^2 = -108\,D . $$
So the cubic has three distinct real roots if $D < 0$, one real root and two non-real roots if $D > 0$, and a repeated root if $D = 0$.
:::

::: proof
The plan is to write the left side as a product of values of the derivative, and then to expand that product with the sums of the roots.

Call the left side $\Delta$, and let $f(t) = (t - r_1)(t - r_2)(t - r_3)$. Then $f^{\prime}(r_1) = (r_1 - r_2)(r_1 - r_3)$, and the same holds for $r_2$ and $r_3$. The product $f^{\prime}(r_1)f^{\prime}(r_2)f^{\prime}(r_3)$ has each difference $r_i - r_j$ twice, once with each sign. Three signs change, so $\Delta = -f^{\prime}(r_1)f^{\prime}(r_2)f^{\prime}(r_3)$.

Now $f^{\prime}(t) = 3t^2 + p$. Comparing the coefficients of $f$ gives $r_1 + r_2 + r_3 = 0$, $r_1r_2 + r_1r_3 + r_2r_3 = p$ and $r_1r_2r_3 = -q$. Squaring the first sum gives $\sum r_i^2 = 0 - 2p = -2p$. Squaring the second gives $\sum_{i<j} r_i^2r_j^2 = p^2 - 2r_1r_2r_3(r_1 + r_2 + r_3) = p^2$. Expand the product:
$$ \begin{aligned} \prod_{i=1}^{3}(3r_i^2 + p) &= 27(r_1r_2r_3)^2 + 9p \sum_{i<j} r_i^2r_j^2 + 3p^2 \sum_i r_i^2 + p^3 \\ &= 27q^2 + 9p^3 - 6p^3 + p^3 = 27q^2 + 4p^3 . \end{aligned} $$
So $\Delta = -4p^3 - 27q^2$, and $-108D = -27q^2 - 4p^3$ is the same number.

A real cubic has a real root, and its non-real roots come in conjugate pairs. If the three roots are real and distinct, $\Delta$ is the square of a nonzero real number, so $\Delta > 0$ and $D < 0$. If the roots are $r$ and $\sigma \pm \tau i$ with $\tau \ne 0$, then
$$ \Delta = \bigl((r - \sigma)^2 + \tau^2\bigr)^2 (2\tau i)^2 = -4\tau^2\bigl((r - \sigma)^2 + \tau^2\bigr)^2 < 0 , $$
so $D > 0$. If a root is repeated, $\Delta = 0$ and $D = 0$. These three cases cover all real cubics, so the sign of $D$ tells which case holds.
:::

So the rule of Cardano works with real numbers exactly when $D \ge 0$, that is, when the cubic has one real root or a repeated root. When all three roots are real and distinct, the rule takes the square root of the negative number $D$. For Cardano's types the case appears in chapter XII, as the example above shows.

## The name and Hölder's theorem

A cubic with rational coefficients that is irreducible over $\mathbb{Q}$ and has three real roots is the **irreducible case (casus irreducibilis)**. The example $x^3 - 3x + 1$ of A5 is one (@exr:kumm-casus-x3-3x-1). Its value of $D$ is $1/4 - 1 = -3/4$, and its roots are $2\cos(2\pi/9) = 1.5320888862$, $2\cos(4\pi/9) = 0.3472963553$ and $2\cos(8\pi/9) = -1.8793852416$. The products of their differences give $\Delta = 81 = -4(-3)^3 - 27$.

The cubic $x^3 = 15x + 4$ is not such a case, because it has the rational root 4. For it a way through real radicals exists, since its other roots are $-2 \pm \sqrt 3$. For an irreducible cubic with three real roots no such way exists. The first page of Hölder's paper of 1891 has the words "Es ist meines Wissens noch nicht streng bewiesen worden" [@holder1891, p. 307]. It goes on: "dass der casus irreducibilis die Eigenschaft besitzt, nach der er genannt ist". As far as he knew, nobody had yet proved strictly that the casus irreducibilis has the property for which it is named. In modern words the property is this.

::: theorem thm:rena-holder (Hölder, 1891) {lean="none: stated here and not proved in this volume"}
Let $f \in \mathbb{Q}[x]$ be an irreducible cubic with three real roots. Then no root of $f$ lies in a radical extension $R$ of $\mathbb{Q}$ with $R \subseteq \mathbb{R}$.
:::

A radical extension is the top of a tower of fields in which each step adjoins a root of an element of the step before (@def:kumm-radical-extension). This volume does not prove the theorem. A5 proves it, over any real field, in @exr:kumm-casus and its solution. No proof in this chapter uses it.

*What the restatement loses.* Cardano saw a rule that fails in some cases of chapter XII, and he did not say that the failure has a reason. The theorem says that the failure belongs to the cubic and not to the rule. It also needs the field of real numbers and the notion of all radical formulas, which no writer of this chapter had.

::: check chk:rena-imaginary

1. Check that $5 + \sqrt{-15}$ and $5 - \sqrt{-15}$ have the sum 10 and the product 40.
2. The cubic $t^3 - 7t + 6$ has the roots $1$, $2$ and $-3$. Compute $D$ and $\Delta$, and check that $\Delta = -108D$.
3. Is $t^3 - 7t + 6$ an irreducible case?
:::
