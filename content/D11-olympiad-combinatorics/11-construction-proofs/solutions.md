---
title: Solutions
---

## Check yourself

::: answer chk:cons-bound-and-example
1. Each block of @ex:cons-kings holds at most one king. There are 16 blocks and 16 kings, so no block is empty, and each block holds exactly one king.
2. For $n = 9$ we get $\lfloor \sqrt{8} \rfloor = 2$, for $n = 10$ we get 3, and for $n = 17$ we get 4.
3. Row 0 is $0 \cdot 2 + 0$, so its rook is in column 0. Rows 1, 2 and 3 have their rooks in columns 2, 1 and 3. Rows 0 and 1 hold rooks in the columns 0 and 2, rows 1 and 2 in 2 and 1, and rows 2 and 3 in 1 and 3. Each of these pairs meets each of the column pairs $\{0, 1\}$, $\{1, 2\}$ and $\{2, 3\}$.
4. The blocks of columns are the columns 2 to $k^2 + 1$, next to column 1. They exist only when $k^2 + 1 \le n$.
:::

::: answer chk:cons-induction
1. The code $G_4$ is $0000$, $0001$, $0011$, $0010$, $0110$, $0111$, $0101$, $0100$, $1100$, $1101$, $1111$, $1110$, $1010$, $1011$, $1001$, $1000$. The first and last words differ only in the first place.
2. The list $G_3$ starts $000$, $001$, $011$, $010$, $110$, so $110$ is in place 4.
3. The vertices are the words $0$ and $1$. The four arrows are $00$, a loop at $0$, then $01$ from $0$ to $1$, then $10$ from $1$ to $0$, and $11$, a loop at $1$.
4. The windows of $0011$, read round the circle, are $00$, $01$, $11$, $10$. The windows of $0101$ are $01$, $10$, $01$, $10$, and $00$ is missing.
5. At a stop at $w \ne v$ the walk has used one more arrow into $w$ than out of it. The in-degree equals the out-degree, so an unused arrow still leaves $w$, and the walk does not stop there.
:::

::: answer chk:cons-greedy
1. $\frac{3}{7} = \frac{1}{3} + \frac{1}{11} + \frac{1}{231}$. After $\frac{1}{3}$ the rest is $\frac{2}{21}$, and after $\frac{1}{11}$ the rest is $\frac{1}{231}$.
2. For $n = 1$ the inequality $\frac{1}{n} \le \frac{p}{q}$ would say $p \ge q$. But $p < q$.
3. The amount 6. Greedy pays $4 + 1 + 1$, but $3 + 3$ uses two coins. For the amounts 1 to 5 the greedy payments $1$, $1 + 1$, $3$, $4$, $4 + 1$ are best.
4. Number the vertices $v_1, \dots, v_6$ round the cycle. Choose $v_1$: this deletes $v_6, v_1, v_2$ and leaves the path $v_3 v_4 v_5$. Choosing $v_4$ next gives a set of size 2, and choosing $v_3$ and then $v_5$ gives a set of size 3. The bound promises $6/3 = 2$.
:::

::: answer chk:cons-algorithms
1. Give a coin in $B_j$ the weight $2^{6-j}$. A type 1 move takes away the weight $2^{6-j}$ and adds $2 \cdot 2^{5-j}$, so the total weight does not change. It starts at $32 + 16 + 8 + 4 + 2 + 1 = 63$, and each coin in $B_6$ has weight 1.
2. $(2, 0, 0) \to (1, 2, 0) \to (1, 1, 2) \to (1, 0, 4) \to (0, 4, 0)$. The last step is the type 2 move on the first box.
3. The sum 100 leaves the remainder 1 when divided by 3. So it names the boxes of the remainders 0 and 1, and the third box is the box of remainder 2.
4. The card $z$ is in $Z$, and @lem:cons-change puts $z - 1$ in $Y$ and $z + 1$ in $X$.
:::

