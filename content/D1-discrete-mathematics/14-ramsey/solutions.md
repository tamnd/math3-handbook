---
title: Solutions
---

## Check yourself

::: answer chk:ram-party
1. The edge $\{i, j\}$ is red when $i$ and $j$ have the same parity. So $\{1, 3, 5\}$ is a red triangle, and so is $\{2, 4, 6\}$.
2. Take any six of the seven people. By @thm:r33, these six contain three mutual acquaintances or three mutual strangers.
3. Two red edges and two blue edges.
:::

::: answer chk:ram-numbers
1. $R(3, 5) \le R(2, 5) + R(3, 4) \le 5 + 10 = 15$, and $R(4, 5) \le R(3, 5) + R(4, 4) \le 15 + 20 = 35$.
2. $\binom{8}{4} = 70$. The table gives $43 \le R(5, 5) \le 46$.
3. A graph $G$ has a clique of size $s$ or an independent set of size $t$ exactly when its complement has an independent set of size $s$ or a clique of size $t$. The complement is a bijection on the graphs with $n$ vertices.
:::

::: answer chk:ram-colors
1. $R(3, 3, 2) = 6$. If some edge has color 3, it is a $K_2$ of color 3. Otherwise the coloring uses the colors 1 and 2 only, and $R(3, 3) = 6$ vertices force a triangle. On $K_5$, the coloring of @ex:ram-k5 has neither.
2. $R(3, 3, 3) \le R(3, R(3, 3)) = R(3, 6) = 18$, one more than @prop:ram-r333.
3. A vertex of $K_{16}$ has 15 edges, and the pigeonhole principle gives only $\lceil 15/3 \rceil = 5$ of one color. Five vertices are fewer than $R(3, 3) = 6$.
:::

::: answer chk:ram-erdos
1. For $k = 4, 10, 20$ the block bound is $9, 81, 361$ and the counting bound is $4, 32, 1024$. The counting bound is larger from $k = 16$ on, where $2^8 = 256 > 225 = 15^2$.
2. $K_4$ has 6 edges and $2^6 = 64$ colorings. Two of them make all four vertices monochromatic: all red and all blue.
3. The factor $n^k$ must cancel $2^{-k^2/2}$. With $n \le 2^{k/2}$, $n^k \le 2^{k^2/2}$. With $n = 2^k$, $n^k = 2^{k^2}$ is far too large.
:::

::: answer chk:ram-schur
1. Say 1 is in the class $A$. Since $1 + 1 = 2$, the number 2 is in the other class $B$, and since $2 + 2 = 4$, the number 4 is in $A$. If 3 were in $A$, then $1 + 3 = 4$ would lie in $A$, so 3 is in $B$. Now $1 + 4 = 5$ forbids $5 \in A$, and $2 + 3 = 5$ forbids $5 \in B$.
2. See @ex:ram-schur-check. The function `SumFree` gives the same answer.
3. If $x \equiv y \equiv 1 \pmod 3$, then $x + y \equiv 2 \pmod 3$.
:::

::: answer chk:ram-infinite
1. The proof takes infinitely many steps. At each step it needs a new vertex and an infinite part, and the infinite pigeonhole principle applies only to an infinite set. A finite nonempty $X_{i-1}$ could have only empty parts after a few steps.
2. The even numbers form an infinite red set. There is no infinite blue set: among any three numbers, two have the same parity, so a blue set has at most 2 elements.
3. The blue numbers are $3, 4, 7, 8$. Their pairs force the third terms $5, 11, 13, 10, 12, 9$, and none of them is blue.
:::

## Exercises

::: solution exr:ram-small-values
1. Let $n = R(s', t')$. Each coloring of $K_n$ has a red $K_{s'}$ or a blue $K_{t'}$, and these contain a red $K_s$ or a blue $K_t$. So $R(s, t) \le n$.
2. Color red the edges inside a block, and blue the edges between blocks. A red clique lies in one block, so it has at most $s - 1$ vertices. A blue clique has its vertices in different blocks, so it has at most $t - 1$ vertices. So $K_{(s-1)(t-1)}$ has a good coloring.
3. $R(3, 5) \le R(2, 5) + R(3, 4) = 5 + 9 = 14$, and part 2 gives $R(3, 5) > 8$. The table gives $R(3, 5) = 14$, so here the recursion is exact.
:::

::: solution exr:ram-petersen
1. The outer and the inner edges form two cycles of length 5, which have no triangle. Each inner vertex has one neighbour outside, so a triangle cannot have two outer vertices and one inner vertex. The same holds for one outer and two inner vertices.
2. $\{0, 2, 8, 9\}$.
3. The outer vertices form a cycle $C_5$, and an independent set in $C_5$ has at most 2 vertices. The same holds for the inner vertices.
4. The coloring has no red triangle and no blue $K_5$, so $R(3, 5) > 10$.
:::

