---
title: Exercises
---

::: exercise exr:ms-axioms-practice {level=1}
Decide which of these functions are metrics. For each one that is not, name a rule that fails and give points where it fails.

1. $d(x, y) = |x^3 - y^3|$ on $\mathbb{R}$.
2. $d(x, y) = |x - 2y|$ on $\mathbb{R}$.
3. $d(x, y) = \sqrt{|x - y|}$ on $\mathbb{R}$.
4. $d(x, y) = |x_1 - y_1|$ on $\mathbb{R}^2$.
5. $d(x, y) = |\log(x / y)|$ on the positive real numbers.
:::

::: exercise exr:ms-sequence-distances {level=1}
Let $x_k = 2^{1-k}$ and $z_k = (-1)^{k+1} 2^{1-k}$ for $k \ge 1$, so that $x = (1, \tfrac12, \tfrac14, \dots)$ and $z = (1, -\tfrac12, \tfrac14, \dots)$.

1. Compute $d_1(x, 0)$, $d_2(x, 0)$ and $d_\infty(x, 0)$, where $0$ is the sequence of zeros.
2. Compute $d_1(x, z)$, $d_2(x, z)$ and $d_\infty(x, z)$.
3. Decide which of the spaces $\ell^1$, $\ell^2$ and $\ell^\infty$ contain the sequences $1/k$, $(-1)^k$ and $1/k^2$.
:::

::: exercise exr:ms-hamming-practice {level=1}
1. Compute $d_H(\mathtt{1100110}, \mathtt{1010101})$ and $d_H(\mathtt{GATTACA}, \mathtt{GACTATA})$.
2. List the words of $\{0, 1\}^3$ at distance exactly 2 from $\mathtt{101}$.
3. How many words of $\{0, 1\}^4$ lie in the closed ball of radius 2 about $\mathtt{0000}$?
4. For words $u$ and $v$ of $\{0, 1\}^n$, let $u \oplus v$ be the word with a 1 exactly at the places where $u$ and $v$ differ. Show that $d_H(u, v)$ is the number of ones in $u \oplus v$.
:::

::: exercise exr:ms-p-adic-practice {level=1}
1. Compute $|\tfrac{3}{40}|_p$ for $p = 2$, $3$, $5$ and $7$, and check that the product of these four numbers and $|\tfrac{3}{40}|$ is 1.
2. Compute $|2^{10} - 1|_2$, $|2^{10} - 1|_3$ and $|2^{10} - 1|_{11}$.
3. List the integers $x$ with $0 \le x \le 100$ and $|x - 1|_5 \le \tfrac{1}{25}$.
4. Show that $|n|_p \le 1$ for each integer $n$ and each prime $p$.
:::

::: exercise exr:ms-truncated-metric {level=2}
Let $(X, d)$ be a metric space.

1. Show that $d'(x, y) = \min(d(x, y), 1)$ is a metric on $X$.
2. Show that $d''(x, y) = d(x, y) / (1 + d(x, y))$ is a metric on $X$. Use that $t \mapsto t/(1 + t)$ grows on $[0, \infty)$, and show $\frac{a + b}{1 + a + b} \le \frac{a}{1 + a} + \frac{b}{1 + b}$ for $a, b \ge 0$.
3. Show that $X$ is bounded for $d'$ and for $d''$. Show that $d'$ has the same open balls as $d$ for each radius $r \le 1$, and express each ball of $d''$ of radius $r < 1$ as a ball of $d$.
4. For $X = \mathbb{R}$, show that $d$ and $d'$ are not comparable with factors as in @eq:ms-comparable.
:::

::: exercise exr:ms-quadrilateral {level=2}
Let $(X, d)$ be a metric space.

1. Prove that $|d(x, y) - d(x', y')| \le d(x, x') + d(y, y')$ for all $x$, $x'$, $y$ and $y'$ in $X$.
2. Prove the polygon inequality $d(x_0, x_n) \le d(x_0, x_1) + d(x_1, x_2) + \dots + d(x_{n-1}, x_n)$ by induction on $n$.
3. Deduce @prop:ms-reverse-triangle from part 1.
:::