::: answer chk:cons-sharp
1. Row $12 = 2^3 + 4$, so its red circle is in place $2 \cdot 4 + 1 = 9$.
2. The number $k$ must work for every triangle. One triangle in which no path has more than $\lfloor \log_2 n \rfloor + 1$ red circles shows that a larger $k$ fails. The other inequality is a statement about every triangle, and one example cannot prove it.
3. $S_1 = 1$. Row 2 has the numbers $2, 1$, so $S_2 = 3$. Row 3 has the numbers $2, 2, 2$, so $S_3 = 6$. The bound gives $1$, $1 \cdot 2 + 0 + 1 = 3$ and $1 \cdot 3 + 2 + 1 = 6$, so it holds with equality.
4. When Amy places the first red stone in a cycle, Ben takes the opposite site. The other two sites of the cycle are at distance $\sqrt{5}$ from the red stone, so Amy may never use them.
:::

## Exercises

::: solution exr:cons-kings-seven
The answer is 16. Put kings on the cells $(r, c)$ with $r$ and $c$ in $\{1, 3, 5, 7\}$. Two of these cells differ by at least 2 in a row or a column, so no two kings attack. For the bound, cut the board into nine $2 \times 2$ blocks on the rows and columns 1 to 6, three $1 \times 2$ pieces in column 7, three $2 \times 1$ pieces in row 7, and the single cell $(7, 7)$. These are 16 pieces. Any two cells of a piece touch, so each piece holds at most one king.
:::

::: solution exr:cons-rooks-small
(a) Number the rows and columns from 1. Put the rooks of the rows 1 to 6 in the columns 1, 3, 5, 2, 4, 6. Three consecutive rows hold the columns $\{1, 3, 5\}$, $\{3, 5, 2\}$, $\{5, 2, 4\}$ or $\{2, 4, 6\}$. Each of these sets meets each of the column blocks $\{1, 2, 3\}$, $\{2, 3, 4\}$, $\{3, 4, 5\}$ and $\{4, 5, 6\}$.

(b) Three consecutive rows hold three rooks, in three different columns. A block of three columns leaves only two other columns, so one of the three rooks is in the block.

For $n = 6$ and $n = 5$, @prop:cons-rooks gives $k = \lfloor \sqrt{5} \rfloor = 2$ and $k = \lfloor \sqrt{4} \rfloor = 2$. So some placement has no empty $3 \times 3$ square, as in both parts.
:::

::: solution exr:cons-gray-four
The code $G_4$ is in the answer to @chk:cons-induction. For $t = 0, 1, \dots, 14$ the bit that changes is in the places

$$
0, 1, 0, 2, 0, 1, 0, 3, 0, 1, 0, 2, 0, 1, 0.
$$

The numbers $t + 1 = 1, 2, \dots, 15$ end with exactly as many zeros in binary: for example $8 = 1000_2$ ends with 3 zeros, and the step from $0100$ to $1100$ changes the bit in place 3.
:::

::: solution exr:cons-de-bruijn-small
The windows of $0011$ are $00$, $01$, $11$, $10$. The windows of the second sequence, read round the circle, are $0000$, $0001$, $0010$, $0100$, $1001$, $0011$, $0110$, $1101$, $1010$, $0101$, $1011$, $0111$, $1111$, $1110$, $1100$ and $1000$. These are the 16 words of length 4, each once.
:::

::: solution exr:cons-egyptian-run
$\frac{3}{7} = \frac{1}{3} + \frac{1}{11} + \frac{1}{231}$, as in @chk:cons-greedy. For $\frac{5}{6}$, the first step takes $\frac{1}{2}$ and leaves $\frac{1}{3}$, so $\frac{5}{6} = \frac{1}{2} + \frac{1}{3}$. For $\frac{2}{9}$, the first step takes $\frac{1}{5}$, since $\frac{1}{5} \le \frac{2}{9} < \frac{1}{4}$, and leaves $\frac{10 - 9}{45} = \frac{1}{45}$. So $\frac{2}{9} = \frac{1}{5} + \frac{1}{45}$. The checks: $\frac{77 + 21 + 1}{231} = \frac{99}{231} = \frac{3}{7}$, $\frac{3 + 2}{6} = \frac{5}{6}$ and $\frac{9 + 1}{45} = \frac{2}{9}$.
:::