::: solution exr:ram-schur-small
1. $\{1, 4\}$, $\{2, 3\}$ and $\{5, 6, 7, 8\}$.
2. The powers of 2 are not sum-free, since $1 + 1 = 2$. The powers of 3 are sum-free: $3^a + 3^a = 2 \cdot 3^a$ is not a power of 3, and for $a < b$, $3^a + 3^b = 3^a (1 + 3^{b-a})$ with $1 + 3^{b-a} > 1$ not divisible by 3.
3. The sum of two of its elements is at least $2n + 2$.
:::

::: solution exr:ram-infinite-examples
1. The multiples of 3 form an infinite red set. A blue set has its elements in different classes modulo 3, so it has at most 3 elements.
2. The even numbers form an infinite blue set, since a sum of two distinct even numbers is even and at least 6. A red set has at most 2 elements, since two of any three numbers have an even sum of at least 4.
3. The numbers $1, 10, 100, \dots$ form an infinite blue set. A red set lies among the numbers with a fixed number of digits, so it is finite.
:::

::: solution exr:ram-binomial-bound
1. $R(3, t) \le \binom{t + 1}{2} = t(t + 1)/2$.
2. The bounds are $10$, $15$ and $21$, against the true values $9$, $14$ and $18$.
3. The row $2m$ of Pascal's triangle has $2m + 1$ entries with the sum $4^m$, and $\binom{2m}{m}$ is the largest of them. So $\binom{2m}{m} \ge 4^m / (2m + 1)$. With $m = k - 1$, the bound of @eq:ram-binomial is at least $4^{k-1} / (2k - 1)$. For $c < 4$, the quotient $4^{k-1} / ((2k - 1) c^k)$ grows without bound, so the binomial bound is not at most a constant times $c^k$.
:::

::: solution exr:ram-multicolor-bound
1. For $r = 1$, $R_1(3) = 3 = 3 \cdot 1!$. For $r \ge 2$, the induction hypothesis gives $R_r(3) \le r (3 (r - 1)! - 1) + 2 = 3 \cdot r! - r + 2 \le 3 \cdot r!$.
2. $R_4(3) \le 4 \cdot 16 + 2 = 66 < 72 = 3 \cdot 4!$ and $R_5(3) \le 5 \cdot 65 + 2 = 327 < 360 = 3 \cdot 5!$.
3. By part 1, $N = R_r(3) - 1 \le 3 \cdot r! - 1$. A coloring of $\{1, \dots, 3 \cdot r! - 1\}$ colors $\{1, \dots, N\}$, and @thm:schur applies there.
:::

::: solution exr:ram-erdos-small
1. $\binom{6}{4} = 15 < 32$ and $\binom{7}{4} = 35 > 32$. So $n = 6$, and the proof gives $R(4, 4) > 6$. This is better than $2^2 = 4$, but far from 18.
2. The factor is $\binom{n}{5} / 512$. Since $\binom{11}{5} = 462$ and $\binom{12}{5} = 792$, the largest $n$ is 11, and $R(5, 5) > 11$, against $2^{2.5} \approx 5.7$.
3. The factor is at most $\frac{n^k}{k!} 2^{1 - k(k-1)/2} \le 2 \bigl(n e \, 2^{-(k-1)/2} / k\bigr)^k$. For $n \le k \, 2^{k/2} / (2e)$ the base is at most $\sqrt{2} / 2$, so the factor is at most $2 \cdot 2^{-k/2} < 1$ for $k \ge 3$. So $R(k, k) > \lfloor k \, 2^{k/2} / (2e) \rfloor$, and as in the proof, $R(k, k) > k \, 2^{k/2} / (2e)$. This improves @thm:erdos-lower-bound by the factor $k / (2e)$, which grows with $k$ but does not change the base $\sqrt{2}$.
:::

::: solution exr:ram-sum-free-size
1. If $m - a \in A$, then $a + (m - a) = m$ with all three numbers in $A$.
2. The set $A$ and the set of the numbers $m - a$ with $a < m$ are disjoint subsets of $\{1, \dots, m\}$, with $|A|$ and $|A| - 1$ elements. So $2|A| - 1 \le m \le N$.
3. $\{1, 3, 5\}$ and $\{3, 4, 5\}$.
:::

::: solution exr:ram-search
1. `Search(8, 3, 4)` finds a coloring and `Search(9, 3, 4)` finds none, so $R(3, 4) = 9$; the two calls take a few seconds at most. `Search(13, 3, 5)` finds a coloring in less than a minute on our server, so $R(3, 5) > 13$. With the bound of @exr:ram-small-values, $R(3, 5) = 14$.
2. The rule needs $d$ and $-d$ to be squares together. Since $-1 \equiv 16 = 4^2 \pmod{17}$, the number $-d = (-1) \cdot d$ is a square when $d$ is.
3. `IsGood(Paley(17), 4, 4)` returns true, so $R(4, 4) > 17$. With $R(4, 4) \le R(3, 4) + R(4, 3) = 18$, this gives $R(4, 4) = 18$.
:::

::: solution exr:ram-lean
1. The edge $\{i, j\}$ is red when $j - i \equiv \pm 1 \pmod 5$. A monochromatic triangle has three edges of one value, and `decide` checks all $125$ triples:

