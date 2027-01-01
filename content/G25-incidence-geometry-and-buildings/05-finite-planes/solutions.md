---
title: Solutions
---

## Check yourself

::: answer chk:fnpl-opening
1. A plane of order $12$ has $v = 144 + 12 + 1 = 157$ lines, and each row has $13$ entries $1$. So there are $157 \cdot 13 = 2041$ of them.
2. Two lines have exactly one common point, so both rows have a $1$ in exactly $1$ column. Each row has $n + 1$ entries $1$, so there are $2 n$ columns in which exactly one of the two rows has a $1$.
3. The line $L_6 = \{6, 0, 2\}$ joins $2$ and $6$. The lines $L_1 = \{1, 2, 4\}$ and $L_5 = \{5, 6, 1\}$ meet in the point $1$.
:::

::: answer chk:fnpl-matrix
1. Here $v = 13$. By the proof of @prop:fnpl-matrix the eigenvalues are $(n + 1)^2 = 16$, once, and $n = 3$, twelve times.
2. It fixes $5$ lines, by @cor:fnpl-orbits.
3. The orders $5$ and $7$ are not squares, so by @thm:fnpl-absolute there are $6$ and $8$ absolute points.
:::

::: answer chk:fnpl-bruck-ryser
1. $15 = 9 + 4 + 1 + 1$ and $28 = 25 + 1 + 1 + 1$.
2. $45 \equiv 1 \pmod 4$ and $45 = 36 + 9$, so it is not excluded. $49 \equiv 1 \pmod 4$ and $49 = 49 + 0$, so it is not excluded. And $49 = 7^2$ is a prime power, so there is a plane. $62 \equiv 2 \pmod 4$ and $62 = 2 \cdot 31$ with $31 \equiv 3 \pmod 4$ once, so $62$ is not a sum of two squares and is excluded.
3. In Step 1. There $n \equiv 1, 2 \pmod 4$ gives $v \equiv 3 \pmod 4$, so that $v + 1$ variables can be grouped in blocks of four.
:::

::: answer chk:fnpl-ovals
1. An oval has $n + 1$ points. Each pair of them gives a secant, so there are $\binom{n + 1}{2} = n(n + 1)/2$ secants. Each point is on exactly one tangent, so there are $n + 1$ tangents. The other $n^2 + n + 1 - n(n + 1)/2 - (n + 1) = n(n - 1)/2$ lines are passants.
2. A hyperoval has $10$ points and no tangents. It has $\binom{10}{2} = 45$ secants and $73 - 45 = 28$ passants.
3. By @eq:fnpl-conic-tangent the tangent at $[1 : t : t^2]$ contains $[0 : 1 : 0]$ exactly when $-2 t = 0$, that is $t = 0$. So the tangents through $[0 : 1 : 0]$ are $z = 0$, at $[1 : 0 : 0]$, and $x = 0$, at $[0 : 0 : 1]$.
:::

::: answer chk:fnpl-segre
1. $1 \cdot 2 \cdot 3 \cdot 4 \cdot 5 \cdot 6 = 720 = 102 \cdot 7 + 6$, so the product is $6 = -1$ in $\mathbb{F}_7$, as @lem:fnpl-wilson says.
2. Step 3. There we divide by $2$, but $2 = 0$ in $\mathbb{F}_8$.
3. At most one, by @lem:fnpl-five-points.
:::

::: answer chk:fnpl-singer
1. Here $n = 5$ and $v = 31$. The fifteen differences $d_1 - d_2$ with $d_1 > d_2$ are $1, 3, 8, 12, 18, 2, 7, 11, 17, 5, 9, 15, 4, 10, 6$. Their negatives modulo $31$ are $30, 28, 23, 19, 13, 29, 24, 20, 14, 26, 22, 16, 27, 21, 25$. Together these are the thirty nonzero elements, each once.
2. $2 D = \{0, 2, 6\}$, and $D + 6 = \{6, 0, 2\}$. So $s = 6$.
3. $3^3 = 27 \equiv 1 \pmod{13}$, and $3 \not\equiv 1$. So the orbit of $0$ has size $1$, and the other twelve elements are in four orbits of size $3$.
:::

