---
title: Apollonius and the symptoms of the conics
---

Apollonius was born at Perga, and he lived in the reign of Ptolemy Euergetes, 247 to 222 BC [@heath1896, p. lxviii]. Of his Conics, "Seven Books only out of the eight have survived, four in the original Greek, and three in an Arabic translation" (p. lxviii). Book I cuts a cone by a plane and finds a property of each section in the plane of the section. The Greek word *symptoma* appears in a definition of Proclus, where Heath translates it as "property" (p. xxxii).

## What Apollonius proves

Propositions I.11 to I.13 take a cone, a triangle through its axis, and a plane that cuts the cone [@heath1896, pp. 8-12]. The plane meets the triangle in a diameter $PM$ of the section, with the vertex $P$. A chord $QQ'$ of the section, parallel to a fixed direction, is bisected by the diameter at $V$. Heath calls $QV$ an ordinate and $PV$ its abscissa. Apollonius fixes a line $PL$ at right angles to $PM$, with a length that the cone gives.

- In I.11 the diameter is parallel to a side of the triangle. Then $QV^2 = PL \cdot PV$. The square on the ordinate is a rectangle applied to $PL$, so the section is called a parabola (p. 9).
- In I.12 the diameter meets the other side of the triangle beyond the apex, at $P'$. The square on the ordinate is a rectangle on $PL$ that overlaps $PL$, and the section is called a hyperbola (p. 10).
- In I.13 the diameter meets both sides, at $P$ and $P'$. The rectangle falls short of $PL$, and the section is called an ellipse (pp. 11-12).

Heath writes: "The fixed straight line PL is called the latus rectum" (p. 9). The **latus rectum** of a section is the line $PL$, and we write $\ell$ for its length; Heath writes $p$. The equation of a conic in this form, with the square on the ordinate compared to a rectangle on the latus rectum, is the **symptom of a conic**.

The three names come from the [[application-of-areas|application of areas]] of @sec:eucl-geometric-algebra. In Greek, *parabole* means application, *hyperbole* means excess and *elleipsis* means a falling short. Before Apollonius the sections had other names. Archimedes calls the parabola a "section of a right-angled cone" [@heath1912, p. 14]. Heath writes: "All authorities agree in attributing to Apollonius the designation of the three conics by the names parabola, ellipse and hyperbola" [@heath1896, p. lxxix]. The word for ellipse does stand in three places in the manuscripts of Archimedes, but Heath has no doubt that "it has no business there" [@heath1896, p. xlii]. The term *latus rectum* is Latin; Heath also calls this line the parameter [@heath1896, p. lxxx].

## The symptoms from a right cone

@fig:arch-symptoms shows the three symptoms when the diameter is an axis of the section. For a right circular cone this is the case of a plane at right angles to the plane of the axial triangle.

::: figure fig:arch-symptoms {fig=f12-arch-symptoms width=0.8}
The three symptoms with $PL = \ell = 1$. For the parabola the square on $QV$ equals the rectangle on $PL$ and $PV$. For the ellipse with $PP' = 3$ it is less, and for the hyperbola with $PP' = 3$ it is more.
:::

Take the cone $x_1^2 + x_2^2 = x_3^2\tan^2\alpha$ with half-angle $\alpha$, $0 < \alpha < \pi/2$. Let $P = (-s\sin\alpha, 0, s\cos\alpha)$ be the point of a generator at the distance $s > 0$ from the apex. Let the plane pass through $P$ and contain the directions $e_2 = (0, 1, 0)$ and $u = (\sin\varphi, 0, \cos\varphi)$, with $0 < \varphi < \pi - \alpha$. Here $\varphi$ is the angle between the diameter and the axis. A point of the plane is $P + xu + ye_2$, with the abscissa $x$ and the ordinate $y$.

