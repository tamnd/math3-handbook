---
title: Solutions
---

## Check yourself

::: answer chk:bij-same-size
1. There are $\binom{4}{2} = 6$ of them. The compositions $3 + 1 + 1$, $1 + 3 + 1$, $1 + 1 + 3$, $2 + 2 + 1$, $2 + 1 + 2$ and $1 + 2 + 2$ give the sets of gaps $\{3, 4\}$, $\{1, 4\}$, $\{1, 2\}$, $\{2, 4\}$, $\{2, 3\}$ and $\{1, 3\}$.
2. With lamps 1 and 2, the sequences counted by $N$ switch lamp 1 an odd number of times and lamp 2 an even number of times: $1, 1, 1$ and $1, 2, 2$ and $2, 1, 2$ and $2, 2, 1$. The only sequence counted by $M$ is $1, 1, 1$. So $N = 4 = 2^{3-1} M$.
3. In the sequence $1, 1, 1, 2$, lamp 2 is switched once, at step 4. A preimage switches lamp 4 in its place at the steps of an even subset of $\{4\}$. The only even subset is the empty set, so step 4 switches lamp 2.
:::

::: answer chk:bij-catalan
1. The path $UUDDUD$ cuts into $U \, UD \, D$ and $UD$, so its tree has a root with one leaf node as its left subtree and one as its right subtree. The triangle on the base is $0, 2, 4$, with the triangles $0, 1, 2$ and $2, 3, 4$ on its sides. The diagonal from 0 to 2 cuts off the sides $a$ and $b$, so it carries $(ab)$, and the base carries $((ab)(cd))$.
2. The sum is 2. From the start 0 the partial sums are $1, 2, 1, 2, 1, 2$, and from the start 5 they are $1, 2, 3, 2, 3, 2$. Every other start reaches 0 or less: the starts 2 and 4 begin with $-1$, the start 1 gives $1, 0$, and the start 3 gives $1, 0$. So exactly 2 starts are good.
3. By @prop:bij-good-words there are $\frac{2}{6} \binom{6}{4} = 5$. They are $1, 1, -1, 1, -1, 1$ and $1, 1, -1, 1, 1, -1$ and $1, 1, 1, -1, -1, 1$ and $1, 1, 1, -1, 1, -1$ and $1, 1, 1, 1, -1, -1$.
:::

::: answer chk:bij-involutions
1. The left side is $1 - 5 + 10 = 6$, and the right side is $\binom{4}{2} = 6$. The sets with no partner are the six 2-element subsets of $\{2, 3, 4, 5\}$.
2. The least fixed point of the identity is 1, so the partner is (the identity, $\{1, 2, 3\}$). The fixed pairs are (a derangement, $\varnothing$), and there are two of them: the two cycles of length 3.
3. The first kind, with $n = 4$ in a cycle of length 2: $(1 \, 4)(2 \, 3)$, $(2 \, 4)(1 \, 3)$ and $(3 \, 4)(1 \, 2)$. The second kind, with 4 in a longer cycle: the six cycles of length 4. So $9 = 3 \cdot (2 + 1)$, with $D_3 = 2$ derangements of the second kind and $D_2 = 1$ of the first kind for each value $\sigma(4)$.
:::

::: answer chk:bij-partitions
1. The part 4 occurs $4 = 1 + 1 \cdot 3$ times, so it becomes one part 4 and one part 12. The part 1 occurs twice, so it stays. The image is $12 + 4 + 1 + 1$, with the sum 18, and no part occurs three times.
2. The base is $b = 3$. The second part is $4 \ne 5$, so the slope is $s = 1$. Since $b > s$, the move takes one cell from the top row and adds a new row of one cell: $5 + 4 + 3 + 1$.
3. With $j = 3$, $j (3j - 1)/2 = 12$, and the exceptional partition is $5 + 4 + 3$, with $b = s = r = 3$. It has three parts, so its sign is $-1$, and $e(12) - o(12) = -1$.
:::

::: answer chk:bij-many-to-one
1. The partner of $x_1 = 1$ is $3 = x_3$, so $f(x) = (2, 1, 3, 4)$. Its neighbours are $2, 1$ and $1, 3$ and $3, 4$, and only $1, 3$ are partners.
2. Here $B = \{1, 2\}$ and $t = 2$. The orbit is $\{1, 2\}$, $\{2, 3\}$, $\{3, 4\}$, $\{4, 5\}$, $\{5, 1\}$, each with $\{6, 7, 8\}$. The sums are $24, 26, 28, 30, 27$, with the remainders $4, 1, 3, 0, 2$ modulo 5. Only $\{4, 5, 6, 7, 8\}$ is good.
3. $\frac15 \bigl( \binom{10}{5} - 2 \bigr) + 2 = \frac{250}{5} + 2 = 52$.
:::

