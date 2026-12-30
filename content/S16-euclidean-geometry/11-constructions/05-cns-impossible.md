---
title: Three problems that ruler and compasses cannot solve
---

## The three problems

Greek geometers of the fifth century BC posed three construction problems [@heath1921v1, Chapter VII]. In each one the tools are a ruler with no marks and compasses, and the rules are those of @sec:cns-rules.

1. Doubling the cube. Given the edge of a cube, construct the edge of a cube with twice its volume. With the given edge as the unit, this asks for the length $\sqrt[3]{2}$.
2. Trisecting the angle. Given an angle, construct an angle one third of its size.
3. Squaring the circle. Given a circle, construct a square with the same area. With the radius as the unit, the circle has the area $\pi$, so this asks for the length $\sqrt{\pi}$.

S12, Chapter 7, told the story of the altar of Delos, which belongs to the first problem. For more than two thousand years no one solved any of the three, and no one proved that they had no solution. The answers came in the nineteenth century, and they came from algebra.

## The answers

By @thm:cns-field and @rem:cns-only-these, the constructible lengths are exactly the positive numbers built from 1 by the four operations and square roots. Each number of this kind is a root of a polynomial equation with integer coefficients. For instance $x = \sqrt{2 + \sqrt3}$ gives $x^2 - 2 = \sqrt3$, so $(x^2 - 2)^2 = 3$, and $x^4 - 4x^2 + 1 = 0$. The degree is 4, a power of 2, because there are two square roots. Pierre Wantzel proved in 1837 that this is the general rule, and that it rules out the first two problems [@wantzel1837]. Ferdinand Lindemann proved in 1882 that $\pi$ is not a root of any such polynomial [@lindemann1882].

::: theorem thm:cns-impossible (The cube and the trisection)
(a) (Wantzel, 1837) A cubic equation $x^3 + px^2 + qx + s = 0$ with integer coefficients that has no root among the fractions has no constructible root. In particular $\sqrt[3]{2}$, a root of $x^3 - 2 = 0$, is not a constructible length, and the cube cannot be doubled.

(b) (Wantzel, 1837) The angle of $60^\circ$ cannot be trisected: an angle of $20^\circ$ cannot be constructed from a unit segment.
:::

::: theorem thm:cns-lindemann (The circle cannot be squared) {lean="none: Lindemann's theorem is quoted for its consequence, and its proof needs analysis far beyond this volume"}
(Lindemann, 1882) The number $\pi$ is not a root of any polynomial with integer coefficients other than the zero polynomial. So $\sqrt\pi$ is not a constructible length, and the circle cannot be squared.
:::

We do not prove these theorems in this book. The proof of @thm:cns-impossible uses the algebra of fields and their degrees, and it is in A5, Chapter 3. The proof of @thm:cns-lindemann uses calculus and is much harder. We can still see why (b) follows from (a). If an angle of $20^\circ$ could be constructed, then so could the right triangle with this angle and the hypotenuse 2, by dropping a perpendicular. Trigonometry in a later volume shows that its leg next to the angle, $x = 2\cos 20^\circ$, is a root of
$$ x^3 - 3x - 1 = 0 . $$
This cubic has no root among the fractions (@exr:cns-no-fraction), so by (a), $x$ is not a constructible length.

Part (b) does not say that no angle can be trisected. An angle of $90^\circ$ can: its third, $30^\circ$, is half of the angle of an equilateral triangle. An angle of $180^\circ$ and an angle of $45^\circ$ can be trisected too. The theorem says that no single construction works for every angle, because it fails for $60^\circ$.

::: pitfall pit:cns-impossible-meaning (What "impossible" means)
"No one can trisect an angle" does not mean "no one has found a way yet". It is a proved theorem, with exact rules: a ruler with no marks, compasses, and a finite number of steps. Each year people send "trisections" to mathematics departments. Each one breaks a rule: it uses a mark on the ruler, or an infinite number of steps, or it gives an angle that is only close to the third. A construction that is correct to one part in a million is still not exact, and an exact proof of a false claim does not exist. Before you check such a construction, measure: the error is often visible.
:::

A common false trisection cuts the opposite side into three equal parts. @fig:cns-wrong-trisection shows why it fails.

::: figure fig:cns-wrong-trisection {fig=s16-cns-wrong-trisection width=0.55}
In the isosceles triangle with apex angle $120^\circ$, the points $D$ and $E$ cut $BC$ into three equal parts. The angles at $A$ are $30^\circ$, $60^\circ$ and $30^\circ$, not three angles of $40^\circ$.
:::

@exr:cns-wrong-trisection proves that the middle angle is always the largest of the three.

## Other tools, and regular polygons

With other tools the problems can be solved. A ruler with two marks on it is enough to trisect every angle. The construction below is in a collection of lemmas that has come down to us under the name of Archimedes. The Greeks called a construction with a sliding marked ruler a *neusis*.

::: remark rem:cns-neusis (Trisection with a marked ruler)
Let $\angle AOB = 3x$ be an acute angle with $A$ and $B$ on a circle with centre $O$ and radius $r$ (@fig:cns-neusis). Mark two points at distance $r$ on a ruler. Lay the ruler through $B$, and slide and turn it until one mark $D$ lies on the line $AO$, beyond $O$, and the other mark $C$ lies on the circle, between $B$ and $D$. Then $\angle ODC = x$, a third of $\angle AOB$. The reason: the triangles $DCO$ and $COB$ are isosceles, and the exterior angle theorem (@cor:pll-exterior-angle) applies twice (@exr:cns-neusis-proof). An obtuse angle is $90^\circ$ and an acute angle together. A third of $90^\circ$ is $30^\circ$, which we can construct, so we add $30^\circ$ to a third of the acute part. The step "slide until" is not allowed by the rules of @sec:cns-rules: it is not the meeting of lines and circles that we have drawn.
:::

::: figure fig:cns-neusis {fig=s16-cns-neusis width=0.6}
Archimedes' trisection. The ruler through $B$ carries the marks $C$ and $D$ with $CD = r$. Then $CD = CO = OB$, and the angle at $D$ is a third of $\angle AOB$.
:::

The regular polygons give a last question of the same kind. Ruler and compasses construct the regular polygons with 3, 4, 5, 6, 8 and 10 sides. From the 3-gon and the 5-gon they also give the 15-gon, because $\frac{2}{5} - \frac{1}{3} = \frac{1}{15}$ of a full turn. The Greeks knew all of these [@joyce1996iv16]. In 1796 the young Carl Friedrich Gauss found that the regular 17-gon can be constructed too. In his book of 1801 he described all the regular $n$-gons that can be constructed. The number $n$ must be a power of 2 times a product of different primes of the form $2^{2^k} + 1$, the Fermat primes, such as 3, 5, 17, 257 and 65537 [@gauss1801, Section VII]. Gauss stated that no other $n$ works, and Wantzel proved it in 1837. So the regular 7-gon and the regular 9-gon cannot be constructed. The 9-gon is the trisection again: its central angle, $40^\circ$, is a third of $120^\circ$.

::: check chk:cns-impossible
1. Which length would double a cube with the edge 3?
2. Can the angle of $45^\circ$ be trisected with ruler and compasses?
3. Which of the regular polygons with 12, 14, 20 and 51 sides can be constructed? (Note that $51 = 3 \cdot 17$.)
:::