::: proposition prop:arch-symptoms (The symptoms from a cone) {lean="none: an identity of trigonometric polynomials in coordinates, and the cone and the plane are not set up in the library for this use"}
The point $P + xu + ye_2$ lies on the cone if and only if
$$ y^2 = \ell x + c x^2, \quad \ell = \frac{2s\sin\alpha\,\sin(\alpha + \varphi)}{\cos\alpha}, \quad c = \frac{\sin(\alpha - \varphi)\sin(\alpha + \varphi)}{\cos^2\alpha}. $$ {#eq:arch-symptom}
So the section is a parabola $y^2 = \ell x$ if $\varphi = \alpha$, and then $\ell = 4s\sin^2\alpha$. Put $d = 2s\sin\alpha\cos\alpha / |\sin(\varphi - \alpha)|$ if $\varphi \ne \alpha$. The section is an ellipse $y^2 = \ell x - \frac{\ell}{d}x^2$ if $\varphi > \alpha$, and a hyperbola $y^2 = \ell x + \frac{\ell}{d}x^2$ if $\varphi < \alpha$.
:::

::: proof
The point has the coordinates $x_1 = x\sin\varphi - s\sin\alpha$, $x_2 = y$ and $x_3 = s\cos\alpha + x\cos\varphi$. So it lies on the cone if and only if
$$ y^2 = \tan^2\alpha\,(s\cos\alpha + x\cos\varphi)^2 - (x\sin\varphi - s\sin\alpha)^2. $$
The terms $s^2\sin^2\alpha$ cancel. The coefficient of $x$ is $2s\sin\alpha\,(\tan\alpha\cos\varphi + \sin\varphi)$, and $\tan\alpha\cos\varphi + \sin\varphi = \sin(\alpha + \varphi)/\cos\alpha$. The coefficient of $x^2$ is
$$ \frac{\sin^2\alpha\cos^2\varphi - \cos^2\alpha\sin^2\varphi}{\cos^2\alpha} = \frac{\sin(\alpha - \varphi)\sin(\alpha + \varphi)}{\cos^2\alpha}. $$
For $\varphi = \alpha$ we get $c = 0$ and $\ell = 2s\sin\alpha\sin 2\alpha/\cos\alpha = 4s\sin^2\alpha$. Otherwise $\sin(\alpha + \varphi) > 0$, so $c$ has the sign of $\sin(\alpha - \varphi)$, and $|c| = \ell/d$ by the definition of $d$.
:::

In the ellipse $y = 0$ at $x = d$, so $d$ is the diameter $PP'$; in the hyperbola $P'$ is at $x = -d$. For $\varphi = \alpha$ the ratio of I.11 gives $PL : PA = BC^2 : (BA \cdot AC)$, where $PA = s$ and $BC^2 : (BA \cdot AC) = 4\sin^2\alpha$. So $PL = 4s\sin^2\alpha$, which agrees with @eq:arch-symptom.

::: example ex:arch-latus-rectum (The latus rectum of a parabola)
Take $\alpha = 30^\circ$ and $s = 2$, and cut parallel to a generator. Then $\ell = 4 \cdot 2 \cdot \frac14 = 2$, and the section is $y^2 = 2x$. The program in examples/F12/archimedes computes $\ell$ and $c$ from a cone and checks points of the section against @eq:arch-symptom.
:::

Put $\ell = 2b^2/a$ and $d = 2a$ in the symptom of the ellipse. Then $y^2 = \frac{b^2}{a^2}(2ax - x^2)$, and the shift $x = a + X$ gives $X^2/a^2 + y^2/b^2 = 1$. This is the equation of @thm:con-ellipse-equation. S24 finds the parabola of a parallel cut in other coordinates, with $1/p$ in place of $\ell$ (@prop:con-parabola-cut). The [[conic-section|conic sections]] of @def:con-conic are the curves of Apollonius.

## The foci

Apollonius determines the foci of the central conics, the ellipse and the hyperbola. Heath notes that he does not mention the focus of a parabola [@heath1896, p. xxxix]. G2 finds the foci from the cone by the spheres of Dandelin (@thm:cnq-dandelin), a proof of 1822.

## What the restatement loses

The symptom $y^2 = \ell x + cx^2$ looks like an equation in coordinates, but Apollonius has no coordinates. His abscissa and ordinate belong to one diameter of one section. For each diameter there is another latus rectum, and in a general cone the ordinates are not at right angles to the diameter. The restatement takes the case of an axis only.

For Apollonius the latus rectum is a line that the cone gives, through the ratio of I.11. For us it is a coefficient. Only the three names keep the Greek picture of a rectangle applied to a line.

::: check chk:arch-apollonius

1. For $\alpha = 30^\circ$, $s = 2$ and $\varphi = 60^\circ$, find $\ell$, $c$ and $d$. Which section is it?
2. Why is $\varphi = 0$ a hyperbola and never a parabola?
3. Which of the three Greek names describes a rectangle that is too large?
:::
