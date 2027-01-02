---
title: "Leibniz: transmutation and the differential calculus"
---

Gottfried Wilhelm Leibniz printed his first paper on the calculus in the Acta Eruditorum of Leipzig in October 1684. Eight years before, on 27 August 1676, he had described a method for areas in a letter for Newton. The Commercium epistolicum of 1712 prints this letter. This section reads the letter first and then the paper. Between them it states the transmutation in modern form, and it derives the series for $\pi/4$ from it.

## A letter of 1676 on transmutations

The letter has the heading "Epistola D. Leibnitii ad D. Oldenburgum, 27 Augusti 1676 data, cum D. Newtono communicanda" [@commercium1712, p. 58]. Henry Oldenburg, the secretary of the Royal Society, is to pass it on to Newton. Leibniz first compares the two methods. Newton's way to find roots and areas by infinite series "prorsus differt a mea: Ut mirari libeat diversitatem itinerum per quæ eodem pertingere licet" [@commercium1712, p. 58]. In our English: it differs wholly from mine, so that one may wonder at the many roads that lead to the same place.

He then names his own method. "Mea Methodus Corollarium est tantum doctrinæ generalis de Transformationibus" [@commercium1712, p. 58]. My method is only a corollary of a general theory of transformations. For the present problem he takes the simplest of these transmutations. By it "unaquæque Figura transformatur in aliam æquipollentem rationalem" [@commercium1712, p. 58]. Each figure is changed into another one with the same area, and the ordinate of the new figure is a rational function. So "sola Mercatoris Divisione", by the division of Mercator and nothing more, its area becomes an infinite series [@commercium1712, p. 58].

On p. 59 Leibniz states the base of the method. "Transformationis fundamentum hoc est: Ut figura proposita rectis innumeris utcunque, modo secundum aliquam regulam sive legem ductis, resolvatur in partes" [@commercium1712, p. 59]. In our English: the base of the transformation is this. Cut the given figure into parts by countless lines, drawn in any way, but by a rule or law. The parts, or others equal to them, are then put together in another position or form. They make "aliam ... figuram priori æquipollentem seu ejusdem Areæ", another figure with the same area [@commercium1712, p. 59].

His example cuts one figure in two ways. "Ea, ductis rectis BD parallelis, resolvi potest in Trapezia 1B2D, 2B3D, &c. Sed, ductis rectis convergentibus ED, resolvi potest in Triangula E1D2D, E2D3D, &c." [@commercium1712, p. 59] Parallel lines cut it into trapezia, and lines that meet at one point $E$ cut it into triangles. If the trapezia of a second curve are equal to these triangles, one by one, then the two figures have the same area [@commercium1712, p. 59]. Leibniz says that such things contain "Indivisibilium Methodum generalissime conceptam", the [[method-of-indivisibles|method of indivisibles]] in its most general form [@commercium1712, p. 59]. Cavalieri's parallel sections of @sec:ancl-quadrature are one case of it.

## The quarter circle of the letter

Page 60 applies the method to a quarter circle. The radius is $AQ = r$, the abscissa from the vertex $A$ is $x$, and the ordinate is $y$, with "Æquatio pro Circulo $2rx - x^2 = y^2$" [@commercium1712, p. 60]. The line from $A$ through the point $D$ of the circle meets the line $QC$, produced, at a point $N$, and $QN$ is called $z$. Then the letter gives
$$ x = \frac{2r^3}{r^2 + z^2} , \qquad y = \frac{2zr^2}{r^2 + z^2} $$
[@commercium1712, p. 60]. By similar triangles $z = ry/x$, and these two formulas satisfy the equation of the circle.