::: answer chk:fnpl-code
1. The prime $5$ divides $n = 5$ once, so by @thm:fnpl-code the dimension is $\binom{6}{2} + 1 = 16$. The extended code has the length $31 + 1 = 32$.
2. $\sigma(c) = 1 - 1 = 0$. The word $c$ is not zero exactly on the points that are on one of the two lines but not on both. So $\mathrm{wt}(c) = 2 n$. Part 1 of @thm:fnpl-weight asks for $\mathrm{wt}(c) \ge n + 2$, and $2 n \ge n + 2$ since $n \ge 2$.
3. Its weight is $n + 1$, and $n + 1$ is odd since $n$ is even.
:::

::: answer chk:fnpl-ten
1. By @cor:fnpl-ten-code a weight is $0$ or $3$ modulo $4$ and at least $11$. So the weights are $11, 12, 15, 16, 19, 20, 23, 24, 27, 28$.
2. Each line meets $S$ in some number $i$ of points, so $\sum_i a_i = 111$. Count the pairs $(P, L)$ with $P \in S \cap L$: each of the $19$ points is on $11$ lines, so $\sum_i i a_i = 209$. Count the triples $(P, Q, L)$ with $P \ne Q$ in $S \cap L$: each ordered pair of points is on exactly one line, so $\sum_i i (i - 1) a_i = 19 \cdot 18 = 342$. Hall's counts give $6 + 37 + 68 = 111$, $30 + 111 + 68 = 209$ and $6 \cdot 20 + 37 \cdot 6 = 342$. So they satisfy the equations.
3. $\chi_L + \chi_M$ is $1$ on the $20$ points that are on exactly one of the two lines. Its weight $20$ is $0$ modulo $4$.
:::

::: answer chk:fnpl-small
1. The line $EG$ is $\{E, G, X_{AC}, X_{BD}\}$. It contains none of $A, B, C, D$, so it is a passant of the oval.
2. Both matchings contain the pair $12$, so the line is the secant $12$. It is $\{1, 2, \{12, 34, 56\}, \{12, 35, 46\}, \{12, 36, 45\}\}$.
3. A passant has all its $5$ points off $H$. Through a point off $H$ there are $5$ lines. Three of them are secants, one for each pair of the matching, so $2$ of them are passants.
:::

## Exercises

::: solution exr:fnpl-det-three
By @prop:fnpl-matrix, $|\det A| = (n + 1) n^{n(n + 1)/2}$. For $n = 3$ this is $4 \cdot 3^6 = 2916$, and the primes $2$ and $3$ divide it. For $n = 4$ this is $5 \cdot 4^{10} = 5 \cdot 2^{20} = 5242880$, and the primes $2$ and $5$ divide it. In both cases the primes are those that divide $n (n + 1)$.
:::

::: solution exr:fnpl-excluded-sixty
1. The theorem speaks about the orders $n \equiv 1, 2 \pmod 4$. Up to $60$ these are $2, 5, 6, 9, 10, \dots, 57, 58$. By @lem:fnpl-two-squares, $n$ is a sum of two squares exactly when each prime $p \equiv 3 \pmod 4$ divides $n$ an even number of times. This fails for
$$ 6 = 2 \cdot 3, \ 14 = 2 \cdot 7, \ 21 = 3 \cdot 7, \ 22 = 2 \cdot 11, \ 30 = 2 \cdot 3 \cdot 5, \ 33 = 3 \cdot 11, $$
$$ 38 = 2 \cdot 19, \ 42 = 2 \cdot 3 \cdot 7, \ 46 = 2 \cdot 23, \ 54 = 2 \cdot 3^3, \ 57 = 3 \cdot 19 . $$
These eleven orders are excluded. The others are sums of two squares. Up to $40$ see @cor:fnpl-excluded, and $41 = 25 + 16$, $45 = 36 + 9$, $49 = 49 + 0$, $50 = 49 + 1$, $53 = 49 + 4$, $58 = 49 + 9$.
2. The prime powers up to $60$ are $2$, $3$, $4$, $5$, $7$, $8$, $9$, $11$, $13$, $16$, $17$, $19$, $23$, $25$, $27$, $29$, $31$, $32$, $37$, $41$, $43$, $47$, $49$, $53$, $59$. The other orders that part 1 does not exclude are
$$ 10, 12, 15, 18, 20, 24, 26, 28, 34, 35, 36, 39, 40, 44, 45, 48, 50, 51, 52, 55, 56, 58, 60 . $$
The chapter answers the question only for $10$: there is no plane, by @thm:fnpl-ten. For $12$ and $15$ it shows that a plane, if it exists, is not cyclic.
:::