## Exercises

::: solution exr:bij-compositions-k
(a) $\binom{6}{2} = 15$. The bars after the second and the sixth dot cut the row of 7 dots into blocks of 2, 4 and 1, so the composition is $2 + 4 + 1$. (b) Taking 1 from each of the $k$ parts turns a composition of $n$ into parts at least 2 into a composition of $n - k$ into $k$ positive parts. Adding 1 to each part undoes this. So the count is the number of compositions of $n - k$ into $k$ parts, $\binom{n - k - 1}{k - 1}$.
:::

::: solution exr:bij-ones-twos
(a) The part $2j + 1$ and the block $1, 2, \dots, 2$ with $j$ parts 2 have the same sum, so the image is a composition of $n$ into 1s and 2s, and it starts with 1. To go back, cut a composition of 1s and 2s that starts with 1 directly before each part 1. Each block is a 1 followed by some 2s, and it gives one odd part. So the map is a bijection. Removing the first part 1 is a bijection to the compositions of $n - 1$ into 1s and 2s, so $f_n = g_{n-1}$. (b) Split the compositions of $n$ into 1s and 2s by their last part. Those that end with 1 give the compositions of $n - 1$, and those that end with 2 give the compositions of $n - 2$. So $g_n = g_{n-1} + g_{n-2}$, and $g_0, g_1, \dots, g_4 = 1, 1, 2, 3, 5$. The compositions of 5 into odd parts are $5$, $3 + 1 + 1$, $1 + 3 + 1$, $1 + 1 + 3$ and $1 + 1 + 1 + 1 + 1$, so $f_5 = 5 = g_4$.
:::

::: solution exr:bij-catalan-read
The word cuts as $U \, D$ followed by $UUDD$, so the root has an empty left subtree. Its right subtree comes from $UUDD = U \, UD \, D$: a node whose left subtree is a single node. The bracketing is $(a((bc)d))$. The left subtree has no nodes, so the triangle on the base has the third corner 1: it is $0, 1, 4$. The right polygon $1, 2, 3, 4$ has the triangle $1, 3, 4$ on its side from 1 to 4, and the triangle $1, 2, 3$. So the diagonals are $1, 4$ and $1, 3$. This is the second column of @fig:bij-catalan-family.
:::

::: solution exr:bij-cycle-small
The sum is 2. From the start 0 the partial sums are $1, 2, 1, 1, 2, 1, 2$, and from the start 6 they are $1, 2, 3, 2, 2, 3, 2$. So 0 and 6 are good. The other starts fail: the starts 2 and 5 begin with $-1$, the start 3 begins with 0, and the starts 1 and 4 give $1, 0$. So there are exactly 2 good starts, as @thm:bij-cycle-lemma says. In the walk $0, 1, 2, 1, 1, 2, 1, 2$, the start 6 is the last time at the level 1 and the start 0 the last time at the level 0, in the first turn.
:::

::: solution exr:bij-glaisher-small
(a) The part 7 occurs once and stays. The part 3 occurs twice, $2 = 0 + 1 \cdot 2$, so it becomes one part 6. The part 1 occurs four times, $4 = 1 \cdot 2^2$, so it becomes one part 4. The image is $7 + 6 + 4$. (b) Write each part as an odd number times a power of 2: $8 = 1 \cdot 8$, $4 = 1 \cdot 4$, $3 = 3 \cdot 1$ and $2 = 1 \cdot 2$. The parts with the odd factor 1 give $8 + 4 + 2 = 14$ parts 1, and the part 3 gives one part 3. So $\lambda = 3 + 1 + 1 + \dots + 1$, with fourteen 1s, and the sum is 17 on both sides.
:::

