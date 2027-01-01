---
title: The line needs another structure
---

Let $\dim V = 2$. Then $\mathbf{P}(V) = \mathbf{P}^1(D)$ has only one line, so each bijection of its points maps lines onto lines. We write $\infty = [1 : 0]$ and $t = [t : 1]$ for $t \in D$.

::: proposition prop:fprj-line (Bijections of a line) {lean="none: this library has not stated it yet"}
Let $D$ be a division ring.

1. If $|D| \ge 5$, then some bijection of $\mathbf{P}^1(D)$ is not $\mathbf{P}(f)$ for any semilinear $f$.
2. If $|D| \le 4$, then each bijection of $\mathbf{P}^1(D)$ is $\mathbf{P}(f)$ for a bijective semilinear $f$.
:::

::: proof
*Part 1.* Choose $x \ne y$ in $D$, both different from $0$ and $1$. Let $\beta$ exchange the points $x$ and $y$ and fix all other points. Suppose that $\beta = \mathbf{P}(f)$, where $f$ is $\sigma$-semilinear. Since $\beta$ fixes $\infty$, $0$ and $1$, we get $f(e_1) = e_1a$, $f(e_2) = e_2b$ and $f(e_1 + e_2) = (e_1 + e_2)c$, so $a = b = c$. The semilinear map $g(v) = f(v)a^{-1}$ has $\mathbf{P}(g) = \beta$ and fixes $e_1$ and $e_2$. Let $\tau$ be its automorphism. Then $g(e_1t + e_2) = e_1\tau(t) + e_2$, so $\beta(t) = \tau(t)$ for each $t \in D$. So $\tau$ fixes each element of $S = D \setminus \{x, y\}$, and $\tau(x) = y$. The elements that $\tau$ fixes form a subring, and it is $S$, since $x$ and $y$ are not fixed. So $S$ is an additive subgroup of $D$, and $D$ is the union of its cosets. The cosets other than $S$ lie in $\{x, y\}$, and there is at least one of them. So $|S| \le 2$, and $|D| \le |S| + 2 \le 4$. This is false for $|D| \ge 5$.

*Part 2.* A finite division ring is a field (@thm:csa-little-wedderburn). So $D$ is $\mathbb{F}_2$, $\mathbb{F}_3$ or $\mathbb{F}_4$, and $\mathbf{P}^1(D)$ has $3$, $4$ or $5$ points. By @cor:fprj-order the group $\mathrm{P}\Gamma\mathrm{L}_2(\mathbb{F}_q)$ has $e \cdot q(q^2 - 1)$ elements, that is $6 = 3!$, $24 = 4!$ and $2 \cdot 60 = 5!$. These are distinct bijections, so they are all of them.
:::

So the line needs another structure: the harmonic quadruple. Let $F$ be a field. For points $A = [a]$, $B = [b]$, $C = [c]$, $D = [d]$ of $\mathbf{P}^1(F)$ let $|x \, y| = x_1y_2 - x_2y_1$. The cross ratio is
$$ (A, B; C, D) = \frac{|c \, a| \, |d \, b|}{|c \, b| \, |d \, a|} $$
for $A, B, C$ distinct and $D \ne A$, as in @def:pmap-cross-ratio. In the coordinate $t$ it is $(c - a)(d - b) / ((c - b)(d - a))$, and the factors that contain $\infty$ are left out (@lem:pmap-cross-ratio-coordinates). Since $|Ax \, Ay| = \det A \, |x \, y|$, the group $\mathrm{PGL}_2(F)$ keeps the cross ratio. Four distinct points form a harmonic quadruple if $(A, B; C, D) = -1$ (@def:pmap-harmonic).

*The midpoint.* With $D = \infty$ the cross ratio is $(c - a)/(c - b)$. So $(a, b; c, \infty)$ is harmonic if and only if $c - a = b - c$, that is, $2c = a + b$. If $2 \ne 0$, this says that $c$ is the midpoint $(a + b)/2$ (@ex:pmap-midpoint).

*Characteristic $2$.* The cross ratio is $1$ only if $C = D$, since $|c \, a| \, |d \, b| - |c \, b| \, |d \, a| = |a \, b| \, |c \, d|$ (expand the brackets). Here $|a \, b| \ne 0$, since $A \ne B$. If $2 = 0$, then $-1 = 1$, and there is no harmonic quadruple.

::: theorem thm:fprj-von-staudt (Von Staudt's theorem) {lean="none: this library has not stated it yet"}
Let $F$ and $F'$ be fields with $2 \ne 0$. Let $\varphi \colon \mathbf{P}^1(F) \to \mathbf{P}^1(F')$ be a bijection that maps each harmonic quadruple to a harmonic quadruple. Then $\varphi = \mathbf{P}(f)$ for an isomorphism $\sigma \colon F \to F'$ and a bijective $\sigma$-semilinear map $f$.
:::

