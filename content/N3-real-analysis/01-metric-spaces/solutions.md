---
title: Solutions
---

## Check yourself

::: answer chk:ms-distances
1. The difference is $(3, -4)$, so $d_1 = 7$, $d_2 = 5$ and $d_\infty = 4$.
2. The equation $|x_1| + |x_2| = \max(|x_1|, |x_2|)$ holds exactly when the smaller of $|x_1|$ and $|x_2|$ is 0. So the points are those of the two axes.
3. For $(0, 0)$ and $(1, 1)$: $d_\infty = 1$, $d_2 = \sqrt 2$, $d_1 = 2$ and $2 d_\infty = 2$, and $1 \le \sqrt 2 \le 2 \le 2$. In general $d_1 = 2 d_\infty$ exactly when $|x_1 - y_1| = |x_2 - y_2|$, that is when the segment from $x$ to $y$ is parallel to a diagonal.
:::

::: answer chk:ms-metric-spaces
1. It is not a metric: $d(0, 2) = 4$, while $d(0, 1) + d(1, 2) = 2$.
2. The dot product of the two points is 0, so the great-circle distance is $\arccos 0 = \pi/2$. The chord has length $\sqrt{1 + 1} = \sqrt 2 \approx 1.414$, less than $\pi/2 \approx 1.571$.
3. The subspace metric is the discrete metric on $Y$: two different points of $Y$ are at distance 1.
:::

::: answer chk:ms-function-spaces
1. $x_k - y_k = \tfrac1k - \tfrac{1}{k+1} = \tfrac{1}{k(k+1)}$, which is largest for $k = 1$, so $d_\infty(x, y) = \tfrac12$. The partial sums telescope to $1 - \tfrac{1}{N+1}$, so the sum is 1. It is not a distance of $\ell^1$ because $x$ and $y$ are not in $\ell^1$: the harmonic series diverges.
2. $f - g = x - x^2 \ge 0$ on $[0, 1]$, with its maximum $\tfrac14$ at $x = \tfrac12$. So $d_\infty(f, g) = \tfrac14$ and $d_1(f, g) = \int_0^1 (x - x^2) \, dx = \tfrac12 - \tfrac13 = \tfrac16$.
3. $\sum_k (1/\sqrt k)^2 = \sum_k 1/k$ diverges, so the sequence is not in $\ell^2$. It is bounded by 1, so it is in $\ell^\infty$.
:::

::: answer chk:ms-hamming
1. The words differ at the places 1, 2 and 4, so $d_H = 3$. The edit distance is 2: delete the first letter to get $\mathtt{0110}$, then add $\mathtt{0}$ at the end. One edit is not enough: an insertion or a deletion changes the length, and one substitution changes one place.
2. The table, with a row for each beginning of $\mathtt{abc}$ and a column for each beginning of $\mathtt{ca}$:

| | $\varnothing$ | c | a |
| --- | --- | --- | --- |
| $\varnothing$ | 0 | 1 | 2 |
| a | 1 | 1 | 1 |
| b | 2 | 2 | 2 |
| c | 3 | 2 | 3 |

So $d_E(\mathtt{abc}, \mathtt{ca}) = 3$.

3. With $n = 5$ and $e = 1$ the bound gives $6|C| \le 32$, so $|C| \le 5$. The code $\{\mathtt{00000}, \mathtt{11111}\}$ has minimum distance $5 \ge 3$, so it corrects one error.
:::

::: answer chk:ms-p-adic
1. $360 = 2^3 \cdot 3^2 \cdot 5$, so $|360|_2 = \tfrac18$, $|360|_3 = \tfrac19$, $|360|_5 = \tfrac15$ and $|360|_7 = 1$.
2. $\tfrac12 - 5 = -\tfrac92$ and $\tfrac12 - \tfrac1{11} = \tfrac{9}{22}$, so both 3-adic distances are $\tfrac19$.
3. The ball is the set of the integers $x$ with $9$ dividing $x - 4$. Between $-10$ and $10$ these are $-5$ and $4$.
:::