::: solution exr:bij-franklin-eight
The partitions of 8 into distinct parts are $8$, $7 + 1$, $6 + 2$, $5 + 3$, $5 + 2 + 1$ and $4 + 3 + 1$. Franklin's move pairs $8$ with $7 + 1$, $6 + 2$ with $5 + 2 + 1$, and $5 + 3$ with $4 + 3 + 1$. For example $6 + 2$ has $b = 2$ and $s = 1$, so the top cell moves down to a new row, which gives $5 + 2 + 1$. Each pair has one partition with an even and one with an odd number of parts, so $e(8) = o(8) = 3$. Since 8 is not of the form $j (3j \mp 1)/2$, no partition is exceptional.
:::

::: solution exr:bij-rotation-three
(a) The orbit of $\{1, 2, 5\}$ is $\{1, 2, 5\}$, $\{2, 3, 5\}$, $\{1, 3, 5\}$, with the sums $8, 10, 9$ and the remainders $2, 1, 0$. The orbit of $\{3, 4, 6\}$ is $\{3, 4, 6\}$, $\{1, 4, 6\}$, $\{2, 4, 6\}$, with the sums $13, 11, 12$ and the remainders $1, 2, 0$. (b) The good sets are $\{1, 2, 3\}$, $\{1, 2, 6\}$, $\{1, 3, 5\}$, $\{1, 5, 6\}$, $\{2, 3, 4\}$, $\{2, 4, 6\}$, $\{3, 4, 5\}$ and $\{4, 5, 6\}$.
:::

::: solution exr:bij-imo1989-small
The 8 permutations without P and their images are: $(1, 2, 3, 4) \mapsto (2, 1, 3, 4)$, $(1, 4, 3, 2) \mapsto (4, 1, 3, 2)$, $(2, 1, 4, 3) \mapsto (1, 2, 4, 3)$, $(2, 3, 4, 1) \mapsto (3, 2, 4, 1)$, $(3, 2, 1, 4) \mapsto (2, 3, 1, 4)$, $(3, 4, 1, 2) \mapsto (4, 3, 1, 2)$, $(4, 1, 2, 3) \mapsto (1, 4, 2, 3)$ and $(4, 3, 2, 1) \mapsto (3, 4, 2, 1)$. The images are different. In each, the pair at the places 2 and 3 are partners, and the pairs at the places 1, 2 and 3, 4 are not.
:::

::: solution exr:bij-ballot
(a) Write $+1$ for a vote for A and $-1$ for a vote for B. Each word with $a$ letters $+1$ and $b$ letters $-1$ comes from the same number $a! \, b!$ of orders of the votes, so the $\binom{a+b}{a}$ words are equally likely. A is strictly ahead during the whole count exactly when all the partial sums of the word are positive. By @prop:bij-good-words the probability is $\frac{a - b}{a + b} \binom{a+b}{a} / \binom{a+b}{a} = \frac{a - b}{a + b}$. (b) Of the 10 orders of $AAABB$, only $AAABB$ and $AABAB$ keep A ahead, and $2/10 = 1/5$. (c) The proof by reflection counts the bad words and subtracts them from all words. The proof by the cycle lemma counts the good words directly: each class of rotations of a word holds the same fraction of good words.
:::

::: solution exr:bij-ternary
(a) Each node except the root is one of the three children of an inner node, so the tree has $3n + 1$ nodes, and $3n + 1 - n = 2n + 1$ of them are leaves. (b) Let $x(T)$ be the preorder word of $T$. Its sum is $(2n + 1) - 2n = 1$. We show by induction that each nonempty proper beginning of $x(T)$ has a sum at most 0. For a leaf there is no such beginning. For an inner node, $x(T) = -2 \, x(L) \, x(M) \, x(R)$, and a proper beginning is $-2$, followed by $i \le 2$ complete subtree words with the sum 1 each. Then comes a proper beginning of the next subtree word, with a sum at most 0. Its sum is at most $-2 + 2 = 0$. The partial sums of the reversed word are the sums of the ends of $x(T)$, that is, $1$ minus the sums of the proper beginnings, so they are all at least 1. Conversely, let $x$ be a word with the sum 1 whose proper beginnings have sums at most 0. If $x$ starts with 1, then $x = 1$, a leaf. If it starts with $-2$, cut the rest after the first beginning with the sum 1, then after the next such piece, and the rest is the third piece. Each piece has the same property, so by induction it is the word of exactly one tree, and $x$ is the word of exactly one tree. (c) A word with $2n + 1$ letters 1 and $n$ letters $-2$ has the sum 1, and each letter is at most 1, so by @thm:bij-cycle-lemma it has exactly one good start. The pairs (word, good start) number $\binom{3n+1}{n}$. Sending a pair to the rotation of the word that begins at the good start is $(3n + 1)$ to 1 onto the good words, as in the proof of @prop:bij-good-words. So there are
$$ \frac{1}{3n + 1} \binom{3n + 1}{n} = \frac{(3n)!}{n! \, (2n + 1)!} = \frac{1}{2n + 1} \binom{3n}{n} $$
trees. For $n = 1$ this is 1, the root with three leaves. For $n = 2$ it is $\frac15 \binom{6}{2} = 3$: the second inner node is the left, the middle or the right child of the root.
:::

