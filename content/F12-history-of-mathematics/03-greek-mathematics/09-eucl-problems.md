---
title: Three problems
---

Three problems of Greek geometry are still known by name: double a cube, trisect an angle, and square a circle. The Elements constructs only with the lines and circles of Postulates 1 to 3, and with these tools the three problems resist. This section shows one solution of the first problem with other curves, and one curved figure that can be squared.

## Doubling the cube

Our main report on the problem is a letter in the commentary of Eutocius on Archimedes. It claims to be by Eratosthenes. Heath judges that the letter is a forgery, but that it quotes a proof and an epigram that are the genuine work of Eratosthenes [@heath1921v1, pp. 244-245]. The letter tells two stories. In the first, a poet made King Minos double a tomb by doubling each of its sides, which gives eight times the volume. In the second, the Delians were told by an oracle to double an altar. In a version that Theon of Smyrna quotes from Eratosthenes, Plato answers that the god wanted to shame the Greeks for their neglect of mathematics (p. 246). These are legends. Heath thinks that the version of Eratosthenes may be true, and he has no doubt that the problem was studied in Plato's Academy.

The mathematical step is older than the legends. The letter says that Hippocrates of Chios found a reduction. If two mean proportionals can be found between two lines, the greater double of the less, "the cube will be doubled" (p. 245). In modern terms, let $a : x = x : y = y : 2a$. Then $x^2 = ay$ and $y^2 = 2ax$, so $x^4 = a^2 y^2 = 2a^3 x$ and $x^3 = 2a^3$. The cube on $x$ has twice the volume of the cube on $a$.

Menaechmus, a pupil of Eudoxus, found the two means as the meeting point of two curves (pp. 251-253). Eutocius reports two solutions, one with two parabolas and one with a parabola and a hyperbola. The names "parabola" and "hyperbola" are later, from Apollonius (p. 255). @fig:eucl-menaechmus shows the solution with two parabolas.

::: proposition prop:eucl-menaechmus (The two parabolas of Menaechmus) {lean="none: a short computation with the real cube root, and the chapter has no Lean file"}
Let $a, b > 0$. The curves $x^2 = ay$ and $y^2 = bx$ meet in exactly one point with $x > 0$. At this point $x^3 = a^2 b$ and $a : x = x : y = y : b$. If $b = 2a$, then $x^3 = 2a^3$.
:::

::: proof
Let $(x, y)$ lie on both curves with $x > 0$. Then $y = x^2/a$, so $x^4/a^2 = bx$, and division by $x$ gives $x^3 = a^2 b$. By @thm:reals-nth-root there is exactly one $x > 0$ with $x^3 = a^2 b$, and $y = x^2/a$ is then fixed. This point lies on both curves, since $y^2 = x \cdot x^3/a^2 = bx$. From $x^2 = ay$ we get $a/x = x/y$, and from $y^2 = bx$ we get $x/y = y/b$. For $b = 2a$ the first equation gives $x^3 = 2a^3$.
:::

::: figure fig:eucl-menaechmus {fig=f12-eucl-menaechmus width=0.6}
The parabolas $x^2 = y$ and $y^2 = 2x$, the case $a = 1$, $b = 2$. They meet at the origin and at $P = (\sqrt[3]{2}, \sqrt[3]{4})$, where $1 : \sqrt[3]{2} = \sqrt[3]{2} : \sqrt[3]{4} = \sqrt[3]{4} : 2$.
:::

The restatement takes the curves as given by equations. Heath stresses that Menaechmus had to discover that curves with these properties exist, and he found them as sections of a cone (pp. 252-253). The meeting point comes from the figure in his proof, where our proof uses the cube root. Sections 6.5 and 6.6 of Chapter 6 turn to Khayyam, who solved cubic equations by meeting conics in the same way.

## The lune of Hippocrates

A *lune* is a plane figure bounded by two arcs of circles. Simplicius reports how Hippocrates squared some lunes, from two sources: Alexander of Aphrodisias, about 220 CE, and Eudemus. Heath translates his choice between them [@heath1908, vol. I, p. 29]:

> As regards Hippocrates of Chios we must pay more attention to Eudemus, since he was nearer the times, being a pupil of Aristotle.

The simplest lune is in both accounts. Alexander describes it with a square in a circle, as in @fig:eucl-lune [@heath1921v1, p. 185].

::: proposition prop:eucl-lune (The lune on the side of the square) {lean="none: areas of curved figures in Euclid's sense, and the proof rests on Elements XII.2"}
Let a circle have center $O$ and radius $r$, and let $A$, $B$ be points on it with the angle $AOB$ right. Draw the semicircle on $AB$ on the side away from $O$. The lune between this semicircle and the arc $AB$ has the area $r^2/2$ of the triangle $AOB$.
:::

::: proof
Put $O = (0, 0)$, $A = (r, 0)$ and $B = (0, r)$. The semicircle has center $M = (r/2, r/2)$ and radius $r/\sqrt 2$. A point $P = (r\cos t, r\sin t)$ of the arc $AB$, with $0 \le t \le \pi/2$, has $|PM|^2 = r^2 (3/2 - \cos t - \sin t)$. This is at most $r^2/2$ because $\cos t + \sin t \ge 1$ there. So the arc lies inside the half-disc on $AB$, and the lune is the half-disc minus the segment between the chord $AB$ and the arc.

By the Pythagorean theorem $AB^2 = 2r^2$, and the diameter of the big circle is $2r$. By @thm:eucl-xii2 the circle on $AB$ is to the big circle as $2r^2$ to $4r^2$, so it is half of the big circle. Hence the half-disc on $AB$ is a quarter of the big circle, which is the sector $AOB$. The sector is the triangle $AOB$ plus the segment. Subtract the segment from the half-disc and from the sector. The lune is left from the half-disc and the triangle from the sector, so they have equal areas.
:::

::: figure fig:eucl-lune {fig=f12-eucl-lune width=0.5}
The lune on the side $AB$ of the square inscribed in a circle with center $O$. The tinted lune and the tinted triangle $AOB$ have equal areas.
:::

Alexander's account goes on: lunes on the sides of a hexagon are used to square the circle. As Alexander himself says, this argument takes for the hexagon what was proved only for the square. He judges that Hippocrates could not have made such an error (pp. 185-186). The account of Eudemus gets the same lune in another way. The segment on the long side of an isosceles right triangle equals the two similar segments on the short sides. Add a part of the triangle to both, and the lune equals the triangle (pp. 191-192). Eudemus also says that Hippocrates proved that circles are to one another as the squares on their diameters (p. 187). That is XII.2, long before the proof of Euclid in @sec:eucl-exhaustion. Eudemus does not report how Hippocrates proved it.

## What became of the problems

A lune can be squared, but the circle cannot, with ruler and compass. Volume A5 proves the three impossibilities. The cube is @thm:rcc-cube, the angle of 60 degrees is @thm:rcc-trisection, and the circle is @prop:rcc-squaring. All rest on @thm:rcc-wantzel, and the circle also needs the theorem of Lindemann that $\pi$ is transcendental, @prop:aclo-hermite-lindemann. The Greek solutions used other tools, such as conics. With lines and circles, as in the Elements, there is no solution.

::: check chk:eucl-problems

1. Take $a = 1$ and $b = 8$ in @prop:eucl-menaechmus. Find the meeting point and the two mean proportionals between 1 and 8.
2. What is the area of the lune of @prop:eucl-lune for $r = 2$?
3. The two curves of @prop:eucl-menaechmus also meet at the origin. Why does this point give no solution?
:::