::: answer chk:ms-balls
1. The ball is the set of the $x$ with $|\arctan x| < 1$, which is the open interval $(-\tan 1, \tan 1) \approx (-1.557, 1.557)$.
2. The three distances between the points are $3$, $4$ and the distance between $(3, 0)$ and $(0, 4)$, which is 7 for $d_1$, 5 for $d_2$ and 4 for $d_\infty$. So the diameters are 7, 5 and 4.
3. Each point $a$ with $\lVert a \rVert \le 1$ has $\lVert (3, 4) - a \rVert \ge 5 - \lVert a \rVert \ge 4$ by @prop:ms-reverse-triangle, with equality at $a = (\tfrac35, \tfrac45)$. This point lies on the circle and in the disc, so both distances are 4.
:::

::: answer chk:ms-isometries
1. No: $|2x - 2y| = 2|x - y|$. The second map is not an isometric embedding either, since it is not injective: $0$ and $2\pi$ have the same image.
2. The distances in the factors are $a = 3$ and $b = d_H(\mathtt{000}, \mathtt{110}) = 2$. So $d_1 = 5$, $d_2 = \sqrt{13}$ and $d_\infty = 3$.
3. $d_2 \le d_1$ by @eq:ms-plane-comparison, so $c = 1$ works. By @lem:ms-cauchy-schwarz-sums, $|s| + |t| \le \sqrt 2 \sqrt{s^2 + t^2}$, so $C = \sqrt 2$ works. For the points $(0, 0)$ and $(1, 1)$, $d_1 = 2 = \sqrt 2 \, d_2$, so no smaller $C$ works.
:::

## Exercises

::: solution exr:ms-axioms-practice
1. A metric, by @ex:ms-metric-from-injection, since $x \mapsto x^3$ is injective.
2. Not a metric: $d(1, \tfrac12) = 0$ although $1 \ne \tfrac12$. Symmetry fails too: $d(1, 0) = 1$ and $d(0, 1) = 2$.
3. A metric. Positivity and symmetry are direct. For the triangle inequality, $\sqrt{a + b} \le \sqrt a + \sqrt b$ for $a, b \ge 0$, since the square of the right side is $a + b + 2\sqrt{ab}$. So $\sqrt{|x - z|} \le \sqrt{|x - y| + |y - z|} \le \sqrt{|x - y|} + \sqrt{|y - z|}$.
4. Not a metric: $d((0, 0), (0, 1)) = 0$ for two different points.
5. A metric, by @ex:ms-metric-from-injection, since $|\log(x/y)| = |\log x - \log y|$ and $\log$ is injective.
:::

::: solution exr:ms-sequence-distances
1. $d_1(x, 0) = \sum_{k \ge 1} 2^{1-k} = 2$, $d_2(x, 0) = (\sum_k 4^{1-k})^{1/2} = (4/3)^{1/2} = 2/\sqrt 3$, and $d_\infty(x, 0) = 1$.
2. $x_k - z_k$ is 0 for odd $k$ and $2^{2-k}$ for even $k$, so the differences are $1, \tfrac14, \tfrac1{16}, \dots$ at the places $2, 4, 6, \dots$. Thus $d_1(x, z) = \tfrac43$, $d_2(x, z) = (\tfrac{16}{15})^{1/2} = 4/\sqrt{15}$ and $d_\infty(x, z) = 1$.
3. $1/k$ lies in $\ell^2$ and $\ell^\infty$ but not in $\ell^1$. $(-1)^k$ lies only in $\ell^\infty$. $1/k^2$ lies in all three.
:::