::: solution exr:fnpl-four-squares
1. $7 = 4 + 1 + 1 + 1$, $23 = 9 + 9 + 4 + 1$ and $2026 = 2025 + 1 = 45^2 + 1^2 + 0^2 + 0^2$.
2. A square is $0$, $1$ or $4$ modulo $8$. A sum of three of these values is $0, 1, 2, 3, 4, 5$ or $6$ modulo $8$. With only $0$ and $1$ the sums are $0, 1, 2, 3$. With one $4$ they are $4, 5, 6$. With two $4$s they are $0, 1$, and with three $4$s the sum is $4$. So the sum is never $7$. But $7$ and $23$ are both $7$ modulo $8$.
:::

::: solution exr:fnpl-difference-31
1. The set has $6$ elements, and $31 = 5^2 + 5 + 1$, so the order would be $5$. The fifteen differences $d_1 - d_2$ with $d_1 > d_2$ are
$$ 4, 10, 23, 24, 26, 6, 19, 20, 22, 13, 14, 16, 1, 3, 2 , $$
and their negatives modulo $31$ are $27, 21, 8, 7, 5, 25, 12, 11, 9, 18, 17, 15, 30, 28, 29$. These are the thirty nonzero elements, each once. So $D$ is a planar difference set of order $5$.
2. $5 D = \{5, 25, 55, 120, 125, 135\} = \{5, 25, 24, 27, 1, 11\} = D$. So $s = 0$. This agrees with the proof of @thm:fnpl-multiplier, part 2: the element sum of $D$ is $93 = 3 \cdot 31 \equiv 0$.
:::

::: solution exr:fnpl-nucleus-four
1. In $\mathbb{F}_4$ the squares are $0^2 = 0$, $1^2 = 1$, $\omega^2 = \omega^2$ and $(\omega^2)^2 = \omega^4 = \omega$. So by @eq:fnpl-conic-points the points are
$$ [1 : 0 : 0], \ [1 : 1 : 1], \ [1 : \omega : \omega^2], \ [1 : \omega^2 : \omega], \ [0 : 0 : 1] . $$
2. In characteristic $2$ we have $-2 t = 0$, so @eq:fnpl-conic-tangent gives the tangent $t^2 x + z = 0$ at $[1 : t : t^2]$, and $x = 0$ is the tangent at $[0 : 0 : 1]$. These are $z = 0$, $x + z = 0$, $\omega^2 x + z = 0$ and $\omega x + z = 0$, and $x = 0$. None of these equations contains $y$, so all five tangents pass through $[0 : 1 : 0]$. This point is the nucleus.
3. By @thm:fnpl-nucleus the hyperoval is $C_0 \cup \{[0 : 1 : 0]\}$, the set of the six points above.
:::

