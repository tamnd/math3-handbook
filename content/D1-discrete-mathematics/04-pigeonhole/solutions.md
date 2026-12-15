---
title: Solutions
---

## Check yourself

::: answer chk:pig-principle
1. Six socks. The boxes are the 5 colours, and 6 socks in 5 boxes put two in one box. Five socks of five colours show that 5 are not enough.
2. The boxes are the five pairs $\{1, 10\}, \{2, 9\}, \{3, 8\}, \{4, 7\}, \{5, 6\}$, each with the sum 11. Six numbers in five pairs put two numbers in one pair.
3. The numbers $1, 3, 5, 7, 9$. @ex:pig-consecutive with $n = 5$ needs $n + 1 = 6$ numbers, and these are only 5.
:::

::: answer chk:pig-general
1. $\lceil 7/3 \rceil = 3$, $\lceil 12/4 \rceil = 3$, $\lceil 0.01 \rceil = 1$ and $\lceil -2.7 \rceil = -2$.
2. A year has at most 366 days and $400 > 366$, so two students share a birthday. The birthdays this year fall on 7 weekdays, so some weekday holds at least $\lceil 400/7 \rceil = 58$ of them, since $57 \cdot 7 = 399 < 400$.
3. Seventeen cards. The boxes are the 4 suits, and $\lceil 17/4 \rceil = 5$. Sixteen cards, four of each suit, show that 16 are not enough.
:::

::: answer chk:pig-classic
1. In $1, 1, 1, 1$ the whole sequence has the sum 4. In $2, 3, 2, 3$ the partial sums are $0, 2, 5, 7, 10$, with remainders $0, 2, 1, 3, 2$ on division by 4. The equal remainders of $s_1$ and $s_4$ give the block $3, 2, 3$ with sum 8.
2. For example $9, 11, 12, 13, 14, 15, 16, 17, 19, 20$: replace 18 by 9. The number 9 divides only 18 among the numbers up to 20 other than itself, and no number of the list divides 9.
3. We need $\sqrt{2}/n \le 0.15$, that is, $n \ge \sqrt{2}/0.15 \approx 9.43$. So $n = 10$ and $10^2 + 1 = 101$ points.
:::

::: answer chk:pig-dirichlet
1. $\sqrt{2} \approx 1.41421$, and $f_1, \dots, f_5 \approx 0.41, 0.83, 0.24, 0.66, 0.07$. The six boxes have length $1/6 \approx 0.167$. The first box holds $f_0 = 0$ and $f_5 \approx 0.07$, and no other box holds two numbers. So $q = 5$, $p = \lfloor 5\sqrt{2} \rfloor = 7$, and $\lvert 5\sqrt{2} - 7 \rvert \approx 0.071 \le 1/6$.
2. $\lvert \sqrt{2} - 7/5 \rvert \approx 0.0142 < 0.04$ and $\lvert \sqrt{2} - 17/12 \rvert \approx 0.00245 < 1/144 \approx 0.00694$.
3. The numbers $f_0, \dots, f_n$ are only $n + 1$ objects for $n + 1$ boxes, and they can all lie in different boxes. The number 1 is the extra object. It also covers the case in which some $f_k$ is close to 1, as $f_7$ is for $\pi$: then $k\alpha$ is close to the integer above it.
:::

::: answer chk:pig-monotone
1. The labels are $(1, 1), (1, 2), (2, 1), (3, 1), (4, 1), (2, 2), (4, 2)$. The largest $u$ is 4, at the terms 9 and 6. Going back from 9 through the labels $u = 3, 2, 1$ gives $3, 4, 5, 9$.
2. The piles, from the bottom up, are $3, 1$, then $4, 2$, then $5$, then $9, 6$. There are 4 piles, and the back links from 6 give $3, 4, 5, 6$.
3. For example $3, 2, 1, 6, 5, 4, 9, 8, 7$, the blocks for $r = s = 3$.
:::

