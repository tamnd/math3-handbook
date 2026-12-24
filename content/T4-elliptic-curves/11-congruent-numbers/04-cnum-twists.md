---
title: Twists
---

All the curves $E_n$ have $j = 1728$, so over $\mathbb{C}$ they are one curve (@thm:glaw-j-classifies). Over $\mathbb{Q}$ they differ, and the difference is a square root of $n$. This section makes that precise, counts the points of $E_n$ over $\mathbb{F}_p$, and states what the counts suggest about the parity of the rank.

## Quadratic twists

::: definition def:cnum-twist (Quadratic twist)
Let $K$ be a field with $2 \neq 0$, let $E : y^2 = x^3 + ax + b$ be an elliptic curve over $K$, and let $d \in K^\times$. The **quadratic twist** of $E$ by $d$ is
$$ E^{(d)} : y^2 = x^3 + d^2a\,x + d^3b . $$
:::

Its discriminant is $d^6$ times that of $E$, so $E^{(d)}$ is an elliptic curve. Three facts follow from the scalings of @eq:glaw-short-scaling.

- Over $K(\sqrt d)$, the substitution $x = dX$, $y = d\sqrt{d}\,Y$ turns $E^{(d)}$ into $E$. So $E^{(d)}$ and $E$ are isomorphic over $K(\sqrt d)$, and $E^{(d)}$ is a twist in the sense of Chapter 2.
- For $k \in K^\times$, the twist by $dk^2$ is isomorphic over $K$ to the twist by $d$, by $(x, y) \mapsto (k^2x, k^3y)$. If $d$ is a square, $E^{(d)} \cong E$ over $K$.
- The map $(x, y) \mapsto (dx, d^2y)$ sends the curve $dy^2 = x^3 + ax + b$ onto $E^{(d)}$, since $(d^2y)^2 = d^3 \cdot dy^2$.

For $E_1 : y^2 = x^3 - x$ and $d = n$ the twist is $y^2 = x^3 - n^2x$. So $E_n = E_1^{(n)}$, the twist of one curve by every $n$. By the third fact, $n$ is congruent exactly when the curve $ny^2 = x^3 - x$ has a rational point with $y \neq 0$. Much of the research literature states the problem in this form. For example, the point $(-4, 6)$ of $E_5$ corresponds to the point $(-4/5, 6/25)$ of $5y^2 = x^3 - x$, and indeed $5 \cdot 36/625 = 36/125 = -64/125 + 4/5$.

## Counting points of twists

Let $p$ be an odd prime with $p \nmid n$. Write $a_p(E) = p + 1 - \#E(\mathbb{F}_p)$ for the trace of Frobenius (@def:ecff-trace).

::: proposition prop:cnum-twist-count (Points of $E_n$ over $\mathbb{F}_p$)
Let $p$ be an odd prime with $p \nmid n$. Then
$$ \#E_n(\mathbb{F}_p) = p + 1 - \left( \frac{n}{p} \right) a_p(E_1) . $$ {#eq:cnum-twist-count}
So $\#E_n(\mathbb{F}_p) = p + 1$ if $p \equiv 3 \pmod 4$. If $p \equiv 1 \pmod 4$, then $\#E_n(\mathbb{F}_p) = p + 1 - 2A\left(\frac{n}{p}\right)$, with $A$ as in @thm:cmul-gaussian-count.
:::

::: proof
By @prop:ecff-legendre-count,
$$ \#E_n(\mathbb{F}_p) = p + 1 + \sum_{x \in \mathbb{F}_p} \left( \frac{x^3 - n^2x}{p} \right) . $$
Since $p \nmid n$, the map $u \mapsto nu$ is a bijection of $\mathbb{F}_p$. Put $x = nu$. Then $x^3 - n^2x = n^3(u^3 - u)$, and $\left(\frac{n^3}{p}\right) = \left(\frac{n}{p}\right)$ by @prop:qres-multiplicative. So the sum is $\left(\frac{n}{p}\right)$ times the sum for $E_1$, which is $-a_p(E_1)$. For $p \equiv 3 \pmod 4$, $a_p(E_1) = 0$ by @prop:ecff-x3-minus-x. For $p \equiv 1 \pmod 4$, $a_p(E_1) = 2A$ by @thm:cmul-gaussian-count.
:::

::: example ex:cnum-minus-one (The twist by $-1$)
The proof of @prop:cnum-twist-count works for every integer $n$ with $p \nmid n$, negative ones too. Since $b = 0$ for $E_1$, the twist by $d$ is $y^2 = x^3 - d^2x$, and it depends only on $d^2$. So $E_{-1}$ is $E_1$ itself. For $p \equiv 3 \pmod 4$, $-1$ is not a square modulo $p$ (@thm:qres-supplements), and @eq:cnum-twist-count with $n = -1$ reads $\#E_1(\mathbb{F}_p) = p + 1 + a_p(E_1)$. Hence $a_p(E_1) = -a_p(E_1)$, so $a_p(E_1) = 0$. This is a second proof that $\#E_1(\mathbb{F}_p) = p + 1$ for these $p$, and it shows where the count comes from: the curve is its own twist by a non-square.
:::