::: solution exr:cons-coins-seven
The amount is 14. Greedy pays $10 + 1 + 1 + 1 + 1$ with five coins, and $7 + 7$ uses two. For smaller amounts $a$ greedy is best. If $a < 7$, only coins of 1 fit. If $7 \le a \le 9$, a payment uses at most one coin of 7, and greedy uses one, so it is best. If $10 \le a \le 13$, greedy uses $a - 9$ coins. A payment without the coin of 10 uses at most one coin of 7 and so at least $1 + (a - 7) = a - 6$ coins, which is more.
:::

::: solution exr:cons-gray-formula
Write $g(t) = t \oplus \lfloor t/2 \rfloor$. We use induction on $d$. For $d = 1$, $g(0) = 0$ and $g(1) = 1$, which is $G_1$. Assume the claim for $G_d$. For $t < 2^d$, place $t$ of $G_{d+1}$ holds a 0 followed by place $t$ of $G_d$, and $g(t)$ has the bit $0$ in place $d$. So the claim holds there.

Now let $t = 2^d + s$ with $0 \le s < 2^d$. By the reflection, place $t$ of $G_{d+1}$ holds a 1 followed by place $2^d - 1 - s$ of $G_d$. Write $\bar s = 2^d - 1 - s$, so $\bar s = s \oplus (2^d - 1)$ is $s$ with its $d$ bits changed. The number $g(t)$ has the bit 1 in place $d$. Its lower $d$ bits are $s \oplus (2^{d-1} + \lfloor s/2 \rfloor)$, because the top bit of $t$ moves into place $d - 1$ of $\lfloor t/2 \rfloor$. By induction the word that we need is

$$
g(\bar s) = \bar s \oplus \lfloor \bar s / 2 \rfloor = s \oplus (2^d - 1) \oplus \lfloor s/2 \rfloor \oplus (2^{d-1} - 1) = s \oplus \lfloor s/2 \rfloor \oplus 2^{d-1}.
$$

This equals the lower $d$ bits of $g(t)$.
:::

::: solution exr:cons-de-bruijn-letters
For $k = 1$ the sequence $0, 1, \dots, q - 1$ works. For $k \ge 2$, build a graph as $D_k$: the vertices are the $q^{k-1}$ words of length $k - 1$, and each word $x_1 \dots x_k$ is an arrow from $x_1 \dots x_{k-1}$ to $x_2 \dots x_k$. Each vertex $w$ has the $q$ arrows $wa$ out and the $q$ arrows $aw$ in. The graph is connected, since a walk can add the letters of any target word one at a time. By @lem:cons-directed-euler it has an Eulerian circuit, with $q^k$ arrows. The last letters of its arrows form the sequence, as in the proof of @thm:cons-de-bruijn. For $q = 3$ and $k = 2$, the sequence $001021122$ has the windows $00$, $01$, $10$, $02$, $21$, $11$, $12$, $22$, $20$.
:::

::: solution exr:cons-de-bruijn-three
Let the sequence be $x_1 \dots x_8$ with $x_1 x_2 x_3 = 000$. If $x_4 = 0$, the window $000$ appears twice, and if $x_8 = 0$, the window $x_8 x_1 x_2$ is $000$ again. So the sequence is $0001abc1$, with the windows $000$, $001$, $01a$, $1ab$, $abc$, $bc1$, $c10$, $100$. The word $111$ must be a window. It can be $1ab$ with $a = b = 1$, or $abc$, or $bc1$ with $b = c = 1$.

If $a = b = 1$, then $c = 1$ makes $111$ appear twice, and $c = 0$ gives $00011101$, which works. If $abc = 111$, then $1ab = 111$ as well. If $b = c = 1$ and $a = 0$, we get $00010111$, which works. So there are exactly two.
:::

::: solution exr:cons-egyptian-split
(a) $\frac{1}{n + 1} + \frac{1}{n(n + 1)} = \frac{n + 1}{n(n + 1)} = \frac{1}{n}$.