This is **von Staudt's theorem**. The hypothesis goes in one direction only. @fig:fprj-harmonic shows the two harmonic quadruples of the proof.

::: figure fig:fprj-harmonic {fig=g25-fprj-harmonic width=0.95}
Two harmonic quadruples on the real line, each with the quadrangle that constructs one of its points (@prop:pmap-complete-quadrilateral). Left: $(a, b; c, \infty)$ with the midpoint $c$. The line $RS$ through $\infty$ is parallel to the axis, the lines $aS$ and $bR$ meet in $T$, and $PT$ meets the axis in $c$. Right: $(x, -x; 1, x^2)$ for $x = 2$, so $x^2 = 4$. Here the line $RS$ goes through $1$, and the same steps give $x^2$.
:::

::: proof
*Normalize.* By part 1 of @thm:fprj-frames some $g = \mathbf{P}(A) \in \mathrm{PGL}_2(F')$ maps $\varphi(\infty)$, $\varphi(0)$, $\varphi(1)$ to $\infty, 0, 1$. The map $g \circ \varphi$ keeps harmonic quadruples, and if $g \circ \varphi = \mathbf{P}(f)$, then $\varphi = \mathbf{P}(A^{-1}f)$. So we may assume that $\varphi$ fixes $\infty$, $0$ and $1$. Then $\varphi(t) = s(t)$ for a bijection $s \colon F \to F'$ with $s(0) = 0$ and $s(1) = 1$.

*Sums.* For $a \ne b$ the quadruple $(a, b; (a + b)/2, \infty)$ is harmonic, and so is its image, with $\infty$ in the last place. So
$$ s\Bigl(\frac{a + b}{2}\Bigr) = \frac{s(a) + s(b)}{2} , $$ {#eq:fprj-midpoint}
and this also holds for $a = b$. With $b = 0$ we get $s(a/2) = s(a)/2$, so $s(2x) = 2s(x)$. With $a = 2x$ and $b = 2y$ we get $s(x + y) = s(x) + s(y)$. So $s$ is additive, and $s(-x) = -s(x)$.

*Squares.* Let $x \ne 0$ and $x^2 \ne 1$. Then the points $x$, $-x$, $1$, $x^2$ are distinct: $x \ne -x$ since $2 \ne 0$, $x^2 \ne \pm x$ since $x \ne 0, \pm 1$, and $1 \ne \pm x$. Their cross ratio is
$$ \frac{(1 - x)(x^2 + x)}{(1 + x)(x^2 - x)} = \frac{(1 - x)\,x(x + 1)}{(1 + x)\,x(x - 1)} = -1 . $$
Let $y = s(x)$. The image $(y, -y; 1, s(x^2))$ is harmonic, so $d = s(x^2)$ satisfies $(1 - y)(d + y) = -(1 + y)(d - y)$. This gives $2d = 2y^2$, so $s(x^2) = s(x)^2$. For $x = 0$ and $x = \pm 1$ this holds as well, since $s(0) = 0$ and $s(\pm 1) = \pm 1$.

*Products.* We have $4xy = (x + y)^2 - (x - y)^2$, and $4 \ne 0$. By the last two steps $4s(xy) = s(4xy) = (s(x) + s(y))^2 - (s(x) - s(y))^2 = 4s(x)s(y)$. So $s$ is a bijective homomorphism of rings, and we let $\sigma = s$. Then $\varphi = \mathbf{P}(\sigma)$, where $\sigma$ acts on each coordinate: it maps $[t : 1]$ to $[\sigma(t) : 1]$ and fixes $[1 : 0]$.
:::

Over $\mathbb{R}$ the only automorphism is the identity, so a bijection of $\mathbf{P}^1(\mathbb{R})$ that keeps harmonic quadruples is projective. This is the form in which von Staudt stated the theorem (@exr:pmap-von-staudt). The program checks the theorem for small fields: the bijections of $\mathbf{P}^1(\mathbb{F}_q)$ that keep harmonic quadruples are $24$, $120$ and $336$ for $q = 3, 5, 7$, and these are the orders of $\mathrm{P}\Gamma\mathrm{L}_2(\mathbb{F}_q)$.

::: check chk:fprj-von-staudt
1. Is $(1, 3; 2, \infty)$ a harmonic quadruple of $\mathbf{P}^1(\mathbb{F}_5)$?
2. In the step on squares, why are the four points $y$, $-y$, $1$, $s(x^2)$ distinct?
3. Over $\mathbb{F}_5$, find the fourth point $d$ with $(2, 3; 1, d)$ harmonic.
:::
