---
title: From 10^15 to a small table
---

The digits of the Fibonacci number $F_{10} = 55$ are equal. Is there a larger one with this property? Matveev's theorem will leave the range $n < 10^{15}$. This is too much for a direct search, but one computation with a continued fraction replaces it by $n \leq 82$.

Write $\lVert x\rVert$ for the distance from $x$ to the nearest integer.

::: lemma lem:dbak-reduction (Reduction) {lean="none: not in the pinned Mathlib"}
Let $\tau$, $\nu$, $A$, $B$, $M$ be real numbers with $A > 0$, $B > 1$ and $M \geq 1$. Let $q \geq 1$ be an integer with
$$ \varepsilon = \lVert\nu q\rVert - M\lVert\tau q\rVert > 0 . $$ {#eq:dbak-epsilon}
Then there are no integers $m$ and $n$ with
$$ \lvert n\tau - m + \nu\rvert < AB^{-n} \qquad\text{and}\qquad \max\Bigl(0, \frac{\log(Aq/\varepsilon)}{\log B}\Bigr) \leq n \leq M . $$ {#eq:dbak-reduction}
:::

::: proof
Let $0 \leq n \leq M$, and suppose that $\lvert n\tau - m + \nu\rvert < AB^{-n}$. Let $p$ be an integer with $\lvert\tau q - p\rvert = \lVert\tau q\rVert$. Then
$$ q(n\tau - m + \nu) = n(\tau q - p) + \nu q + (np - mq) . $$
The last bracket is an integer, so $\lvert\nu q + np - mq\rvert \geq \lVert\nu q\rVert$. Hence
$$ qAB^{-n} > \lVert\nu q\rVert - n\lVert\tau q\rVert \geq \lVert\nu q\rVert - M\lVert\tau q\rVert = \varepsilon . $$
So $B^n < Aq/\varepsilon$, and $n < \log(Aq/\varepsilon)/\log B$.
:::

This step is the **Baker-Davenport reduction**. Baker and Davenport found it in 1969 [@bakerdavenport1969], and the form with $\varepsilon$ is due to Dujella and Pethő [@dujellapetho1998]. How do we find $q$? Take the denominator $q > 6M$ of a convergent of $\tau$. Then $\lVert\tau q\rVert < \frac1q$ (@thm:cfr-error), so $M\lVert\tau q\rVert < \frac16$. If $\lVert\nu q\rVert \geq \frac16$, the lemma applies. If $\varepsilon \leq 0$, we try the next convergent. The new bound for $n$ is about $\log M/\log B$: one step takes the logarithm of the bound. A small case is in @fig:dbak-reduction.

::: figure fig:dbak-reduction {fig=t8-dbak-reduction width=0.85}
The lemma for the numbers of @ex:dbak-fibonacci with $c = 3$, but with $M = 100$ and $q = 445$. The points are the distances from $q(n\tau + \nu)$ to the nearest integer. They are in the strip of half width $M\lVert\tau q\rVert$ around the level $\lVert\nu q\rVert$. A solution needs a point below the curve $qAB^{-n}$. From $n = 19$ on the curve is below the strip.
:::

The lemma never applies if $\nu = a + b\tau$ with small integers $a, b$ (@exr:dbak-reduction-fails). For $\nu = 0$ the partial quotients of $\tau$ give the answer. The program of this section works with intervals that have exact integers as end points, so each inequality is proved.

## Fibonacci numbers with equal digits

::: example ex:dbak-fibonacci (55 is the largest)
By @thm:dbak-matveev (stated) and @lem:dbak-reduction, the only Fibonacci numbers with equal decimal digits are $0, 1, 2, 3, 5, 8$ and $55$. We use the four steps of @fig:dbak-pipeline.

*The linear form.* Let $F_n = c\,\frac{10^m - 1}9$ with a digit $1 \leq c \leq 9$ and $n \geq 13$. We have $\sqrt5F_n = \varphi^n - \psi^n$ with $\psi = -1/\varphi$. Put
$$ \Gamma = \varphi^n10^{-m}\frac{9}{c\sqrt5} - 1 = 10^{-m}\Bigl(\frac{9\psi^n}{c\sqrt5} - 1\Bigr) . $$ {#eq:dbak-fibonacci}
As $\frac9{\sqrt5}\varphi^{-13} < 0.01$, the bracket is negative, so $\Gamma \neq 0$ and $\lvert\Gamma\rvert < 1.01 \cdot 10^{-m}$. From $F_n < 10^m$ we get $\varphi^n < \sqrt5 \cdot 10^m + 1$, and so $\lvert\Gamma\rvert < 2.3\,\varphi^{-n}$.

*First bound.* Take $K = \mathbb{Q}(\sqrt5)$, $d = 2$, and the numbers $\varphi$, $10$ and $\frac9{c\sqrt5}$ with the exponents $n$, $-m$ and $1$. Since $10^{m-1} \leq F_n < \varphi^n$, we have $m \leq n$, and $B = n$ is allowed. The first two heights give $A_1 = \log\varphi$ and $A_2 = 2\log10$. The square of the third number is $\frac{81}{5c^2}$, so by @eq:dbak-height-rational $2h$ is $\log\max(u, w)$ for this fraction $\frac uw$ in lowest terms. The largest value is $\log320$, for $c = 8$. By part 3 of @prop:dbak-height-rules, $\lvert\log\alpha\rvert \leq d\,h(\alpha)$, so $A_3 = \log320$ is allowed. @Thm:dbak-matveev gives
$$ n\log\varphi - \log2.3 < -\log\lvert\Gamma\rvert < 1.24 \cdot 10^{13}(1 + \log n) . $$
This is false for $n \geq 10^{15}$. So $n < 10^{15}$.

*Reduction.* Let $\tau = \frac{\log\varphi}{\log10} = 0.208987\ldots$ and $\nu = \log\frac9{c\sqrt5}/\log10$. As $\lvert\Gamma\rvert < 0.005$, the number $\Lambda = \log(1 + \Gamma)$ has $\lvert\Lambda\rvert < 2.4\,\varphi^{-n}$, and after division by $\log10$
$$ \lvert n\tau - m + \nu\rvert < 2\varphi^{-n} . $$
We use @lem:dbak-reduction with $M = 10^{15}$, $A = 2$ and $B = \varphi$. The first convergent of $\tau = [0; 4, 1, 3, 1, 1, 1, 6, 4, 2, \dots]$ with a denominator above $6M$ has $q = 9146274886090674$. For the nine digits $\varepsilon$ lies between $0.120$ ($c = 7$) and $0.485$. So $n \leq 82$ in all nine cases.

*Table.* The program computes $F_{13}, \dots, F_{82}$. None has equal digits. Among $F_0, \dots, F_{12}$ there are $0, 1, 1, 2, 3, 5, 8$ and $55$.
:::

::: figure fig:dbak-pipeline {fig=t8-dbak-pipeline width=0.95}
The four steps for the Fibonacci numbers. Only the first bound uses a theorem that this book states without proof.
:::

Luca proved this in 2000 in an elementary way, with congruences [@luca2000]. The way with logarithms is more general, and @exr:dbak-alternating uses it again.

## The equations of Baker and Davenport

::: example ex:dbak-davenport (Two equations with one unknown in common)
By @thm:dbak-matveev (stated) and @lem:dbak-reduction, the only positive integers $x$ for which $3x^2 - 2 = y^2$ and $8x^2 - 7 = z^2$ have integer solutions $y$ and $z$ are $x = 1$ and $x = 11$.

*Two sequences.* Let $x, y, z > 0$. Then $w = y + x\sqrt3$ satisfies $w(y - x\sqrt3) = -2$. Multiply $w$ by a power of $2 + \sqrt3$, whose norm is $1$, until it is in $(\sqrt3 - 1, \sqrt3 + 1]$. The quotient of the end points is $2 + \sqrt3$, so this is possible. The new $x$ is $\frac{1}{2\sqrt3}(w + \frac2w)$. This convex function of $w$ is $1$ at both end points and positive, so $x = 1$, and $w = \sqrt3 + 1$. Hence the original $w$ is $(1 + \sqrt3)(2 + \sqrt3)^m$, and $m \geq 0$ because $w \geq 1 + \sqrt3$. In the same way $z + x\sqrt8$ can be moved to $[\sqrt8 - 1, 5 + 2\sqrt8)$ by a power of $3 + \sqrt8$. There $x < 2$, and so $z + x\sqrt8 = (\pm1 + \sqrt8)(3 + \sqrt8)^k$ with $k \geq 0$.

*The linear form.* Let $P = \frac1{\sqrt3}(y + x\sqrt3)$ and $Q = \frac1{\sqrt8}(z + x\sqrt8)$. Both equations give $2x$, namely
$$ P + \frac{2}{3P} = 2x = Q + \frac{7}{8Q} . $$ {#eq:dbak-two-sequences}
The function $t + \frac2{3t}$ increases for $t \geq 1$, and $P > 1$. If $P \leq Q$, the left side is at most $Q + \frac2{3Q}$, which is too small. So $P > Q$ and $P - Q < \frac7{8Q}$. Let $m \geq 1$. Then $x \geq 3$, and $Q > 0.96P$ follows. For $\Lambda = \log\frac PQ$ we get
$$ 0 < \Lambda < \frac PQ - 1 < \frac{7}{8Q^2} < 0.385\,(2 + \sqrt3)^{-2m} . $$
Here $\Lambda = m\log(2 + \sqrt3) - k\log(3 + \sqrt8) + \log\alpha_3$ with $\alpha_3 = \frac{(1 + \sqrt3)\sqrt8}{\sqrt3(\sqrt8 \pm 1)}$, and $k \leq m$ since $Q < P$.

*First bound.* All numbers are in $\mathbb{Q}(\sqrt2, \sqrt3)$, so $d = 4$. The heights of the two units give $A_1 = 2\log(2 + \sqrt3)$ and $A_2 = 2\log(3 + \sqrt8)$. The numbers $1 + \frac1{\sqrt3}$ and $1 \pm \frac1{\sqrt8}$ have the polynomials $3x^2 - 6x + 2$ and $8x^2 - 16x + 7$ with the Mahler measures $3 + \sqrt3$ and $8 + \sqrt8$, so $A_3 = 2\log(3 + \sqrt3) + 2\log(8 + \sqrt8)$ is allowed. @Thm:dbak-matveev for $\Gamma = \frac PQ - 1$ gives $2m\log(2 + \sqrt3) < 4 \cdot 10^{14}(1 + \log m)$, and so $m < 10^{16}$.

*Reduction.* Divide by $\log(3 + \sqrt8)$ and take $A = 0.22$ and $B = (2 + \sqrt3)^2$. With $q = 94729525691142289$ the lemma gives $m \leq 14$ for the sign $+$ and $m \leq 15$ for the sign $-$. A second step with these bounds as $M$, and with $q = 87$ and $q = 518$, gives $m \leq 1$ and $m \leq 2$.

*Table.* For $m = 0, 1, 2$ we have $x = 1, 3, 11$, and $8x^2 - 7$ is $1$, $65$ and $961 = 31^2$.
:::

The product of any two of the numbers $1, 3, 8, 120$ plus $1$ is a square. If $N > 0$ can replace $120$, then $N + 1 = x^2$, and $3x^2 - 2$ and $8x^2 - 7$ are squares. So $x = 11$ and $N = 120$ [@bakerdavenport1969].

::: check chk:dbak-reduction
1. Let $\varepsilon = 0.1$, $q = 1000$, $A = 2$ and $B = 10$. Which $n \leq M$ remain?
2. Why must $M\lVert\tau q\rVert$ be small, and which property of convergents gives this?
3. In @ex:dbak-fibonacci, where do we use $n \geq 13$?
:::
