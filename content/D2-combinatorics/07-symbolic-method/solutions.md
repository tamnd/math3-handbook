---
title: Solutions
---

## Check yourself

::: answer chk:smb-classes
1. There are $2^n$ objects of size $n$, so $A(x) = \sum_n 2^n x^n = 1/(1 - 2x)$.
2. The series of $\mathcal{A} \times \mathcal{A}$ is $1/(1 - 2x)^2$, with the coefficient $(n + 1) 2^n$, so there are $6 \cdot 32 = 192$ pairs of size 5.
3. No. Infinitely many words have the size 1, so the set of objects of size 1 is not finite.
:::

::: answer chk:smb-sequence
1. By @eq:smb-compositions the series is $1/(1 - x - x^3)$, with the coefficients $1, 1, 1, 2, 3, 4, 6$, so there are 6. They are $3 + 3$, the 4 orders of $3 + 1 + 1 + 1$, and $1 + 1 + 1 + 1 + 1 + 1$.
2. $\binom{6}{2} = 15$.
3. Such a word is a sequence of the blocks $b$ and $aa$, so the class is $\operatorname{SEQ}(\mathcal{Z} + \mathcal{Z}^2)$, with the series $1/(1 - x - x^2)$.
:::

::: answer chk:smb-multiset
1. $\sigma(1), \dots, \sigma(5)$ are $1, 3, 4, 7, 6$, so $5 p(5) = 1 \cdot 5 + 3 \cdot 3 + 4 \cdot 2 + 7 \cdot 1 + 6 \cdot 1 = 35$ and $p(5) = 7$.
2. $\operatorname{MSET}(\mathcal{B})$ has the series $1/(1 - x)^2$, so it has 4 objects of size 3: $aaa$, $aab$, $abb$ and $bbb$. $\operatorname{PSET}(\mathcal{B})$ has the series $(1 + x)^2$, with no object of size 3.
3. $\frac14 (2^4 + 2^2 + 2 \cdot 2) = 6$: 0000, 0001, 0011, 0101, 0111 and 1111.
:::

::: answer chk:smb-recursive
1. $M_5 = M_4 + \sum_{k=0}^{3} M_k M_{3-k} = 9 + (4 + 2 + 2 + 4) = 21$.
2. $\binom{4}{0} C_0 + \binom{4}{2} C_1 + \binom{4}{4} C_2 = 1 + 6 + 2 = 9$.
3. With the outer bracket left out: $abcd$; $(ab)cd$, $a(bc)d$ and $ab(cd)$; $(abc)d$ and $a(bcd)$; $((ab)c)d$, $(a(bc))d$, $a((bc)d)$, $a(b(cd))$ and $(ab)(cd)$.
:::

::: answer chk:smb-parameters
1. A letter is $u x$, $x$ or $x$, so the series is $1/(1 - (2 + u) x)$. Then $A_u(x, 1) = x/(1 - 3x)^2$, with the coefficient $n 3^{n-1}$, and the mean is $n/3$.
2. $N(5, k) = 1, 10, 20, 10, 1$, with the sum $42 = C_5$.
3. $C(x, -1) = 1/(1 + x/(1 - x)) = 1 - x$. Its coefficient of $x^n$ is the number of compositions of $n$ with an even number of parts minus the number with an odd number of parts, which is 0 for $n \ge 2$.
:::

::: answer chk:smb-trees
1. $c_4 = 1 + 2 \cdot 1 + 4 \cdot 4 = 19$, and $4 h_5 = c_1 h_4 + c_2 h_3 + c_3 h_2 + c_4 h_1 = 4 + 6 + 7 + 19 = 36$.
2. The trees are the path, the star with four leaves, and the tree with a vertex of degree 3 and one longer branch. Then $f_5 = 9 - \frac12 (4 + 2 + 2 + 4) = 3$.
3. One: the root has a leaf and a path of two vertices as its children.
:::

## Exercises