::: exercise exr:ms-ball-diameters {level=2}
1. In the plane, compute the diameter of each of the three closed unit balls of $d_1$, $d_2$ and $d_\infty$ about the origin, measured in each of the three metrics. Arrange the nine numbers in a table.
2. Show that $\operatorname{diam} \overline{B}(x, r) \le 2r$ in each metric space.
3. Show that the closed ball $\overline{B}(0, r)$ of $\ell^\infty$ has diameter exactly $2r$, and give a metric space and a closed ball of radius 1 with diameter 0.
:::

::: exercise exr:ms-railway {level=2}
Let $P$ be the origin of the plane and $\lVert x \rVert$ the Euclidean length. Put $d(x, y) = \lVert x - y \rVert$ when $P$, $x$ and $y$ lie on one line, and $d(x, y) = \lVert x \rVert + \lVert y \rVert$ otherwise.

1. Show that $\lVert x - y \rVert \le d(x, y) \le \lVert x \rVert + \lVert y \rVert$ for all $x$ and $y$.
2. Prove that $d$ is a metric. In the triangle inequality $d(x, z) \le d(x, y) + d(y, z)$, treat the case where $P$, $x$ and $z$ lie on one line, then the case where they do not.
3. Let $x \ne P$. Describe the ball $B(x, r)$ for $r \le \lVert x \rVert$ and for $r > \lVert x \rVert$, and describe the ball $B(P, r)$.
:::

::: exercise exr:ms-chord-arc {level=2}
Let $u$ and $w$ be points of the unit sphere $S^2$, and let $\theta = d(u, w)$ be their great-circle distance.

1. Show that $\lVert u - w \rVert = 2 \sin(\theta / 2)$, where $\lVert u - w \rVert$ is the length of the chord.
2. Deduce that $\tfrac{2}{\pi}\, \theta \le \lVert u - w \rVert \le \theta$, so that the two metrics on $S^2$ are comparable with factors as in @eq:ms-comparable.
3. Compute the diameter of $S^2$ in each of the two metrics.
:::

::: exercise exr:ms-isometry-practice {level=2}
1. Show that each bijection of a set onto itself is an isometry for the discrete metric.
2. Show that each isometric embedding of a finite metric space in itself is onto.
3. Show that the maps of $\{0, 1\}^n$ that permute the places, and the maps that flip the bits at a fixed set of places, are isometries for the Hamming distance. Find the 8 isometries of $\{0, 1\}^2$ that arise from these maps and their composites.
:::

::: exercise exr:ms-edit-compute {level=2 compute=true}
Use the Go package `examples/N3/editdist`, or write your own program, for these tasks.

1. Compute $d_E(\mathtt{intention}, \mathtt{execution})$ and $d_E(\mathtt{sunday}, \mathtt{saturday})$.
2. Extend the program so that it also returns a shortest list of edits. Start at the entry $D(m, n)$, step back each time to an entry from which the recursion @eq:ms-edit-recursion takes its minimum, and record the edit of each step. Print a list for the two pairs of part 1.
3. Change the program so that it keeps only two rows of the table at any time, and so uses memory proportional to $n$. Why does this version not give the list of part 2 directly?
:::

::: exercise exr:ms-hamming-lean {level=2 lean=true}
In Mathlib, `hammingDist x y` is the Hamming distance of two functions `x y : ι → β` on a finite type `ι`; a word of length $n$ over the alphabet $\{0, 1\}$ is a function `Fin n → Bool`. Prove in Lean the triangle inequality and the symmetry of the Hamming distance for these words, and the fact that $d_H(u, u) = 0$.
:::

::: lean exr:ms-hamming-lean
:::

::: exercise exr:ms-lp-spaces {level=3}
Let $1 < p < \infty$, and let $q$ be given by $\tfrac1p + \tfrac1q = 1$. For a real sequence $x$ put $\lVert x \rVert_p = (\sum_k |x_k|^p)^{1/p}$, and let $\ell^p$ be the set of the sequences with $\lVert x \rVert_p$ finite.

