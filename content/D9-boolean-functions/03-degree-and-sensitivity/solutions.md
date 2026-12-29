---
title: Solutions
---

## Check yourself

::: answer chk:dsen-opening

1. Take the four even points and add $(-1, 1, 1)$. Its three neighbours $(1, 1, 1)$, $(-1, -1, 1)$ and $(-1, 1, -1)$ are even, so all of them are in the set.
2. The missing vertex of the square is opposite to one of the three chosen vertices. Both neighbours of that vertex are chosen. So $h(2) = 2$, since $2^{2-1} + 1 = 3$.
3. $\lceil \sqrt{16} \rceil = 4$ and $\frac{1}{2} \log_2 16 = 2$.
:::

::: answer chk:dsen-trees

1. $\mathrm{AND}_2$ is $-1$ only at $(-1, -1)$, and there both bits are needed, so $C^1 = 2$. At a point with $f = 1$ one bit $x_i = 1$ fixes the value, so $C^0 = 1$. A tree of depth 1 computes a function of one bit, so $D = 2$.
2. $\{2, 3\}$: two votes $-1$ fix the value $-1$. No set of size 1 works, since the other two votes can be $1$.
3. At most 3, since $\deg f \le D(f)$. $\mathrm{Maj}_3$ and the parity $x_1 x_2 x_3$ reach it.
:::

::: answer chk:dsen-sensitivity

1. At $(-1, -1, -1)$ all three bits are sensitive. At the three points with exactly one coordinate $1$, that coordinate is sensitive. At the other four points no bit is sensitive. The mean is $\frac{3 + 3}{8} = \frac{3}{4} = \mathbf{I}[\mathrm{AND}_3]$.
2. $\{1\}$ and $\{2\}$. The value at $(1, 1, -1)$ is $x_2 = 1$. A change of $x_2$ gives $-1$, and a change of $x_1$ gives $x_3 = -1$.
3. $\mathrm{bs} \le C \le s \cdot \mathrm{bs}$ gives $3 \le C(f) \le 6$.
:::

::: answer chk:dsen-degree

1. $\mathrm{AND}_3 = 1 - \frac{1}{4} (1 - x_1)(1 - x_2)(1 - x_3)$, so the coefficients are $\frac{3}{4}$, then $\frac{1}{4}$ at the singletons, $-\frac{1}{4}$ at the pairs and $\frac{1}{4}$ at $\{1, 2, 3\}$. The degree is 3, and all are multiples of $2^{1-3} = \frac{1}{4}$.
2. No. By @thm:dsen-nisan-szegedy it depends on at most $2 \cdot 2^{1} = 4$ coordinates.
3. The values are $2, 0, 0, -2$, so $p \ne 0$ on half of the points, and $\frac{1}{2} \ge 2^{-1}$.
:::

::: answer chk:dsen-markov

1. The values at $k = 0, 1, 2, 3$ are $1, 1, -1, -1$. With $t = k - \frac{3}{2}$ the values are odd in $t$, so $P = at + bt^3$. The conditions at $t = -\frac{1}{2}$ and $t = -\frac{3}{2}$ give $b = \frac{2}{3}$ and $a = -\frac{13}{6}$. So $P(k) = \frac{2}{3} (k - \frac{3}{2})^3 - \frac{13}{6} (k - \frac{3}{2})$, of degree $3 = \deg \mathrm{Maj}_3$.
2. $T_2 = 2x^2 - 1$ and $T_3 = 4x^3 - 3x$. Then $T_2'(1) = 4$ and $T_3'(1) = 12 - 3 = 9$.
3. $\mathrm{bs}(f) \le 8$. @thm:dsen-nisan-szegedy gives at most 4 relevant coordinates. Disjoint sensitive blocks each contain a relevant coordinate, so $\mathrm{bs}(f) \le 4$, which is better.
:::

::: answer chk:dsen-signs

1. The numbers $5$ and $7$ have $u = (1, 0, 1)$ and $(1, 1, 1)$. They differ in the coordinate 2, and $u_3 = 1$, so the sign is $-1$. In $A_3$ the row of the number $5$ has $-1$ in the column of the number $7$.
2. $2$ and $-2$, each $8$ times.
3. $A_2 v = (2, 1 + \sqrt{2}, 1 + \sqrt{2}, 0)$, and this is not a multiple of $v$: the ratios of the first two entries differ. The vector $(\sqrt{2}, 1, 1, 0)$ goes to $(2, \sqrt{2}, \sqrt{2}, 0)$, which is $\sqrt{2}$ times it.
:::

