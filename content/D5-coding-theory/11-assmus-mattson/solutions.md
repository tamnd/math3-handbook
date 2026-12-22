---
title: Solutions
---

## Check yourself

::: answer chk:asm-opening
1. The line is 356, so the third point is 5. The lines 145 and 246 share the point 4.
2. $8 + 8 - 2 \cdot 4 = 8$.
3. There are $2^3 = 8$ words with this support. Two of them, $111$ and $222$, are multiples of $111$.
:::

::: answer chk:asm-designs
1. $\lambda_0 = \binom{9}{2}/\binom{3}{2} = 12$ blocks, and $\lambda_1 = 8/2 = 4$ through a point.
2. No. Since $2 \le 6 < 16$, Fisher's inequality applies and needs $b \ge 16$.
3. $\lambda_1 - \lambda_2 = 253 - 77 = 176$.
:::

::: answer chk:asm-transitive
1. The shifts can map each position to each other one, so $t = 1$ works, and the supports form a 1-design. For $t = 2$ the 15 shifts cannot be transitive on the 105 pairs.
2. For $\lambda \ge 1$: a support with $w < t$ elements contains no $t$-subset.
3. Only for $t = n$, where there is one $t$-subset. For $t < n$ there are at least two.
:::

::: answer chk:asm-theorem
1. For $t = 5$ the weights $12, 16, \dots, 36$ are at most 43, so $s = 7 = d - t$. For $6 \le t \le 11$ the bound $n - t \ge 37$ still leaves $s = 7 > d - t$. So $t = 5$.
2. In Step 2: the equations need that $C^T$ has no words of weight $1, \dots, s - 1$, and its weights are at least $d - t$.
3. Here $w - \lfloor (w + 1)/2 \rfloor = \lfloor w/2 \rfloor < 6$ for $w \le 11$, so $v_0 = 11$.
:::

::: answer chk:asm-golay
1. $\lambda_2 - \lambda_3 = 77 - 21 = 56$.
2. For $t = 6$ the weights $8, 12, 16$ are at most 18, so $s = 3$, but $d - t = 2$.
3. The complements are the 253 supports of weight 7. A word of weight 16 contains four positions when its complement misses them. So $\lambda = 253 \cdot \binom{16}{4} / \binom{23}{4} = 253 \cdot 1820/8855 = 52$.
:::

::: answer chk:asm-witt
1. By @thm:act-orbit-stabilizer there are $244823040/759 = 322560$.
2. $24!/244823040$, by @thm:asm-witt and the argument of @ex:asm-count-systems.
3. The identity, because exactly one automorphism maps $(1, 2, 3, 4, 5)$ to itself.
:::

::: answer chk:asm-limits
1. $\lambda_1 = 42/6 = 7$ and $b = 43$. Fisher's inequality needs $b \ge 43$ and does not exclude it. This is the plane of order 6, which another theorem excludes.
2. $11 + 11 - 2 = 20$.
3. No. It is a statement about designs, and its proof depends on the programs. Independent programs with certificates make an error less likely.
:::

## Exercises

::: solution exr:asm-eight
Two different words of weight 4 whose supports share three positions would have a sum of weight 2, but the minimum distance is 4. So each set of three positions lies in at most one support. The 14 supports contain $14 \cdot 4 = 56 = \binom{8}{3}$ such sets, so each set lies in exactly one.
:::

::: solution exr:asm-lambda-two
$\lambda_2 = \binom{6}{1}/\binom{2}{1} = 3$, $\lambda_1 = \binom{7}{2}/\binom{3}{2} = 7$ and $b = \binom{8}{3}/\binom{4}{3} = 14$. By @prop:asm-avoid, $14 - 2 \cdot 7 + 3 = 3$ blocks miss two given points.
:::

::: solution exr:asm-eleven
$b = \binom{11}{4}/\binom{5}{4} = 330/5 = 66$. An $S(5, 6, 12)$ has $132 \cdot 6/12 = 66$ blocks through each point, and removing the point gives the blocks of an $S(4, 5, 11)$.
:::

