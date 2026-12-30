---
title: Lower bounds
---

Halton points reach $D^*_n = O((\log n)^d/n)$. Can a cleverer set reach $O(1/n)$, as the midpoints do in one dimension? Roth proved in 1954 that it cannot [@roth1954]. In two dimensions every set of $n$ points has $D_2 \ge c \sqrt{\log n}/n$, and so $D^*_n \ge D_2$ has the same lower bound. The proof uses Haar functions on small rectangles, and it is short enough to give in full.

## Haar functions on dyadic rectangles

For a dyadic interval $I = [k 2^{-r}, (k + 1) 2^{-r})$ with $r \ge 0$ and $0 \le k < 2^r$, let $s_I$ be the function that is $+1$ on the left half of $I$, $-1$ on the right half, and $0$ outside $I$. A dyadic rectangle is $R = I \times J$ with $I$ and $J$ dyadic intervals, and its Haar function is

$$ h_R(x_1, x_2) = s_I(x_1) \, s_J(x_2) . $$

We use the rectangles of the area $2^{-m}$ for one fixed $m$. They have the shapes $2^{-r} \times 2^{r-m}$, $r = 0, 1, \dots, m$, and for each $r$ the $2^m$ rectangles of shape $r$ tile the square. Inner products are those of $L^2([0, 1]^2)$.

::: lemma lem:qmcd-haar (Haar functions of the rectangles of area $2^{-m}$) {lean="none: not in Mathlib"}
Let $R$ and $R'$ be dyadic rectangles of area $2^{-m}$, with $R \ne R'$.