::: solution exr:fnpl-frobenius-fixed
1. The map $a \mapsto a^2$ of $\mathbb{F}_4$ satisfies $(a + b)^2 = a^2 + b^2$, since $2 = 0$, and $(a b)^2 = a^2 b^2$. It is injective, since $a^2 = b^2$ gives $(a - b)^2 = 0$. So it is an automorphism of the field. Then $\phi$ is well defined, since $(\lambda x)$ goes to $\lambda^2 (x_1^2, x_2^2, x_3^2)$, and it is a bijection of the points. If $u_1 x_1 + u_2 x_2 + u_3 x_3 = 0$, then $u_1^2 x_1^2 + u_2^2 x_2^2 + u_3^2 x_3^2 = (u_1 x_1 + u_2 x_2 + u_3 x_3)^2 = 0$. So $\phi$ maps the line with the coordinates $u$ into the line with the coordinates $(u_1^2, u_2^2, u_3^2)$, and $\phi$ is a collineation.
2. Scale $x$ so that its first nonzero coordinate is $1$. Then $\phi[x] = [x]$ means $x_i^2 = \lambda x_i$ for all $i$, with one $\lambda$. The first nonzero coordinate gives $\lambda = 1$, so $x_i^2 = x_i$, and each $x_i$ is $0$ or $1$. So the fixed points are the $7$ points with coordinates in $\mathbb{F}_2$. By part 1 the same computation for the coordinates $u$ gives the $7$ fixed lines, those with coordinates in $\mathbb{F}_2$. The numbers agree, as @cor:fnpl-orbits says.
3. A fixed line $u$ with $u \in \mathbb{F}_2^3$ contains the points $x \in \mathbb{F}_2^3$ with $u \cdot x = 0$. These $x$ form a subspace of dimension $2$ of $\mathbb{F}_2^3$, so $3$ of them are not $0$. The line through two fixed points is fixed, since $\phi$ maps it to the line through the same two points. In the same way the common point of two fixed lines is fixed. The four points $[1 : 0 : 0]$, $[0 : 1 : 0]$, $[0 : 0 : 1]$, $[1 : 1 : 1]$ are fixed, and no three of them are on a line. So the fixed points and lines form a subplane in the sense of @def:plax-subplane. Its lines have $3$ points, so its order is $2$.
:::

::: solution exr:fnpl-cyclic-six
1. $2^7 = 128 = 2 \cdot 43 + 42 \equiv -1 \pmod{43}$. So $2^{14} \equiv 1$. The order of $2$ divides $14$. It is not $1$, $2$ or $7$, since $2 \ne 1$, $4 \ne 1$ and $2^7 \equiv -1$. So the order is $14$.
2. The orbit of $0$ is $\{0\}$. Since $43$ is prime, each $i \ne 0$ is invertible, and $2^k i = i$ exactly when $2^k \equiv 1$. So each orbit of a nonzero element has $14$ elements, and the $42$ nonzero elements fall into $3$ orbits. The sizes are $1, 14, 14, 14$.
3. Here $n = 6$, $v = 43$ and $p = 2$ divides $n$. By @thm:fnpl-multiplier, part 2, a translate $E$ of $D$ is a union of orbits. But $E$ has $7$ elements, and the unions of orbits have $0, 1, 14, 15, 28, 29, 42$ or $43$ elements. So $D$ does not exist. (@ex:fnpl-br-six shows more: there is no plane of order $6$ at all.)
:::

::: solution exr:fnpl-rank-coprime
1. By @prop:fnpl-matrix, $\det A = \pm (n + 1) n^{n(n + 1)/2}$. If $p$ does not divide $n (n + 1)$, then $p$ does not divide $\det A$. So $\det A \ne 0$ in $\mathbb{F}_p$, and $A$ has the rank $v$ over $\mathbb{F}_p$.
2. Each row of $A$ has $n + 1$ entries $1$, so $A \mathbf{1} = (n + 1) \mathbf{1} = 0$ over $\mathbb{F}_p$. So the rank is at most $v - 1$. Over $\mathbb{F}_p$ also $A^{\mathsf T} A = n I + J$. Here $n \equiv -1 \ne 0$. Let $x$ be in the kernel of $n I + J$. If also $J x = 0$, then $n x = 0$, so $x = 0$. So the kernel of $n I + J$ meets the kernel of $J$ only in $0$. The kernel of $J$ has the dimension $v - 1$, so the kernel of $n I + J$ has the dimension at most $1$, and $n I + J$ has the rank at least $v - 1$. The rank of a product is at most the rank of each factor, so the rank of $A$ is at least $v - 1$.
3. For $\mathbf{P}^2(\mathbb{F}_2)$ we have $n + 1 = 3$, so the rank over $\mathbb{F}_3$ is $6$. For $\mathbf{P}^2(\mathbb{F}_3)$ we have $n + 1 = 4$, so the rank over $\mathbb{F}_2$ is $12$. The program finds the same numbers.
:::