Leibniz then lets $z$ change by an infinitely small $\beta$, and he computes the change of $x$. The strip between the two ordinates has the width $4r^3 z\beta/(r^2 + z^2)^2$ [@commercium1712, p. 60]. The rectangle under the ordinate $y$ is then $8r^5z^2\beta/(r^2 + z^2)^3$. He draws a new curve whose ordinate over the abscissa $z$ is
$$ NP = \frac{8r^5 z^2}{(r^2 + z^2)^3} = \frac{8r^5 z^2}{r^6 + 3r^4z^2 + 3r^2z^4 + z^6} $$
[@commercium1712, p. 60]. Its rectangles are equal to those of the circle, one by one, so the two areas are equal. The new ordinate is rational in $z$, so Mercator's division gives it as a series. "Quod cum facillimum sit facere hic omitto." [@commercium1712, p. 60] As this is easy, I leave it out here.

In modern terms, $x$ runs from 0 to $r$ while $z$ runs down from $\infty$ to $r$, and the letter claims
$$ \int_0^r \sqrt{2rx - x^2}\, dx = \int_r^{\infty} \frac{8r^5 z^2}{(r^2 + z^2)^3}\, dz . $$
For $r = 1$ both sides are $\pi/4$. Our own midpoint sum of 200000 terms for the right side, after the change $z = 1/t$, gives $0.785398163398$. This differs from $\pi/4$ by about $10^{-12}$. The same page has a footnote of the editors of 1712 on this method, and @sec:ancl-priority reads it.

On p. 61 Leibniz gives the series. Let a sector of a conic have the tangent $t$ at the vertex. Then the sector is "$\frac{t}{1} \pm \frac{t^3}{3} + \frac{t^5}{5} \pm \frac{t^7}{7}$ &c.", with $+$ for the hyperbola and $-$ for the circle or the ellipse [@commercium1712, p. 61]. If the square about the circle is 1, the circle is "$\frac11 - \frac13 + \frac15 - \frac17$ &c." [@commercium1712, p. 61]. He adds that this expression "jam Triennio abhinc & ultra a me communicata amicis" [@commercium1712, p. 61]. That is, he had sent it to friends three years before or more. We opened no letter of 1673, so this date is Leibniz's own statement.

## The characteristic triangle

The modern form of the transmutation uses a small triangle at each point of the curve. Let $y = f(x)$ be a curve, and let $P = (x, y)$ be a point of it. Take a step $dx$ along the axis, and put $dy = f^{\prime}(x)\, dx$ and $ds = \sqrt{dx^2 + dy^2}$. The right triangle with the legs $dx$ and $dy$ and the hypotenuse $ds$ on the tangent at $P$ is the **characteristic triangle** at $P$. Its shape is the shape of the tangent, and its size is free. @fig:ancl-char-triangle draws it large.

::: figure fig:ancl-char-triangle {fig=f12-ancl-char-triangle width=0.62}
The characteristic triangle $QRP$ at the point $P$ of a curve, with the legs $dx$ and $dy$ and the hypotenuse $ds$ on the tangent. The tangent meets the vertical axis at $(0, z)$, with $z = y - x\,y^{\prime}$. The triangle $OQP$ has the base $ds$ and the height $p$, the distance from $O$ to the tangent. Since $p\,ds = z\,dx$, its area is $\frac12 z\,dx$.
:::