::: solution exr:smb-words-compositions
1. The parts are $\operatorname{SEQ}_{\ge 3}(\mathcal{Z})$, with the series $x^3/(1 - x)$, so the series is $1/(1 - x^3/(1 - x)) = (1 - x)/(1 - x - x^3)$. The counts for $n = 0, \dots, 10$ are $1, 0, 0, 1, 1, 1, 2, 3, 4, 6, 9$.
2. $\binom{9}{3} = 84$.
3. The class is $\mathcal{E} + (\mathcal{Z} + \mathcal{Z}) \times \operatorname{SEQ}(\mathcal{Z} + \mathcal{Z} + \mathcal{Z})$, with the series $1 + 2x/(1 - 3x) = (1 - x)/(1 - 3x)$, so there are $2 \cdot 3^{n-1}$ words of length $n \ge 1$.
:::

::: solution exr:smb-motzkin-first
1. $HHH$, $HUD$, $UDH$ and $UHD$.
2. $\binom{6}{0} C_0 + \binom{6}{2} C_1 + \binom{6}{4} C_2 + \binom{6}{6} C_3 = 1 + 15 + 30 + 5 = 51$.
3. The path of 4 vertices; the root with two children, the left or the right of which has one child; and the root with one child that has two children. These are $4 = M_3$ trees.
:::

::: solution exr:smb-parts-one-two
1. The class is $\operatorname{SEQ}(\mathcal{Z} + u \mathcal{Z}^2)$, with the mark $u$ on each part 2, so the series is $1/(1 - x - u x^2)$.
2. A composition with $k$ parts 2 has $n - 2k$ parts 1, so $n - k$ parts in all, and it is a choice of the places of the $k$ twos among them. Setting $u = 1$ gives $\sum_k \binom{n-k}{k} = [x^n] \, 1/(1 - x - x^2) = F_{n+1}$.
:::

::: solution exr:smb-odd-parts
1. Let $G = 1/(1 - x - x^2) = \sum_n F_{n+1} x^n$. The coefficient of $x^n$ in $(1 - x^2) G$ is $F_{n+1} - F_{n-1} = F_n$ for $n \ge 2$, and $F_2 = F_1$ for $n = 1$.
2. $5$, $3 + 1 + 1$, $1 + 3 + 1$, $1 + 1 + 3$ and $1 + 1 + 1 + 1 + 1$, five in all.
3. Replace the first part $2j + 1$ by $j$ parts 2, and each later part $2j + 1$ by a part 1 followed by $j$ parts 2. The sum drops by 1. To invert, cut the composition of $n - 1$ before each part 1.
:::

::: solution exr:smb-degree-023
1. A tree is a root with no subtree, with two, or with three, so $\mathcal{T} = \mathcal{Z} \times (\mathcal{E} + \mathcal{T}^2 + \mathcal{T}^3)$.
2. $t_1, \dots, t_9 = 1, 0, 1, 1, 2, 5, 8, 21, 42$.
3. Two trees have a root with two children: a leaf and the tree of a root with three leaves, in the two orders. Three trees have a root with three children: two leaves and the tree of a root with two leaves, in the three places.
:::

::: solution exr:smb-narayana-bgf
1. A plane tree is a single vertex, which is a leaf and gives $xu$, or a root with a nonempty sequence of subtrees, which gives $x P/(1 - P)$. The root is then not a leaf, and the leaves are those of the subtrees.
2. The coefficients are $u + 3u^2 + u^3$ and $u + 6u^2 + 6u^3 + u^4$, the rows $N(3, k)$ and $N(4, k)$ of @eq:smb-narayana.
:::

::: solution exr:smb-mean-leaves
1. Since $N(n, k) = N(n, n + 1 - k)$, the number $k$ of leaves and $n + 1 - k$ have the same distribution, so their means are equal and add to $n + 1$.
2. Differentiating gives $P_u = x + x P_u/(1 - P)^2$ at $u = 1$. Since $1 - P = x/P$ and $P^2 = P - x$, this is $P_u = x^2/(2x - P)$. Now $2x - P = \sqrt{1 - 4x} \, P$, so $P_u = x(1 - P)/\sqrt{1 - 4x} = x \bigl( 1/\sqrt{1 - 4x} + 1 \bigr)/2$. Its coefficient of $x^{n+1}$ is $\binom{2n}{n}/2$, and dividing by $C_n$ gives $(n + 1)/2$.
:::

::: solution exr:smb-distinct-pset
1. They are $\operatorname{PSET}$ of the class of the odd integers, with the series $\prod_{k \ge 0} (1 + x^{2k+1})$.
2. For $n = 0, \dots, 15$: $1, 1, 0, 1, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 4$.
3. The counts agree. The hooks of a self-conjugate partition, from the diagonal, have distinct odd lengths, and this is a bijection.
:::

