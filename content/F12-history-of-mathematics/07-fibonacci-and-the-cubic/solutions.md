---
title: Solutions
---

## Check yourself

::: answer chk:rena-opening
1. $(\sqrt 3 - 1)^3 = 3\sqrt 3 - 9 + 3\sqrt 3 - 1 = 6\sqrt 3 - 10$, and $6\sqrt 3 = \sqrt{108}$.
2. The quotient is $x^2 + 2x + 10$ with remainder 0. Since $x^2 + 2x + 10 = (x + 1)^2 + 9 \ge 9$, it has no real root.
3. It is $\sqrt[3]{\sqrt{108} + 10}$: the cube root of the whole sum.
:::

::: answer chk:rena-fibonacci
1. The next two counts are $233 + 377 = 610$ and $377 + 610 = 987$.
2. $f(1.3688) = -0.000171$ and $f(1.3689) = 0.001939$, to six places. The first is negative, so the root lies between the two numbers.
3. The polynomial is monic. So by @thm:rrt-rational-root a rational root is an integer that divides 20.
:::

::: answer chk:rena-priority
1. Tartaglia's Quesiti gives 25 March 1539, in the heading of Quesito XXXIIII on fol. 120r. Cardano's chapter XI gives "about thirty years ago" on fol. 29v, which is about 1515.
2. The poem asks for two numbers that differ by the given number. These are $u^3$ and $v^3$, so $u$ and $v$ are their cube roots.
3. No source that we opened gives the year. A year from a book that we did not open would be a fact without a source.
:::

::: answer chk:rena-cardano
1. Here $D = 4 + 1 = 5$, so $u^3 = \sqrt 5 + 2$ and $v^3 = \sqrt 5 - 2$. Now $\bigl((1 + \sqrt 5)/2\bigr)^3 = (16 + 8\sqrt 5)/8 = 2 + \sqrt 5$. In the same way $v = (\sqrt 5 - 1)/2$, and $u - v = 1$. Check: $1 + 3 = 4$.
2. Positive $u$ and $v$ give $uv > 0$, so $uv = p/3 < 0$ is impossible.
3. It is a cube equal to things and a number, the type of chapter XII.
:::

::: answer chk:rena-imaginary
1. The sum is $5 + 5 = 10$. The product is $25 - (\sqrt{-15})^2 = 25 + 15 = 40$.
2. Here $p = -7$ and $q = 6$, so $D = 9 - 343/27 = -100/27$. The roots give $\Delta = \bigl((1 - 2)(1 + 3)(2 + 3)\bigr)^2 = 400$, and $-108D = 400$.
3. No. It has the rational root 1, so it is reducible over $\mathbb{Q}$. The rule still needs $\sqrt D$ with $D < 0$, but the roots are rational.
:::

::: answer chk:rena-bombelli
1. With $a = 2$ and $b = -1$, the real part is $8 - 6 = 2$ and the part with $i$ is $-12 + 1 = -11$. So $(2 - i)^3 = 2 - 11i$.
2. $(-i)(-i) = i^2 = -1$.
3. The product of the two cube roots is $5\omega$, not $p/3 = 5$. The sum is $1.8660 + 3.2321i$, which is not real, and the cubic has three real roots.
:::

::: answer chk:rena-ferrari
1. Multiply by $6x$: $36 + 6x^2 + x^4 = 60x$.
2. The difference is $2y(x^2 + 6) + y^2 + 6x^2 + 60x = (2y + 6)x^2 + 60x + y^2 + 12y$, the right side of @eq:rena-ferrari-square.
3. $(z - 5)^3 + 15(z - 5)^2 + 36(z - 5) = z^3 - 39z + 70$. Setting this equal to 450 gives $z^3 = 39z + 380$.
:::

::: answer chk:rena-viete
1. Here $m = 1$ and $\cos\theta = 2/2 = 1$, so $\theta = 0$. The roots are $2$ and $-1$, and $-1$ is a double root: $(x - 2)(x + 1)^2 = x^3 - 3x - 2$.
2. Here $m = \sqrt 2$, so $2m^3 = 4\sqrt 2 = 5.657 < 20$. Then $\cos\theta = 20/5.657 > 1$, and no angle exists. The cubic has only one real root.
3. $B$ stands for a given magnitude. $A$ and $E$ are vowels, so they stand for sought magnitudes.
:::

::: answer chk:rena-notation
1. $x^3 = 15x + 4$.
2. In words, "cubus & 6 positiones, aequantur 20" (fol. 30r). With the signs of fol. 74r it is "1 cubus p: 6 positionibus aequantur 20".
3. "bicause noe .2. thynges, can be moare equalle".
:::

