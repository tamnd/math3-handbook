---
title: Solutions
---

## Check yourself

::: answer chk:fld-fields
1. $5 + 4 = 9 = 2$, $5 \cdot 4 = 20 = 6$, $-3 = 4$, and $3^{-1} = 5$, since $3 \cdot 5 = 15 = 1$.
2. By @eq:fld-inverse-sqrt2, $1/(1 + \sqrt{2}) = -1 + \sqrt{2}$, and $1/(3 - 2\sqrt{2}) = (3 + 2\sqrt{2})/(9 - 8) = 3 + 2\sqrt{2}$.
3. $2 \cdot 3 = 6 = 0$ in $\mathbb{Z}/6\mathbb{Z}$, so by the proof of @thm:fld-fp-field the element 2 has no inverse. The invertible elements are those prime to 6, namely 1 and 5, with $5 \cdot 5 = 25 = 1$.
:::

::: answer chk:fld-spaces
1. The multiples $t(1, 3)$ are $(0, 0)$, $(1, 3)$, $(2, 1)$, $(3, 4)$, $(4, 2)$. The plane $\mathbb{F}_5^2$ has $5 + 1 = 6$ lines through the origin.
2. $x^3 - x$, or $x^3 + 2x$: its values at 0, 1, 2 are $0$, $0$ and $8 - 2 = 6 = 0$.
3. The determinant is $-2$. The rank is 2 over $\mathbb{Q}$ and over $\mathbb{F}_3$, where $-2 = 1 \neq 0$. Over $\mathbb{F}_2$ the matrix is $\begin{bmatrix} 1 & 0 \\ 1 & 0 \end{bmatrix}$, of rank 1.
:::

::: answer chk:fld-families
1. The family is dependent, since $v_1 - v_3 = 0$. The set $\{v_1, v_2, v_3\}$ is $\{(1, 0), (0, 1)\}$, which is independent.
2. Let $p_k = 1 + x + \dots + x^k$. Then $1 = p_0$ and $x^k = p_k - p_{k - 1}$, so the $p_k$ span $F[x]$. In a combination $\sum c_k p_k$ of finite support with $c_K \neq 0$ for the largest such $K$, the coefficient of $x^K$ is $c_K$, so the combination is not zero.
3. No. A finite combination of the $e_k$ is zero from some place on, and this sequence is not.
:::

::: answer chk:fld-zorn
1. The first is a chain, since $\{1\} \subseteq \{1, 2\} \subseteq \{1, 2, 3\}$. The second is not, since neither of $\{1\}$ and $\{2\}$ contains the other.
2. For example $(1, 1, 0)$, $(0, 1, 0)$, $(0, 0, 1)$: these span, since $(1, 0, 0) = (1, 1, 0) - (0, 1, 0)$, and three vectors that span $\mathbb{R}^3$ form a basis.
3. The proof needs one member of the chain that contains a given finite set. The sets $\{(1, 0)\}$ and $\{(2, 0)\}$ are independent, but their union is dependent.
:::

::: answer chk:fld-dimension
1. $\dim_{\mathbb{R}} \mathbb{C}^3 = 6$, and $\dim_{\mathbb{Q}} \mathbb{Q}(\sqrt{2})^2 = 2 \cdot 2 = 4$ by @thm:fld-tower.
2. $(8 - 1)/(2 - 1) = 7$ lines and $\binom{3}{2}_2 = (7 \cdot 6)/(3 \cdot 2) = 7$ planes.
3. Yes. It is the image of $\mathbb{Q} \times \mathbb{Q}$, which is countable by @prop:card-product-countable.
:::

::: answer chk:fld-hom
1. $3 \cdot 4 = 12$, and $3 \cdot 3 = 9$, since $\dim \mathcal{P}_2 = 3$.
2. $E_{11} + 2E_{12} - E_{22} + 3E_{23}$.
3. No. A linear $T$ has $T(1, 1) = T(1, 0) + T(0, 1) = 7$.
:::