::: answer chk:dsen-huang

1. $2^3 + 1 = 9$ vertices, and some vertex has at least $\sqrt{4} = 2$ neighbours in $H$.
2. $\lambda_{8 - 5 + 1}(A) = \lambda_4(A)$.
3. Any two even points differ in two coordinates, so all entries between the four points are $0$. Here $m = 4$, so the lemma gives only $\lambda_1(A_H) = 0 \ge \lambda_5(A_3) = -\sqrt{3}$.
:::

::: answer chk:dsen-equivalence

1. $g = \chi_{[n]}^2 = 1$, so $H$ is the whole cube, with $2^n \ne 2^{n-1}$ points. This agrees with $\deg \chi_{[n]} = n$.
2. $\deg f \le 9$ and $\mathrm{bs}(f) \le 2 \cdot 81 = 162$. With Tal's bound, $\mathrm{bs}(f) \le 81$.
3. $\mathrm{OR}_n = -1 + 2 \cdot 1_{\{(1, \dots, 1)\}}$ gives $\sum_x f \chi_{[n]} = 2$, so $|H| = 2^{n-1} + 1$. The point $(1, \dots, 1)$ has $g = 1$. Each neighbour $y$ has $f(y) = -1$ and $\chi_{[n]}(y) = -1$, so $g(y) = 1$, and all $n$ neighbours are in $H$.
:::

## Exercises

::: solution exr:dsen-and
At $(-1, \dots, -1)$ each bit is sensitive, so $s = \mathrm{bs} = n$, since $s \le \mathrm{bs} \le n$. The only true point needs all $n$ bits, so $C^1 = n$, and at a false point one coordinate $1$ suffices, so $C^0 = 1$. Then $n = C \le D \le n$. From $\mathrm{AND}_n = 1 - 2^{1-n} \prod_i (1 - x_i)$, the top coefficient is $(-1)^{n+1} 2^{1-n} \ne 0$, so $\deg = n$.
:::

::: solution exr:dsen-parity
Let $k = |S|$. At every point each $i \in S$ is sensitive and no other $i$ is, so $s = k$. A sensitive block must contain an element of $S$, so $\mathrm{bs} \le k$, and $\mathrm{bs} = k$. A set $T$ is a certificate exactly when $T \supseteq S$, so $C^0 = C^1 = C = k$. Reading the bits of $S$ gives $D \le k$, and $D \ge C = k$. Last, $\deg \chi_S = k$, and $\mathbf{I}[\chi_S] = k$.
:::

::: solution exr:dsen-address
At any point only the $k$ address bits and the data bit $y_a$ that is read can be sensitive, so $s \le k + 1$. Take $y_a = 1$ and all other data bits $-1$. A change of an address bit selects a data bit $-1$, and a change of $y_a$ changes the value, so $s = k + 1$. Reading the address and then $y_a$ gives $D \le k + 1$, and $D \ge s$. The test `TestTextNumbers` confirms $s = D = \deg = k + 1$ for $k = 1, 2, 3$.
:::

::: solution exr:dsen-influence-sensitivity
$\mathbf{I}[f]$ is the mean of the numbers $s(f, x)$, all at most $s(f)$. A mean of numbers at most $M$ equals $M$ exactly when all of them equal $M$. For $\chi_S$, $s(\chi_S, x) = |S|$ at every point. For $\mathrm{Maj}_3$, $s(f, (1, 1, 1)) = 0 < 2 = s(f)$, and indeed $\mathbf{I} = \frac{3}{2}$.
:::

::: solution exr:dsen-tree-coefficients
For a leaf $\ell$ with the value $b_\ell$, let $P_\ell(x) = \prod (1 + a x_i)/2$ over the questions $x_i$ with the answers $a$ on its path. Then $P_\ell(x) = 1$ if $x$ follows the path and $0$ else, and $f = \sum_\ell b_\ell P_\ell$. A product of $d_\ell \le d$ factors, each with coefficients in $\frac{1}{2} \mathbb{Z}$, has coefficients in $2^{-d_\ell} \mathbb{Z} \subseteq 2^{-d} \mathbb{Z}$, also after the rule $x_i^2 = 1$. @prop:dsen-granularity is stronger: it gives multiples of $2^{1 - \deg f}$, and $\deg f \le d$.
:::

::: solution exr:dsen-equal
At a point where not all bits are equal, two coordinates with different values form a certificate. One coordinate does not, since the others can all take its value. So $C^0 = 2$. At a point with all bits equal, a set that misses a coordinate $i$ is not a certificate: change $x_i$. So $C^1 = n$, and $C = n$. Then $n = C \le D \le n$.
:::