## Exercises

::: solution exr:rena-six-twenty
Here $a^3 - b^3 = (\sqrt{108} + 10) - (\sqrt{108} - 10) = 20$ and $(ab)^3 = 108 - 100 = 8$, so $ab = 2$. Put $x = a - b$. Then $x^3 = a^3 - b^3 - 3ab(a - b) = 20 - 6x$, so $x$ is a root of $x^3 + 6x = 20$. By @chk:rena-opening this cubic has the one real root 2, so $a - b = 2$.
:::

::: solution exr:rena-parts
The parts $x$ and $10 - x$ have the product $x(10 - x) = 40$, so $x^2 - 10x + 40 = 0$. The formula gives $x = 5 \pm \sqrt{25 - 40} = 5 \pm \sqrt{-15}$. Their product is $25 - (-15) = 40$. This is Cardano's problem of fol. 66r.
:::

::: solution exr:rena-two-i
$(2 + i)^3 = 8 + 12i + 6i^2 + i^3 = 8 + 12i - 6 - i = 2 + 11i$. Its conjugate gives $(2 - i)^3 = 2 - 11i$. Since $\sqrt{-121} = 11i$, the choices $2 + i$ and $2 - i$ of the cube roots give the sum 4. Their product is $5 = p/3$, as the rule needs.
:::

::: solution exr:rena-rabbits
Let $c_n$ be the count after month $n$, with $c_0 = 1$ and $c_1 = 2$. The first pair bears at once, and a pair born in month $k$ bears from month $k + 2$ on. So the pairs that bear in month $n$ are the pairs that lived after month $n - 2$. Hence $c_n = c_{n-1} + c_{n-2}$. The counts are 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233 and 377, and the twelfth is 377.
:::

::: solution exr:rena-flos-shift
With $x = y - \frac23$ we get $x^3 = y^3 - 2y^2 + \frac43y - \frac{8}{27}$ and $2x^2 = 2y^2 - \frac83y + \frac89$. Also $10x = 10y - \frac{20}{3}$. The sum minus 20 is $y^3 + \frac{26}{3}y - \frac{704}{27}$. So $p = \frac{26}{3}$, $q = \frac{704}{27}$, and $(q/2)^2 + (p/3)^3 = \frac{123904}{729} + \frac{17576}{729} = \frac{141480}{729} = \frac{5240}{27}$.
:::

::: solution exr:rena-flos-candidates
The values are $f(1) = -7$, $f(-1) = -29$, $f(2) = 16$, $f(-2) = -40$, $f(4) = 116$ and $f(-4) = -92$. Then $f(5) = 205$, $f(-5) = -145$, $f(10) = 1280$, $f(-10) = -920$, $f(20) = 8980$ and $f(-20) = -7420$. None is 0.
:::

::: solution exr:rena-flos-root
Here $D = 5240/27 = 194.0740740741$. The rule gives $y = \sqrt[3]{\sqrt D + q/2} - \sqrt[3]{\sqrt D - q/2}$, and $x = y - 2/3 = 1.3688081078214$. Newton's step is $x \mapsto x - f(x)/f^{\prime}(x)$ with $f^{\prime}(x) = 3x^2 + 4x + 10$. From $x = 1$ it reaches the same 13 places. Exact fractions give $1;22,7,42,33,4,40 = 1.3688081078532\dots$. The difference from the root, computed to 40 digits, is $3.19 \cdot 10^{-11}$.
:::

::: solution exr:rena-flos-field
Irreducibility is part 2 of @prop:rena-flos: a factor of degree 1 would give a rational root. Let $\alpha$ be the root. If $\alpha \in K = \mathbb{Q}(\sqrt a, \sqrt b)$, then $\mathbb{Q} \subseteq \mathbb{Q}(\sqrt a) \subseteq K$ is a tower in which each step has degree 1 or 2. So $[K : \mathbb{Q}]$ divides 4. The tower law gives that $[\mathbb{Q}(\alpha) : \mathbb{Q}] = 3$ divides $[K : \mathbb{Q}]$. This is false.
:::

::: solution exr:rena-casus-example
Here $p = -3$ and $q = 1$, so $D = \frac14 - 1 = -\frac34$. Put $t = 2\cos\varphi$. Then $t^3 - 3t + 1 = 2(4\cos^3\varphi - 3\cos\varphi) + 1 = 2\cos 3\varphi + 1$. This is 0 when $\cos 3\varphi = -\frac12$, so for $3\varphi = \frac{2\pi}{3}, \frac{4\pi}{3}, \frac{8\pi}{3}$. These give the three distinct numbers $2\cos\frac{2\pi}{9} = 1.5320888862$, $2\cos\frac{4\pi}{9} = 0.3472963553$ and $2\cos\frac{8\pi}{9} = -1.8793852416$. Then $-4p^3 - 27q^2 = 108 - 27 = 81$. The product of the differences of the three numbers is $9.0000000000$ in absolute value, and its square is 81.
:::

