---
title: Fermat
---

Pierre de Fermat printed almost nothing in his life. The first page of his Varia opera mathematica, printed at Toulouse in 1679, calls him "senatoris Tolosani", a senator of Toulouse [@fermat1679, p. 1]. His notes on Diophantus came out nine years earlier, in an edition of Bachet's Diophantus [@fermat1670]. This section reads three things in these two prints: his equations for places, his method of maxima and his note in a margin.

## An equation with two unknowns

The Varia opera opens with a short work on places, "Ad locos planos et solidos isagoge" [@fermat1679, p. 1]. A place (locus) is the set of points that a condition fixes. Its first rule is the rule of analytic geometry.

"Quoties in ultima æqualitate duæ quantitates ignotæ reperiuntur, fit locus loco, & terminus alterius ex illis describit lineam rectam, aut curvam." [@fermat1679, p. 1] In our English: whenever two unknown quantities are found in the final equation, there is a place. The end point of one of them then describes a straight line or a curve.

The same page says how to set up the two unknowns. They stand at a given angle, "quem ut plurimùm rectum sumemus", which we shall mostly take to be a right angle [@fermat1679, p. 1]. The place is plane or solid "modò neutra quantitatum ignotarum quadratum prætergrediatur", provided that neither unknown goes past the square [@fermat1679, p. 1]. A plane place is a line or a circle, and a solid place is a parabola, a hyperbola or an ellipse. So an equation of the second degree in two unknowns gives a conic.

Fermat writes the two unknowns as $A$ and $E$, in the manner of Viète (@sec:rena-viete). Descartes, in the same years, wrote $x$ and $y$ (@sec:ancl-descartes). We do not try to say who was first. The two opened prints give no date for the writing of these pages.

## The method of maxima

On p. 63 the Varia opera gives a method "ad disquirendam maximam & minimam", for finding the largest and the smallest [@fermat1679, p. 63]. It is one rule in six steps. We give it in our words, with Fermat's letters.

1. Call the unknown $A$, and write the quantity that must be largest or smallest in terms of $A$.
2. Put $A + E$ in the place of $A$, and write the quantity again.
3. Set the two expressions "equal", in a sense that we explain below, and remove the terms that they have in common.
4. Divide all terms by $E$, or by a power of $E$, until some term is free of $E$.
5. Delete the terms that still contain $E$, and set the rest equal.
6. Solve this last equation for $A$.

Step 3 is the key. Fermat writes "Adæquentur, ut loquitur Diophantus, duo homogenea maximæ aut minimæ æqualia" [@fermat1679, p. 63]. That is: let the two terms that are equal to the maximum or minimum be "adequated", as Diophantus says.

Fermat's first example is on the same page. A line $AC$, called $B$, must be cut at a point $E$ so that the rectangle of the two parts is largest [@fermat1679, p. 63]. Let one part be $A$. The other is $B - A$, and the rectangle is $BA - A^2$. With $A + E$ for $A$, the rectangle is
$$ BA - A^2 + BE - 2AE - E^2 . $$
Remove the common terms $BA - A^2$. Then $BE$ is adequated to $2AE + E^2$. Divide by $E$: $B$ is adequated to $2A + E$. Delete $E$: $B = 2A$. So "B bifariam est dividenda", the line must be cut in half [@fermat1679, p. 63]. Fermat adds "nec potest generalior dari methodus": no more general method can be given [@fermat1679, p. 63].

A note on the print. It writes a number that multiplies a letter as a small raised figure before the letter. So the print has "$^2A + E$" where we write $2A + E$ [@fermat1679, p. 63].

## The word adequality

Fermat explains the word in a second example, on p. 66. A given line $AC$ must be cut at a point $B$ so that the solid of the square on $AB$ and the line $BC$ is largest [@fermat1679, p. 66]. The letter $B$ then serves twice, since Fermat again calls the whole line $AC$ by the name $B$. With $AB = A$, the solid is $A^2(B - A)$. He compares it with the solid for $A + E$, "tamquam essent æqualia, licet reverà æqualia non sint" [@fermat1679, p. 66]. That is: as if they were equal, though in truth they are not equal. Then he names the step: "hujusmodi comparationem vocavi adæqualitatem, ut loquitur Diophantus" [@fermat1679, p. 66]. In English: I have called a comparison of this kind an adequality, as Diophantus says.