::: solution exr:fnpl-conic-seven
1. Write the points as the rows of a matrix. Three points are on a line exactly when the determinant of their three rows is $0$. Three of the unit vectors give the determinant $\pm 1$. Two unit vectors and $[1 : 1 : 1]$ or $[1 : 2 : 3]$ give $\pm$ one coordinate of the third point, and these coordinates are not $0$. The triples with one unit vector give
$$ \det \begin{pmatrix} 1 & 0 & 0 \\ 1 & 1 & 1 \\ 1 & 2 & 3 \end{pmatrix} = 1, \quad \det \begin{pmatrix} 0 & 1 & 0 \\ 1 & 1 & 1 \\ 1 & 2 & 3 \end{pmatrix} = -2, \quad \det \begin{pmatrix} 0 & 0 & 1 \\ 1 & 1 & 1 \\ 1 & 2 & 3 \end{pmatrix} = 1 , $$
and none of them is $0$ in $\mathbb{F}_7$.
2. The points $[1 : 0 : 0]$, $[0 : 1 : 0]$ and $[0 : 0 : 1]$ give $a = b = c = 0$. The point $[1 : 1 : 1]$ gives $d + e + f = 0$, and $[1 : 2 : 3]$ gives $2 d + 3 e + 6 f = 0$. Put $f = -d - e$ into the second equation: $-4 d - 3 e = 0$, so $4 d = -3 e = 4 e$, and $d = e$. Then $f = -2 e = 5 e$. With $e = 3$ we get $3 x y + 3 x z + y z = 0$, and each solution is a multiple of this one. The symmetric matrix of this form has $0$ on the diagonal and $3/2, 3/2, 1/2$ off the diagonal, so its determinant is $2 \cdot \frac{3}{2} \cdot \frac{3}{2} \cdot \frac{1}{2} = \frac{9}{4} \ne 0$. Its zero set is not empty, so it is a projective conic (@def:pmap-projective-conic), and by @thm:pmap-conic-normal-form it is a conic in our sense.
3. For $z = 0$ the equation is $3 x y = 0$, with the points $[1 : 0 : 0]$ and $[0 : 1 : 0]$. For $z = 1$ it is $y (3 x + 1) = -3 x$. For $x = 2$ we get $3 x + 1 = 0$ but $-3 x \ne 0$, so there is no point. For the other $x$ we get $y = -3 x / (3 x + 1)$:
$$ x = 0, 1, 3, 4, 5, 6 \quad \text{give} \quad y = 0, 1, 4, 5, 3, 2 . $$
After scaling, the conic has the $8$ points
$$ [1 : 0 : 0], \ [0 : 1 : 0], \ [0 : 0 : 1], \ [1 : 1 : 1], $$
and
$$ [1 : 6 : 5], \ [1 : 3 : 2], \ [1 : 2 : 3], \ [1 : 5 : 6] . $$
:::

::: solution exr:fnpl-polarity-odd
1. Let $L$ be absolute, and let $P = \pi(L)$. Then $P \in L$, and $\pi(P) = \pi(\pi(L)) = L$ contains $P$, so $P$ is absolute. Let $Q \ne P$ be an absolute point on $L$. Since $Q \in L = \pi(P)$, the polarity gives $P = \pi(\pi(P)) \in \pi(Q)$. So the lines $\pi(Q)$ and $L$ both contain $P$ and $Q$, and $\pi(Q) = L = \pi(P)$. Then $Q = P$, a contradiction. So $P$ is the only absolute point on $L$.
2. Let $X \in L$. If $\pi(X) = L$, then $X = \pi(L)$ is on $L$, and $L$ is absolute. So $\pi(X) \ne L$, and $f(X)$ is one point of $L$. Let $Y = f(X)$. Then $Y \in \pi(X)$, so $X \in \pi(Y)$. Also $X \in L$ and $\pi(Y) \ne L$, so $f(Y) = L \cap \pi(Y) = X$. Finally $f(X) = X$ exactly when $X \in \pi(X)$, that is, when $X$ is absolute.
3. Let $L$ be a line that is not absolute. By part 2 the points of $L$ that are not absolute fall into pairs $\{X, f(X)\}$. So the number of absolute points on $L$ has the same parity as $n + 1$, and it is even. Now let $P$ be an absolute point. The line $\pi(P)$ is absolute, since $\pi(\pi(P)) = P \in \pi(P)$. Let $M \ne \pi(P)$ be a line through $P$. If $M$ were absolute, then by part 1 its only absolute point would be $\pi(M)$, so $\pi(M) = P$ and $M = \pi(P)$. So $M$ is not absolute. It contains $P$, so it contains an even number $\ge 2$ of absolute points. The $n$ lines $M$ meet only in $P$, and there are only $n$ absolute points besides $P$. So each $M$ contains exactly one of them. Thus a line through two absolute points $P$ and $Q$ contains no third one. The $n + 1$ absolute points are an arc with $n + 1$ points, that is an oval.
:::