::: answer chk:fld-change-of-field
1. The basis $(1, 0)$, $(i, 0)$, $(0, 1)$, $(0, i)$. Since $(1 + i, 2) = 1 \cdot (1, 0) + 1 \cdot (i, 0) + 2 \cdot (0, 1) + 0 \cdot (0, i)$, the coordinates are $(1, 1, 2, 0)$.
2. Multiplication by $a + bi$ has the matrix $\begin{bmatrix} a & -b \\ b & a \end{bmatrix}$, so here $\begin{bmatrix} 2 & 3 \\ -3 & 2 \end{bmatrix}$.
3. No. If $K$ with 4 elements were inside $F$ with 8, then $F$ would be a space over $K$ of some dimension $d$, with $4^d = 8$ elements, and no whole $d$ does this.
:::

## Exercises

::: solution exr:fld-arithmetic
1. $3 + 4 = 2$, $3 \cdot 4 = 2$, $3 - 4 = -1 = 4$ and $2^{-1} = 3$. From $3x + 4 = 1$ we get $3x = -3 = 2$, so $x = 2 \cdot 3^{-1} = 2 \cdot 2 = 4$. Check: $12 + 4 = 16 = 1$.
2. $1^{-1} = 1$, $2^{-1} = 4$, $3^{-1} = 5$, $4^{-1} = 2$, $5^{-1} = 3$, $6^{-1} = 6$.
3. $2^6 = 64 = 9 \cdot 7 + 1 = 1$, and $3^6 = 729 = 104 \cdot 7 + 1 = 1$, as Fermat's little theorem (@thm:fermat-little) says.
:::

::: solution exr:fld-solve-f5
1. Subtract row 1 from rows 2 and 3: $y + 2z = 1$ and $2y + 3z = 2$. Subtract 2 times the first from the second: $-z = 0$. So $z = 0$, $y = 1$ and $x = -y - z = -1 = 4$. The solution is $(4, 1, 0)$.
2. The second equation gives $x = -2y = y$. The first then gives $z = 1 - 2y = 1 + y$. With $y$ free there are 3 solutions: $(0, 0, 1)$, $(1, 1, 2)$ and $(2, 2, 0)$.
3. Twice the first equation minus the second gives $5y = -1$. Over $\mathbb{Q}$, $y = -\frac15$ and $x = \frac45$. Over $\mathbb{F}_5$ it reads $0 = -1$, so there is no solution. Over $\mathbb{F}_7$, $5^{-1} = 3$, so $y = -3 = 4$ and $2x = 1 - 12 = 3$, so $x = 3 \cdot 4 = 12 = 5$. The solution $(5, 4)$ is the reduction of $(\frac45, -\frac15)$ modulo 7.
:::

::: solution exr:fld-plane-design
1. A line is $p + \operatorname{span}(v)$ with $v \neq 0$. The map $t \mapsto p + tv$ is one to one, since $tv = sv$ gives $(t - s)v = 0$ and $t = s$. So the line has $q$ points.
2. A line through the point $P$ is $P + \operatorname{span}(v)$, since a line $p + \operatorname{span}(v)$ that contains $P$ equals $P + \operatorname{span}(v)$. So the lines through $P$ match the $q + 1$ lines through the origin.
3. For $q = 3$ there are $\binom{9}{2} = 36$ pairs of points. There are 12 lines, each with $\binom{3}{2} = 3$ pairs, so $12 \cdot 3 = 36$, as it must be when each pair is on exactly one line.
:::