Take $p = 13 = 3^2 + 2^2$. Here $A = 3$ and $B = 2$, since $3 + 2 \equiv 1 \pmod 4$, so $a_{13}(E_1) = 6$ and $\#E_1(\mathbb{F}_{13}) = 8$. The squares modulo 13 are 1, 3, 4, 9, 10 and 12. So $\#E_n(\mathbb{F}_{13}) = 8$ for $n \equiv 1, 3, 4, 9, 10, 12$ and $\#E_n(\mathbb{F}_{13}) = 20$ for $n \equiv 2, 5, 6, 7, 8, 11$ (@fig:cnum-twist). A count of all points by machine agrees, for $n = 1$ to $12$.

::: figure fig:cnum-twist {fig=t4-cnum-twist width=0.95}
The number of points of $E_n$ over $\mathbb{F}_{13}$ for $n = 1, \dots, 12$, as bars. The six $n$ that are squares modulo 13 have 8 points, and the other six have 20. The dashed line is $p + 1 = 14$, and the bars sit $a_{13} = 6$ below it or above it.
:::

So the trace of $E_n$ is the trace of $E_1$ multiplied by the sign $\left(\frac{n}{p}\right)$. Chapter 12 builds from the numbers $a_p$ the L-function of a curve. The L-function of $E_n$ is then that of $E_1$ with its coefficients multiplied by the signs $\left(\frac{n}{p}\right)$. Its behaviour at $s = 1$ is the subject of the rest of this chapter.

## The parity of the rank

The L-function of an elliptic curve over $\mathbb{Q}$ satisfies a functional equation that relates $s$ and $2 - s$, with a sign $w(E) = \pm 1$ in front, the root number of Chapter 12. If $w(E) = -1$, the L-function vanishes at $s = 1$ to odd order. The conjecture of Birch and Swinnerton-Dyer, also stated in Chapter 12, predicts that this order of vanishing is the rank. For the curves $E_n$ the sign has a simple formula.

::: theorem thm:cnum-parity (The parity of the rank, stated)
Let $n \geq 1$ be squarefree, and let $s$ be the Selmer rank of $E_n$ from Chapter 5, so that $|S^{(2)}(E_n/\mathbb{Q})| = 2^{s + 2}$.

1. The root number of $E_n$ is $w(E_n) = +1$ if $n \equiv 1, 2, 3 \pmod 8$, and $w(E_n) = -1$ if $n \equiv 5, 6, 7 \pmod 8$.
2. The Selmer rank $s$ is odd exactly when $n \equiv 5, 6, 7 \pmod 8$.
3. If Ш of $E_n$ is finite, then the rank $r$ of $E_n$ satisfies $r \equiv s \pmod 2$. So $r$ is odd, and in particular positive, exactly when $n \equiv 5, 6, 7 \pmod 8$.
:::

We do not prove this. Part 1 is a computation with the functional equation [@koblitz1993, Chapter II; @tian2014, Section 1]. Part 2 is in Monsky's appendix to [@heathbrown1994]. Part 3 follows from part 2 and the Selmer sequence (@thm:tdsc-selmer-sequence), since $s = r + \dim$ Ш$[2]$. A finite Ш is a product $A \times A$ by Cassels's pairing, so Ш$[2]$ has even dimension [@silverman2009, Chapter X].

The table of Chapter 5 checks part 2 for $n \leq 50$. The 17 squarefree $n \leq 50$ with $n \equiv 5, 6, 7 \pmod 8$ all have $s = 1$. The other 14 have $s = 0$, except $n = 17$, 34 and 41 with $s = 2$. The test `TestTunnellDescent` checks, with the package `examples/T4/descent`, the parity of $s$ and that $s = 0$ makes Tunnell's criterion fail.

So, granting the finiteness of Ш, every squarefree $n \equiv 5, 6, 7 \pmod 8$ is congruent. Without that hypothesis, for most of these $n$ no refereed proof that $n$ is congruent is known as of December 2026, and @sec:cnum-known lists what is proved. For $n \equiv 1, 2, 3 \pmod 8$, parity predicts an even rank, which may be 0 or 2 or more: $n = 41$ is congruent, while $n = 1$ is not.

::: check chk:cnum-twists
1. Write $E_{10}$ as a twist of $E_1$, and say over which field the two curves become isomorphic.
2. Find $\#E_2(\mathbb{F}_{13})$ and $\#E_3(\mathbb{F}_{13})$ from @eq:cnum-twist-count.
3. What does @thm:cnum-parity predict for $n = 13$, 14 and 17?
:::