::: solution exr:fnpl-polarity-even
1. If a line is absolute, it contains exactly one absolute point by @exr:fnpl-polarity-odd, part 1. If it is not absolute, then by part 2 of that exercise the points that are not absolute fall into pairs. Since $n + 1$ is odd, the number of absolute points on the line is odd, so it is at least $1$.
2. $\sum_i a_i = n^2 + n + 1$, the number of lines. Count the pairs $(P, L)$ with an absolute point $P \in L$: each of the $n + 1$ absolute points is on $n + 1$ lines, so $\sum_i i a_i = (n + 1)^2$. Count the triples $(P, Q, L)$ with $P \ne Q$ absolute points on $L$: each ordered pair is on one line, so $\sum_i i (i - 1) a_i = (n + 1) n$.
3. From part 2, $\sum_i i^2 a_i = n (n + 1) + (n + 1)^2 = (n + 1)(2 n + 1)$. So
$$ \begin{aligned} \sum_i (i - 1)(n + 1 - i) a_i &= (n + 2) \sum_i i a_i - \sum_i i^2 a_i - (n + 1) \sum_i a_i \\ &= (n + 1) \bigl( (n + 2)(n + 1) - (2 n + 1) - (n^2 + n + 1) \bigr) = 0 . \end{aligned} $$
By part 1 each line has $1 \le i \le n + 1$, so each term $(i - 1)(n + 1 - i) a_i$ is at least $0$. The sum is $0$, so each line has $i = 1$ or $i = n + 1$. Also $\sum_i (i - 1) a_i = (n + 1)^2 - (n^2 + n + 1) = n > 0$, so some line has $i = n + 1$. This line contains all $n + 1$ absolute points.
:::

::: solution exr:fnpl-ovals-five
1. Let $X_1, \dots, X_5$ be five points with no three on a line. A form $a x^2 + b y^2 + c z^2 + d x y + e x z + f y z$ is $0$ at a point by one linear equation in $(a, \dots, f)$. Five equations in six unknowns have a solution $Q \ne 0$. Let $S$ be the symmetric matrix of $Q$, so $Q(x) = x^{\mathsf T} S x$. Suppose that $S k = 0$ for some $k \ne 0$, and let $K = [k]$. For a zero $[x]$ of $Q$ we get $Q(\lambda k + \mu x) = \lambda^2 k^{\mathsf T} S k + 2 \lambda \mu k^{\mathsf T} S x + \mu^2 Q(x) = 0$, so the whole line $K X$ consists of zeros of $Q$. Each line through $K$ contains at most two of the points $X_i$, so at least three lines through $K$ consist of zeros. A line $M$ not through $K$ meets them in three different points. On $M$ the form $Q$ is a binary quadratic form with three zeros, so it is $0$ on all of $M$. So $Q$ is $0$ at every point. But a nonzero polynomial of degree at most $2 < 5$ in each variable is not $0$ at every point of $\mathbb{F}_5^3$. So $S$ is invertible, and its zero set is a projective conic. By @thm:pmap-conic-normal-form it is a conic in our sense. By @lem:fnpl-five-points it is the only conic through the five points.

   Now count. An ordered first point can be chosen in $31$ ways, the second in $30$, and the third off their line in $25$. The fourth must be off the three lines of the first three points, so it has $31 - 15 = 16$ choices. The six lines through two of these four points cover $6 \cdot 6 - 4 \cdot 2 - 3 = 25$ points: each corner is on three of them, and each of the three diagonal points on two. So there are $6$ choices for the fifth point. This gives $31 \cdot 30 \cdot 25 \cdot 16 \cdot 6 = 2232000$ ordered sets, and $2232000 / 120 = 18600$ sets. Each conic has $6$ points, so it contains $6$ of these sets, and each set is in exactly one conic. So there are $18600 / 6 = 3100$ conics.
