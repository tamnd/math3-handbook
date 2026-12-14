---
title: Exercises
---

::: exercise exr:cx-parts {level=1}
Give the real part and the imaginary part of each number. Say whether it is real, purely imaginary, or neither.

(a) $6 - i$ (b) $-4$ (c) $7i$ (d) $\frac{2 + i}{3}$ (e) $i^2$ (f) $0$
:::

::: exercise exr:cx-compute {level=1}
Compute.

(a) $(4 + i) + (2 - 3i)$ (b) $(4 + i) - (2 - 3i)$ (c) $(4 + i)(2 - 3i)$ (d) $(1 + 2i)^2$ (e) $(2 - i)(2 + i)$ (f) $i(1 - i)$ (g) $(1 + i)^3$
:::

::: exercise exr:cx-powers {level=1}
Compute.

(a) $i^9$ (b) $i^{15}$ (c) $i^{42}$ (d) $(-i)^5$ (e) $i + i^2 + i^3 + \dots + i^8$ (f) $\frac{1}{i^3}$
:::

::: exercise exr:cx-conjugates {level=1}
Let $z = 2 - 5i$ and $w = -1 + 3i$. Compute $\overline{z}$, $\overline{w}$, $z\overline{z}$, $z + \overline{z}$ and $z - \overline{z}$. Then compute $\overline{zw}$ and $\overline{z}\,\overline{w}$, and compare.
:::

::: exercise exr:cx-solve-simple {level=1}
Solve in $\mathbb{C}$.

(a) $z^2 = -16$ (b) $z^2 = -7$ (c) $z^2 + 9 = 0$ (d) $z^2 + 2z + 2 = 0$
:::

::: exercise exr:cx-root-pitfall {level=1}
(a) Compute $\sqrt{-3} \cdot \sqrt{-12}$ and $\sqrt{(-3)(-12)}$.

(b) Compute $\sqrt{-3} \cdot \sqrt{12}$ and $\sqrt{(-3) \cdot 12}$.

(c) In which part does the rule $\sqrt{a}\sqrt{b} = \sqrt{ab}$ fail? Say why in one sentence.
:::

::: exercise exr:cx-divide {level=2}
Compute, and check (a) by multiplication.

(a) $\frac{1 + 3i}{1 - i}$ (b) $\frac{4 - 2i}{i}$ (c) $\frac{5}{2 - i}$ (d) $\frac{2 + i}{3 + 4i}$
:::

::: exercise exr:cx-equal-solve {level=2}
Find the real numbers $x$ and $y$.

(a) $(2x - y) + (x + y)i = 1 + 5i$ (b) $(x + yi)(1 + 2i) = 7 + 4i$
:::

::: exercise exr:cx-real-condition {level=2}
For which real numbers $t$ is $(1 + ti)(2 + i)$ real? For which is it purely imaginary?
:::

::: exercise exr:cx-quadratics {level=2}
Solve, and check (c) with the rules of Vieta.

(a) $z^2 - 6z + 13 = 0$ (b) $3z^2 - 2z + 1 = 0$ (c) $z^2 + z + 1 = 0$
:::

::: exercise exr:cx-from-roots {level=2}
(a) Find a quadratic equation with real coefficients and the solution $-1 + 4i$.

(b) Find a quadratic equation with the solutions $2i$ and $-2i$.

(c) Is there a quadratic equation with real coefficients and the two solutions $i$ and $1 + i$? Explain.
:::

::: exercise exr:cx-sqrt {level=2}
Find the square roots of $-5 + 12i$ and of $2i$, as in @ex:cx-sqrt-3-4i. Check one root of each by squaring.
:::

::: exercise exr:cx-false-proof {level=2}
A friend writes
$$ -1 = i \cdot i = \sqrt{-1} \cdot \sqrt{-1} = \sqrt{(-1)(-1)} = \sqrt{1} = 1. $$
Find the wrong step, and explain the error to your friend.
:::

::: exercise exr:cx-cardano-use {level=2}
Use @eq:cx-cardano to find a real solution of $x^3 = 6x + 6$. Check it without a calculator: let $u = \sqrt[3]{4}$ and $v = \sqrt[3]{2}$, and compute $uv$ and $u^3 + v^3$.
:::

::: exercise exr:cx-bombelli-other {level=2}
Divide $x^3 - 15x - 4$ by $x - 4$, and find the other two solutions of $x^3 = 15x + 4$. Compare with @fig:cx-opening.
:::

::: exercise exr:cx-associative {level=3}
Let $z = a + bi$, $w = c + di$ and $u = e + fi$. Prove $(zw)u = z(wu)$ with @eq:cx-product. This finishes the proof of @prop:cx-rules (b).
:::

::: exercise exr:cx-sqrt-general {level=3}
Let $a$ and $b$ be real numbers with $b \ne 0$, and let $(x + yi)^2 = a + bi$ with real $x$ and $y$.

(a) Show that $x^2 + y^2 = \sqrt{a^2 + b^2}$.

(b) Find $x^2$ and $y^2$. Show that $a + bi$ has exactly two square roots, and that they are opposite numbers.

(c) Use your formulas for $3 + 4i$, and compare with @ex:cx-sqrt-3-4i.
:::

::: exercise exr:cx-complex-coefficients {level=3}
Solve $z^2 - 3z + (3 - i) = 0$. Are the two solutions conjugates? Why does @thm:cx-quadratic not apply?
:::

::: exercise exr:cx-depress {level=3}
(a) Show that the substitution $x = y + 2$ turns $x^3 - 6x^2 + 9x - 4 = 0$ into $y^3 = 3y + 2$.

(b) Solve $y^3 = 3y + 2$ with @eq:cx-cardano, and find a solution $x$ of the first equation.

(c) Explain why the substitution $x = y - \frac{b}{3}$ turns each cubic $x^3 + bx^2 + cx + d = 0$ into a cubic with no $y^2$ term.
:::

::: exercise exr:cx-conj-poly {level=3}
Let $p(z) = z^3 + bz^2 + cz + d$ with real numbers $b$, $c$ and $d$.

(a) Prove that $p(\overline{z}) = \overline{p(z)}$ for each complex number $z$.

(b) Deduce that if $z$ is a solution of $p(z) = 0$, then $\overline{z}$ is a solution too.

(c) Check that $1 + i$ is a solution of $z^3 - 4z^2 + 6z - 4 = 0$, and find all three solutions.
:::

::: exercise exr:cx-z-squared-conj {level=4 source=andreescu2005}
Find all complex numbers $z$ with $z^2 = \overline{z}$.
:::

## Talk about it

1. A friend says: "The equation $x^2 + 1 = 0$ has no solution." Another friend says: "It has two solutions." Who is right? Agree on a sentence that is true in every case.
2. For a long time many mathematicians did not accept negative numbers either. Discuss what makes a new kind of number acceptable: rules that work, a picture, or uses in problems.
3. Why may we add complex numbers part by part, but not divide them part by part? Use @fig:cx-product-grid in your answer.
4. Project: find out more about the contest of 1535 and about the quarrel between Tartaglia and Cardano, and tell the story to the class. Say which parts are sure and which come from one side only.