::: answer chk:pig-infinite
1. The boxes are the 7 remainders $0, 1, \dots, 6$. By @thm:pigeonhole-infinite one remainder belongs to infinitely many of the integers.
2. No. The map $f(n) = n$ from the positive integers to themselves has all fibers of size 1.
3. $a_1 = -1$ and all later terms are larger, so $c_1$ is up and $S_1 = \{2, 3, \dots\}$. Then $i_2 = 2$, $a_2 = 1/2$, and all later terms are at most $1/4$, so $c_2$ is down and $S_2 = \{3, 4, \dots\}$. Then $i_3 = 3$, $a_3 = -1/3$, and all later terms are larger, so $c_3$ is up. The colours go on alternating with $i_k = k$. Both colours occur infinitely often. The colour up gives the increasing subsequence $-1, -1/3, -1/5, \dots$, and the colour down gives $1/2, 1/4, 1/6, \dots$.
:::

## Exercises

::: solution exr:pig-direct
1. Four socks: 3 colours are the boxes. To be sure of two black socks you need 22, since the first 20 socks may be all the white and red ones.
2. The students are the objects and the 11 scores are the boxes. Since $\lceil 30/11 \rceil = 3$, some score belongs to at least 3 students.
3. The boxes are the 4 remainders on division by 4, as in @ex:pig-remainders.
4. The boxes are even and odd. Two of the 3 integers have the same parity, and the sum of two numbers of the same parity is even.
:::

::: solution exr:pig-ceiling
1. $1$, $6$, $0$ and $4$.
2. Let $k = \lfloor -x \rfloor$, so $k \le -x < k + 1$. Then $-k - 1 < x \le -k$. So $-k$ is an integer at least $x$, and the next smaller integer $-k - 1$ is less than $x$. Thus $-k$ is the least integer at least $x$, that is, $\lceil x \rceil = -k$.
3. Write $m = qn + r$ with $0 \le r < n$. If $r = 0$, then $\lceil m/n \rceil = q$ and $(m + n - 1)/n = q + (n - 1)/n$ has the floor $q$. If $r \ge 1$, then $\lceil m/n \rceil = q + 1$ and $(m + n - 1)/n = q + 1 + (r - 1)/n$ with $0 \le (r - 1)/n < 1$, so the floor is $q + 1$.
4. For an integer $k$, $kn \ge m$ holds if and only if $k \ge m/n$, and the least such integer is $\lceil m/n \rceil$ by @def:pig-ceiling. So "some box holds at least $k$ objects" follows from @thm:pigeonhole-general as soon as $(k - 1)n < m$. In practice we check this inequality: if each box held at most $k - 1$ objects, there would be at most $(k - 1)n$ objects.
:::

::: solution exr:pig-patience-hand
1. The piles, from the bottom up, are $5, 2, 1$, then $8, 6, 3$, then $6, 4$, then $9, 7$. The term 7 went on the fourth pile when the top of the third pile was the second 6. That 6 went on the third pile when the top of the second pile was 3, and 3 went on the second pile when the top of the first pile was 2. So the back links give $2, 3, 6, 7$, of length 4.
2. The negated sequence also gives 4 piles: $-5, -8, -9$, then $-2, -6, -6, -7$, then $-3, -4$, then $-1$. An increasing subsequence of the negated sequence is a decreasing subsequence of the first one, so the longest decreasing subsequence of the first sequence has length 4, for example $8, 6, 3, 1$.
3. One pile means that the longest increasing subsequence has length 1, so each term is smaller than all earlier terms: only $N, N - 1, \dots, 1$. $N$ piles means an increasing subsequence of length $N$: only $1, 2, \dots, N$.
:::

::: solution exr:pig-party
Each person has between $0$ and $n - 1$ friends at the party. If someone has $n - 1$ friends, that person is a friend of everybody, so nobody has 0 friends. So the numbers of friends lie in $\{0, \dots, n - 2\}$ or in $\{1, \dots, n - 1\}$, a set of $n - 1$ values. There are $n$ people, so two of them have the same number.
:::