::: solution exr:dsen-degree-one
Write $f = a + \sum_i b_i x_i$. By @prop:dsen-granularity with $d = 1$ the coefficients are integers. By @thm:wcub-parseval, $a^2 + \sum_i b_i^2 = 1$. So exactly one coefficient is $\pm 1$ and the others are $0$. Since $\deg f = 1$, it is some $b_i$, and $f = \pm x_i$.
:::

::: solution exr:dsen-degree-two
Write $f = \frac{1}{2} \big( x_1 (x_2 + x_3) + x_4 (x_2 - x_3) \big)$. If $x_2 = x_3$, then $f = x_1 x_2$. If $x_2 = -x_3$, then $f = x_2 x_4$. So $f = \pm 1$. A loop over all $2^{16}$ tables with `Degree` and `Relevant` finds 24 such functions; `TestTextNumbers` checks this count.
:::

::: solution exr:dsen-minimal-blocks
1. Let $i \in B$. Then $(x^{\oplus B})^{\oplus \{i\}} = x^{\oplus (B \setminus \{i\})}$, where $f$ has the value $f(x)$. This differs from $f(x^{\oplus B})$, so $i$ is sensitive at $x^{\oplus B}$. Hence $|B| \le s(f, x^{\oplus B}) \le s(f)$.
2. Let $f = -1$ only at $(-1, 1, 1)$ and $(-1, -1, -1)$. At $x = (1, 1, 1)$ the sensitive blocks are $\{1\}$ and $\{1, 2, 3\}$. No pair is sensitive, so $\{1, 2, 3\}$ is locally minimal. It contains $\{1\}$, so it is not minimal.
:::

::: solution exr:dsen-smallest-degree
The program prints $1, 2, 2, 2$, and $\lceil \sqrt{n} \rceil = 1, 2, 2, 2$ for $n = 1, 2, 3, 4$. The test `TestSmallestMaxDegree` checks these values. The search fixes one vertex in the set, since each vertex looks the same.
:::

::: solution exr:dsen-adjacency
$(A \chi_S)(x) = \sum_i \chi_S(x^{\oplus \{i\}})$. A change of $x_i$ with $i \in S$ changes the sign of $\chi_S$, and other changes do not, so the sum is $(n - 2|S|) \chi_S(x)$. The $2^n$ characters are orthogonal, so the eigenvalue $n - 2k$ has the multiplicity $\binom{n}{k}$. For $n$ odd, the eigenvalues at least $1$ are those with $k \le \frac{n-1}{2}$, and there are $2^{n-1}$ of them, so $\lambda_{2^{n-1}}(A) = 1$. For $n$ even, fewer than $2^{n-1}$ are at least $2$, and more than $2^{n-1}$ are at least $0$, so $\lambda_{2^{n-1}}(A) = 0$. So interlacing and the bound by a row sum give a vertex of degree at least 1 or 0. This is far from $\sqrt{n}$.
:::

::: solution exr:dsen-monotone
Always $s \le \mathrm{bs} \le C$, so we show $C \le s$. Let $f(x) = 1$; the case $f(x) = -1$ follows for $-f(-x)$, which is increasing with the same measures. Let $T = \{i : x_i = 1\}$. If $S$ is a certificate at $x$, so is $S \cap T$. Indeed, let $y$ agree with $x$ on $S \cap T$, and set the coordinates of $y$ in $S \setminus T$ to $-1$. This gives a point $y' \le y$ that agrees with $x$ on $S$, so $1 = f(y') \le f(y)$. So a smallest certificate $S$ lies in $T$.

Let $z$ be $1$ on $S$ and $-1$ elsewhere. Then $f(z) = 1$. For $i \in S$ the set $S \setminus \{i\}$ is not a certificate, so some $y$ agrees with $x$ on $S \setminus \{i\}$ and has $f(y) = -1$. Now $z^{\oplus \{i\}} \le y$, so $f(z^{\oplus \{i\}}) = -1$. So each $i \in S$ is sensitive at $z$, and $s(f) \ge |S| = C(f, x)$.
:::

