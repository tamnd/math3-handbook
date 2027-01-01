---
title: Cyclic planes and difference sets
---

In @ex:fnpl-seven the lines of the plane of order $2$ are the sets $\{i, i + 1, i + 3\}$ modulo $7$. So the map $i \mapsto i + 1$ is a collineation, and it moves all seven points in one cycle. In this section we show that each plane $\mathbf{P}^2(\mathbb{F}_q)$ has such a collineation. Then we turn the question around: which sets of integers modulo $n^2 + n + 1$ give planes in this way? A theorem of Marshall Hall gives a strong condition, and it excludes a cyclic plane of order $10$ with a short computation.

## Singer cycles

Let $q$ be a prime power and $d \ge 1$. By @thm:ffld-existence there is a field $K$ with $q^{d + 1}$ elements, and by @thm:ffld-subfields it has exactly one subfield $F$ with $q$ elements. Then $K$ is a vector space of dimension $d + 1$ over $F$, since $|K| = q^{d + 1}$. So we can take $K$ as the space $F^{d + 1}$, and its points are the sets $F^\times x$ for $x \in K^\times$. A hyperplane is a subspace of $K$ of dimension $d$ over $F$. For $a \in K^\times$ the map $m_a(x) = a x$ is $F$-linear and invertible, so it gives a projective transformation of $\mathbf{P}(K) = \mathbf{P}^d(\mathbb{F}_q)$.