1. Prove Young's inequality $ab \le \frac{a^p}{p} + \frac{b^q}{q}$ for $a, b \ge 0$. One way: fix $b > 0$ and find the minimum of the right side minus the left side as a function of $a$.
2. Prove Hölder's inequality $\sum_k |x_k y_k| \le \lVert x \rVert_p \lVert y \rVert_q$ for $x \in \ell^p$ and $y \in \ell^q$. Reduce to $\lVert x \rVert_p = \lVert y \rVert_q = 1$ and apply part 1 to each term.
3. Prove Minkowski's inequality $\lVert x + y \rVert_p \le \lVert x \rVert_p + \lVert y \rVert_p$ for $x, y \in \ell^p$. Write $|x_k + y_k|^p \le |x_k|\, |x_k + y_k|^{p-1} + |y_k|\, |x_k + y_k|^{p-1}$, sum over $k \le N$, and apply part 2 to the finite sums.
4. Conclude that $d_p(x, y) = \lVert x - y \rVert_p$ is a metric on $\ell^p$. Together with $\ell^1$ and $\ell^\infty$, this gives a metric space $\ell^p$ for each $1 \le p \le \infty$.
5. Show that $\ell^p \subseteq \ell^r$ and $\lVert x \rVert_r \le \lVert x \rVert_p$ for $1 \le p \le r \le \infty$. Start with $\lVert x \rVert_p = 1$, where $|x_k| \le 1$ for each $k$.
:::

::: exercise exr:ms-sequence-ultrametric {level=3}
Let $\Omega$ be the set of the sequences $x = (x_1, x_2, \dots)$ with each $x_k$ equal to 0 or 1. For $x \ne y$ put $d(x, y) = 2^{-m}$, where $m$ is the least $k$ with $x_k \ne y_k$, and put $d(x, x) = 0$.

1. Prove that $d$ is an ultrametric on $\Omega$, with $d(x, y) \le \tfrac12$.
2. Let $m \ge 1$. Show that the closed ball $\overline{B}(x, 2^{-m})$ is the set of the sequences that agree with $x$ in the first $m - 1$ terms. Show that it is the union of two disjoint closed balls of radius $2^{-m-1}$, and draw the balls as a binary tree, as in @fig:ms-p-adic-tree.
3. Let $f(x) = \sum_k 2x_k / 3^k$. Show that $3^{-m} \le |f(x) - f(y)| \le 3^{1-m}$ when $d(x, y) = 2^{-m}$. Deduce that $f$ is injective.
4. Show that the subspace metric of $\ell^\infty$ on $\Omega$ is the discrete metric.
:::

::: exercise exr:ms-indel-distance {level=3}
For strings $s$ and $t$, let $L(s, t)$ be the length of a longest common subsequence. This is a string whose letters occur in $s$ in order, not necessarily next to each other, and also in $t$ in order. Let $d_{ID}(s, t)$ be the least number of insertions and deletions, with no substitutions, that turn $s$ into $t$.

1. Show that $d_{ID}(s, t) = m + n - 2 L(s, t)$, where $m$ and $n$ are the lengths of $s$ and $t$.
2. Prove that $d_{ID}$ is a metric on $\Sigma^*$.
3. Prove that $d_E \le d_{ID} \le 2\, d_E$, and find strings with $d_{ID} = 2\, d_E \ne 0$.
4. Write the recursion for $d_{ID}$ that corresponds to @eq:ms-edit-recursion, and compute $d_{ID}(\mathtt{flaw}, \mathtt{lawn})$.
:::

::: exercise exr:ms-hamming-perfect {level=3}
For a word $x = x_1 x_2 \dots x_7$ of $\{0, 1\}^7$, compute the three bits
$$ s_1 = x_1 + x_3 + x_5 + x_7 , \quad s_2 = x_2 + x_3 + x_6 + x_7 , \quad s_3 = x_4 + x_5 + x_6 + x_7 , $$
each taken modulo 2. Place $i$ appears in $s_j$ exactly when the binary digit of $i$ with value $2^{j-1}$ is 1. Let $C$ be the set of the words with $s_1 = s_2 = s_3 = 0$.