::: solution exr:asm-recursion
We show by induction, from $s = t$ down to $s = 0$, that each $s$-subset lies in the same number $\lambda_s$ of blocks, with $\lambda_t = \lambda$. Let $S$ with $s < t$ lie in $m$ blocks. Each of these blocks has $k - s$ points outside $S$, so there are $m(k - s)$ pairs. There are $v - s$ points $p \notin S$, and $S \cup \{p\}$ lies in $\lambda_{s+1}$ blocks. So $m(k - s) = (v - s)\lambda_{s+1}$. Since $k > s$, the number $m$ does not depend on $S$. The product of these equations is
$$ \lambda_s = \lambda \prod_{i=s}^{t-1} \frac{v - i}{k - i} , $$
and this is @eq:asm-lambda-s, since $\binom{v-s}{t-s} = \prod_{i=s}^{t-1} (v - i) / (t - s)!$.
:::

::: solution exr:asm-quadruples
The numbers $\lambda_2 = (v - 2)/2$ and $\lambda_1 = (v - 1)(v - 2)/6$ are integers. So $v$ is even, and 3 divides $(v - 1)(v - 2)$, so 3 does not divide $v$. This leaves the remainders 2 and 4. The example gives the systems with $v = 2^r$ and $r \ge 2$.
:::

::: solution exr:asm-symmetric
From $b k = v \lambda_1$ and $b = v$ we get $\lambda_1 = k$. By the proof of @thm:asm-fisher the square matrix $M^{\mathsf T}$ has the null space $\{0\}$, so $M$ is invertible. Let $J$ be the $v \times v$ matrix with all entries 1. Each row and each column of $M$ has the sum $k$, so $MJ = kJ = JM$. So $M^{-1} J = \frac{1}{k} J$ and $M^{-1} J M = J$. With $M M^{\mathsf T} = (k - \lambda) I + \lambda J$ we get $M^{\mathsf T} M = (k - \lambda) I + \lambda J$. Its entry for two different blocks counts their common points, and it is $\lambda$.
:::

::: solution exr:asm-affine
If $f$ is a polynomial of degree at most $r$, then so is $f(Ax + a)$, after reduction with $x_i^2 = x_i$. The inverse of such a map has the same form. So each map permutes the positions and sends the code onto itself.

Let $x, y, z$ be three different points. The vectors $x + y$ and $x + z$ are nonzero and different, so over $\mathbb{F}_2$ they are linearly independent. The same holds for $x', y', z'$. So some invertible $A$ maps $x + y$ to $x' + y'$ and $x + z$ to $x' + z'$, and $u \mapsto A(u + x) + x'$ maps $x, y, z$ to $x', y', z'$. By @thm:asm-transitive the supports of the words of each weight $w \ge 3$ that occurs form a 3-design.
:::

::: solution exr:asm-lean
```lean
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Ring.Finset

example {α : Type*} [Fintype α] [DecidableEq α] (blocks : Finset (Finset α)) :
    ∑ B ∈ blocks, B.card = ∑ x : α, (blocks.filter (fun B => x ∈ B)).card := by
  simp_rw [Finset.card_filter]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun B _ => ?_
  simp
```
After the first step the right side is a double sum of numbers 0 and 1. The second step exchanges the two sums. The last step says that the sum over $x$ is the size of $B$.
:::

::: solution exr:asm-one-weight
Let $T$ have $t$ elements, and let $N = n - t$. As in Step 1, $C^T$ has distance at least $d - t = 1$, and its dual $D_T$ has $K = 2^{N-k}$ words: 0 and $K - 1$ words of weight $w_1$. Apply @thm:macw-krawtchouk to $D_T$ with $K_1(X) = N - 2X$. The number of words of $C^T$ of weight 1 is
$$ \frac{1}{K} \bigl( N + (K - 1)(N - 2w_1) \bigr) = N - 2w_1 + \frac{2w_1}{K} . $$
A codeword that becomes a word of weight 1 has weight at most $1 + t = d$. So it has weight $d$ and is 1 on all of $T$. So the number is $\lambda$.

For the $[7, 4, 3]$ code, $t = 2$, $w_1 = 4$ and $K = 2$ give $5 - 8 + 4 = 1$. For the $[8, 4, 4]$ code, $t = 3$, $w_1 = 4$ and $K = 2$ give the same.
:::

::: solution exr:asm-forty-eight
Let $t = 5$. The weights of the dual code that are at most 43 are $12, 16, 20, 24, 28, 32, 36$. So $s = 7 = 12 - 5$, and @thm:asm-assmus-mattson gives a 5-design with $\lambda = 17296 \binom{12}{5} / \binom{48}{5} = 17296 \cdot 792/1712304 = 8$. By @exr:asm-recursion, $\lambda_4 = 8 \cdot 44/8 = 44$, $\lambda_3 = 44 \cdot 45/9 = 220$, $\lambda_2 = 220 \cdot 46/10 = 1012$, $\lambda_1 = 1012 \cdot 47/11 = 4324$ and $\lambda_0 = 4324 \cdot 48/12 = 17296$.
:::