::: solution exr:pig-sum-pairs
1. The boxes are the $n$ pairs $\{1, 2n\}, \{2, 2n - 1\}, \dots, \{n, n + 1\}$, each with the sum $2n + 1$. Two of the $n + 1$ numbers lie in one pair. The $n$ numbers $1, \dots, n$ have no two with a sum larger than $2n - 1$.
2. The boxes are the $n - 1$ pairs $\{k, 2n - k\}$ for $1 \le k \le n - 1$, with the sum $2n$, and the two sets $\{n\}$ and $\{2n\}$. These are $n + 1$ boxes. Two of the $n + 2$ numbers lie in one box, and since they are different, the box is a pair. The $n + 1$ numbers $n, n + 1, \dots, 2n$ have no two with a sum of $2n$, since two different ones have a sum of at least $2n + 1$.
3. The boxes are the remainders on division by 10, grouped as $\{0\}, \{5\}, \{1, 9\}, \{2, 8\}, \{3, 7\}, \{4, 6\}$. These are 6 boxes, so two of the 7 integers have remainders in one box. If the remainders are equal, the difference is divisible by 10. If they are $r$ and $10 - r$, the sum is divisible by 10.
:::

::: solution exr:pig-triangle-points
1. The segments that join the midpoints of the sides cut the triangle into 4 equilateral triangles of side $1/2$. A point on a cut lies in two small triangles; put it into one of them. Two of the 5 points lie in one small triangle. For two points of a triangle the distance is at most its longest side, since the point of a triangle farthest from a given point is a corner. So the distance is at most $1/2$.
2. Cut each side into $n$ equal parts and draw the lines parallel to the sides through the cut points. The rows of the cut hold $1, 3, 5, \dots, 2n - 1$ triangles of side $1/n$, so there are $n^2$ of them. As in part 1, two of $n^2 + 1$ points lie in one small triangle.
3. Yes. The three corners and the centre are 4 points. Two corners are at distance 1, and the centre is at distance $1/\sqrt{3} \approx 0.577$ from each corner, so all distances are larger than $1/2$.
:::

::: solution exr:pig-lattice-midpoint
1. The midpoint of $(x_1, y_1)$ and $(x_2, y_2)$ is a lattice point if and only if $x_1 + x_2$ and $y_1 + y_2$ are even, that is, $x_1$ and $x_2$ have the same parity and so do $y_1$ and $y_2$. The boxes are the 4 parity patterns (even, even), (even, odd), (odd, even), (odd, odd). Two of the 5 points have the same pattern.
2. $(0, 0), (1, 0), (0, 1), (1, 1)$: they have 4 different patterns.
3. Nine. There are 8 parity patterns in space, and the 8 corners of the unit cube show that 8 points are not enough.
:::

::: solution exr:pig-decimal-period
1. If no remainder is 0, the remainders lie in $\{1, \dots, b - 1\}$. The $b$ remainders $r_0, \dots, r_{b-1}$ lie in $b - 1$ boxes, so two of them are equal.
2. If some $r_k = 0$, all later remainders and digits are 0, and the expansion ends. Otherwise take $r_i = r_j$ with $i < j \le b - 1$. Since $r_{k+1}$ and $d_{k+1}$ depend only on $r_k$, we get $r_{i+t} = r_{j+t}$ and $d_{i+1+t} = d_{j+1+t}$ for all $t \ge 0$. So from the place $i + 1$ on, the digits repeat the block $d_{i+1} \cdots d_j$ of length $j - i \le b - 1$.
3. $1/7 = 0.142857\,142857\ldots$ repeats $142857$, a block of $6 = 7 - 1$ digits; the remainders $1, 3, 2, 6, 4, 5$ are all the nonzero remainders. $1/13 = 0.076923\,076923\ldots$ repeats a block of 6 digits, less than 12.
:::

::: solution exr:pig-rational-dirichlet
1. $\lvert a/b - p/q \rvert = \lvert aq - bp \rvert/(bq)$, and $aq - bp$ is a nonzero integer, so its absolute value is at least 1.
2. Let $p/q \ne a/b$ in lowest terms satisfy the inequality. By part 1, $1/(bq) \le \lvert \alpha - p/q \rvert < 1/q^2$, so $q < b$. For each such $q$ the integer $p$ satisfies $\lvert q\alpha - p \rvert < 1/q \le 1$, so there are at most two values of $p$. Together with $a/b$ itself this gives finitely many rational numbers.
3. If $\alpha$ is irrational, @cor:pig-dirichlet-infinite gives infinitely many. If $\alpha$ is rational, part 2 gives only finitely many.
:::