::: solution exr:rena-casus-identity
With $r_3 = -(r_1 + r_2)$ we get $p = r_1r_2 + (r_1 + r_2)r_3 = -(r_1^2 + r_1r_2 + r_2^2)$ and $q = -r_1r_2r_3 = r_1r_2(r_1 + r_2)$. Put $s = r_1 + r_2$ and $d = r_1 - r_2$. Then $r_1 - r_3 = 2r_1 + r_2$ and $r_2 - r_3 = r_1 + 2r_2$, so $(r_1 - r_3)(r_2 - r_3) = 2s^2 + r_1r_2$. With $r_1r_2 = (s^2 - d^2)/4$ this is $(9s^2 - d^2)/4$. So the left side is $d^2(9s^2 - d^2)^2/16$. On the right, $p = -(3s^2 + d^2)/4$ and $q = s(s^2 - d^2)/4$. So
$$ -4p^3 - 27q^2 = \frac{(3s^2 + d^2)^3 - 27s^2(s^2 - d^2)^2}{16} . $$
The numerator expands to $d^6 - 18s^2d^4 + 81s^4d^2$, which is $d^2(9s^2 - d^2)^2$. A program confirms the identity at random points.
:::

::: solution exr:rena-viete-exact
Here $m = \sqrt 5$ and $\cos\theta = 2/(5\sqrt 5)$. Let $\varphi = \theta/3$, so $0 \le \varphi \le \pi/3$. Then $c = \cos\varphi$ lies in $[1/2, 1]$, and $4c^3 - 3c = \cos\theta$ by the formula for the cosine of a triple angle. The number $c = 2/\sqrt 5$ is a solution, since $4c^3 - 3c = (32/5 - 6)/\sqrt 5 = 2/(5\sqrt 5)$. The derivative $12c^2 - 3$ is positive for $c > 1/2$, so $4c^3 - 3c$ increases on $[1/2, 1]$, and no other $c$ there is a solution. So $\cos\varphi = 2/\sqrt 5$, and then $\sin\varphi = 1/\sqrt 5$. The first root is $2\sqrt 5 \cdot 2/\sqrt 5 = 4$. By the formula for the cosine of a difference,
$$ 2\sqrt 5\cos\left(\varphi - \frac{2\pi}{3}\right) = 2\sqrt 5\left(-\frac12 \cdot \frac{2}{\sqrt 5} + \frac{\sqrt 3}{2} \cdot \frac{1}{\sqrt 5}\right) = -2 + \sqrt 3 . $$
The third angle $\varphi - 4\pi/3$ has the sine $-\sqrt 3/2$ in the same formula, so it gives $-2 - \sqrt 3$.
:::

::: solution exr:rena-resolvent
Add $2y(x^2 + 6) + y^2$ to both sides. The left side is $(x^2 + 6 + y)^2$, and the right side is $(2y + 6)x^2 + 60x + y^2 + 12y$. A quadratic $Ax^2 + Bx + C$ with $A \ne 0$ is a square of a polynomial of degree 1 exactly when $B^2 = 4AC$. So $3600 = 4(2y + 6)(y^2 + 12y)$. This is $2y^3 + 30y^2 + 72y = 900$, and division by 2 gives the cubic.
:::

::: solution exr:rena-ferrari-compute
Here $190^2 - 13^3 = 33903$ and $\sqrt{33903} = 184.1276730967$. The cube roots of $190 \pm 184.1276730967$ are $7.2056518964$ and $1.8041393321$, so $z = 9.0097912285$ and $y_0 = 4.0097912285$. Then $\lambda = 3.7442732882$ and $\mu = 8.0122356705$. The factor $x^2 - \lambda x + 6 + y_0 - \mu$ has the roots $3.0998744240$ and $0.6443988642$. The other factor has the roots $-1.8721366 \pm 3.8101353i$.

The print has $287\frac12$ in the place of 190 and $80449\frac14$ in the place of 33903. It also subtracts 5. Its value is $4.866081554$, and it gives 645.58 on the left side of the cubic. Now $287\frac12 = 575/2$, and $287\frac12^2 - 13^3 = 80459\frac14$. So the printed expression is not the rule for $z^3 = 39z + 575$ either. The sources that we opened do not say how the numbers arose.
:::