::: solution exr:ms-hamming-practice
1. The first two words differ at the places 2, 3, 6 and 7, so the distance is 4. $\mathtt{GATTACA}$ and $\mathtt{GACTATA}$ differ at the places 3 and 6, so the distance is 2.
2. Change two of the three places: $\mathtt{011}$, $\mathtt{110}$ and $\mathtt{000}$.
3. $\binom40 + \binom41 + \binom42 = 1 + 4 + 6 = 11$.
4. The place $i$ of $u \oplus v$ is 1 exactly when $u_i \ne v_i$, so the ones of $u \oplus v$ mark the places that $d_H$ counts.
:::

::: solution exr:ms-p-adic-practice
1. $\tfrac{3}{40} = \tfrac{3}{2^3 \cdot 5}$, so the values are $8$, $\tfrac13$, $5$ and $1$. The product with $\tfrac{3}{40}$ is $8 \cdot \tfrac13 \cdot 5 \cdot \tfrac{3}{40} = 1$.
2. $2^{10} - 1 = 1023 = 3 \cdot 11 \cdot 31$. So $|1023|_2 = 1$, $|1023|_3 = \tfrac13$ and $|1023|_{11} = \tfrac1{11}$.
3. The condition says that $25$ divides $x - 1$: the integers are $1$, $26$, $51$ and $76$.
4. For $n \ne 0$, $v_p(n) \ge 0$ is the exponent of $p$ in $n$, so $|n|_p = p^{-v_p(n)} \le 1$; and $|0|_p = 0$.
:::

::: solution exr:ms-truncated-metric
1. If $d(x, y) \ge 1$ or $d(y, z) \ge 1$, the right side of the triangle inequality is at least $1 \ge d'(x, z)$. Otherwise it is $d(x, y) + d(y, z) \ge d(x, z) \ge d'(x, z)$.
2. $\varphi(t) = t/(1 + t) = 1 - 1/(1 + t)$ grows, so $\varphi(d(x, z)) \le \varphi(d(x, y) + d(y, z))$, and
$$ \frac{a + b}{1 + a + b} = \frac{a}{1 + a + b} + \frac{b}{1 + a + b} \le \frac{a}{1 + a} + \frac{b}{1 + b} . $$
3. Both metrics are at most 1. For $r \le 1$, $\min(d, 1) < r$ exactly when $d < r$. For $r < 1$, $d/(1 + d) < r$ exactly when $d < r/(1 - r)$.
4. $|x - y| \le C \min(|x - y|, 1)$ fails for $|x - y| > C$.
:::

::: solution exr:ms-quadrilateral
1. By the triangle inequality, $d(x, y) \le d(x, x') + d(x', y') + d(y', y)$, so $d(x, y) - d(x', y') \le d(x, x') + d(y, y')$. Exchanging the roles of $(x, y)$ and $(x', y')$ gives the bound for $d(x', y') - d(x, y)$.
2. For $n = 1$ there is nothing to prove. If the inequality holds for $n$ points after $x_0$, then $d(x_0, x_{n+1}) \le d(x_0, x_n) + d(x_n, x_{n+1})$ by the triangle inequality, and the induction hypothesis bounds $d(x_0, x_n)$.
3. Put $x' = x$ and $y' = z$ in part 1, and rename: $|d(x, y) - d(x, z)| \le d(y, z)$.
:::

::: solution exr:ms-ball-diameters
1. Write $D$, $E$ and $S$ for the closed unit balls of $d_1$, $d_2$ and $d_\infty$.

| Ball | $d_1$ | $d_2$ | $d_\infty$ |
| --- | --- | --- | --- |
| $D$ | 2 | 2 | 2 |
| $E$ | $2\sqrt2$ | 2 | 2 |
| $S$ | 4 | $2\sqrt2$ | 2 |

The values are reached by $(\pm 1, 0)$ for $D$, by $\pm(1/\sqrt2, 1/\sqrt2)$ and $(\pm 1, 0)$ for $E$, and by $\pm(1, 1)$ for $S$; @eq:ms-plane-comparison gives the upper bounds.