::: solution exr:pig-patience-code
1. The function `Patience` of `examples/D1/lis` is such a program. Its test compares it with `LongestBrute`, the $O(N^2)$ rule, on all permutations of up to 8 numbers and on random sequences with repeated terms.
2. Put $x$ on the leftmost pile whose top is larger than $x$, not at least $x$: in the program, search for `a[tops[j]] > x`. Then equal terms go on new piles to the right, each pile strictly decreases from the bottom up, and the back links point to a term at most $x$. The proof of @prop:patience-sorting goes through with "increasing" replaced by "does not decrease".
3. The time is $O(N \log N)$; in Go it is well under a second for $N = 10^6$. The length is about 1980, a little below 2000, since the mean of $L_N$ approaches $2\sqrt{N}$ from below.
:::

::: solution exr:pig-lean
```lean
import Mathlib

theorem two_same_month (f : Fin 13 → Fin 12) : ∃ a b, a ≠ b ∧ f a = f b :=
  Fintype.exists_ne_map_eq_of_card_lt f (by simp)

theorem not_injective_succ (n : ℕ) (f : Fin (n + 1) → Fin n) :
    ¬ Function.Injective f := by
  intro hf
  have h := Fintype.card_le_of_injective f hf
  simp at h

theorem infinite_digit (f : ℕ → Fin 10) : ∃ d : Fin 10, (f ⁻¹' {d}).Infinite := by
  obtain ⟨d, hd⟩ := Finite.exists_infinite_fiber f
  exact ⟨d, Set.infinite_coe_iff.mp hd⟩
```
In the second proof, `h` says $n + 1 \le n$ after `simp` rewrites the two cardinalities, and `simp` turns it into a contradiction. In the third, `Finite.exists_infinite_fiber` gives an infinite type, and `Set.infinite_coe_iff` turns it into an infinite set.
:::

::: solution exr:pig-erdos-szekeres-full
1. Let $u_i$ be the length of a longest subsequence that does not decrease and ends at $a_i$, and $d_i$ that of a longest strictly decreasing one that ends at $a_i$. For $i < j$, either $a_i \le a_j$, and then $u_j > u_i$, or $a_i > a_j$, and then $d_j > d_i$. So the labels are different, and the proof of @thm:erdos-szekeres goes through.
2. The proof shows that the $rs$ labels are different and lie in the set $\{1, \dots, r\} \times \{1, \dots, s\}$ of $rs$ pairs. An injective map between two finite sets of the same size is a bijection (F1 Chapter 10), so each pair is the label of exactly one place.
3. $101 = 10 \cdot 10 + 1$, so @thm:erdos-szekeres with $r = s = 10$ gives a monotone subsequence of length 11. The sequence $10, 9, \dots, 1, \ 20, 19, \dots, 11, \ \dots, \ 100, 99, \dots, 91$ of ten decreasing blocks has none.
4. Sort the points by their $x$-coordinates, $x_1 < x_2 < \dots < x_N$, and apply the theorem to the distinct numbers $y_1, \dots, y_N$. An increasing subsequence $y_{i_1} < \dots < y_{i_{r+1}}$ gives points that go up from left to right, and the broken line through them, extended at both ends by lines of slope 1, is the graph of an increasing function. The decreasing case is the same.
:::