```lean
def pent (i j : Fin 5) : Bool :=
  (j.val + 5 - i.val) % 5 == 1 || (i.val + 5 - j.val) % 5 == 1

theorem pent_no_mono : ∀ a b c : Fin 5, a ≠ b → b ≠ c → a ≠ c →
    ¬ (pent a b = pent b c ∧ pent b c = pent a c) := by
  decide
```

2. The three classes of @fig:schur-coloring get the colors 0, 1 and 2, and `decide` checks the pairs $x, y \le 13$:

```lean
def schurColor (n : Nat) : Nat :=
  if n = 1 ∨ n = 4 ∨ n = 10 ∨ n = 13 then 0
  else if n = 2 ∨ n = 3 ∨ n = 11 ∨ n = 12 then 1
  else 2

theorem schur_13 : ∀ x y : Fin 14, 1 ≤ x.val → 1 ≤ y.val → x.val + y.val ≤ 13 →
    ¬ (schurColor x.val = schurColor y.val ∧ schurColor y.val = schurColor (x.val + y.val)) := by
  decide
```

3. A proof of $R(4, 5) \le 25$ by `decide` would check all colorings of $K_{25}$. There are $2^{300}$ of them, far too many. The computer proof of $R(4, 5) = 25$ used symmetry and clever search to cut the work down.
:::

::: solution exr:ram-infinite-monotone
1. Color the pair $\{i, j\}$ with $i < j$ red if $a_i < a_j$ and blue if $a_i \ge a_j$. By @prop:ramsey-infinite-pairs there is an infinite monochromatic set $H$. List $H$ in increasing order. If $H$ is red, the terms with indices in $H$ strictly increase. If $H$ is blue, they do not increase.
2. Use three colors: $a_i < a_j$, $a_i > a_j$ and $a_i = a_j$. An infinite set in one color gives a subsequence that is strictly increasing, strictly decreasing or constant.
3. $a_n = -n$.
:::

::: hint exr:ram-r34
1. If $v$ has 4 red edges, the four ends span no red edge, or a red triangle forms with $v$, so they are a blue $K_4$. If $v$ has 6 blue edges, the six ends contain a red triangle or a blue triangle by @thm:r33, and a blue triangle with $v$ is a blue $K_4$.
2. Each vertex has $8 = 3 + 5$ edges, so it has exactly 3 red edges. The red graph would have 9 vertices of degree 3, and the sum $27$ of the degrees is odd.
3. The red edges have the differences $1$, $4$ and $7$. A triangle needs three differences with the sum $0$ modulo 8, which no three of $1, 4, 7$ have. The blue edges have the differences $2, 3, 5, 6$. Check that a blue $K_4$ would need four vertices with pairwise differences in $\{2, 3, 5, 6\}$, or run `IsGood(Circulant(8, []int{1, 4, 7}), 3, 4)`.
4. Let $a = R(s - 1, t)$ and $b = R(s, t - 1)$, and take a good coloring of $K_{a+b-1}$. As in part 1, each vertex has exactly $a - 1$ red edges. The number $a - 1$ and the number $a + b - 1$ of vertices are both odd, so the red degrees have an odd sum.
:::

::: hint exr:ram-goodman
The product $r(5 - r)$ is at most $2 \cdot 3 = 6$. There are at most $6 \cdot 6 = 36$ mixed angles, and each triangle that is not monochromatic has two of them, so there are at most 18 such triangles. For part 4, color the edges of $K_{3,3}$ red and the other edges blue. The red graph is bipartite and has no triangle, and the blue edges form two disjoint triangles.
:::

::: hint exr:ram-vdw-9
Suppose a coloring has no monochromatic progression, and look at 4 and 6. If they have the same color, then $2$, $5$ and $8$ have the other color, because of $2, 4, 6$, $4, 5, 6$ and $4, 6, 8$; but $2, 5, 8$ is a progression. So 4 and 6 differ. The map $x \mapsto 10 - x$ swaps 4 and 6 and keeps 5, so you can assume that 4 and 5 are red and 6 is blue. Then follow the forced colors: 3 is blue, 9 is red, 1 is blue, 2 is red, 8 is blue, 7 is red, and $5, 7, 9$ is a red progression.
:::

::: hint exr:ram-r333
1. In $\mathbb{F}_{16}$, $1 + 1 = 0$, so $x - y = y - x$.
2. A triangle $x, y, z$ of the color of $g^i C$ gives $a = (x - y)/g^i$ and $b = (y - z)/g^i$ in $C$ with $a + b = (x - z)/g^i \in C$. Conversely, $a, b, a + b \in C$ give the triangle $0, b, a + b$ in the color of $C$.
3. Write $\mathbb{F}_{16}$ as the polynomials of degree at most 3 over $\mathbb{F}_2$, modulo $\alpha^4 = \alpha + 1$. The cubes are $1$, $\alpha^3$, $\alpha^3 + \alpha^2$, $\alpha^3 + \alpha$ and $\alpha^3 + \alpha^2 + \alpha + 1$. Add each two of them, and check that no sum is in this list.
:::