::: solution exr:fld-euclid-inverses
1. The remainders are $101, 17, 16, 1, 0$ with the quotients $5, 1, 16$. The coefficients are $s = 0, 1, -5, 6$, so the inverse is 6. Check: $17 \cdot 6 = 102 = 101 + 1$.
2. $7^{-1} = 9$, since $7 \cdot 9 = 63 = 2 \cdot 31 + 1$.
3. At the start $r_0 = n \equiv 0 \cdot a$ and $r_1 = a = 1 \cdot a$. If $r_0 \equiv s_0a$ and $r_1 \equiv s_1a$, then $r_0 - qr_1 \equiv (s_0 - qs_1)a$, which is the relation for the new pair.
:::

::: solution exr:fld-dim-hom
1. $\dim \mathcal{P}_3 = 4$, so $\dim \operatorname{Hom}(\mathbb{R}^2, \mathcal{P}_3) = 2 \cdot 4 = 8$. $\dim \mathbb{R}^{2 \times 2} = 4$, so $\dim \operatorname{End}(\mathbb{R}^{2 \times 2}) = 16$.
2. One map for each $3 \times 2$ matrix over $\mathbb{F}_2$: $2^6 = 64$.
3. An operator is invertible when its two columns are independent. The first column is any of the 3 nonzero vectors, and the second is any vector outside the span of the first, $4 - 2 = 2$ choices. So 6 of the 16 are invertible. Over $\mathbb{F}_q$ the same count gives $(q^2 - 1)(q^2 - q)$.
:::

::: solution exr:fld-q-sqrt2-field
1. $\dfrac{1}{3 + \sqrt{2}} = \dfrac{3 - \sqrt{2}}{9 - 2} = \dfrac37 - \dfrac17\sqrt{2}$.
2. The two numbers span $\mathbb{Q}(\sqrt{2})$ by its definition. If $a + b\sqrt{2} = 0$ with $b \neq 0$, then $\sqrt{2} = -a/b$ would be rational. So $b = 0$, and then $a = 0$.
3. Suppose $c^2 = a + bc$ with rational $a$, $b$. Multiply by $c$: $2 = ac + bc^2 = ac + b(a + bc) = ab + (a + b^2)c$. If $a + b^2 \neq 0$, then $c = (2 - ab)/(a + b^2)$ is rational, which is false. So $a = -b^2$ and $ab = 2$, which give $b^3 = -2$ and $b = -c$, again irrational. So $c^2$ is not of the form $a + bc$, and the field generated by $c$ needs the basis $1$, $c$, $c^2$.
:::

::: solution exr:fld-rank-mod-p
1. $\det A = 1(50 - 48) - 2(40 - 42) + 3(32 - 35) = 2 + 4 - 9 = -3$, so the rank over $\mathbb{Q}$ is 3.
2. The rank drops only when $p$ divides $\det A = -3$, so only for $p = 3$. Modulo 3 the rows are $(1, 2, 0)$, $(1, 2, 0)$ and $(1, 2, 1)$. The first two are equal, the first and the third are independent, so the rank is 2.
3. Let the rank over $\mathbb{F}_p$ be $s$. Then some $s$ rows reduce to $s$ independent rows modulo $p$, and their $s \times n$ matrix has an $s \times s$ submatrix with nonzero determinant modulo $p$. That determinant is an integer that is not a multiple of $p$, so it is not zero. So those $s$ rows are independent over $\mathbb{Q}$ too, and the rank over $\mathbb{Q}$ is at least $s$.
:::