::: solution exr:smb-necklace-prime
1. The class is $\operatorname{CYC}(q \mathcal{Z})$. The divisors of $p$ are 1 and $p$, with $\varphi(1) = 1$ and $\varphi(p) = p - 1$, so the count is $\frac{1}{p} \bigl( q^p + (p - 1) q \bigr)$.
2. The count is an integer, so $p$ divides $q^p - q$.
3. A word equal to another of its rotations has a period that divides $p$, so it is one of the $q$ constant words. The other $q^p - q$ words fall into classes of $p$ different rotations.
:::

::: solution exr:smb-cyclic-compositions
1. The class is $\operatorname{CYC}(\mathcal{I})$ with $I(x) = x/(1 - x)$. In @eq:smb-cycle, $\log \frac{1}{1 - I(x^d)}$ has the coefficient $(2^{m} - 1)/m$ at $x^{dm}$, since $1/(1 - I(x)) = (1 - x)/(1 - 2x)$ and $\log \frac{1 - x}{1 - 2x} = \sum_m (2^m - 1) x^m/m$. Collecting $d m = n$ gives the formula.
2. For 4: $4$, $3 + 1$, $2 + 2$, $2 + 1 + 1$, $1 + 1 + 1 + 1$. For 5: $5$, $4 + 1$, $3 + 2$, $3 + 1 + 1$, $2 + 2 + 1$, $2 + 1 + 1 + 1$, $1 + 1 + 1 + 1 + 1$. The counts for $n \le 10$ are $1, 2, 3, 5, 7, 13, 19, 35, 59, 107$.
:::

::: hint exr:smb-powerset-proof
Take the logarithm of a finite product $\prod_{n \le N} (1 + x^n)^{b_n}$ and expand $\log(1 + x^n)$. Exchanging the two sums gives $\sum_k (-1)^{k-1} B_N(x^k)/k$, and the terms of degree at most $N$ do not depend on the later $b_n$.
:::

::: hint exr:smb-parts-variance
$C_{uu}(x, 1) = 2x^2 (1 - x)/(1 - 2x)^3$, so $\mathbb{E} \bigl( \chi (\chi - 1) \bigr) = (n - 1)(n + 2)/4$. Without series, each of the $n - 1$ gaps is a cut with the probability $1/2$, independently, and the parts are one more than the cuts.
:::

::: hint exr:smb-schroeder-paths
Turn the plane by $45°$: the steps $(1, 0)$, $(0, 1)$ and $(1, 1)$ become $U$, $D$ and $F$. A path with $k$ up steps has $n - k$ flat steps and $n + k$ steps in all. The values are $1, 2, 6, 22, 90, 394, 1806, 8558, 41586$.
:::

::: hint exr:smb-otter-small
$f_6 = 20 - \frac12 (30 - 2) = 6$ and $f_7 = 48 - \frac12 \cdot 74 = 11$. An alkane has no vertex of degree above 4, and the star with five leaves is the first tree that fails.
:::

::: hint exr:smb-motzkin-paper
Point 1 is on no chord, or it is joined to a point $k$, and the chord cuts the other points into the $k - 2$ points inside and the $n - k$ points outside. This gives $M = 1 + xM + x^2 M^2$. For the paths, read the points in order: a free point is $H$, the first end of a chord is $U$ and the second end is $D$.
:::

::: hint exr:smb-cayley-trees
A tree with $n$ vertices has $n - 1$ edges, so Cayley's count of the trees with $r$ branches is $h_{r+1}$. Divide @eq:smb-rooted-trees by $x$.
:::

::: hint exr:smb-otter
For a tree, the kinds of vertices minus the kinds of edges plus the number of symmetric edges is 1, and a tree has at most one symmetric edge. Summed over the trees with $n$ vertices, the vertices give $h_n$, the edges give the unordered pairs of rooted trees, $\frac12 (H^2 + H(x^2))$, and the symmetric edges give $H(x^2)$.
:::

::: hint exr:smb-flajolet
Pointing gives $x \, \frac{d}{dx} A(x)$, and substitution gives $A(B(x))$. The pointed plane trees have the series $x P'(x)$, so there are $n C_{n-1}$ of them, six for $n = 3$.
:::