1. $\langle h_R, h_{R'} \rangle = 0$ and $\langle h_R, h_R \rangle = 2^{-m}$.
2. $\langle h_R, a_1 a_2 \rangle = 2^{-2m}/16$, where $a_1 a_2$ is the function $a \mapsto a_1 a_2$.
3. If $g(a) = \alpha(a_1) + \beta(a_2)$ on $R$ for bounded measurable $\alpha$ and $\beta$, then $\langle h_R, g \rangle = 0$.
:::

::: proof
For 1, write $\langle h_R, h_{R'} \rangle = \int s_I s_{I'} \cdot \int s_J s_{J'}$. If $R$ and $R'$ have the same shape, they are disjoint, so one factor is $0$. If not, say $\lvert I' \rvert < \lvert I \rvert$. Two dyadic intervals are disjoint or nested, so $I'$ is disjoint from $I$ or lies in one half of $I$, where $s_I$ is constant. In both cases $\int s_I s_{I'} = c \int s_{I'} = 0$ for a constant $c$. Also $h_R^2$ is the indicator of $R$, so $\langle h_R, h_R \rangle = \lvert R \rvert = 2^{-m}$.

For 2, let $I = [\alpha, \alpha + L)$. Then

$$ \int_I t \, s_I(t) \, dt = \int_\alpha^{\alpha + L/2} t \, dt - \int_{\alpha + L/2}^{\alpha + L} t \, dt = -\frac{L^2}{4} , $$

since the second integral exceeds the first by $(L/2) \cdot (L/2)$. So $\langle h_R, a_1 a_2 \rangle = (\lvert I \rvert^2/4)(\lvert J \rvert^2/4) = \lvert R \rvert^2/16$.

For 3, $\int_R \alpha(a_1) s_I(a_1) s_J(a_2) \, da = \int_I \alpha s_I \cdot \int_J s_J = 0$, since $\int_J s_J = 0$. The term with $\beta$ is $0$ in the same way.
:::

## Roth's theorem in the plane

::: theorem thm:qmcd-roth (Roth's lower bound) {lean="none: not in Mathlib"}
Let $n \ge 1$, and let $P$ be a list of $n$ points in $[0, 1)^2$. Let $m$ be the integer with $2^{m-1} \le 2n < 2^m$. Then

$$ D_2 \ge \frac{\sqrt{m + 1}}{64 \sqrt{2} \, n} \ge c \, \frac{\sqrt{\ln n}}{n} , \qquad c = \frac{1}{64 \sqrt{2 \ln 2}} \approx 0.013271 . $$
:::

::: proof
*Plan.* For each shape $r$ of area $2^{-m}$, more than half of the $2^m$ rectangles hold no point. On an empty rectangle the count $A([0, a))$ is a sum of a function of $a_1$ and a function of $a_2$, so its Haar coefficient is $0$, and the coefficient of $\delta$ comes from the volume term alone. Sum the Haar functions of the empty rectangles of all shapes into one test function $F$, and apply the inequality of Cauchy and Schwarz to $\langle \delta, F \rangle$.

*Step 1.* Since $2n < 2^m$, we have $n < 2^{m-1}$. The $2^m$ rectangles of shape $r$ are disjoint, and at most $n$ of them hold a point. So the number $E_r$ of empty rectangles of shape $r$ satisfies $E_r \ge 2^m - n > 2^{m-1}$.

*Step 2.* Let $R = I \times J$ be empty and $a \in R$. For each point $x_i$, the term $\mathbb{1}\{x_{i1} < a_1\} \mathbb{1}\{x_{i2} < a_2\}$ of $A([0, a))$ has one of two forms. If $x_{i1} \notin I$, then $\mathbb{1}\{x_{i1} < a_1\}$ is the same for all $a_1 \in I$, because $x_{i1}$ lies left of $I$ or at or right of its end; so the term is a function of $a_2$ alone. If $x_{i1} \in I$, then $x_{i2} \notin J$, since $R$ is empty, and the term is a function of $a_1$ alone. By part 3 of @lem:qmcd-haar, $\langle h_R, A([0, \cdot)) \rangle = 0$, and by part 2,

$$ \langle \delta, h_R \rangle = -\langle a_1 a_2, h_R \rangle = -\frac{2^{-2m}}{16} . $$

*Step 3.* Let $F = -\sum_R h_R$, with the sum over all empty rectangles $R$ of all shapes $r = 0, \dots, m$. Write $E = \sum_{r=0}^m E_r$. By Step 2, $\langle \delta, F \rangle = E \, 2^{-2m}/16$. By part 1 of @lem:qmcd-haar the $h_R$ are orthogonal, so $\lVert F \rVert^2 = E \, 2^{-m}$. The inequality of Cauchy and Schwarz gives $\langle \delta, F \rangle \le D_2 \lVert F \rVert$, so

$$ D_2 \ge \frac{E \, 2^{-2m}/16}{E^{1/2} 2^{-m/2}} = \frac{2^{-3m/2} E^{1/2}}{16} . \tag{1} $$

*Step 4.* By Step 1, $E \ge (m + 1) 2^{m-1}$. Put this into (1):

$$ D_2 \ge \frac{2^{-3m/2} \, 2^{(m-1)/2} \sqrt{m + 1}}{16} = \frac{2^{-m} \sqrt{m + 1}}{16 \sqrt{2}} . $$

Since $2^m \le 4n$, $2^{-m} \ge 1/(4n)$, and this gives the first inequality. For the second, $2^m > 2n$ gives $m + 1 > \log_2 (4n) \ge \log_2 n = \ln n/\ln 2$.
:::

@fig:qmcd-haar shows Step 1 for five points. With $n = 5$ we get $m = 4$. In the family $r = 2$ the 16 rectangles are squares of side $1/4$, and 11 of them are empty. The program finds $E_r = 11$ for each of the five shapes, so (1) gives $D_2 \ge 2^{-6} \sqrt{55}/16 = 0.00724$. The true value is $D_2 = 0.08114$, by Warnock's formula.

::: figure fig:qmcd-haar {fig=c13-qmcd-haar width=0.85}
Left: five points and the 16 dyadic squares of side $1/4$, the family $r = 2$ with $m = 4$. The 11 empty squares are shaded. Right: the Haar function $h_R$ of one empty square, with the sign $+1$ or $-1$ on each quarter.
:::

The constant is far from the truth. For the first $n$ Halton points in the bases 2 and 3, the program gives $n D_2 = 1.0920$ at $n = 16$, $1.3584$ at $n = 256$ and $1.7472$ at $n = 4096$, while $c \sqrt{\ln n} = 0.0221$, $0.0312$ and $0.0383$. What the theorem gives is the order: $n D_2$ must grow without bound, at least like $\sqrt{\log n}$. In one dimension it does not grow, since the midpoints have $n D^*_n = 1/2$.

## What is known in higher dimensions

Roth proved the bound in every dimension, with the same method and Haar functions on boxes in $d$ coordinates. The number of shapes of area $2^{-m}$ is then of order $m^{d-1}$, and the result is the following.

Roth's theorem in $d$ dimensions says: for each $d \ge 2$ there is a $c_d > 0$ such that every list of $n \ge 2$ points in $[0, 1)^d$ has $n D_2 \ge c_d (\log n)^{(d-1)/2}$ [@roth1954] [@bilyk2008, Theorem 2.2].

For the star discrepancy in two dimensions the truth is larger by a power of $\log n$.

Schmidt's theorem of 1972 says: there is a $c > 0$ such that every list of $n \ge 2$ points in $[0, 1)^2$ has $n D^*_n \ge c \log n$ [@schmidt1972b]; see [@bilyk2008, Section 2] for this statement.

This is sharp. The net bound of @sec:qmcd-nets gives $n D^*_n \le \log_2 n + 1$ for the Hammersley points $(\varphi_2(i), i/2^m)$ with $n = 2^m$. For $d \ge 3$ there is a gap. The classical constructions, such as the nets of @sec:qmcd-nets, have $n D^*_n = O((\log n)^{d-1})$, and Roth's bound gives only $(\log n)^{(d-1)/2}$. Bilyk, Lacey and Vagharshakyan proved a gain over Roth: for each $d \ge 3$ there is $\eta(d) > 0$ with $n D^*_n \ge c_d (\log n)^{(d-1)/2 + \eta(d)}$ [@bilyk2008, Theorem 2.4]. They state the conjecture that $n D^*_n \ge c_d (\log n)^{d/2}$ for all sets [@bilyk2008, Conjecture 2.3].

The order of $D^*_n$ for $d \ge 3$ is open on 2026-12-30. A preprint of N. Wengiel (November 2026) claims a proof of the conjectured bound $n D^*_n \ge c (\log n)^{3/2}$ in $d = 3$ and of $(\log n)^{d/2}$ up to a power of $\log \log n$ in $d \ge 4$, and claims sets with $n D^*_n = O_d((\log n)^{d - 1 - 1/16})$ for $d \ge 3$ [@wengiel2026]; it was not refereed on 2026-12-30. The second claim would show that the classical order $(\log n)^{d-1}$ is not optimal. Even if the claims hold, the order stays open, since in $d = 3$ the exponents $3/2$ and $2 - 1/16$ still differ.

::: pitfall pit:qmcd-roth-star (A lower bound for $D_2$ is not the order of $D^*_n$)
Roth's theorem bounds $D_2$, and $D^*_n \ge D_2$ transfers the bound to $D^*_n$. But the order of $D^*_n$ can be larger: in $d = 2$ it is $(\log n)/n$, not $\sqrt{\log n}/n$. Do not read the exponent $(d - 1)/2$ as the true order of the star discrepancy.
:::

::: check chk:qmcd-lower

1. For $n = 100$ points, which $m$ does the proof use, and how many rectangles of shape $r$ are empty at least?
2. Why is the Haar coefficient of $A([0, \cdot))$ zero on an empty rectangle, but not on a rectangle that holds a point?
3. Which part of the proof fails in one dimension, where the midpoints have $D_2 = 1/(\sqrt{12} \, n)$?
:::
