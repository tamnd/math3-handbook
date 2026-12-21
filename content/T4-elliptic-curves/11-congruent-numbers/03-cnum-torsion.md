---
title: The torsion is always the 2-torsion
---

By @thm:cnum-congruent-rank, the triangles of area $n$ live in the points of infinite order of $E_n$. This section shows that $E_n$ has no other points of finite order than $O$, $T_1$, $T_2$ and $T_3$. Then every point with $y \neq 0$ has infinite order, and one triangle gives infinitely many.

::: theorem thm:cnum-torsion (The torsion of $E_n$)
For every integer $n \geq 1$,
$$ E_n(\mathbb{Q})_{\mathrm{tors}} = \{ O, (0, 0), (n, 0), (-n, 0) \} \cong \mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z} . $$
:::

The proof reduces modulo primes $p \equiv 3 \pmod 4$, where the count is the same as for $y^2 = x^3 - x$ in @prop:ecff-x3-minus-x.

::: proof
Step 1: the count. Let $p \equiv 3 \pmod 4$ be a prime with $p \nmid n$, and $f(x) = x^3 - n^2x$ over $\mathbb{F}_p$. Its roots $0$, $n$, $-n$ are distinct, since $p$ is odd and $p \nmid n$. The function $f$ is odd, and $\left(\frac{-1}{p}\right) = -1$ by @thm:qres-supplements. So for $x \notin \{0, \pm n\}$ exactly one of $f(x)$ and $f(-x) = -f(x)$ is a nonzero square. Each of the $(p - 3)/2$ pairs $\{x, -x\}$ then gives two points, the three roots give one point each, and $O$ is one more. So $\#\tilde{E}_n(\mathbb{F}_p) = (p - 3) + 3 + 1 = p + 1$.

Step 2: the divisibility. Here $p \nmid 2(4a^3 + 27b^2) = -8n^6$. So by @thm:tors-reduction-injective the order $m$ of $E_n(\mathbb{Q})_{\mathrm{tors}}$ divides $p + 1$, for every prime $p \equiv 3 \pmod 4$ with $p \nmid n$.

Step 3: the primes. The four points of the statement form a subgroup, so $4 \mid m$. Suppose $m \neq 4$. Then $8 \mid m$, or an odd prime $\ell$ divides $m$. If $8 \mid m$, Dirichlet's theorem (@thm:cheb-dirichlet) gives a prime $p \equiv 3 \pmod 8$ with $p > n$. Then $p + 1 \equiv 4 \pmod 8$, so $8 \nmid p + 1$, a contradiction. If $\ell \mid m$, the Chinese remainder theorem gives a class modulo $4\ell$ with $p \equiv 3 \pmod 4$ and $p \equiv 1 \pmod \ell$, prime to $4\ell$. Dirichlet's theorem gives such a prime $p > n$. Then $p + 1 \equiv 2 \pmod \ell$, so $\ell \nmid p + 1$, again a contradiction. So $m = 4$.
:::

The proof uses Dirichlet's theorem, which T1 states and cites. For a given $n$ two primes usually suffice. If $3 \nmid n$, then $p = 3$ gives $\#\tilde{E}_n(\mathbb{F}_3) = 4$ and $m = 4$ at once. For $n = 6$, the primes 7 and 11 give 8 and 12, with gcd 4; these are the primes that @sec:tdsc-examples uses for $n = 1, 2, 3$. @exr:cnum-torsion-proof gives a second proof through Mazur's theorem, without Dirichlet.

## One triangle gives infinitely many

::: proposition prop:cnum-infinitely-many (Infinitely many triangles)
If $n$ is a congruent number, then there are infinitely many right triangles with rational sides and area $n$, no two with the same sides.
:::

::: proof
Let $(a, b, c)$ be a triangle of area $n$, and $P$ its point from @thm:cnum-triangles-points. By @thm:cnum-torsion, $P$ is not a torsion point, since $y(P) \neq 0$. So the multiples $kP$ for $k \geq 1$ are distinct, and none of them is torsion, so each has $y \neq 0$. Each gives a triple of $\mathcal{T}_n$, and distinct points give distinct triples. Taking absolute values sends a triple to a triangle of area $n$, and at most eight triples have the same triangle. So infinitely many triangles occur.
:::