::: theorem thm:fnpl-singer (Singer's theorem) {lean="none: this library has not stated it yet"}
Let $q$ be a prime power, $d \ge 1$, and $v = (q^{d + 1} - 1)/(q - 1)$. The maps $m_a$ give an action of the group $K^\times / F^\times$ on $\mathbf{P}^d(\mathbb{F}_q)$. This group is cyclic of order $v$. It acts regularly on the points, and regularly on the hyperplanes.
:::

A generator of $K^\times / F^\times$, as a collineation of $\mathbf{P}^d(\mathbb{F}_q)$, is a **Singer cycle**. For $d = 2$ the theorem and the proof below are in Moorhouse's notes as Theorem 15.5 [@moorhouse2007], and the construction is due to James Singer. "Regularly" means that for two points $X, Y$ exactly one group element maps $X$ to $Y$, and the same for hyperplanes.

::: proof
We have $m_a m_b = m_{ab}$. The map $m_a$ fixes each point if $a \in F^\times$. So $F^\times x \mapsto F^\times a x$ is an action of the quotient group $K^\times / F^\times$. The group $K^\times$ is cyclic by @prop:ffld-generators, so its quotient is cyclic too. Its order is $(q^{d + 1} - 1)/(q - 1) = v$.

*Points.* Let $X = F^\times x$ and $Y = F^\times y$ be points. The class of $a$ maps $X$ to $Y$ if and only if $a x \in F^\times y$, that is $a \in F^\times y x^{-1}$. So exactly one element of $K^\times / F^\times$ maps $X$ to $Y$.

*Hyperplanes.* Let $H$ be a hyperplane, and suppose that $a H = H$. Let $L = \{c \in K : c H \subseteq H\}$. It contains $F$ and $a$, and it is closed under addition and multiplication. For $c \in L$ with $c \ne 0$ the map $m_c$ is injective, so $c H$ has as many elements as $H$, and $c H = H$. Then $c^{-1} H = H$ and $c^{-1} \in L$. So $L$ is a subfield of $K$ that contains $F$. Let $m$ be its dimension over $F$, so $|L| = q^m$. Now $H$ is a vector space over $L$, so $q^d = |H|$ is a power of $q^m$, and $m$ divides $d$. In the same way $K$ is a vector space over $L$, and $m$ divides $d + 1$. So $m = 1$, $L = F$ and $a \in F^\times$. So only the identity of $K^\times / F^\times$ fixes $H$, and the orbit of $H$ has $v$ elements. A hyperplane is the kernel of a nonzero linear form, and two forms have the same kernel if and only if one is a nonzero multiple of the other. So there are $(q^{d + 1} - 1)/(q - 1) = v$ hyperplanes. The orbit of $H$ contains all of them, and the action is regular.
:::

Now let $d = 2$. Then $v = q^2 + q + 1$, and the hyperplanes are the lines. Let $\alpha$ be a generator of $K^\times$. The order of $\alpha$ is $q^3 - 1 = v (q - 1)$, so $\alpha^k \in F^\times$ if and only if $v$ divides $k$. So the points $P_i = F^\times \alpha^i$ for $i \in \mathbb{Z}/v$ are all the points, each once. The Singer cycle $m_\alpha$ maps $P_i$ to $P_{i + 1}$. Fix a line $L_0$, and let $D = \{i : P_i \in L_0\}$. The line $m_\alpha^j(L_0)$ consists of the points $P_{i + j}$ for $i \in D$. So with the points numbered by $\mathbb{Z}/v$, the lines are the sets
$$ D + j = \{ i + j : i \in D \} , \qquad j \in \mathbb{Z}/v . $$
The program computes $D$ in this way. For $q = 2$ it finds $\{1, 2, 4\}$ modulo $7$, and for $q = 3$ it finds $\{0, 1, 3, 9\}$ modulo $13$.

## Planar difference sets

The set $D$ has a property that we can test without the field. Two points $0$ and $r \ne 0$ are on exactly one line $D + j$. So exactly one pair of elements of $D$ has the difference $r$. This is the next definition.

::: definition def:fnpl-difference-set (Planar difference set) {lean="none: this library has not stated it yet"}
Let $n \ge 2$ and $v = n^2 + n + 1$. A set $D \subseteq \mathbb{Z}/v$ with $n + 1$ elements is a **planar difference set** of order $n$ if each $r \ne 0$ in $\mathbb{Z}/v$ is $d_1 - d_2$ for exactly one pair $(d_1, d_2)$ of elements of $D$. For $j \in \mathbb{Z}/v$ the set $D + j$ is a *translate* of $D$, and for an integer $t$ the set $t D = \{t d : d \in D\}$ is a *multiple* of $D$.
:::

There are $(n + 1) n$ pairs $(d_1, d_2)$ with $d_1 \ne d_2$, and $v - 1 = n^2 + n$ nonzero elements. So it is enough to ask that each $r \ne 0$ is a difference at least once, or that it is a difference at most once.

::: example ex:fnpl-difference-sets (Three planar difference sets)
The set $\{0, 1, 3\}$ modulo $7$ has the differences $1, 3, 2$ and their negatives $6, 4, 5$. These are the six nonzero elements, so it is a planar difference set of order $2$. The set $\{0, 1, 3, 9\}$ modulo $13$ has the differences
$$ 1 - 0 = 1, \ 3 - 0 = 3, \ 9 - 0 = 9, \ 3 - 1 = 2, \ 9 - 1 = 8, \ 9 - 3 = 6 , $$
and their negatives $12, 10, 4, 11, 5, 7$. So it has order $3$. For $\{0, 1, 4, 14, 16\}$ modulo $21$ the ten differences $d_1 - d_2$ with $d_1 > d_2$ are
$$ 1, \ 4, \ 14, \ 16, \ 3, \ 13, \ 15, \ 10, \ 12, \ 2 , $$
and their negatives are $20, 17, 7, 5, 18, 8, 6, 11, 9, 19$. These are the twenty nonzero elements, so it has order $4$.
:::

@fig:fnpl-singer shows the second set. In it a difference is the length of a chord, counted in steps around the circle.

::: figure fig:fnpl-singer {fig=g25-fnpl-singer width=0.55}
The planar difference set $\{0, 1, 3, 9\}$ modulo $13$. The thirteen residues are on a circle. The six chords between the four marked points have the lengths $1, 2, 3, 4, 5, 6$ in steps around the circle, each length once. So each nonzero residue is a difference exactly once.
:::

A projective plane is *cyclic* if it has a collineation that moves all points in one cycle.

::: proposition prop:fnpl-cyclic-plane (Difference sets and cyclic planes) {lean="none: this library has not stated it yet"}
Let $n \ge 2$ and $v = n^2 + n + 1$.

1. Let $D$ be a planar difference set of order $n$. Then the points $\mathbb{Z}/v$ and the lines $D + j$, $j \in \mathbb{Z}/v$, are a projective plane of order $n$, and $i \mapsto i + 1$ is a collineation that moves all points in one cycle.
2. Let $\Pi$ be a cyclic plane of order $n$, and let $\sigma$ be a collineation that moves all points in one cycle. Fix a point $P_0$ and a line $L_0$, and let $D = \{i \in \mathbb{Z}/v : \sigma^i(P_0) \in L_0\}$. Then $D$ is a planar difference set of order $n$, and $i \mapsto \sigma^i(P_0)$ is an isomorphism from the plane of part 1 onto $\Pi$.
:::

::: proof
*Part 1.* First, the translates are different. Suppose that $D + u = D$ with $u \ne 0$. Then $d + u \in D$ for each $d \in D$, so $u$ is the difference $(d + u) - d$ for $n + 1 \ge 3$ pairs. This is false, so the $v$ sets $D + j$ are different.

Two different translates $D + i$ and $D + j$ have exactly one common element. Indeed, $x$ is in both if and only if $x - i$ and $x - j$ are in $D$. Their difference is $j - i \ne 0$. There is exactly one pair $(d_1, d_2)$ in $D$ with $d_1 - d_2 = j - i$, and then $x = d_1 + i$ is the only common element. Also no element $x$ is in all translates: $x \in D + j$ means $j \in x - D$, and this holds for only $n + 1 < v$ values of $j$.

Now use @prop:plax-deck with the translates as cards and the elements of $\mathbb{Z}/v$ as pictures. Each card has $k = n + 1 \ge 3$ pictures, two cards share exactly one picture, and no picture is on all cards. There are $v = k^2 - k + 1$ cards. So the pictures that occur, $k^2 - k + 1 = v$ of them and so all of $\mathbb{Z}/v$, as points, and the cards as lines are a projective plane of order $k - 1 = n$. The map $i \mapsto i + 1$ maps $D + j$ onto $D + j + 1$, so it is a collineation. It moves all $v$ points in one cycle.

*Part 2.* Let $P_i = \sigma^i(P_0)$. Since the cycle has length $v$, the points $P_i$ for $i \in \mathbb{Z}/v$ are all the points, each once, and $\sigma^v$ fixes all points. A line is fixed by its points, so $\sigma^v$ also fixes all lines. The group $\langle \sigma \rangle$ has one orbit on the points. By @cor:fnpl-orbits it has one orbit on the lines. An orbit of $\langle \sigma \rangle$ has at most $v$ elements, and there are $v$ lines. So the lines $L_j = \sigma^j(L_0)$, $j \in \mathbb{Z}/v$, are different, and they are all the lines.

The line $L_j$ consists of the points $\sigma^j(P_i) = P_{i + j}$ for $i \in D$. So in the numbering $i \mapsto P_i$ the lines are the translates $D + j$. The set $D$ has $n + 1$ elements. Let $r \ne 0$. A pair $(d_1, d_2)$ in $D$ with $d_1 - d_2 = r$ gives the line $D - d_2$, which contains $d_2 - d_2 = 0$ and $d_1 - d_2 = r$. Conversely, the line $D + j$ through $0$ and $r$ gives the pair $(r - j, -j)$. These two maps are inverse to each other. There is exactly one line through $P_0$ and $P_r$, so there is exactly one pair. So $D$ is a planar difference set, and $i \mapsto P_i$ maps the lines $D + j$ onto the lines $L_j$.
:::

By @thm:fnpl-singer and part 2, each plane $\mathbf{P}^2(\mathbb{F}_q)$ is cyclic and gives a planar difference set of order $q$. The program finds planar difference sets by a search for each order $n \le 9$. It finds some for $n = 2, 3, 4, 5, 7, 8, 9$, and none for $n = 6$. For $n = 6$ we know the reason already from @ex:fnpl-br-six: there is no plane of order $6$ at all.

## Hall's multiplier theorem

The next theorem is due to Marshall Hall. The proof below follows the proof of Theorem 15.7 in Moorhouse's notes [@moorhouse2007], written with polynomials instead of group algebras. Let $R = \mathbb{Z}[x]/(x^v - 1)$. Since $x^v = 1$ in $R$, the power $x^i$ depends only on $i$ modulo $v$, and $x^{-1} = x^{v - 1}$. The elements $1, x, \dots, x^{v - 1}$ are a basis of $R$ as a free $\mathbb{Z}$-module. For a set $S \subseteq \mathbb{Z}/v$ let $S(x) = \sum_{s \in S} x^s$, and let $T(x) = \sum_{i = 0}^{v - 1} x^i$.

Before the proof, here is its plan.

1. Write $D$ as the polynomial $D(x)$ in $R$. Then the property of the differences becomes $D(x) D(x^{-1}) = n + T(x)$.
2. Modulo $p$ the $p$-th power of a sum is the sum of the $p$-th powers. So $S = D(x^p) D(x^{-1})$ is $T$ plus $p$ times a polynomial $U$ with coefficients $u_i \ge 0$.
3. The product $S(x) S(x^{-1})$ shows that $U$ has only one nonzero coefficient, so $S = T + n x^s$.
4. A multiplication by $D(x)$ gives $D(x^p) = x^s D(x)$, that is $p D = D + s$. The translate of $D$ with the element sum $0$ has $s = 0$.

::: theorem thm:fnpl-multiplier (Hall's multiplier theorem) {lean="none: this library has not stated it yet"}
Let $D$ be a planar difference set of order $n$ modulo $v = n^2 + n + 1$, and let $p$ be a prime that divides $n$.

1. Then $p D = D + s$ for some $s \in \mathbb{Z}/v$.
2. Some translate $E$ of $D$ satisfies $p E = E$. So $E$ is a union of orbits of the map $i \mapsto p i$ on $\mathbb{Z}/v$.
:::

::: proof
We use three facts.

(a) $D(x) D(x^{-1}) = n + T(x)$. Indeed $D(x) D(x^{-1}) = \sum_{d_1, d_2 \in D} x^{d_1 - d_2}$. The $n + 1$ pairs with $d_1 = d_2$ give $n + 1$, and each $r \ne 0$ occurs once. So the sum is $(n + 1) + (T - 1) = n + T$.

(b) For each $U(x) = \sum u_i x^i$ in $R$ we have $U(x) T(x) = U(1) T(x)$, where $U(1) = \sum u_i$. This holds since $x^i T = T$ for each $i$.

(c) $U(x)^p - U(x^p)$ has all coefficients divisible by $p$. Indeed $R / p R = \mathbb{F}_p[x]/(x^v - 1)$ is a commutative ring in which $p = 0$, so $(a + b)^p = a^p + b^p$ there. So $U(x)^p \equiv \sum u_i^p x^{i p}$, and $u_i^p \equiv u_i \pmod p$ by Fermat's little theorem.

*Part 1.* The prime $p$ divides $n$, so $v = n(n + 1) + 1 \equiv 1 \pmod p$, and $p$ does not divide $v$. Hence $i \mapsto p i$ is a bijection of $\mathbb{Z}/v$, so $D(x^p) = (p D)(x)$ and $T(x^p) = T(x)$. Let
$$ S(x) = D(x^p) \, D(x^{-1}) . $$ {#eq:fnpl-multiplier-s}
Modulo $p$, by (c), (a) and (b),
$$ S \equiv D(x)^{p - 1} D(x) D(x^{-1}) = D(x)^{p - 1} (n + T) \equiv D(x)^{p - 1} T = (n + 1)^{p - 1} T \equiv T , $$
since $p \mid n$ and $n + 1 \equiv 1 \pmod p$. So $S = T + p U$ for some $U \in R$. The coefficients of $S$ are integers $s_i \ge 0$, since $S$ is a sum of powers of $x$. The coefficients of $T$ are $1$. So $p u_i = s_i - 1 \ge -1$, and $u_i \ge 0$. Also $S(1) = (n + 1)^2$ and $T(1) = v$, so $p U(1) = (n + 1)^2 - v = n$, and $U(1) = n / p$.

The map $x \mapsto x^p$ is a ring homomorphism of $R$, since it maps $x^v - 1$ to $x^{p v} - 1$, a multiple of $x^v - 1$. In the same way $x \mapsto x^{-1}$ is a ring homomorphism of $R$, and $T(x^{-1}) = T(x)$. Apply $x \mapsto x^p$ to (a). This gives $D(x^p) D(x^{-p}) = n + T(x^p) = n + T$. So
$$ S(x) S(x^{-1}) = D(x^p) D(x^{-p}) \, D(x) D(x^{-1}) = (n + T)^2 = n^2 + (2 n + v) T , $$
by (b) with $T(1) = v$. On the other side, by (b),
$$ S(x) S(x^{-1}) = (T + p U(x)) (T + p U(x^{-1})) = v T + 2 p \frac{n}{p} T + p^2 U(x) U(x^{-1}) . $$
Compare: $p^2 U(x) U(x^{-1}) = n^2$, so $U(x) U(x^{-1}) = (n/p)^2$. The coefficient of $x^0$ on the left is $\sum_i u_i^2$. So $\sum_i u_i^2 = (\sum_i u_i)^2$. All $u_i \ge 0$, so the products $u_i u_j$ with $i \ne j$ are $0$, and at most one $u_i$ is not $0$. So $U = (n/p) x^s$ for some $s$, and $S = T + n x^s$.

Now multiply @eq:fnpl-multiplier-s by $D(x)$ and use (a) and (b):
$$ D(x^p) (n + T) = (T + n x^s) D(x) , \quad \text{so} \quad n D(x^p) + (n + 1) T = (n + 1) T + n x^s D(x) . $$
Here $D(x^p)(1) = n + 1$. So $n D(x^p) = n x^s D(x)$. The module $R$ is free over $\mathbb{Z}$, so $D(x^p) = x^s D(x)$. Both sides have coefficients $0$ and $1$, and they are the sets $p D$ and $D + s$. So $p D = D + s$.

*Part 2.* For a set $E \subseteq \mathbb{Z}/v$ let $\Sigma(E)$ be the sum of its elements in $\mathbb{Z}/v$. Then $\Sigma(D + j) = \Sigma(D) + (n + 1) j$. Since $v = n (n + 1) + 1$, the number $n + 1$ is invertible modulo $v$. So there is exactly one $j$ with $\Sigma(D + j) = 0$. Let $E = D + j$. It is again a planar difference set, since translation does not change differences. By part 1, $p E = E + s'$ for some $s'$. Then $0 = p \Sigma(E) = \Sigma(p E) = \Sigma(E) + (n + 1) s' = (n + 1) s'$, so $s' = 0$ and $p E = E$. Then $E$ contains with each element $i$ the elements $p i, p^2 i, \dots$, so it is a union of orbits of $i \mapsto p i$.
:::

The theorem asks nothing about the size of $p$. For $\{0, 1, 3, 9\}$ modulo $13$ and $p = 3$ we get $3 D = \{0, 3, 9, 27\} = \{0, 3, 9, 1\} = D$. For $\{0, 1, 4, 14, 16\}$ modulo $21$ and $p = 2$ we get $2 D = \{0, 2, 8, 28, 32\} = \{0, 2, 8, 7, 11\}$, and this is $D + 7 = \{7, 8, 11, 0, 2\}$. Here the element sum of $D$ is $35 \equiv 14$, and $D + 7$ has the sum $14 + 5 \cdot 7 = 49 \equiv 7$. The translate with sum $0$ is $D + 14 = \{14, 15, 18, 7, 9\}$, and indeed $2 \cdot \{7, 9, 14, 15, 18\} = \{14, 18, 28, 30, 36\} = \{14, 18, 7, 9, 15\}$.

::: corollary cor:fnpl-cyclic-ten (No cyclic plane of order 10) {lean="none: this library has not stated it yet"}
There is no planar difference set of order $10$. So there is no cyclic plane of order $10$.
:::

::: proof
Here $v = 111 = 3 \cdot 37$ and $p = 2$. Suppose that $D$ is a planar difference set of order $10$. By @thm:fnpl-multiplier, part 2, a translate $E$ of $D$ with $11$ elements is a union of orbits of $i \mapsto 2 i$ on $\mathbb{Z}/111$. We find these orbits. By the Chinese remainder theorem $\mathbb{Z}/111 = \mathbb{Z}/3 \times \mathbb{Z}/37$, and the map is $(a, b) \mapsto (2 a, 2 b)$. The order of $2$ modulo $3$ is $2$. Modulo $37$ we have $2^{12} = 4096 = 110 \cdot 37 + 26$ and $2^{18} = 2^{12} \cdot 2^6 \equiv 26 \cdot 64 = 1664 = 44 \cdot 37 + 36 \equiv -1$. So the order of $2$ modulo $37$ divides $36$ but neither $12$ nor $18$, and it is $36$. The orbits are:

- $(0, 0)$, one element;
- $(a, 0)$ with $a \ne 0$, one orbit with $2$ elements;
- $(0, b)$ with $b \ne 0$, one orbit with $36$ elements;
- $(a, b)$ with $a \ne 0$ and $b \ne 0$, $72$ elements in orbits of size $\mathrm{lcm}(2, 36) = 36$, so two orbits.

So the orbit sizes are $1, 2, 36, 36, 36$. No union of orbits has $11$ elements. By @prop:fnpl-cyclic-plane, part 2, a cyclic plane of order $10$ gives a planar difference set of order $10$. So there is no such plane.
:::

The program computes the same orbits. It also checks the orders $6$, $12$, $14$ and $15$ in the same way: for each prime $p$ that divides $n$, no union of orbits of $i \mapsto p i$ is a planar difference set. So there is no cyclic plane of these orders. For $6$ and $14$ the theorem of Bruck and Ryser excludes each plane. For $12$ and $15$ it says nothing, since $12 \equiv 0$ and $15 \equiv 3 \pmod 4$. So here the multiplier theorem gives new information: a plane of order $12$ or $15$, if it exists, is not cyclic. @exr:fnpl-cyclic-twelve asks you to check these orders.

::: check chk:fnpl-singer
1. Check that $\{0, 1, 3, 8, 12, 18\}$ is a planar difference set modulo $31$. You can use the chords of @fig:fnpl-singer as a model.
2. For the set $\{0, 1, 3\}$ modulo $7$, compute $2 D$ and find $s$ with $2 D = D + s$.
3. What are the orbit sizes of $i \mapsto 3 i$ on $\mathbb{Z}/13$?
:::