2. $d(y, z) \le d(y, x) + d(x, z) \le 2r$.
3. The sequences $\pm(r, 0, 0, \dots)$ are at distance $2r$. In the subspace $\{0, 5\}$ of $\mathbb{R}$, $\overline{B}(0, 1) = \{0\}$.
:::

::: solution exr:ms-railway
1. On one line through $P$, $d(x, y) = \lVert x - y \rVert \le \lVert x \rVert + \lVert y \rVert$. Otherwise $d(x, y) = \lVert x \rVert + \lVert y \rVert \ge \lVert x - y \rVert$.
2. Part 1 gives positivity, and symmetry is clear. If $P$, $x$ and $z$ lie on one line, $d(x, z) = \lVert x - z \rVert \le \lVert x - y \rVert + \lVert y - z \rVert \le d(x, y) + d(y, z)$. If not, $d(x, z) = \lVert x \rVert + \lVert z \rVert$. For $y = P$ the right side is the same. For $y \ne P$, $y$ is off one of the two lines, say the line through $x$. Then $d(x, y) = \lVert x \rVert + \lVert y \rVert$ and $d(y, z) \ge \lVert z \rVert - \lVert y \rVert$.
3. A point $y$ off the line through $P$ and $x$ lies in $B(x, r)$ exactly when $\lVert y \rVert < r - \lVert x \rVert$. For $r \le \lVert x \rVert$ the ball is the open segment of the line with centre $x$ and length $2r$; for $r > \lVert x \rVert$ it is this segment and the open disc of radius $r - \lVert x \rVert$ about $P$. The ball $B(P, r)$ is the Euclidean disc.
:::

::: solution exr:ms-chord-arc
1. $\lVert u - w \rVert^2 = \lVert u \rVert^2 - 2 u \cdot w + \lVert w \rVert^2 = 2 - 2\cos\theta = 4 \sin^2(\theta/2)$, and $\sin(\theta/2) \ge 0$ for $\theta \in [0, \pi]$.
2. For $0 \le t \le \pi/2$, $\tfrac{2}{\pi} t \le \sin t \le t$: the sine is concave there, so its graph lies above the chord from $(0, 0)$ to $(\pi/2, 1)$ and below the tangent at 0. Put $t = \theta/2$ and multiply by 2.
3. Antipodal points $u$ and $-u$ give the largest values: the diameter is $\pi$ for the great-circle distance and 2 for the chord.
:::

::: solution exr:ms-isometry-practice
1. A bijection $f$ has $f(x) = f(y)$ exactly when $x = y$, so $d(f(x), f(y)) = d(x, y)$ for the discrete metric, and $f$ is onto.
2. An isometric embedding is injective, and an injective map of a finite set into itself is onto.
3. A permutation of the places moves the differing places of $u$ and $v$ to the differing places of the images, so it keeps their number. Flipping the bits at a fixed set of places changes both words at the same places, so it keeps the places where they agree. For $n = 2$ there are 2 permutations and 4 sets of places, and the 8 composites are different maps. They are the 8 symmetries of the square with corners $\mathtt{00}$, $\mathtt{10}$, $\mathtt{11}$ and $\mathtt{01}$.
:::

::: solution exr:ms-edit-compute
1. The program prints $d_E(\mathtt{intention}, \mathtt{execution}) = 5$ and $d_E(\mathtt{sunday}, \mathtt{saturday}) = 3$.
2. At the entry $(i, j)$, step to $(i - 1, j - 1)$ if the first term of @eq:ms-edit-recursion gives the minimum, and record a substitution if $a_i \ne b_j$. Else step to $(i - 1, j)$ with a deletion, or to $(i, j - 1)$ with an insertion. Reverse the list at the end. In this order of the tests the program finds five substitutions for the first pair, $\mathtt{inten} \to \mathtt{execu}$, and for the second pair the insertions of $\mathtt{a}$ and $\mathtt{t}$ after the $\mathtt{s}$ and the substitution $\mathtt{n} \to \mathtt{r}$.
3. Row $i$ needs only row $i - 1$, so two arrays of length $n + 1$ suffice. The steps back of part 2 need the whole table.
:::