2. The program finds $3100$ ovals. A conic is an oval by @prop:fnpl-conic-oval, and by @thm:fnpl-segre each oval is a conic. So the two numbers must agree.
:::

::: solution exr:fnpl-lean-six
The first lemma checks the squares modulo $3$. In `ZMod 3` the squares are $0, 1, 1$, so a sum of two squares is $0$ only if both are $0$; `decide` tries all nine cases. The theorem `six_sq` uses strong induction on $|z|$. We write $x = 3a$ and $y = 3b$. Then $3(a^2 + b^2) = 2 z^2$, so $3$ divides $z$, and $z = 3c$ gives $a^2 + b^2 = 6 c^2$ with $|c| < |z|$ if $z \ne 0$. The theorem `six_not_sum_two_sq` clears the denominators and applies `six_sq`. The product of the denominators is not $0$, which gives the contradiction. The file below was checked with Lean 4 and Mathlib, with no errors.

```lean
import Mathlib

theorem three_dvd_of_sq_add_sq (x y : ℤ) (h : (3 : ℤ) ∣ x ^ 2 + y ^ 2) :
    (3 : ℤ) ∣ x ∧ (3 : ℤ) ∣ y := by
  have key : ∀ a b : ZMod 3, a ^ 2 + b ^ 2 = 0 → a = 0 ∧ b = 0 := by decide
  have h' : ((x : ZMod 3)) ^ 2 + ((y : ZMod 3)) ^ 2 = 0 := by
    have := (ZMod.intCast_zmod_eq_zero_iff_dvd (x ^ 2 + y ^ 2) 3).2 h
    push_cast at this
    exact this
  obtain ⟨hx, hy⟩ := key _ _ h'
  exact ⟨(ZMod.intCast_zmod_eq_zero_iff_dvd x 3).1 hx,
    (ZMod.intCast_zmod_eq_zero_iff_dvd y 3).1 hy⟩

theorem six_sq (x y z : ℤ) (h : x ^ 2 + y ^ 2 = 6 * z ^ 2) : z = 0 := by
  induction' hn : z.natAbs using Nat.strong_induction_on with n ih
    generalizing x y z
  obtain ⟨⟨a, rfl⟩, ⟨b, rfl⟩⟩ :=
    three_dvd_of_sq_add_sq x y ⟨2 * z ^ 2, by rw [h]; ring⟩
  have h2 : 3 * (a ^ 2 + b ^ 2) = 2 * z ^ 2 := by linarith
  have h3 : (3 : ℤ) ∣ z := by
    have : (3 : ℤ) ∣ 2 * z ^ 2 := ⟨a ^ 2 + b ^ 2, h2.symm⟩
    have hp : Prime (3 : ℤ) := Int.prime_three
    rcases hp.dvd_or_dvd this with h4 | h4
    · norm_num at h4
    · exact hp.dvd_of_dvd_pow h4
  obtain ⟨c, rfl⟩ := h3
  have h5 : a ^ 2 + b ^ 2 = 6 * c ^ 2 := by linarith
  by_contra hz
  have hc : c ≠ 0 := by rintro rfl; simp at hz
  have hlt : c.natAbs < n := by
    rw [← hn, Int.natAbs_mul]
    have : 0 < c.natAbs := Int.natAbs_pos.2 hc
    simp; omega
  exact hc (ih _ hlt a b c h5 rfl)

theorem six_not_sum_two_sq (a b : ℚ) : a ^ 2 + b ^ 2 ≠ 6 := by
  intro h
  have ha := Rat.num_div_den a
  have hb := Rat.num_div_den b
  have hda : (a.den : ℚ) ≠ 0 := by exact_mod_cast a.den_nz
  have hdb : (b.den : ℚ) ≠ 0 := by exact_mod_cast b.den_nz
  have key : ((a.num * b.den : ℤ) : ℚ) ^ 2 + ((b.num * a.den : ℤ) : ℚ) ^ 2
      = 6 * ((a.den * b.den : ℤ) : ℚ) ^ 2 := by
    rw [← ha, ← hb] at h
    field_simp at h
    push_cast
    linear_combination h
  have key' : (a.num * b.den) ^ 2 + (b.num * a.den) ^ 2
      = 6 * ((a.den : ℤ) * b.den) ^ 2 := by
    exact_mod_cast key
  have := six_sq _ _ _ key'
  have : ((a.den : ℤ) * b.den) ≠ 0 := by
    have h1 : (a.den : ℤ) ≠ 0 := by exact_mod_cast a.den_nz
    have h2 : (b.den : ℤ) ≠ 0 := by exact_mod_cast b.den_nz
    exact mul_ne_zero h1 h2
  contradiction
```
:::