(b) For $k = 3$, $1 = \frac{1}{2} + \frac{1}{3} + \frac{1}{6}$. Given $k$ different denominators with the sum 1, let $d$ be the largest, and replace $\frac{1}{d}$ by $\frac{1}{d + 1} + \frac{1}{d(d + 1)}$. As $d \ge 2$, the new denominators are larger than $d$ and different from each other. So we get $k + 1$ different denominators, and induction on $k$ finishes the proof.

(c) Let $1 = \frac{1}{a} + \frac{1}{b}$ with $a < b$. Then $\frac{1}{a} > \frac{1}{2}$, so $a = 1$, and then $\frac{1}{b} = 0$, which is impossible.
:::

::: solution exr:cons-boxes-finite
Write the state as the list $(b_1, \dots, b_6)$ of natural numbers. A type 1 move on $B_j$ lowers $b_j$ by 1 and changes only $b_{j+1}$, which comes later. A type 2 move on $B_k$ lowers $b_k$ by 1 and changes only $b_{k+1}$ and $b_{k+2}$. In both cases the first place where the lists differ is the place of the chosen box, and the new list is smaller there. So every move lowers the state in the order of @def:mono-lex. By @thm:mono-lex-wellfounded there is no infinite falling chain, so every sequence of moves is finite.
:::

::: solution exr:cons-knights
The answer is 32. A knight move goes from a light square to a dark square, so the 32 knights on the light squares do not attack each other. For the bound, cut the board into eight pieces of 2 rows and 4 columns. In a piece with the cells $(r, c)$, $r \in \{1, 2\}$, $c \in \{1, 2, 3, 4\}$, the pairs

$$
(1, 1)\text{ and }(2, 3), \quad (1, 2)\text{ and }(2, 4), \quad (1, 3)\text{ and }(2, 1), \quad (1, 4)\text{ and }(2, 2)
$$

are knight moves apart. Each pair holds at most one knight, so each piece holds at most 4, and the board at most 32.
:::

::: solution exr:cons-stones-small
The answer is $4m^2$. The proof of @prop:cons-stones works with the numbers changed. There are $8m^2$ sites with $x + y$ even. Before her $i$th turn the players have placed $2(i - 1)$ stones, which is less than $8m^2$ for $i \le 4m^2$, so Amy places at least $4m^2$ stones. The board splits into $m^2$ blocks of 4 by 4 sites, and so into $4m^2$ cycles. With Ben's strategy, each cycle gets at most one red stone.
:::

::: solution exr:cons-japanese-four
(a) The red circles are in the places 1, 1, 3, 1 of the rows 1 to 4. A path is given by its places, which start at 1 and go up by 0 or 1. The paths $1111$, $1112$, $1122$, $1123$, $1222$, $1223$, $1233$, $1234$ have 3, 2, 2, 2, 1, 1, 2, 2 red circles. So the best path has 3.

(b) $S_1 = M_1 = 1$. Then $S_2 \ge 1 + 1 + 1 = 3$, and $M_2 \ge 3/2$, so $M_2 \ge 2$. Then $S_3 \ge 3 + 2 + 1 = 6$ and $M_3 \ge 2$. Then $S_4 \ge 6 + 2 + 1 = 9$ and $M_4 \ge 9/4$, so $M_4 \ge 3$. So every triangle with 4 rows has a path with 3 red circles, and the answer for $n = 4$ is $3 = \lfloor \log_2 4 \rfloor + 1$.
:::

::: solution exr:cons-coins-best
Take a payment of the amount $a$ with the fewest coins. It has at most one coin of 1, since $1 + 1$ can become $2$. It has at most two coins of 2, since $2 + 2 + 2$ can become $5 + 1$. It does not have $2 + 2 + 1$, which can become $5$. It has at most one coin of 5, since $5 + 5$ can become $10$. Each change uses fewer coins. So the coins below 10 have the value at most $5 + 2 + 2 = 9$.