::: solution exr:ms-hamming-lean
Mathlib proves the three facts for each family of types, so they hold for the words `Fin n → Bool`:

```lean
example (n : ℕ) (x y z : Fin n → Bool) :
    hammingDist x z ≤ hammingDist x y + hammingDist y z :=
  hammingDist_triangle x y z

example (n : ℕ) (x y : Fin n → Bool) :
    hammingDist x y = hammingDist y x :=
  hammingDist_comm x y

example (n : ℕ) (x : Fin n → Bool) : hammingDist x x = 0 :=
  hammingDist_self x
```
:::

::: hint exr:ms-lp-spaces
1. For $b > 0$, the function $g(a) = a^p/p + b^q/q - ab$ has $g'(a) = a^{p-1} - b$, so its minimum is at $a_0 = b^{1/(p-1)}$. There $a_0^p = a_0 b = b^q$, so $g(a_0) = b^q(\tfrac1p + \tfrac1q - 1) = 0$.
2. Both sides scale by the same factor, so take $\lVert x \rVert_p = \lVert y \rVert_q = 1$. Part 1 gives $\sum_k |x_k y_k| \le \tfrac1p + \tfrac1q = 1$.
3. With $S_N = \sum_{k \le N} |x_k + y_k|^p$ and $(p - 1)q = p$, part 2 gives $S_N \le (\lVert x \rVert_p + \lVert y \rVert_p) S_N^{1/q}$. Divide by $S_N^{1/q}$ and let $N \to \infty$.
4. Apply part 3 to $x - y$ and $y - z$.
5. For $\lVert x \rVert_p = 1$, each $|x_k| \le 1$, so $|x_k|^r \le |x_k|^p$ and $\sum_k |x_k|^r \le 1$.
:::