::: solution exr:rena-cube-four
Here $u = \sqrt[3]{4} = 1.5874010520$ and $x = u - 1 = 0.5874010520$. The rule needs $uv = p/3$ and $u^3 - v^3 = q$, so $p = 3u = 4.7622031559$ and $q = 3$. The cube of side $u$ cuts into a cube of side $x$, a cube of side 1, three boxes $x \times x \times 1$ and three boxes $x \times 1 \times 1$. Their volumes are $x^3 = 0.2026768565$, $1$, $x^2 = 0.3450399959$ for each of the first three boxes and $x = 0.5874010520$ for each of the last three. The sum is $0.2026768565 + 1 + 1.0351199876 + 1.7622031559 = 4.0000000000$. And $x^3 + px = 0.2026768565 + 2.7973231435 = 3$.
:::

::: solution exr:rena-real-roots
Write the rule as $t = u + v$ with $u^3 = -q/2 + \sqrt D$, $v^3 = -q/2 - \sqrt D$ and $uv = -p/3$, as in @thm:rrt-cardano. For any such $u$ and $v$, $t^3 = u^3 + v^3 + 3uv(u + v) = -q - pt$, so $t$ is a root.

Suppose that the cubic has exactly one real root. If $p = q = 0$, the root is 0 and the rule gives 0. Otherwise the cases of @prop:rena-casus give $D > 0$. Then $u^3$ and $v^3$ are real. Take the real cube roots. Since $u^3v^3 = q^2/4 - D = -(p/3)^3$, the real number $uv$ is $-p/3$. So $u + v$ is a real root, and it is the one real root.

Suppose now that the roots are real and distinct. By @prop:rena-casus, $D < 0$. So $\sqrt D$ is not real, and $u^3 = -q/2 + \sqrt D$ is not real for either choice of the square root. A real $u$ has a real cube. So every cube root $u$ is not real, and the same holds for $v$.
:::

::: solution exr:rena-poem
The opened sources answer the first question. Write $p$ for the number of things and $q$ for the number. The poem on fol. 120v has three cases [@tartaglia1554, fol. 120v].

1. "Quando chel cubo con le cose appresso / Se agguaglia à qualche numero": this is $x^3 + px = q$. Find $U$ and $V$ with $U - V = q$ and $UV = (p/3)^3$. Then "Delli lor lati cubi ben sottratti", the difference of their cube roots, is the thing: $x = \sqrt[3]{U} - \sqrt[3]{V}$. This is the type of chapter XI, "De cubo & rebus aequalibus numero" [@cardano1545, fol. 29v].
2. "Quando che'l cubo restasse lui solo", when the cube stays alone: this is $x^3 = px + q$. Cut the number into two parts $U$ and $V$ with the product $(p/3)^3$, so $U + V = q$. Then "Torrai li lati cubi insieme gionti", take the cube roots added: $x = \sqrt[3]{U} + \sqrt[3]{V}$. This is the type of chapter XII, "De cubo aequali rebus & numero" [@cardano1545, fol. 31r].
3. "El terzo poi de questi nostri conti / Se solue col secondo": the third is solved with the second. The poem does not name the type. The one type with a cube, things and a number that is left is $x^3 + q = px$. This is the type of chapter XIII, "De cubo & numero aequalibus rebus", and its proof starts "Hoc capitulum ex praecedenti trahitur", this chapter comes from the one before [@cardano1545, fol. 31v]. So both texts solve the third type with the second.

Each text gives things that the other lacks. The poem does not say how to find $U$ and $V$. The rule of chapter XI does: cube a third of the number of things, add the square of half the number, take the square root, and add half the number to it and subtract half the number from it [@cardano1545, fol. 30r]. The poem has no proof and no example. After it, Tartaglia writes that it speaks so clearly that Cardano will understand all of it "senz'altro essempio", with no other example [@tartaglia1554, fol. 120v]. Chapter XI has the proof by the cut of the cube, then the rule and two examples. Chapter XII gives a condition that the poem does not give. Its rule holds when the cube of a third of the number of things is not greater than the square of half the number. When the cube is greater, Cardano sends the reader to "quaestionem Alizam" [@cardano1545, fol. 31r and 31v]. This is the case of @sec:rena-imaginary. The poem gives what the Ars Magna does not give: a year and a place for Tartaglia's finding.

Two things stay open. First, no opened source shows how del Ferro or Tartaglia found the rule. Cardano says only that the contest with Fior gave Tartaglia the occasion to find it [@cardano1545, fol. 29v]. Second, we opened the reprint of 1554, not the first edition of 1546, so we do not know if the words of the poem changed.
:::