::: solution exr:dsen-rubinstein
1. Let a block be false, with the set $T$ of coordinates $-1$. A change of $i$ makes it true when $T \triangle \{i\}$ is a pair $P$. If $|T| = 1$, then $P$ is the pair of the element of $T$, and $i$ is its partner. If $|T| = 3$, then $T$ contains exactly one pair, and $i$ is the third element. Else no $i$ works. So each block has at most one sensitive coordinate.
2. If two blocks are true, no change of one bit makes $f$ false, so $s(f, x) = 0$. If one block is true, only its $2k$ coordinates can be sensitive, and all of them are.
3. Each of the $2k$ blocks has $k$ pairs, and the change of a pair at $(1, \dots, 1)$ makes its block true. These are $2k^2$ disjoint sensitive blocks. With parts 1 and 2, $s(f) = 2k$, so $\mathrm{bs}(f) \ge 2k^2 = s(f)^2 / 2$. The test `TestRubinstein` finds $\mathrm{bs} = 2k^2$ exactly for $k = 1, 2$.
:::

::: solution exr:dsen-second-signing
1. A square in the directions $i < j$ has the vertices $u$, $u + e_i$, $u + e_j$ and $u + e_i + e_j$. The two edges in the direction $i$ start at $u$ and $u + e_j$. Their exponents $u_1 + \dots + u_{i-1}$ agree, since $j > i$. The two edges in the direction $j$ start at $u$ and $u + e_i$, and their exponents differ by $1$, since $i < j$. So the four signs multiply to $-1$.
2. The entry of $B^2$ at $(u, w)$ is $\sum_v B_{uv} B_{vw}$. For $u = w$ it is the number of neighbours, $n$. If $u$ and $w$ differ in an odd number of coordinates, or in more than 2, they have no common neighbour. If they differ in two coordinates, they have two common neighbours, and they form a square. The two products of signs are opposite, since the four signs multiply to $-1$. So the entry is $0$.
:::

::: solution exr:dsen-symmetric
Let $f(x) = F(k)$ at the points with $k$ coordinates $-1$. Since $F$ is not constant, $F(k) \ne F(k + 1)$ for some $k$. At a point with $k$ coordinates $-1$, the $n - k$ coordinates $1$ are sensitive. At a point with $k + 1$ coordinates $-1$, these $k + 1$ coordinates are sensitive. So $s(f) \ge \max(n - k, k + 1) \ge \frac{n + 1}{2}$.
:::

::: solution exr:dsen-subcube
1. The subcube is a copy of $Q_k$, and the submatrix has $\pm 1$ exactly on its edges. Each square of the subcube is a square of $Q_n$, so it has an odd number of minus signs by the argument before @fig:dsen-signs. By @exr:dsen-second-signing, part 2, for $Q_k$, the square of the submatrix is $kI$.
2. Let $z$ have the upper part $y$ and the lower part $0$. By @eq:dsen-signed, $A_n z$ has the upper part $A_{n-1} y$ and the lower part $y$. If $A_n z = \sqrt{n} z$, the lower parts give $y = 0$. The space of such $z$ has the dimension $2^{n-1}$, and so has the eigenspace. Two subspaces of these dimensions in a space of dimension $2^n$ need not share a nonzero vector. One more point makes the sum of the dimensions $2^n + 1$, and then they must share a nonzero vector.
:::

::: solution exr:dsen-prime
1. $k! \binom{p-1}{k} = \prod_{j=1}^k (p - j) \equiv (-1)^k k! \pmod{p}$, and $k!$ is invertible modulo $p$ for $k < p$.
2. $\chi_{[n]}(x) = (-1)^k$ at the points with $k$ coordinates $-1$. So $2^n \hat{f}([n]) = \sum_x f(x) \chi_{[n]}(x) = \sum_k (-1)^k \binom{n}{k} F(k)$, an integer. By part 1, $(-1)^k \binom{n}{k} \equiv 1$, so the sum is $\equiv \sum_{k=0}^{p-1} F(k)$.
3. If $m$ of the $p$ values are $-1$, the sum is $p - 2m$ with $1 \le m \le p - 1$. Since $p$ is odd, $p$ divides $p - 2m$ only if $p$ divides $m$, which is false. So $\hat{f}([n]) \ne 0$ and $\deg f = n$.

Buhrman and de Wolf state this as part of their Theorem 19, due to J. von zur Gathen and J. Roche [@buhrmandewolf2002], [@vonzurgathenroche1997]. The same theorem gives $\deg f = n - O(n^{0.548})$ for every symmetric $f$ that is not constant. The steps above are ours.
:::

::: solution exr:dsen-lean-signed
Compare the two matrices entry by entry. Each entry of the product is a sum of four products.

```lean
example : A2 * A2 = (2 : ℤ) • (1 : Matrix (Fin 4) (Fin 4) ℤ) := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [A2, Matrix.mul_apply, Fin.sum_univ_four]
```
:::