::: solution exr:fld-gaussian-binomial
1. Write $q^n - q^i = q^i(q^{n - i} - 1)$ and $q^k - q^i = q^i(q^{k - i} - 1)$. The powers $q^i$ cancel, and with $[m]! = (q - 1)(q^2 - 1) \cdots (q^m - 1)$,
$$ \binom{n}{k}_q = \frac{(q^n - 1) \cdots (q^{n - k + 1} - 1)}{(q^k - 1) \cdots (q - 1)} = \frac{[n]!}{[k]!\,[n - k]!} , $$
which is unchanged when $k$ and $n - k$ trade places.
2. The subspaces inside $H$, a copy of $\mathbb{F}_q^{n - 1}$, number $\binom{n - 1}{k}_q$. If $W \not\subseteq H$, the map $x \mapsto x_n$ on $W$ is onto $\mathbb{F}_q$, so $U = W \cap H$ has dimension $k - 1$ by rank-nullity. Fix such a $U$ in $H$. A $W$ of dimension $k$ with $W \cap H = U$ is $U + \operatorname{span}(v)$ for a $v$ outside $H$. There are $q^n - q^{n - 1}$ such $v$, and each $W$ contains $q^k - q^{k - 1}$ of them, the vectors of $W$ outside $U$. So each $U$ lies in $q^{n - 1}(q - 1)/(q^{k - 1}(q - 1)) = q^{n - k}$ such $W$, and the sum is $\binom{n - 1}{k}_q + q^{n - k}\binom{n - 1}{k - 1}_q$.
3. $1 + 7 + 7 + 1 = 16$.
:::

::: solution exr:fld-r-over-q
1. By @ex:fld-tower-sqrt2-sqrt3, $1$, $\sqrt{2}$, $\sqrt{3}$, $\sqrt{6}$ is a basis of a field over $\mathbb{Q}$. A part of an independent family is independent.
2. Let $a\ln 2 + b\ln 3 = 0$ with rational $a$, $b$. Multiply by a common denominator to make $a$, $b$ integers. Then $2^a3^b = 1$, and unique factorization gives $a = b = 0$.
3. A finite combination $\sum c_p \ln p = 0$ with integer $c_p$ gives $\prod p^{c_p} = 1$, so all $c_p = 0$ by unique factorization. There are infinitely many primes, so $\mathbb{R}$ has an infinite independent family over $\mathbb{Q}$. By the exchange lemma, no finite list spans it.
:::

::: solution exr:fld-four-elements
1. Write $b = a + 1$. In characteristic 2, $a \cdot a = a + 1 = b$, $a \cdot b = a^2 + a = 1$, and $b \cdot b = a^2 + 2a + 1 = a^2 + 1 = a$. With $1 \cdot x = x$ and $0 \cdot x = 0$ this is the whole table, and the inverses are $1^{-1} = 1$, $a^{-1} = b$, $b^{-1} = a$. The other rules hold because this is the product of polynomials in $a$ with $a^2$ replaced by $a + 1$ (A4 Rings).
2. $2 \cdot 2 = 0$ in $\mathbb{Z}/4\mathbb{Z}$, so 2 has no inverse (@thm:fld-fp-field).
3. A field with $2^m$ elements has degree $m$ over $\mathbb{F}_2$, by the proof of @prop:fld-finite-field-size. If $K \subseteq L$ with $[L : \mathbb{F}_2] = 3$ and $[K : \mathbb{F}_2] = 2$, the tower law would give $3 = [L : K] \cdot 2$. In the same way $4 = [L : K] \cdot 3$ is impossible.
:::

::: solution exr:fld-complements
1. Let $(u_j)_{j \in J}$ be a basis of $U$. By @thm:fld-basis-exists it extends to a basis $(u_j)_{j \in J} \cup (w_k)_{k \in K}$ of $V$. Let $W$ be the span of the $w_k$. Then $U + W = V$, since the whole basis lies in $U + W$. If $v$ is in $U \cap W$, then $v = \sum a_ju_j = \sum b_kw_k$, and independence of the whole basis gives all $a_j = b_k = 0$, so $v = 0$.
2. Each line through the origin other than $U$ meets $U$ only in 0, and together with $U$ it spans $\mathbb{R}^2$. There are infinitely many such lines.
3. $\mathbb{F}_2^2$ has 3 lines, so a line has 2 complements. $\mathbb{F}_q^2$ has $q + 1$ lines, so a line has $q$ complements.
:::