So the payment uses $\lfloor a/10 \rfloor$ coins of 10, as greedy does. Let $r < 10$ be the rest. The coins 1 and 2 give at most $2 + 2 = 4$, so the payment uses a coin of 5 exactly when $r \ge 5$, as greedy does. The rest $r' \le 4$ is paid with at most two coins of 2 and at most one of 1, not $2 + 2 + 1$. So $r' = 4$ is $2 + 2$, $r' = 3$ is $2 + 1$, $r' = 2$ is $2$, and $r' = 1$ is $1$. This is the greedy payment again. So greedy is best.
:::

::: solution exr:cons-egyptian-code
There are 773 such fractions. Their greedy expansions have from 1 to 6 terms, and 7 fractions need 6 terms: $\frac{27}{29}$, $\frac{30}{31}$, $\frac{33}{41}$, $\frac{34}{41}$, $\frac{36}{41}$, $\frac{35}{47}$ and $\frac{39}{47}$. The largest last denominator comes from

$$
\frac{35}{47} = \frac{1}{2} + \frac{1}{5} + \frac{1}{23} + \frac{1}{832} + \frac{1}{1498987} + \frac{1}{6740884579520}.
$$

The last denominator has 13 digits, so a program needs integers larger than 64 bits for longer runs, as `Egyptian` uses.
:::

::: hint exr:cons-fleas
The answer is $k \ge \frac{1}{N - 1}$. If $k \ge \frac{1}{N - 1}$, let the leftmost point always jump over the rightmost one. Each new gap between neighbours is $k$ times the sum of the $N - 1$ gaps before it, so it is at least their mean. After $N - 1$ moves all gaps are positive, and from then on no gap is less than the least of them. If $k < \frac{1}{N - 1}$, let $M$ be the largest position, $S$ the sum of the positions, $D = NM - S$ and $c = \frac{1}{k} - (N - 1) > 0$. Show that a jump that moves $M$ up by $\delta$ lowers $D$ by at least $c\delta$, and a jump that leaves $M$ lowers $D$. So $M + D/c$ never grows, and $M$ stays below the first value of $M + D/c$.
:::

::: hint exr:cons-caro-wei
Change the greedy rule of @ex:cons-independent: choose a vertex $v$ of least degree, and delete it with its neighbours. Each deleted vertex $u$ has $d(u) \ge d(v)$, so the deleted vertices add at most $(d(v) + 1) \cdot \frac{1}{d(v) + 1} = 1$ to the sum. Deleting vertices does not raise the degrees of the others, so the sum for the graph that remains is at least the old sum minus 1. Use strong induction on the number of vertices. For the comparison, use $d(v) \le \Delta$, and look at a star with $n$ vertices.
:::

::: hint exr:cons-line-graph
Read the windows $w_1, w_2, \dots, w_{2^k}$ of a sequence in order, starting with $w_1 = 0 \dots 0$. Two windows in a row overlap in $k - 1$ letters, so the word of length $k + 1$ that they cover is an arrow of $D_{k+1}$ from $w_i$ to $w_{i+1}$, and also from $w_{2^k}$ to $w_1$. For the converse, start a Hamiltonian cycle at the vertex $0 \dots 0$ and write down the first letter of each vertex. By @exr:cons-de-bruijn-three, $D_4$ has 2 Hamiltonian cycles.
:::

::: hint exr:cons-prefer-one
By the rule, no word appears twice. First show that the run stops only when its last $k - 1$ letters are zeros. If the last $k - 1$ letters form a word $u$ that is not all zeros, then $u$ does not occur at the start, so each occurrence of $u$ is preceded by a letter. Count the occurrences of $u$ and the words $0u$, $1u$, $u0$, $u1$. Next, the rule adds $u0$ only when $u1$ has appeared. So if a word $xu$ is missing and $u$ is not all zeros, then $u0$ is missing too: count again. Repeat this step until the missing word is $10 \dots 0$. At the end of the run, the word $0 \dots 0$ of length $k - 1$ occurs three times, once at the start, so $10 \dots 0$ has appeared.
:::