::: solution exr:bij-handshakes
Each pair gives one $U$, to the person who comes first, and one $D$, so the word has $n$ letters of each kind. Each $D$ comes after the $U$ of its partner, so no beginning of the word has more letters $D$ than $U$, and the word is a Dyck word. Now let persons $i < j$ be partners. The arms from $i$ to $j$ cut the table into two parts, and the people strictly between $i$ and $j$ cannot shake hands across the arm, so they pair among themselves. So the letters between $i$ and $j$ form a Dyck word, and $j$ is the letter $D$ that closes the bracket opened at $i$. So the pairs can be read from the word as matching brackets, and the map is one to one. Conversely, the matching brackets of a Dyck word give pairs that are nested or disjoint, and these never cross. So the map is a bijection, and there are $C_n$ ways. For $n = 3$ the five Dyck words give the pairings $\{12, 34, 56\}$, $\{12, 36, 45\}$, $\{14, 23, 56\}$, $\{16, 23, 45\}$ and $\{16, 25, 34\}$.
:::

::: solution exr:bij-staircase
(a) Let $\lambda_1 > \lambda_2 > \dots > \lambda_k \ge 1$, and let $\mu_i = \lambda_i - (k - i)$. Then $\mu_i - \mu_{i+1} = \lambda_i - \lambda_{i+1} - 1 \ge 0$ and $\mu_k = \lambda_k \ge 1$, so $\mu$ is a partition into exactly $k$ parts. Its sum is $n - (0 + 1 + \dots + (k - 1)) = n - \binom{k}{2}$. Adding $k - i$ back to the part $\mu_i$ gives distinct parts again, so the map is a bijection. (b) The partitions of 10 into 3 distinct parts are $7 + 2 + 1$, $6 + 3 + 1$, $5 + 4 + 1$ and $5 + 3 + 2$. They map to $5 + 1 + 1$, $4 + 2 + 1$, $3 + 3 + 1$ and $3 + 2 + 2$, the four partitions of 7 into 3 parts.
:::

::: solution exr:bij-surjection-zero
(a) For a fixed $S$ with $k$ elements there are $(n - k)^m$ maps $h$, and there are $\binom{n}{k}$ such sets $S$. (b) The map $\varphi$ does not change $h$, so the least element $x$ that is not a value of $h$ stays the same, and $\varphi$ applied twice gives the pair back. The new pair is in $X$: if $x$ goes into $S$, the map $h$ still avoids $S \cup \{x\}$, since $x$ is not a value of $h$. The size of $S$ changes by one, so the sign changes. The map is not defined, and we let it fix the pair, when every element of $[n]$ is a value of $h$. Then $S = \varnothing$, and $h$ maps $[m]$ onto $[n]$. So the fixed points are the pairs $(\varnothing, h)$ with $h$ onto $[n]$, all with the sign $+1$. (c) By @lem:bij-involution the sum is the number of maps from $[m]$ onto $[n]$. For $m < n$ there are none. For $m = n$ they are the $n!$ bijections.
:::

::: solution exr:bij-subset-sums-p
Let $g$ add 1 to each element of a subset $A$ of $\{1, \dots, p\}$, with $p + 1$ read as 1. As in the proof of @prop:bij-imo1995, $g$ changes the sum by $\lvert A \rvert$ modulo $p$. The empty set and the whole set are fixed. Their sums are $0$ and $p (p + 1)/2$, and both are divisible by $p$ since $p$ is odd. Every other set has $0 < t < p$ elements, so its orbit has $p$ sets with the sums $\sigma, \sigma + t, \dots, \sigma + (p - 1) t$, all different modulo $p$, and exactly one of them is good. So the good sets number $(2^p - 2)/p + 2$. For $p = 3$ they are $\varnothing$, $\{3\}$, $\{1, 2\}$ and $\{1, 2, 3\}$. For $p = 5$ they are $\varnothing$, $\{5\}$, $\{1, 4\}$, $\{2, 3\}$, $\{1, 4, 5\}$, $\{2, 3, 5\}$, $\{1, 2, 3, 4\}$ and $\{1, 2, 3, 4, 5\}$.
:::

