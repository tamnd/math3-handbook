---
title: False position, the frustum and the circle
---

Three Egyptian problems close the mathematics of the chapter. Each has a rule that we can prove, and each raises a question that the text does not answer.

## Single false position

Problem 24 of the Rhind papyrus begins: "A quantity whose seventh part is added to it becomes 19" [@peet1923, p. 61]. The scribe takes the trial number 7, whose seventh part is 1, and gets $7 + 1 = 8$. Then he divides 19 by 8, which gives $2 + 1/4 + 1/8$, and multiplies by 7. The answer is $16 + 1/2 + 1/8$. The proof is a check: one seventh is $2 + 1/4 + 1/8$, and the total is 19 (p. 61). Peet calls the method a "false supposition" followed by a proportion (p. 60).

In modern terms we solve $f(x) = c$. The method of **single false position** takes a guess $g$, computes $f(g)$, and gives the answer $g \cdot c/f(g)$. Here $f(x) = x + x/7$, $g = 7$ and $c = 19$.

::: proposition prop:meso-false-position (When single false position works) {lean="none: a fact about linear functions used for one historical method"}
Let $f(x) = kx + m$ with $k \ne 0$, and let $c$ be a number. If $m = 0$, then for every guess $g \ne 0$ the number $g c/f(g)$ solves $f(x) = c$. If $m \ne 0$, then a guess $g$ with $f(g) \ne 0$ gives the solution only if $g$ is already the solution.
:::

::: proof
Let $m = 0$. Then $f(g) = kg \ne 0$ and $f(gc/(kg)) = k \cdot c/k = c$.

Let $m \ne 0$. The solution is $x^* = (c - m)/k$. Write $x_g = gc/(kg + m)$. Then $x_g = x^*$ means $gck = (c - m)(kg + m)$. Expand the right side to $ckg + cm - mkg - m^2$. The equation becomes $0 = m(c - kg - m)$. Since $m \ne 0$, this says $kg = c - m$, that is, $g = x^*$.
:::

For $x + 1 = 3$ the guess 1 gives $1 \cdot 3/2 = 3/2$, but the solution is 2. Problems 24 and 25 of the papyrus both have the form $kx = c$ (p. 61). Double false position, with two guesses, also solves $kx + m = c$, but it is a different method.

## The frustum of the Moscow papyrus

Touraeff published the problem of the Moscow papyrus in 1917. In his translation the scribe squares 4 to get 16, doubles 4 to get 8, squares 2 to get 4, and adds them to get 28. He takes a third of 6, which is 2, and takes 28 twice. "This is the 56. You will find it correct." [@touraeff1917, p. 101]. Touraeff saw that the steps follow our formula for the volume of a frustum of a pyramid, with a square base of side 4, a square top of side 2 and height 6 (@fig:meso-frustum). He could not see how the scribe came to the mean proportional area $\sqrt{4 \cdot 16} = 8$, and wrote that "it can be only empirically" (p. 101).

Peet adds a doubt. The solution is correct if the 6 is the vertical height, but the word may mean the slant height of the figure. "On present evidence we have no means of deciding this" [@peet1923, p. 93]. A recent preprint (not refereed) calls the text problem 14. It suggests that the scribes cut three copies of the frustum into three boxes, as Liu Hui did about 2000 years later [@siegmundschultze2022]. Its author says that he is not a specialist and argues from secondary sources.

::: figure fig:meso-frustum {fig=f12-meso-frustum width=0.5}
A frustum with bottom side $a$, top side $b$ and height $h$. Its slanted edges meet at the apex of a pyramid of height $H$. In the Moscow problem, $a = 4$, $b = 2$, $h = 6$ and $H = 12$.
:::

::: proposition prop:meso-frustum (The volume of a frustum) {lean="none: a volume formula proved from the volume of a pyramid in school geometry"}
A plane parallel to the base cuts a pyramid with a square base of side $a$. The part between the base and the plane is a frustum with a square top of side $b$, where $0 < b < a$, and height $h$. Its volume is
$$ V = \frac{h}{3}\left(a^2 + ab + b^2\right). $$ {#eq:meso-frustum}
:::

::: proof
Let $H$ be the height of the pyramid. The plane cuts off a smaller pyramid of height $H - h$. The dilation with center at the apex and ratio $(H - h)/H$ maps the base onto the top, so $b = a(H - h)/H$. Hence $H = ah/(a - b)$ and $H - h = bh/(a - b)$. By @thm:cone-pyramid-volume, the frustum has the volume
$$ \begin{aligned} V &= \frac{1}{3} a^2 H - \frac{1}{3} b^2 (H - h) = \frac{h}{3} \cdot \frac{a^3 - b^3}{a - b} \\ &= \frac{h}{3}\left(a^2 + ab + b^2\right). \end{aligned} $$
The last step uses $a^3 - b^3 = (a - b)(a^2 + ab + b^2)$.
:::

With $a = 4$, $b = 2$ and $h = 6$, @eq:meso-frustum gives $2 \cdot 28 = 56$, the steps of the papyrus in order. The formula proves that the rule is right. It does not tell us how the scribes found it.

## The circle of Rhind 50

Problem 50 reads: "Method of reckoning a circular piece of land of diameter 9 khet. What is its area in land? You are to subtract one-ninth of it, namely 1; remainder 8." [@peet1923, p. 90]. Then the scribe multiplies 8 by 8 and gets 64. So the rule is $A = (d - d/9)^2 = (8d/9)^2$ (@fig:meso-rhind50).

::: figure fig:meso-rhind50 {fig=f12-meso-rhind50 width=0.45}
A circle of diameter 9 and a square of side 8 with the same center. The circle has the area $81\pi/4 \approx 63.62$, and the square has the area 64.
:::

The true area is $\pi d^2/4$. The two agree if $\pi = 4 \cdot 64/81 = 256/81 = 3.1605$. This value is 0.60% above $\pi$, and Peet judges the rule a good approximation (p. 21). The text gives no reason for the ninth.

::: check chk:meso-false-position

1. Rhind 25 asks for a quantity whose half is added to it to give 16 (p. 61). Solve it by false position with the guess 2.
2. Put $b = 0$ and then $b = a$ in @eq:meso-frustum. Which solids do you get?
3. A scribe subtracts a tenth of the diameter and squares. What value of $\pi$ does this rule imply?
:::