::: solution exr:pig-dirichlet-full
1. Two numbers in one box $[j/(n+1), (j+1)/(n+1))$ are at distance less than $1/(n + 1)$. Equality is possible only in the last box, which is closed, for the pair $f_k$ and 1 with $f_k = n/(n + 1)$. Here $k \ge 1$, since $f_0 = 0$. Then $k\alpha = \lfloor k\alpha \rfloor + n/(n + 1)$ is rational, and so is $\alpha$.
2. For $1 \le q \le n$ the number $q\alpha = q/(n + 1)$ lies between $1/(n + 1)$ and $n/(n + 1)$. Its distance to 0 is $q/(n + 1) \ge 1/(n + 1)$, its distance to 1 is $(n + 1 - q)/(n + 1) \ge 1/(n + 1)$, and all other integers are farther away.
3. Let $P_k$ be the point $(k\alpha - \lfloor k\alpha \rfloor, \ k\beta - \lfloor k\beta \rfloor)$ for $k = 0, 1, \dots, n^2$. These $n^2 + 1$ points lie in $[0, 1)^2$, which is the union of the $n^2$ squares $[i/n, (i+1)/n) \times [j/n, (j+1)/n)$. Two points $P_k$ and $P_l$ with $k > l$ lie in one square. Put $q = k - l$, $p = \lfloor k\alpha \rfloor - \lfloor l\alpha \rfloor$ and $p' = \lfloor k\beta \rfloor - \lfloor l\beta \rfloor$. Then $1 \le q \le n^2$, and the two coordinates of $P_k - P_l$ are $q\alpha - p$ and $q\beta - p'$, each less than $1/n$ in absolute value.
:::

::: solution exr:pig-random-lis
1. For a set $I$ of $k$ places, the values of $\pi$ on $I$ come in each of their $k!$ orders equally often. The reason is that permuting these $k$ values among the places of $I$ is a bijection of the permutations. So the values increase with chance $1/k!$. There are $\binom{n}{k}$ sets $I$, and the mean of the sum of the counts is $\binom{n}{k}/k!$.
2. If $L_n \ge k$, then $X_k \ge 1$. Since $X_k \ge 0$, $\Pr(X_k \ge 1) \le \mathbb{E} X_k$. Next $\binom{n}{k}/k! \le n^k/(k!)^2 \le n^k e^{2k}/k^{2k} = (e^2 n/k^2)^k$. Fix $\varepsilon > 0$, let $k = \lceil (1 + \varepsilon/2) e\sqrt{n} \rceil$, and put $\theta = (1 + \varepsilon/2)^{-2} < 1$. Then $e^2 n/k^2 \le \theta$, so $\Pr(L_n \ge k) \le \theta^k \le \theta^{e\sqrt{n}}$. Since $L_n \le n$, we have $L_n \le (k - 1) + n$ when $L_n \ge k$, and $L_n \le k - 1$ otherwise. So
$$ \mathbb{E} L_n \le (k - 1) + n\theta^{e\sqrt{n}} \le (1 + \varepsilon/2) e\sqrt{n} + n\theta^{e\sqrt{n}} . $$
The last term tends to 0, since $\theta^{e\sqrt{n}}$ falls faster than any power of $n$. So $\mathbb{E} L_n \le (1 + \varepsilon) e\sqrt{n}$ for all large $n$.
3. Let $\pi'(i) = \pi(n + 1 - i)$. The map $\pi \mapsto \pi'$ is a bijection of the permutations, so $\pi'$ is also a random permutation. The increasing subsequences of $\pi'$ are the decreasing subsequences of $\pi$, read backwards, so $D_n(\pi) = L_n(\pi')$, and $D_n$ has the distribution of $L_n$. If $n \ge L_n D_n + 1$, @thm:erdos-szekeres with $r = L_n$ and $s = D_n$ would give a longer monotone subsequence, so $L_n D_n \ge n$. Then $L_n + D_n \ge 2\sqrt{L_n D_n} \ge 2\sqrt{n}$, and $\mathbb{E} L_n = \mathbb{E}(L_n + D_n)/2 \ge \sqrt{n}$.
4. With 200 permutations for each $n$ up to $10^4$, 50 for $10^5$, and the seed 7, `MeanLongest` gives the means $16.8$, $58.2$, $192.4$ and $620.2$, and the ratios $1.68$, $1.84$, $1.92$ and $1.96$. The ratio rises slowly to 2, between the bounds 1 and $e \approx 2.72$ of parts 2 and 3. In 1999 J. Baik, P. Deift and K. Johansson showed that $\mathbb{E} L_n$ is about $2\sqrt{n} - 1.77\, n^{1/6}$, which explains the slow approach [@aldous1999].
:::