1. Show that $C$ has 16 words: the bits $x_3$, $x_5$, $x_6$ and $x_7$ can be chosen freely, and they fix the others.
2. With $\oplus$ as in @exr:ms-hamming-practice, show that $c \oplus c'$ lies in $C$ for $c, c' \in C$. Deduce that the minimum distance of $C$ is the least number of ones in a nonzero code word.
3. Show that no word with one or two ones lies in $C$, and find a code word with three ones. So the minimum distance is 3.
4. Show that $C$ reaches the packing bound of @thm:ms-packing-bound with $e = 1$, so that each word of $\{0, 1\}^7$ is within distance 1 of exactly one code word.
5. Show that if one bit of a code word is flipped, at place $i$, then $s_1 + 2s_2 + 4s_3 = i$ for the received word. Correct the received word $\mathtt{1111010}$.
:::

::: exercise exr:ms-kuratowski {level=4 source=kuratowski1935}
Let $(X, d)$ be a metric space, and fix a point $a \in X$. For each $x \in X$ define the function $f_x \colon X \to \mathbb{R}$ by $f_x(z) = d(z, x) - d(z, a)$.

1. Show that $|f_x(z)| \le d(x, a)$ for each $z$, so that $f_x \in B(X)$.
2. Show that $d_\infty(f_x, f_y) = d(x, y)$ for all $x, y \in X$. For the lower bound, take $z = y$.
3. Conclude that $x \mapsto f_x$ is an isometric embedding of $X$ in $B(X)$ with the uniform distance.
4. Show that when $X$ is bounded, the simpler map $x \mapsto d(\cdot, x)$ is also an isometric embedding of $X$ in $B(X)$.
5. Deduce that each metric space with $n$ points is isometric to a subspace of $\mathbb{R}^n$ with the metric $d_\infty$.
:::

::: exercise exr:ms-ostrowski {level=4 source=ostrowski1916}
An absolute value on $\mathbb{Q}$ is a function $x \mapsto \lVert x \rVert$ from $\mathbb{Q}$ to $[0, \infty)$ with $\lVert x \rVert = 0$ only for $x = 0$, $\lVert xy \rVert = \lVert x \rVert \lVert y \rVert$, and $\lVert x + y \rVert \le \lVert x \rVert + \lVert y \rVert$. The trivial absolute value is 1 at each $x \ne 0$. Prove that each other absolute value is $|x|^\alpha$ with $0 < \alpha \le 1$, or $|x|_p^\alpha$ for a prime $p$ and some $\alpha > 0$.

1. Show that $\lVert 1 \rVert = \lVert -1 \rVert = 1$ and $\lVert n \rVert \le n$ for each integer $n \ge 1$. Deduce that the absolute value is fixed by its values at the integers $n \ge 2$.
2. Let $m, n \ge 2$ be integers. Write $m^k$ in base $n$ and show $\lVert m \rVert^k \le (1 + k \log m / \log n)\, n \max(1, \lVert n \rVert)^{k \log m / \log n}$. Take $k$-th roots and let $k \to \infty$ to get $\lVert m \rVert \le \max(1, \lVert n \rVert)^{\log m / \log n}$.
3. Suppose $\lVert n_0 \rVert > 1$ for some integer $n_0$. Show that $\lVert n \rVert > 1$ for each $n \ge 2$, and then that $\lVert n \rVert^{1/\log n}$ does not depend on $n$. Conclude that $\lVert x \rVert = |x|^\alpha$, and show $\alpha \le 1$ from $\lVert 2 \rVert \le 2$.
4. Suppose $\lVert n \rVert \le 1$ for each integer $n$. Expand $(x + y)^k$ by the binomial theorem to prove $\lVert x + y \rVert \le \max(\lVert x \rVert, \lVert y \rVert)$. Show that the integers $n$ with $\lVert n \rVert < 1$ are the multiples of one prime $p$, and conclude that $\lVert x \rVert = |x|_p^\alpha$ with $\lVert p \rVert = p^{-\alpha}$.
:::