::: solution exr:bij-binary-partitions
(a) A partition of an odd number into powers of 2 has a part 1, since the other parts are even. Removing one part 1 gives a partition of $2m$, and adding a part 1 undoes this. (b) The partitions of $2m$ with a part 1 match the partitions of $2m - 1$, by removing one part 1. In a partition of $2m$ with no part 1 all parts are even, and halving them gives a partition of $m$ into powers of 2. Doubling undoes this. (c) For $n = 0, 1, \dots, 10$ the values are $1, 1, 2, 2, 4, 4, 6, 6, 10, 10, 14$. The partitions of 6 are $4 + 2$, $4 + 1 + 1$, $2 + 2 + 2$, $2 + 2 + 1 + 1$, $2 + 1 + 1 + 1 + 1$ and $1 + 1 + 1 + 1 + 1 + 1$.
:::

::: solution exr:bij-compute
(a) For $n = 2$ the program finds $(N, M) = (2, 2)$, $(32, 8)$ and $(512, 32)$ for $k = 2, 4, 6$. For $n = 3$ it finds $(6, 6)$, $(240, 60)$ and $(8736, 546)$ for $k = 3, 5, 7$. Each ratio is $2^{k-n}$. (b) The counts are 8, 52 and 492, the values of the formula of @prop:bij-imo1995. (c) The counts are $1, 2, 5, 14, 42, 132, 429, 1430, 4862, 16796$ for $n = 1, \dots, 10$, the Catalan numbers.
:::

::: hint exr:bij-chung-feller
Add a letter $U$ at the end of the word, and read the result around a circle. The $2n + 1$ rotations of the circle are all different, since its sum is 1, and $n + 1$ of them end with $U$. Removing that $U$ gives $n + 1$ words with $n$ letters of each kind, one of which is the word we started from. Show that these $n + 1$ words have $0, 2, 4, \dots, 2n$ steps below the axis, one word for each number. Then each class of rotations holds exactly one word with $2j$ steps below the axis, and there are $\binom{2n+1}{n}/(2n + 1) = C_n$ classes. Check the claim on the circle of $UDDU$ followed by $U$ before you prove it.
:::

::: solution exr:bij-imo2002
Let $c_h$ be the number of blue points with the first member $h$, and $r_k$ the number of blue points with the second member $k$, for $h, k = 0, \dots, n - 1$. A type 1 set has $n$ different first members out of $n$, so it takes exactly one blue point from each column, and there are $c_0 c_1 \cdots c_{n-1}$ type 1 sets. In the same way there are $r_0 r_1 \cdots r_{n-1}$ type 2 sets. We show that the lists $c_0, \dots, c_{n-1}$ and $r_0, \dots, r_{n-1}$ are the same up to order, by induction on the number of red points.

With no red point, $c_h = n - h$ and $r_k = n - k$, and both lists are $n, n - 1, \dots, 1$. Otherwise choose a red point $(h, k)$ with $h + k$ as large as possible. No red point lies to its right in its row or above it in its column, since that point would have a larger sum. So making it blue gives a colouring with the same property, and with one red point less. In that colouring the red points of column $h$ are $(h, 0), \dots, (h, k - 1)$, and the red points of row $k$ are $(0, k), \dots, (h - 1, k)$. Column $h$ has $n - h$ points, so $c_h = n - h - k$. Row $k$ has $n - k$ points, so $r_k = n - k - h$. By induction the two lists agree up to order. Turning $(h, k)$ red again lowers $c_h$ and $r_k$ by 1 each, from the same value $n - h - k$, so the lists still agree. Hence the two products are equal [@imo2002].
:::