::: solution exr:fld-hamel-cauchy
1. $f(0) = f(0 + 0) = 2f(0)$, so $f(0) = 0$, and then $f(-x) = -f(x)$. By induction $f(nx) = nf(x)$ for whole $n \ge 0$, and with the negative also for all integers $n$. For $q = n/m$, $mf(qx) = f(mqx) = f(nx) = nf(x)$, so $f(qx) = qf(x)$.
2. By part 1, $f(q) = qf(1) = cq$ for rational $q$. Each real $x$ is a limit of rationals $q_k$, and continuity gives $f(x) = \lim f(q_k) = \lim cq_k = cx$.
3. A $\mathbb{Q}$-linear map is additive. Its values are rational, since $f(x)$ is the coordinate of $x$ at $h_1$. If $f$ were continuous, part 2 would give $f(x) = f(1)x = x$, and $f(\sqrt{2}) = \sqrt{2}$ would not be rational.
4. If $f$ is continuous at $x_0$, then for any $y$, $f(x) - f(y) = f(x - y + x_0) - f(x_0)$, which tends to 0 as $x \to y$. So $f$ is continuous everywhere, and part 3 rules this out.
:::

::: solution exr:fld-dehn
1. If $a\pi + b\theta = 0$ with rational $a$, $b$ and $b \neq 0$, then $\theta = -(a/b)\pi$, a rational multiple of $\pi$, which is false. So $b = 0$, and then $a = 0$. By @thm:fld-basis-exists, $\{\pi, \theta\}$ extends to a basis of $\mathbb{R}$ over $\mathbb{Q}$. By @thm:fld-free-on-basis there is a $\mathbb{Q}$-linear $f$ with $f(\pi) = 0$, $f(\theta) = 1$ and $f = 0$ on the other basis vectors. Its values are rational.
2. All 12 dihedral angles of a cube are $\pi/2$, and $f(\pi/2) = \frac12 f(\pi) = 0$. So $D_f = 0$ for every cube.
3. The tetrahedron has 6 edges of length 1, all with the angle $\theta$, so $D_f = 6f(\theta) = 6$. Since $6 \neq 0$, no cutting of the tetrahedron into polyhedral pieces can be put together into a cube.
:::

::: solution exr:fld-count-subspaces-f2
The two functions agree. The numbers of subspaces of dimension $k = 0, \dots, n$ are:

| $n$ | by dimension | total |
| --- | --- | --- |
| 1 | 1, 1 | 2 |
| 2 | 1, 3, 1 | 5 |
| 3 | 1, 7, 7, 1 | 16 |
| 4 | 1, 15, 35, 15, 1 | 67 |
| 5 | 1, 31, 155, 155, 31, 1 | 374 |
| 6 | 1, 63, 651, 1395, 651, 63, 1 | 2825 |

The brute force runs over $2^{nk}$ lists, so for $k = n/2$ its time grows like $2^{n^2/2}$. For $n = 6$ and $k = 3$ this is $2^{18}$ lists, a few seconds. For $n = 8$ and $k = 4$ it would be $2^{32}$, too many. The formula takes $k$ steps for any $n$.
:::

::: solution exr:fld-lean-zmod5
Each statement is about finitely many elements, so `decide` checks it by computation.

```lean
import Mathlib

example : (3 : ZMod 5) * 2 = 1 := by decide
example : (3 : ZMod 5) + 4 = 2 := by decide
example : ∀ a : ZMod 5, a ≠ 0 → ∃ b : ZMod 5, a * b = 1 := by decide
example : ¬ ∀ a : ZMod 4, a ≠ 0 → ∃ b : ZMod 4, a * b = 1 := by decide
example : ∀ a : ZMod 5, a ^ 5 = a := by decide
```

The third line checks 4 elements and, for each one, 5 candidates for $b$. In `ZMod 4` the element 2 has no inverse, since $2b$ is 0 or 2. The last line is Fermat's little theorem for $p = 5$.
:::