::: solution exr:asm-hexads
Let $c$ and $c'$ have weight 6 with supports that share at least five positions. On five common positions the quotients $c_i/c'_i$ are 1 or $-1$, so some value $a$ occurs at least three times. The two supports have at most $6 + 6 - 5 = 7$ positions together. So $c - ac'$ has weight at most $7 - 3 = 4 < 6$, and $c = ac'$.

So the 264 words have $264/2 = 132$ supports, and no five positions lie in two of them. The supports contain $132 \cdot 6 = 792 = \binom{12}{5}$ sets of five positions, so each set lies in exactly one.
:::

::: solution exr:asm-split
Let $O$ share $j$ positions with $D$. The sum of the two words has the weight $20 - 2j$, which must be 8, 12 or 16, since it is between 4 and 20. So $j$ is 6, 4 or 2. Five positions of $D$ lie in exactly one octad. It shares at least five positions with $D$, so it shares six. So the sets $O \cap D$ of size 6 form an $S(5, 6, 12)$ on $D$. Two octads do not give the same set, since they share at most four positions. So there are 132 octads with $j = 6$.

The complement of $D$ is a dodecad too, and $j = 2$ means that $O$ shares six positions with it. So there are 132 octads with $j = 2$, and $759 - 264 = 495$ with $j = 4$.
:::

::: solution exr:asm-seven-unique
Let $p$ be a point. It lies in three blocks, which split the other points into pairs $\{a, a'\}$, $\{b, b'\}$ and $\{c, c'\}$. The other four blocks do not contain $p$ or one of the pairs, so each contains one point of each pair. Exchange the names $c$ and $c'$ if necessary, so that $abc$ is the block through $a$ and $b$. The block through $a$ and $b'$ cannot contain $c$, since $a$ and $c$ are already together. So it is $ab'c'$. In the same way the block through $a'$ and $b$ is $a'bc'$, and the last one is $a'b'c$. So every such system has this form for suitable names of the points, and the names give an isomorphism.
:::

::: solution exr:asm-plane-code
1. A line has 11 points, and two different lines share one point. So the sum of $m$ lines has a weight that is odd exactly when $m$ is odd. A line $\ell$ shares an odd number of points with each of the $m$ lines, 11 or 1. So the number of points that $\ell$ shares with the sum is odd exactly when $m$ is odd.

2. Let $c \ne 0$ have even weight, and let $p \in \operatorname{supp}(c)$. Each of the 11 lines through $p$ contains a second point of the support. These points are different, so $\operatorname{wt}(c) \ge 12$.

Let $w = \operatorname{wt}(c)$ be odd, and let $x_\ell \ge 1$ be the number of points of the support on the line $\ell$. Each point lies on 11 lines, so $\sum x_\ell = 11w$. There are 111 lines, so $11 w \ge 111$ and $w \ge 11$. For $w = 11$ we have $\sum (x_\ell - 1) = 121 - 111 = 10$. Each ordered pair of points of the support lies on one line, so $\sum x_\ell (x_\ell - 1) = 110$. If $x$ is the largest $x_\ell$, then $110 \le 10x$. So $x = 11$, and the support is a line. The lines themselves have weight 11.
:::

::: solution exr:asm-compute
The programs `Supports` and `Lambda` of `examples/D5/designs` do this in a few seconds. The octads give $\lambda = 1$ for $t = 5$. The dodecads give $\lambda = 48$ for $t = 5$. For $t = 6$ the number is not constant: six positions of an octad and six positions that lie in no octad have different counts.
:::

::: hint exr:asm-paper
For part 1 take $t = 5$: the weights that are at most 19 are $9, 12, 15, 18$, so $s = 4 = 9 - 5$. In @eq:asm-v0 the left side is $\lfloor w/2 \rfloor$, so $v_0 = 17$. In part 2 the six unknown numbers $A_9, A_{12}, \dots, A_{24}$ satisfy the equations @eq:macw-binomial-moments for $r = 0, \dots, 5$. The solution starts with $A_9 = 4048$, $A_{12} = 61824$ and $A_{15} = 242880$. Each support belongs to two words.
:::