For $n = 6$ take $P = (-3, 9)$. Its first multiples are
$$ 2P = \left( \frac{25}{4}, -\frac{35}{8} \right) , \qquad 3P = \left( -\frac{1587}{1369}, -\frac{321057}{50653} \right) , \qquad 4P = \left( \frac{1442401}{19600}, \frac{1726556399}{2744000} \right) . $$
The triangles of $P$, $2P$ and $3P$ have the sides
$$ (3, 4, 5) , \qquad \left( \frac{7}{10}, \frac{120}{7}, \frac{1201}{70} \right) , \qquad \left( \frac{3404}{1551}, \frac{4653}{851}, \frac{7776485}{1319901} \right) . $$
For instance $\frac12 \cdot \frac{7}{10} \cdot \frac{120}{7} = 6$, and $49/100 + 14400/49 = (2401 + 1440000)/4900 = 1442401/4900 = (1201/70)^2$. The number of digits of $kP$ grows roughly like $k^2$, as the canonical height of Chapter 4 predicts. @fig:cnum-curve shows the points.

::: figure fig:cnum-curve {fig=t4-cnum-curve width=0.95}
The curve $y^2 = x^3 - 36x$ for $-6 \le x \le 19$. The eight hollow dots are the points of the eight triples of the triangle 3, 4, 5: $(-3, \pm 9)$, $(-2, \pm 8)$, $(12, \pm 36)$ and $(18, \pm 72)$. The filled dots are $2P = (25/4, -35/8)$ and $3P \approx (-1.16, -6.34)$ for $P = (-3, 9)$, and the crosses are the three points of order 2.
:::

## The triangle of area 157

The number 157 is a prime with $157 \equiv 5 \pmod 8$, so it is congruent by the theorem of Heegner and Monsky in Section 11.6 (@prop:cnum-heegner). A triangle is hard to find. Zagier computed one from a point of $E_{157}$ [@koblitz1993, Chapter I]:
$$ a = \frac{6803298487826435051217540}{411340519227716149383203} , \qquad b = \frac{411340519227716149383203}{21666555693714761309610} , $$
$$ c = \frac{224403517704336969924557513090674863160948472041}{8912332268928859588025535178967163570016480830} . $$
Its legs are about 16.54 and 18.99, and its hypotenuse is about 25.18. The numerator and the denominator of $a$ have 25 and 24 digits, those of $b$ have 24 and 23, and those of $c$ have 48 and 46 (@fig:cnum-157). By @thm:cnum-triangles-points the triple $(-b, -a, c)$ comes from the point with
$$ x = -\frac{166136231668185267540804}{2825630694251145858025} \approx -58.80 , $$
whose $y$ has a numerator of 36 digits and a denominator of 33.

::: figure fig:cnum-157 {fig=t4-cnum-157 width=0.95}
The number of digits in the triangles of area 5, 6, 7 and 157, as bars. For each side, the left bar is the numerator and the right bar the denominator. The sides of the triangles of area 5, 6 and 7 have at most 3 digits. For 157 the bars of $a$, $b$ and $c$ have lengths 25 and 24, 24 and 23, and 48 and 46.
:::

## Searching for points

A point of small height is found by a search. Chapter 5 shows where to look. Let $n$ be squarefree and $P = (x, y)$ a point with $y \neq 0$. By @thm:tdsc-image-finite applied to $e_1 = 0$, the squarefree part $d$ of $x$ has its prime factors in $n$. So $x = du^2/t^2$ with $d \mid n$ up to sign and coprime integers $u, t \geq 1$. Then
$$ x^3 - n^2x = \frac{du^2 (du^2 - nt^2)(du^2 + nt^2)}{t^6} , $$
and $P$ exists exactly when $R = d(du^2 - nt^2)(du^2 + nt^2)$ is a square.

::: algorithm alg:cnum-search (Search for points of small height)
Input: a squarefree integer $n \geq 1$ and a bound $H$.
1. for $h = 1, 2, \dots, H$:
2. | for coprime $u, t \geq 1$ with $\max(u, t) = h$, and $d = \pm$ each divisor of $n$:
3. | | $R \gets d(du^2 - nt^2)(du^2 + nt^2)$
4. | | if $R > 0$ is a square: return $(du^2/t^2, \ u\sqrt{R}/t^3)$
5. report that no point was found
:::

The function `Search` in `examples/T4/congruent/search.go` implements it. With $H = 10$ it finds $(-4, 6)$ on $E_5$, $(-2, 8)$ on $E_6$ and $(112/9, 980/27)$ on $E_7$, the point of the triple $(35/12, 24/5, 337/60)$. A failure proves nothing. For the point of $E_{157}$ above, $d = -1$, $u = 407598125202$ and $t = 53156661805$. So the search would need $H$ near $4 \cdot 10^{11}$, and about $10^{23}$ pairs $(u, t)$.

::: check chk:cnum-torsion
1. Compute $\#\tilde{E}_5(\mathbb{F}_3)$, and deduce the torsion of $E_5$ without Dirichlet's theorem.
2. Why can $(12, 36)$ not be a point of finite order on $E_6$?
3. In the search for $n = 6$, which $d$, $u$ and $t$ give the point $(12, 36)$?
:::