The tangent at $P$ meets the vertical axis at the height
$$ z = f(x) - x f^{\prime}(x) . $$ {#eq:ancl-intercept}
Join $O$ to the two ends of the hypotenuse. This gives a thin triangle $OQP$ with the base $ds$. Its height is the distance $p$ from $O$ to the tangent. The right triangle with the hypotenuse $z$ on the axis and the leg $p$ is similar to the characteristic triangle, so $p : z = dx : ds$. So the thin triangle has the area $\frac12 p\,ds = \frac12 z\,dx$. The thin triangles from $O$ fill the region between the curve and the two lines from $O$ to its ends. Leibniz's triangles $E\,1D\,2D$ on p. 59 are triangles of this kind, with the vertex $E$ in place of $O$. This is the geometry behind the following statement.

::: proposition prop:ancl-transmutation (Leibniz's transmutation) {lean="none: the proof is integration by parts, which Mathlib has as intervalIntegral.integral_mul_deriv_eq_deriv_mul"}
Let $0 \le b < a$, and let $f$ be differentiable on $[b, a]$ with a continuous derivative. Put $z(x) = f(x) - x f^{\prime}(x)$. Then
$$ \int_b^a f(x)\, dx = \frac12 \big( a f(a) - b f(b) \big) + \frac12 \int_b^a z(x)\, dx . $$ {#eq:ancl-transmutation}
:::

::: proof
The functions $f$ and $z$ are continuous on $[b, a]$, so both integrals exist. Apply integration by parts (@thm:integration-by-parts) to the functions $x$ and $f$, whose derivatives $1$ and $f^{\prime}$ are continuous:
$$ \int_b^a x f^{\prime}(x)\, dx = a f(a) - b f(b) - \int_b^a f(x)\, dx . $$
By the linearity of the integral,
$$ \int_b^a z(x)\, dx = \int_b^a f(x)\, dx - \int_b^a x f^{\prime}(x)\, dx = 2 \int_b^a f(x)\, dx - \big( a f(a) - b f(b) \big) . $$
Solve this for $\int_b^a f(x)\,dx$. This gives @eq:ancl-transmutation.
:::

For $b = 0$ the proposition has a picture. The term $\frac12 a f(a)$ is the triangle with the vertices $O$, $(a, 0)$ and $(a, f(a))$. The term $\frac12 \int_0^a z\,dx$ is the sum of the thin triangles, the region between the curve and the line from $O$ to $(a, f(a))$. The proof with the integral replaces the sum of infinitely many triangles.

## The series for the circle

Take the circle $y^2 = 2x - x^2$ of radius 1 through $O$, and the arc over $[0, 1]$. So $f(x) = \sqrt{2x - x^2}$, and the area under the arc is a quarter of the disk, $\pi/4$. Here $f^{\prime}(x) = (1 - x)/f(x)$, and @eq:ancl-intercept gives
$$ z = f(x) - \frac{x(1 - x)}{f(x)} = \frac{2x - x^2 - x + x^2}{f(x)} = \frac{x}{y} . $$
The derivative of $f$ is not bounded at $0$. So we use the proposition on $[b, 1]$ for $0 < b < 1$, and then we let $b$ tend to $0$. The term $b f(b)$ tends to 0. The function $z = \sqrt{x/(2 - x)}$ is continuous on $[0, 1]$, so its integral over $[b, 1]$ tends to its integral over $[0, 1]$. We get
$$ \frac{\pi}{4} = \frac12 + \frac12 \int_0^1 z\, dx . $$

Now we change the variable to $z$. From $z^2 = x/(2 - x)$ we get $x = 2z^2/(1 + z^2)$. This function of $z$ increases from 0 to 1 on $[0, 1]$, with the continuous derivative $x^{\prime}(z) = 4z/(1 + z^2)^2$. By the rule of substitution (@thm:substitution) and then integration by parts,
$$ \int_0^1 z\, dx = \int_0^1 z\, x^{\prime}(z)\, dz = 1 - \int_0^1 \frac{2z^2}{1 + z^2}\, dz . $$
So
$$ \frac{\pi}{4} = 1 - \int_0^1 \frac{z^2}{1 + z^2}\, dz = \int_0^1 \frac{dz}{1 + z^2} . $$
The last integral is $\arctan 1$, and the series of Leibniz (@prop:leibniz-pi) expands it:
$$ \frac{\pi}{4} = 1 - \frac13 + \frac15 - \frac17 + \dots $$ {#eq:ancl-leibniz-series}

The package checks the two sides of the transmutation for this circle. A midpoint sum with $10^6$ steps gives the area to eight places. The right side, computed in the variable $z$, gives $\pi/4$ to twelve places. Its test also checks $z = x/y = y - x\,y^{\prime}$ and $x = 2z^2/(1 + z^2)$ at four points. The series converges slowly: after 1000 terms the error is $2.5 \cdot 10^{-4}$.

The route of the letter is not this one. It uses the line $AD$ from the vertex, not the tangent, and its new curve is $8r^5z^2/(r^2 + z^2)^3$. Both routes change the variable to a $z$ that makes the ordinate rational, and both end with a division of series.

## Newton on the series of Leibniz

Newton answered in his letter of 24 October 1676 (@sec:ancl-newton). He writes "Per Seriem Leibnitii etiam", by the series of Leibniz too, and he states a relation between two series [@commercium1712, p. 79]. The first series is "1 − 1/7 + 1/9 − 1/15 + 1/17 − 1/23 + 1/25 − 1/31 + 1/33 &c." [@commercium1712, p. 79]. The second is the whole series "1 − 1/3 + 1/5 − 1/7 + 1/9 − 1/11 + &c." [@commercium1712, p. 79]. The first is to the second "ut 1+√2 ad 2", as $1 + \sqrt2$ is to 2 [@commercium1712, p. 79]. In modern terms the first series keeps the terms with the denominators $8k + 1$ and $8k + 7$. The claim is
$$ \sum_{k=0}^{\infty} \Big( \frac{1}{8k + 1} - \frac{1}{8k + 7} \Big) = \frac{1 + \sqrt2}{2} \cdot \frac{\pi}{4} . $$
The package adds $10^7$ pairs of terms and gets the ratio $(1 + \sqrt2)/2 = 1.2071068$ to seven places. The letter gives no proof on this page.

## The paper of 1684

The title of the paper begins "Nova methodus pro maximis et minimis, itemque tangentibus" [@leibniz1684, p. 467]. It goes on "quæ nec fractas, nec irrationales quantitates moratur, & singulare pro illis calculi genus" [@leibniz1684, p. 467]. That is, a new method for maxima and minima, and also for tangents. Fractions and irrational quantities do not stop it, and it has a special kind of calculus for them. It is signed "per G.G.L." and starts on p. 467 of the issue of October 1684 [@leibniz1684, p. 467]. It ends on p. 473, where the next review of the issue begins [@leibniz1684, p. 473].

Leibniz sets up his letters on p. 467. The curves have the ordinates $v, w, y, z$ over the abscissa $x$ on the axis $AX$, and their tangents meet the axis at $B, C, D, E$. "Jam recta aliqua pro arbitrio assumta vocetur dx" [@leibniz1684, p. 467]. Now let a line taken at will be called $dx$. The line that is to $dx$ as $v$ is to $VB$ "vocetur dv", is called $dv$ [@leibniz1684, p. 467]. It is "differentia ipsarum v", the difference of the $v$ [@leibniz1684, p. 467].

So $dx$ is a finite line that we may choose, and $dv$ is fixed by the tangent. The print has $VB$, the tangent itself, in this place. The slope of the tangent at $V$ is $v : XB$, with the segment $XB$ of the axis under the tangent. On p. 473 Leibniz puts a segment of the axis in the same place [@leibniz1684, p. 473]. There he writes "XW seu w ad XC seu a, ut dw ad dx". With $XB$, the definition says in modern terms
$$ dv = v^{\prime}(x)\, dx . $$
This is the modern differential of $v$, with $dx$ any number.

The rules follow on the same page. For a constant $a$, "erit da æqualis 0, & d ax erit æqu. a dx" [@leibniz1684, p. 467]. For the sum, $d(z - y + w + x) = dz - dy + dw + dx$. "Multiplicatio, d xv æqu. x dv + v dx" [@leibniz1684, p. 467]. In the notation of the print:
$$ d(xv) = x\,dv + v\,dx , \qquad d\frac{v}{y} = \frac{\pm v\,dy \mp y\,dv}{yy} $$
[@leibniz1684, p. 467]. On p. 468 he explains the double signs. They are "Signa Ambigua, ut nuper in divisione" [@leibniz1684, p. 468]. We read them so that the fraction is positive when $v/y$ grows with $x$ [@leibniz1684, p. 468]. With the lower signs, the rule is the quotient rule $(y\,dv - v\,dy)/y^2$. These are the sum, product and quotient rules of N1 (@thm:derivative-rules), written with differentials.

## Maxima and inflections

The rule for maxima is on p. 468. Where the ordinates $v$ neither grow nor shrink, "adeoque fit dv æqu. 0", so $dv = 0$ [@leibniz1684, p. 468]. There the ordinate "est maxima (vel si convexitatem Axi obverteret, Minima)", and the tangent is parallel to the axis [@leibniz1684, p. 468]. So it is a maximum, or a minimum if the curve turns its convex side to the axis. There it does not matter whether $dv$ is positive or negative, "nam +0 æqu. −0", for $+0$ equals $-0$ [@leibniz1684, p. 468]. In modern form this is Fermat's rule of N1 (@thm:fermat-extremum): at an interior maximum of a differentiable function, $v^{\prime}(x) = 0$.

The same page uses the second differences $ddv$, the "differentiæ differentiarum", for the concave and convex sides of a curve. It names the "punctum flexus contrarii", the point of inflection [@leibniz1684, p. 468]. At such a point $ddv$ is 0 while $v$ and $dv$ are not [@leibniz1684, p. 468]. He then compares the two problems. "Unde etiam problema flexus contrarii non duas ut problema maximæ, sed tres habet radices æquales." [@leibniz1684, p. 468] So the problem of inflection has not two equal roots, like the problem of the maximum, but three. In modern terms, take a polynomial $v$ and a point $c$. At a maximum, $v(x) - v(c)$ has a double root at $c$. At an inflection, $v(x)$ minus its tangent line at $c$ has a root of order at least three. The comparison of $f(A)$ with $f(A + E)$ in @sec:ancl-fermat looks at the same two nearby values.

The paper ends on p. 473 with a claim and an example. The rules are "initia ... tantum Geometriæ cujusdam multo sublimioris", only the beginnings of a much higher geometry [@leibniz1684, p. 473]. Its problems are such "quæ sine calculo nostro differentiali aut simili non temere quisquam pari facilitate tractabit" [@leibniz1684, p. 473]. In our English: no one will easily treat them with the same ease without our differential calculus or a similar one.

The example is a problem that Florimond de Beaune set to Descartes. Leibniz says that Descartes tried it "sed non solvit", but did not solve it [@leibniz1684, p. 473]. We must find a curve $WW$ whose segment $XC$ of the axis under the tangent is always the same line $a$. From "w ad XC seu a, ut dw ad dx", with $dx$ a constant $b$, he gets $w = \frac{a}{b}\, dw$ [@leibniz1684, p. 473]. So the $w$ are proportional to their differences. If the $x$ are in arithmetic progression, the $w$ are in geometric progression. So "linea ergo WW logarithmica est", the curve is the logarithmic line [@leibniz1684, p. 473]. In modern terms, $w^{\prime} = w/a$, so $w = Ce^{x/a}$, and the segment under the tangent is $w/w^{\prime} = a$.

We read pp. 467, 468 and 473 on the images, and not pp. 469 to 472. The restatement changes the meaning of $dx$. In 1684 it is a line that we choose, and $dv$ is a line fixed by the tangent, so the rules are facts about tangents. Leibniz fixes the signs by the figure, not by a rule of algebra. The modern derivative is a limit, and the rules of N1 are proved from that limit.

::: check chk:ancl-leibniz

1. Use the rule for $d(xv)$ twice to find $d(x^2 v)$.
2. For $f(x) = x^2$, find $z = f - x f^{\prime}$, and check @eq:ancl-transmutation on $[0, 1]$.
3. Check that the curve $w = e^{x/a}$ has the segment $a$ of the axis under each tangent.
:::