::: solution exr:bij-even-derangements
(a) In the first kind, $\sigma$ is $\tau$ together with the cycle $(j \, n)$, where $\tau$ is a derangement of the other $n - 2$ elements. A cycle of length 2 is odd, so $\sigma$ and $\tau$ have opposite signs. In the second kind, $\sigma$ comes from $\tau$ by putting $n$ into a cycle, which makes it one longer. A cycle of length $\ell$ has the sign $(-1)^{\ell - 1}$, so again $\sigma$ and $\tau$ have opposite signs. Each value $j$ of $\sigma(n)$ gives the two bijections, so $d_n = -(n - 1)(d_{n-1} + d_{n-2})$. (b) We have $d_1 = 0$, and $d_2 = -(0 + 1) = -1$, since the only derangement of $[2]$ is odd. If $d_{n-1} = (-1)^{n-2}(n - 2)$ and $d_{n-2} = (-1)^{n-3}(n - 3)$ for $n \ge 3$, then
$$ d_n = -(n - 1)(-1)^n \bigl( (n - 2) - (n - 3) \bigr) = (-1)^{n-1} (n - 1) . $$
(c) The three products of two cycles of length 2 are even, and the six cycles of length 4 are odd, so $d_4 = 3 - 6 = -3 = (-1)^3 \cdot 3$.
:::

::: solution exr:bij-imo1989-bonferroni
(a) A permutation that lies in exactly $t$ of the sets is counted $t - \binom{t}{2}$ times on the right. For $t = 0$ this is 0. For $t \ge 1$ it is at most 1, since $1 - t + \binom{t}{2} = (t - 1)(t - 2)/2 \ge 0$. A permutation in the union is counted once on the left, so the right side is at most the left side. (b) Glue $i$ and $i + n$ into one block, in one of 2 orders, and arrange the block with the other $2n - 2$ numbers: $\lvert A_i \rvert = 2 (2n - 1)!$. In the same way $\lvert A_i \cap A_j \rvert = 4 (2n - 2)!$. So the number of permutations with P is at least
$$ 2n (2n - 1)! - \binom{n}{2} 4 (2n - 2)! = (2n - 2)! \bigl( 2n (2n - 1) - 2n (n - 1) \bigr) = 2n^2 (2n - 2)! . $$
Half of all permutations is $(2n)!/2 = n (2n - 1) (2n - 2)! = (2n^2 - n)(2n - 2)!$, which is less.
:::

::: solution exr:bij-k-subsets-shift
(a) Let $g$ add 1 modulo $n$ to every element of a $k$-element set. Then $g$ is a bijection of these sets, and it changes the sum by $k$ modulo $n$. If $g^m(A) = A$ with $m \ge 1$, then $mk \equiv 0$ modulo $n$, and since $\gcd(k, n) = 1$, $n$ divides $m$. So each orbit has exactly $n$ sets, with the sums $\sigma, \sigma + k, \dots, \sigma + (n - 1) k$. These are all different modulo $n$, since $k$ has an inverse modulo $n$, so they take each remainder once. There are $\binom{n}{k}/n$ orbits, and each gives one set for each remainder. (b) The six 2-element subsets of $\{0, 1, 2, 3\}$ have the sums $1, 2, 3, 3, 4, 5$, with the remainders $1, 2, 3, 3, 0, 1$ modulo 4. The remainders 0 and 2 occur once, and 1 and 3 occur twice. Here $\gcd(2, 4) = 2$, and the orbit of $\{0, 2\}$ has only 2 sets.
:::

::: solution exr:bij-lamps-count
For a sequence $s = (s_1, \dots, s_k)$ of lamps in $[n]$, let $c_i$ be the number of switches of lamp $i$. The product $\prod_{i=1}^{n} \bigl( 1 - (-1)^{c_i} \bigr)$ is $2^n$ when every $c_i$ is odd, and 0 otherwise. So $2^n M$ is the sum of this product over all $n^k$ sequences. Expand the product: it is $\sum_{J \subseteq [n]} (-1)^{\lvert J \rvert} \prod_{i \in J} (-1)^{c_i}$. For a fixed $J$, let $\varepsilon(i) = -1$ for $i \in J$ and $\varepsilon(i) = 1$ otherwise. Then $\prod_{i \in J} (-1)^{c_i} = \varepsilon(s_1) \cdots \varepsilon(s_k)$, and the sum of this over all sequences is $\bigl( \sum_{i=1}^{n} \varepsilon(i) \bigr)^k = (n - 2 \lvert J \rvert)^k$. Group the sets $J$ by their size $j$ to get the formula. For $n = 2$, $k = 4$ it gives $\frac14 (16 - 0 + 16) = 8$, and for $n = 3$, $k = 5$ it gives $\frac18 (243 - 3 - 3 + 243) = 60$.
:::