::: hint exr:fnpl-blocking
1. Let $s = |L \cap B|$. Since $L$ is not contained in $B$, there is a point $X \in L \setminus B$. Each of the other $n$ lines through $X$ meets $B$ in a point off $L$, and these points are different. So $n + k = |B| \ge s + n$.
2. Let $\tau_i$ be the number of lines that meet $B$ in $i$ points, so $1 \le i \le k$. As in @chk:fnpl-ten, $\sum_i \tau_i = n^2 + n + 1$, $\sum_i i \tau_i = (n + k)(n + 1)$ and $\sum_i i (i - 1) \tau_i = (n + k)(n + k - 1)$. Show that $\sum_i (i - 1)(k - i) \tau_i = n \bigl( (k - 1)^2 - n \bigr)$, and use that each term is at least $0$.
3. Write $\mathbb{F}_{q^2} = \mathbb{F}_q + \theta \mathbb{F}_q$. A line $u \cdot x = 0$ with $u = u' + \theta u''$ contains each $x \in \mathbb{F}_q^3$ with $u' \cdot x = u'' \cdot x = 0$, and such an $x \ne 0$ exists. A line with two points of the subplane has only $q + 1$ points in it, but $q^2 + 1$ points in all.
:::

::: hint exr:fnpl-unital
1. The point $[x]$ is on the line with the coordinates $(x_1^s, x_2^s, x_3^s)$ exactly when $\sum_i x_i^s x_i = 0$.
2. Since $t^q = t$, we get $N(t)^s = t^{s^2 + s} = t^{s + 1} = N(t)$, so $N(t) \in \mathbb{F}_s$. On the cyclic group $\mathbb{F}_q^\times$ of order $s^2 - 1$, the map $N$ is a homomorphism whose kernel has $s + 1$ elements.
3. Let $A(c)$ be the number of pairs $(x_1, x_2)$ with $N(x_1) + N(x_2) = c$. Show that $A(0) = 1 + (s^2 - 1)(s + 1)$. Multiplication by $\lambda \in \mathbb{F}_q^\times$ multiplies the sum by $N(\lambda)$, so $A(c)$ is the same for all $c \ne 0$. From $A(0) + (s - 1) A(c) = s^4$ get $A(c) = s (s^2 - 1)$. Then count the vectors $x \ne 0$ with $x_3 = 0$ and with $x_3 \ne 0$, and divide by $q - 1$.
:::

::: hint exr:fnpl-cyclic-twelve
The numbers $157$, $211$ and $241$ are prime. So each nonzero orbit of $i \mapsto p i$ has as many elements as the order of $p$. These orders are $52$ for $p = 2$ and $78$ for $p = 3$ modulo $157$, $210$ for $p = 2$ and for $p = 7$ modulo $211$, and $120$ for $p = 3$ and $40$ for $p = 5$ modulo $241$. To check an order $m$ by hand, compute $p^m$ and $p^{m / r}$ for each prime $r$ that divides $m$. No union of these orbits has $n + 1 = 13$, $15$ or $16$ elements. Only the order $14 = 2 \cdot 7$ is excluded by @thm:fnpl-bruck-ryser.
:::

::: hint exr:fnpl-order-three
1. $13 \cdot 12 \cdot 9 \cdot 4 = 5616$: the third point is off the line of the first two, and the fourth point is off the three lines of the first three.
2. In the proof of @thm:fnpl-small each point and each line of $\Pi$ gets a name from $A, B, C, D$, and the incidences between the names are forced. So a bijection between two quadruples extends to exactly one map of the names that keeps incidence.
3. The group acts regularly on the ordered quadruples, so it has $5616$ elements. $|\mathrm{PGL}_3(\mathbb{F}_3)| = (27 - 1)(27 - 3)(27 - 9) / 2 = 5616$.
:::