In modern form, the difference of the two solids is
$$ (A + E)^2 (B - A - E) - A^2 (B - A) = E (2AB - 3A^2) + E^2 (B - 3A) - E^3 . $$ {#eq:ancl-fermat-solid}
Fermat removes the common terms and divides by $E$. He then compares $BE + 2BA$ with $3AE + 3A^2 + E^2$, which is @eq:ancl-fermat-solid divided by $E$ with its terms moved to two sides [@fermat1679, p. 66]. After the terms with $E$ are deleted, he says, we no longer make "comparationes fictas & adæqualitates, sed veram æquationem", feigned comparisons and adequalities, but a true equation [@fermat1679, p. 66]. The true equation is $2BA = 3A^2$, so $2B = 3A$. Hence $AC$ is to $AB$ as 3 to 2 [@fermat1679, p. 66].

We call Fermat's step **adequality**. In our words, two expressions are adequated when we treat them as equal although they differ by terms that hold $E$. After the division by $E$, those terms are deleted.

## The tangent to a parabola

Fermat then turns the method to tangents, on p. 64 [@fermat1679, p. 64]. Take a parabola with the vertex $D$ and the diameter $DC$, and a point $B$ on it with the ordinate $BC$. The tangent at $B$ meets the diameter at $E$. Fermat puts $CD = D$, a given length, and $CE = A$, the unknown. He takes a point $O$ on the tangent with the ordinate $OI$, and he puts $CI = E$.

The point $O$ is outside the parabola. So the ratio $CD : DI$ is larger than $BC^2 : OI^2$. By similar triangles $BC^2 : OI^2 = CE^2 : IE^2$. In his letters, this says
$$ \frac{D}{D - E} > \frac{A^2}{(A - E)^2} , \quad\text{so}\quad D (A - E)^2 > A^2 (D - E) . $$
Fermat now adequates the two sides [@fermat1679, p. 64]. The common term $DA^2$ goes. Then $DE^2 - 2DAE$ is adequated to $-A^2 E$. Divide by $E$ and delete the term $DE$: $A^2 = 2DA$, so $A = 2D$. So $E$ is twice as far from $C$ as the vertex $D$ is: $CE = 2\,CD$. Fermat ends "quod quidem ita se habet", which is indeed so, and "Nec unquam fallit methodus", the method never fails [@fermat1679, p. 64].

We can check the result. Put the vertex at the origin and the diameter on the $x$ axis, so that the parabola is $y^2 = px$. At the point $(d, y_0)$ the slope is $p/(2y_0)$. The tangent meets the axis at the distance $y_0 \big/ \tfrac{p}{2y_0} = 2y_0^2/p = 2d$ from $C$. This is Fermat's $CE = 2\,CD$.

## The modern reading

In our words, Fermat's recipe computes the [[derivative]] of a polynomial. The steps 2 to 5 form $f(A + E) - f(A)$, divide it by $E$, and put $E = 0$.

::: proposition prop:ancl-adequality (Adequality for polynomials) {lean="none: a short fact about polynomials, proved here from Fermat's rule of N1"}
Let $f$ be a polynomial with real coefficients, and let $A$ be a real number.

1. There is exactly one polynomial $q$ in one variable $E$ with $f(A + E) - f(A) = E\, q(E)$.
2. Its value at zero is $q(0) = f^{\prime}(A)$.
3. If $f$ has a [[local-maximum|local maximum]] or a local minimum at $A$, then $q(0) = 0$.
:::

::: proof
Expand $f(A + E)$ in powers of $E$. This gives a polynomial in $E$ whose constant term is $f(A)$, because the constant term is the value at $E = 0$. So every term of $f(A + E) - f(A)$ contains $E$, and we can take $E$ out as a factor. This gives $q$. If $E\, q_1(E) = E\, q_2(E)$ for two polynomials, then $E\,(q_1 - q_2)$ is the zero polynomial, so $q_1 = q_2$. This proves part 1.

For $E \ne 0$ we have $q(E) = \bigl(f(A + E) - f(A)\bigr)/E$. A polynomial is continuous, so
$$ q(0) = \lim_{E \to 0} q(E) = \lim_{E \to 0} \frac{f(A + E) - f(A)}{E} = f^{\prime}(A) . $$
This proves part 2. A polynomial is differentiable on the whole line, so a local extremum at $A$ gives $f^{\prime}(A) = 0$ by Fermat's rule (@thm:fermat-extremum). With part 2 this is part 3.
:::

For Fermat's first example, $f(A) = BA - A^2$ and $q(E) = B - 2A - E$, so $q(0) = B - 2A$. For the example of p. 66, @eq:ancl-fermat-solid gives $q(0) = 2AB - 3A^2$. The tests of the package `examples/F12/calculus` compute these derivatives in exact arithmetic. They also check the quotient for $f(A) = A^3 - 3A$, which is $3A^2 - 3 + 3AE + E^2$. At $A = 1$ and $E = 0.1$ it is $0.31$, and at $E = 0$ it is $0$.

## What the restatement loses

The proposition gives a condition that every inner extremum meets. It does not give the converse. For $f(A) = A^3$ we get $q(0) = 3A^2$, which is zero at $A = 0$, but $A^3$ has no extremum at 0. So "Nec unquam fallit methodus" needs a second argument in each problem. In the example of p. 63 the rectangle is a continuous function on $[0, B]$, so it has a largest value (@thm:extreme-value). The value is 0 at both ends, so the largest value is at an inner point, and that point must be $B/2$.

Fermat also gives no reason why the recipe is right. His $E$ is a length that is not zero when he divides by it, and that he then deletes as if it were zero. The modern reading replaces this double role by a limit. Fermat himself speaks only of comparisons that are "fictas", feigned, and then of a "veram æquationem", a true equation [@fermat1679, p. 66].

## The note in the margin

Bachet's Diophantus of 1670 prints, after some problems, a note headed "Observatio Domini Petri de Fermat" [@fermat1670, p. 61]. Problem 8 of Book II asks: "Propositum quadratum diuidere in duos quadratos" [@fermat1670, p. 61]. That is, divide a given square into two squares. Diophantus takes the square 16, and he finds the two squares $256/25$ and $144/25$.

His method is a line through a point of a circle. He puts the first side equal to $x$ and the second side equal to $2x - 4$ [@fermat1670, p. 61]. Then $x^2 + (2x - 4)^2 = 16$ gives $5x^2 = 16x$, so $x = 16/5$ and $2x - 4 = 12/5$. In our words, the line $y = 2x - 4$ passes through the point $(0, -4)$ of the circle $x^2 + y^2 = 16$. It meets the circle a second time at $(16/5, 12/5)$.

Fermat's note follows this problem. We give it in four parts, with the spelling of the print [@fermat1670, p. 61].

1. "Cubum autem in duos cubos, aut quadratoquadratum in duos quadratoquadratos": but a cube into two cubes, or a fourth power into two fourth powers;
2. "& generaliter nullam in infinitum vltra quadratum potestatem in duos eiusdem nominis fas est diuidere". In English: and in general no power past the square can be divided into two of the same name;
3. "cuius rei demonstrationem mirabilem sane detexi": of this I have found a truly wonderful proof;
4. "Hanc marginis exiguitas non caperet": the smallness of the margin would not hold it.

In modern words the note claims this. For every whole number $n \ge 3$ there are no positive integers $x$, $y$ and $z$ with $x^n + y^n = z^n$. The print of 1670 is our only source for the note. We opened no source on Fermat's own copy of Bachet, so we say nothing about it. The print gives no proof of the claim.

The claim was proved in 1995, in two papers in the same issue of the Annals of Mathematics. Andrew Wiles proved that every semistable elliptic curve over the rationals is modular, and this gives the claim [@wiles1995]. One step of his proof rests on the paper of Richard Taylor and Wiles [@taylorwiles1995]. We opened only the pages of the issue that list the two papers. This volume does not prove the theorem, and no proof in it uses the theorem. Equations in whole numbers belong to the volume Elementary Number Theory (T1), which this chapter does not assume.

## The fourth powers

For $n = 4$ the prints hold more. In a note in Book VI, Fermat states "Area trianguli rectanguli in numeris non potest esse quadratus" [@fermat1670, p. 338]. That is: the area of a right triangle in whole numbers cannot be a square. This time he sketches a proof. He shows that a triangle with a square area would give "duo quadratoquadrati quorum differentia esset quadratus", two fourth powers whose difference is a square [@fermat1670, p. 339]. From these he builds smaller numbers with the same property, and so on without end. This is "Quod impossibile est", which is impossible, because below a given positive whole number there are only finitely many [@fermat1670, p. 339]. Once more the note stops short: "Demonstrationem integram & fusius explicatam inserere margini vetat ipsius exiguitas" [@fermat1670, p. 339]. That is: the smallness of the margin forbids me to put in the full proof, explained at more length.

For $n = 3$ the note on Problem II.8 is all that the opened pages give. The case $n = 4$, however, follows from the theorem on triangles by a short computation.

::: proposition prop:ancl-fourth-powers (Fourth powers from the triangle) {lean="none: an implication between two statements on whole numbers, proved here by a computation"}
Suppose that no right triangle with sides in positive integers has an area that is a square. Then there are no positive integers $a$, $b$ and $c$ with $a^4 + b^4 = c^4$.
:::

::: proof
Let $a^4 + b^4 = c^4$ with positive integers, and put $m = c^2$ and $n = b^2$. Then $m > n > 0$. For any numbers
$$ (m^2 - n^2)^2 + (2mn)^2 = (m^2 + n^2)^2 . $$
So the triangle with the legs $m^2 - n^2$ and $2mn$ and the hypotenuse $m^2 + n^2$ is a right triangle with sides in positive integers. Its first leg is $c^4 - b^4 = a^4$, and its second leg is $2b^2c^2$. So its area is
$$ \tfrac12 \cdot a^4 \cdot 2b^2c^2 = \left(a^2 b c\right)^2 , $$
a square. This contradicts the hypothesis.
:::

The hypothesis is Fermat's theorem on triangles. Its proof by descent needs the theory of the right triangles in whole numbers, and we leave it to the volume on number theory.

::: check chk:ancl-fermat

1. Use adequality to cut a line $B$ at $A$ so that $A^3 (B - A)$ is largest. Then check the answer with @prop:ancl-adequality.
2. For $f(A) = A^3 - 3A$, find the polynomial $q$ of @prop:ancl-adequality, and the two points with $q(0) = 0$.
3. Which line through $(0, -4)$ gives Diophantus the squares $256/25$ and $144/25$?
:::