::: hint exr:ms-sequence-ultrametric
1. Let $m$ and $m'$ be the first places where $x, y$ and $y, z$ differ. Before the place $\min(m, m')$ all three sequences agree, so $d(x, z) \le 2^{-\min(m, m')} = \max(d(x, y), d(y, z))$.
2. $d(x, y) \le 2^{-m}$ means that $x$ and $y$ do not differ before the place $m$, so the first $m - 1$ terms agree. The term $m$ splits the ball into two balls of radius $2^{-m-1}$.
3. If $m$ is the first place of difference, $f(x) - f(y) = \pm 2 \cdot 3^{-m} + \sum_{k > m} 2(x_k - y_k) 3^{-k}$, and the sum is at most $3^{-m}$ in absolute value.
4. Two different 0-1 sequences differ by 1 at some place and by at most 1 at each place.
:::

::: hint exr:ms-indel-distance
1. In a shortest list no inserted letter is deleted later. The letters of $s$ that are never deleted form a common subsequence of length $\ell \le L$, and the list has $(m - \ell) + (n - \ell)$ edits. Conversely, keep a longest common subsequence and delete and insert the rest.
2. Follow the proof of @thm:ms-edit-distance.
3. A substitution is a deletion and an insertion. For $\mathtt{a}$ and $\mathtt{b}$, $d_E = 1$ and $d_{ID} = 2$.
4. $D(i, j) = D(i - 1, j - 1)$ when $a_i = b_j$, and $\min(D(i - 1, j), D(i, j - 1)) + 1$ otherwise. For $\mathtt{flaw}$ and $\mathtt{lawn}$, $L = 3$ and $d_{ID} = 2$.
:::

::: solution exr:ms-hamming-perfect
1. $x_1$ appears only in $s_1$, $x_2$ only in $s_2$ and $x_4$ only in $s_3$, so the equations fix them from $x_3$, $x_5$, $x_6$ and $x_7$.
2. Each $s_j$ of $c \oplus c'$ is the sum of those of $c$ and $c'$ modulo 2. By @exr:ms-hamming-practice, $d_H(c, c')$ is the number of ones of $c \oplus c'$, and $d_H(c, \mathtt{0000000})$ is the number of ones of $c$.
3. A single one at place $i$ gives $s_1 + 2s_2 + 4s_3 = i \ne 0$. Ones at places $i \ne j$ give the binary digits of $i$ and $j$ added modulo 2, which is not zero. The word $\mathtt{1110000}$ lies in $C$.
4. $16 \cdot (1 + 7) = 2^7$, and the 16 disjoint sets $S_c$ have 128 words together.
5. Flipping place $i$ adds the binary digits of $i$ to $(s_1, s_2, s_3)$. For $\mathtt{1111010}$, $(s_1, s_2, s_3) = (0, 1, 0)$, so $i = 2$ and the code word is $\mathtt{1011010}$.
:::

::: hint exr:ms-kuratowski
1. By @prop:ms-reverse-triangle, $|d(z, x) - d(z, a)| \le d(x, a)$.
2. $|f_x(z) - f_y(z)| = |d(z, x) - d(z, y)| \le d(x, y)$, with equality at $z = y$.
3. Parts 1 and 2.
4. The same argument without $a$.
5. For $X = \{x_1, \dots, x_n\}$, $B(X)$ is $\mathbb{R}^n$ with $d_\infty$, and part 4 sends $x$ to $(d(x_1, x), \dots, d(x_n, x))$.
:::

::: hint exr:ms-ostrowski
1. $\lVert 1 \rVert^2 = \lVert 1 \rVert \ne 0$ gives $\lVert 1 \rVert = 1$, and $\lVert -1 \rVert^2 = \lVert 1 \rVert$. Then $\lVert n \rVert \le n \lVert 1 \rVert$ by the triangle inequality, and $\lVert a/b \rVert = \lVert a \rVert / \lVert b \rVert$.
2. Write $m^k = \sum_{i=0}^{L} a_i n^i$ with digits $0 \le a_i < n$ and $n^L \le m^k$, so $L \le k \log m / \log n$. Then $\lVert m \rVert^k \le \sum_i \lVert a_i \rVert \lVert n \rVert^i \le (L + 1)\, n \max(1, \lVert n \rVert)^L$. The $k$-th root of $(1 + k \log m / \log n)\, n$ tends to 1.
3. Part 2 with $m = n_0$ gives $1 < \lVert n_0 \rVert \le \max(1, \lVert n \rVert)^{\log n_0 / \log n}$, so $\lVert n \rVert > 1$. Then part 2 gives $\lVert m \rVert^{1/\log m} \le \lVert n \rVert^{1/\log n}$, and exchanging $m$ and $n$ gives equality. Call the common value $e^\alpha$ with $\alpha > 0$, so $\lVert n \rVert = n^\alpha$. Then $2^\alpha = \lVert 1 + 1 \rVert \le 2$.
4. $\lVert x + y \rVert^k \le \sum_{i=0}^{k} \lVert \tbinom{k}{i} \rVert \lVert x \rVert^i \lVert y \rVert^{k-i} \le (k + 1) \max(\lVert x \rVert, \lVert y \rVert)^k$; take $k$-th roots and let $k \to \infty$. The integers with $\lVert n \rVert < 1$ are closed under sums and under products by integers, and they include a nonzero integer, since otherwise the absolute value is trivial. So they are the multiples of their least positive member $p$. If $p = ab$ with $1 < a, b < p$, then $\lVert a \rVert = \lVert b \rVert = 1$ and $\lVert p \rVert = 1$, which is false; so $p$ is prime. Write $n = p^k m$ with $p \nmid m$: then $\lVert m \rVert = 1$ and $\lVert n \rVert = \lVert p \rVert^k = |n|_p^\alpha$.
:::
