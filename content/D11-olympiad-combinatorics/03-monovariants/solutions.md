---
title: Solutions
---

## Check yourself

::: answer chk:mono-one-way
1. Row 2 has sum $-2$; changing it gives the rows $-1, 2$ and $-3, 5$, with total 3. Now column 1 has sum $-4$; changing it gives the rows $1, 2$ and $3, 5$, with total 11. The totals are $-1$, $3$ and $11$, and the process stops.
2. The sum of the numbers is an invariant, since $a + b$ leaves and $a + b$ arrives. The count of numbers on the board falls by 1 at each move, so it is a strict monovariant.
3. A strict monovariant has $f(t) \ne f(s)$ for every move from $s$ to $t$, and an invariant has $f(t) = f(s)$. Both cannot hold for the same move.
:::

::: answer chk:mono-must-stop
1. The states are $1, 1, 1, 1, -3$, then $-2, 1, 1, -2, 3$, then $2, -1, 1, -2, 1$, then $1, 1, 0, -2, 1$, then $1, 1, -2, 2, -1$, then $1, -1, 2, 0, -1$, then $0, 1, 1, 0, -1$, then $-1, 1, 1, -1, 1$, then $1, 0, 1, -1, 0$, then $1, 0, 0, 1, -1$, then $0, 0, 0, 0, 1$. That is 10 steps. The sum is $S = 1$, and $f$ falls from 32 to 2.
2. The states are the positive real numbers, and a move takes $x$ to $x/2$. The function $f(x) = x$ falls strictly at every move, and the process never stops.
3. The number of piles grows by 1 at each move, and it is at most $n$. So the process stops, by @thm:mono-stops applied to $n$ minus the number of piles. It stops only when every pile has one stone, that is, with $n$ piles, so it always takes exactly $n - 1$ moves.
:::

::: answer chk:mono-weights
1. For row 1, put one soldier below another, and let the lower one jump up. For row 2, use the squares in the columns $-1$, $0$, $1$ of the top row below the line, and the square below column $-1$. The soldier below jumps up over its neighbour into row 1. The soldier in column 1 jumps left over column 0 into column $-1$ of the top row. That soldier jumps up over the soldier in row 1 and lands in row 2.
2. The top row below the line now starts at distance 1, so the half plane weighs $x \cdot \frac{1 + x}{(1 - x)^2} = x \cdot x^{-1} \cdot x^{-4} = x^{-4} \approx 6.85$. This is more than 1, so a finite army can weigh more than 1, and the proof gives no contradiction.
3. The weight $x^2 + x^1$ leaves and $x^0 = 1$ arrives, and $x^2 + x = 1$. So $W$ does not change.
:::

::: answer chk:mono-lex
1. $(0, 9, 9) < (1, 4, 9) < (1, 5, 0) < (1, 5, 2)$.
2. For 5 moves, replace the ball with label 3 by four balls with label 1, and remove them one at a time. For 101 moves, put in 100 balls with label 1 instead.
3. Every move lowers the pair in the lexicographic order, so every run stops by @thm:mono-lex-wellfounded. There is no bound: from $(1, 0)$ go to $(0, N)$, and then $N$ more moves are possible, for any $N$.
:::

::: answer chk:mono-how-long
1. From THH: THH, TTH, HTH, HHH, HHT, HTT, TTT, which is 6 steps. With $C' = \mathrm{TH}$, the row $\overline{C'}$ is TH again, and $L(\mathrm{TH}) = 3$ by the run TH, HH, HT, TT, so the formula gives $3 + 3 = 6$. From HTHT: HTHT, HHHT, HHTT, HTTT, TTTT, which is 4 steps.
2. $\operatorname{inv}(p) = 6 = \binom42$ means that every pair of places is an inversion, so the numbers fall from left to right, and the row is $4, 3, 2, 1$.
3. $E_1 = \frac12$ and $E_2 = E_1 + 1 = \frac32$. The starts TT, TH, HT, HH take 0, 3, 1 and 2 steps, with average $\frac64 = \frac32$.
:::

::: answer chk:mono-where-it-ends
1. ABABBABA, BBABAABA, AABBABBA, AAABBBBA, BBBBAAAA, with 7, 6, 5, 3 and 2 blocks.
2. AABBAABB becomes BBAABBAA and then AABBAABB again. With $n = 5$ and $k = 9$: AAABBBAABB, BBAAABBBAA, AABBAAABBB, BBBAABBAAA, and then AAABBBAABB again.
3. The block $X$ leaves, and its two neighbours join, so $c$ falls by 2. At the front, $X$ either joins the first block or stays as a new block, so $c$ then falls by 0 more or rises by 1. In all, $c$ falls by 2 or by 1. One block can join only one other block at the front, so $c$ never falls by 3.
:::

## Exercises

::: solution exr:mono-ht
Count the pairs of places $i < j$ with an H at $i$ and a T at $j$. A move at the places $i$ and $i + 1$ removes the pair $(i, i + 1)$. For any other place $k$, the pairs that join $k$ to $i$ and to $i + 1$ exchange their coins, so their count does not change. So every move lowers the count by exactly 1. The process stops when no H stands directly before a T, that is, when the row is all T followed by all H, and then the count is 0. So every run takes exactly the starting count of moves.
:::

::: solution exr:mono-signs-run
Row 2 has sum $-1$; changing it gives total 1. Then column 2 has sum $-2$; changing it gives the rows $2, 3, 1$ and $1, -1, -1$, with total 5. Then row 2 has sum $-1$; changing it gives the rows $2, 3, 1$ and $-1, 1, 1$, with total 7, row sums 6 and 1 and column sums 1, 4 and 2. The totals are $-1, 1, 5, 7$. Here $A = 9$ and $T_0 = -1$, so the bound is 5 moves, and the process takes 3.
:::

::: solution exr:mono-pentagon-run
The states are $-1, 0, 0, 2, 0$, then $1, -1, 0, 2, -1$, then $0, 1, -1, 2, -1$, then $0, 0, 1, 1, -1$, then $-1, 0, 1, 0, 1$, then $1, -1, 1, 0, 0$, then $0, 1, 0, 0, 0$. The values of $f$ are 14, 12, 10, 8, 6, 4 and 2. Here $S = 1$ and every step acts at $y = -1$, so each step lowers $f$ by $2 \cdot 1 \cdot 1 = 2$, as the values show.
:::

::: solution exr:mono-bag-which
The number of balls can rise: one ball with label 3 can become ten balls with label 2. So can the sum of the labels. The count $c_3$ never rises, but it stays the same when a ball with label 2 or 1 leaves, so it does not fall at every move. The list $(c_3, c_2, c_1)$ falls at every move in the lexicographic order, as Section 4 shows.
:::

::: solution exr:mono-conway-rows
For a target in row $r$, the square of the top row below the line in the column of $T$ has distance $r$, and the computation of Section 3 gives the weight $x^r (1 + x)/(1 - x)^2 = x^r \cdot x^{-1} \cdot x^{-4} = x^{r - 5}$. For the rows 4, 3, 2 and 1 this is $x^{-1} \approx 1.618$, $x^{-2} \approx 2.618$, $x^{-3} \approx 4.236$ and $x^{-4} \approx 6.854$. Each is more than 1, so a large finite army can weigh at least 1, and the monovariant gives no contradiction. Indeed, armies of 20, 8, 4 and 2 soldiers reach these rows.
:::

::: solution exr:mono-parliament
Split the members into two houses in any way, and let $E$ be the number of pairs of enemies in the same house. If some member has at least two enemies in the same house, that member has at most one enemy in the other house. Move the member to the other house. The pairs of enemies that contain this member go from at least 2 in the same house to at most 1, and no other pair changes. So $E$ falls by at least 1. Since $E$ is a natural number, by @thm:mono-stops this can happen only finitely often. When it stops, every member has at most one enemy in the same house.
:::

::: solution exr:mono-sort-any
Let $a$ be at place $i$ and $b$ at place $j$, with $i < j$ and $a > b$. The pair $(i, j)$ is an inversion before the swap and not after. For a place $k$ outside the range from $i$ to $j$, the pairs that join $k$ to $i$ and to $j$ exchange their values, so they give the same count. For a place $k$ between $i$ and $j$ with value $v$: if $v > a$ or $v < b$, the pairs $(i, k)$ and $(k, j)$ give one inversion before and one after. If $b < v < a$, they give two inversions before and none after. So the number of inversions falls by 1 plus twice the number of values between $b$ and $a$ in between, at least 1. By @thm:mono-stops the process stops.
:::

::: solution exr:mono-gcd-lcm
Let $g = \gcd(a, b)$ and $l = \operatorname{lcm}(a, b)$, so that $gl = ab$. Neither number divides the other, so $g < a$ and $g < b$. Then
$$ (a - g)(b - g) = ab - g(a + b) + g^2 = g(l + g - a - b) > 0 , $$
so $g + l > a + b$, and the sum of the numbers on the board rises by at least 1 at each move. Let $M$ be the least common multiple of the numbers at the start. Every number at the start divides $M$, and if $a$ and $b$ divide $M$, so do their gcd and their lcm. So every number on the board always divides $M$. The count $N$ of numbers on the board does not change, so the sum is at most $NM$. An integer that rises at every step and stays at most $NM$ can rise only finitely often, so the process stops.
:::

::: solution exr:mono-lex-words
In a falling chain the lengths never rise, so all words of the chain have at most the length $\ell$ of the first word. There are only $2 + 4 + \dots + 2^\ell$ words of length 1 to $\ell$, and the words of a falling chain are all different, so the chain is finite. The move "replace some ba by ab" keeps the length, and the first place where the two words differ is the place of the old b, which becomes a. So the word falls in the order, and the process stops.
:::

::: solution exr:mono-oslo-small
The rows are AABB, ABAB, ABBA, BAAB, BABA and BBAA, and the goal is AABB or BBAA. For $k = 1$, the row ABAB never changes, since its first coin is a block by itself; so $k = 1$ fails. For $k = 2$ every row works: ABAB goes to BAAB and then AABB, ABBA to BBAA, BAAB to AABB, and BABA to ABBA and then BBAA. For $k = 3$ every row works in one move. For $k = 4$, ABAB goes to BABA and back for ever, so $k = 4$ fails. So the good values are $k = 2$ and $k = 3$, which are the values with $n \le k \le \lceil 3n/2 \rceil = 3$ in @prop:mono-oslo.
:::

::: solution exr:mono-process-code
For each $n$, loop over the $2^n$ starts as `Total` does, and keep the largest value of `Steps` and the starts that reach it. The program finds the largest value $n(n + 1)/2$, reached by one start: H, TH, THH, TTHH, TTHHH, TTTHHH, and so on, with $\lfloor n/2 \rfloor$ tails followed by $\lceil n/2 \rceil$ heads. For the pentagon, the longest run with entries from $-4$ to $4$, always at the first negative number, takes 36 steps. Twenty starts give it, among them $4, 4, 1, -4, -4$, which has $S = 1$ and $f = 226$, so the bound of @prop:mono-pentagon is 113 steps.
:::

::: solution exr:mono-lean
Take the relation `fun t s => step s t`, which says that $t$ comes after $s$. It is contained in the relation `fun t s => f t < f s`, which is well-founded as the inverse image of the order of ℕ under `f`; Mathlib gives this as `InvImage.wf f wellFounded_lt`, and `Subrelation.wf` passes it to the smaller relation. An infinite run `s` gives a sequence with each term related to the one before, and `WellFounded.not_rel_apply_succ` says that a well-founded relation has no such sequence. For pairs, the instance `Prod.Lex.instWellFounded` in `Mathlib/Order/RelClasses.lean` says that the lexicographic order of two well-founded relations is well-founded.
:::

::: solution exr:mono-ngon
Number the vertices modulo $m$ and let the step act at vertex 0, with $x_0 = y$. It adds $y$ at the vertices $-1$ and $1$, and replaces $y$ by $-y$. Sort the arcs.

- An arc that contains none of the vertices $-1$, $0$, $1$, or all three of them, keeps its sum, since $y - 2y + y = 0$.
- The arc $\{0\}$ has sum $y$ before and $-y$ after, with the same absolute value.
- For $1 \le j \le m - 2$, the arc from 0 to $j$ and the arc from 1 to $j$ exchange their sums. Before, they are $y + R$ and $R$ for the sum $R$ of the vertices 1 to $j$; after, they are $-y + (R + y) = R$ and $R + y$.
- In the same way, the arcs that end at 0 and contain $-1$ exchange their sums with the same arcs without the vertex 0.
- The arc of all vertices except 0 contains both $-1$ and $1$ and not 0, so its sum goes from $S - y$ to $S - y + 2y = S + y$.

Every arc is in exactly one of these groups, so the absolute values are the same before and after, except that $\lvert S - y \rvert = S - y$ becomes $\lvert S + y \rvert$. So $g$ falls by $(S - y) - \lvert S + y \rvert$. If $S + y \ge 0$ this is $-2y \ge 2$, and if $S + y < 0$ it is $2S \ge 2$. Since $g$ is a natural number, the process stops by @thm:mono-stops.
:::

::: solution exr:mono-ducci
After the first step all four numbers are at least 0. For $a, b \ge 0$ we have $\lvert a - b \rvert \le \max(a, b)$, so from then on the largest number $M$ never rises.

Modulo 2, $\lvert a - b \rvert \equiv a + b$. So, modulo 2, one step takes $(a, b, c, d)$ to $(a + b, b + c, c + d, d + a)$. Two steps give $(a + c, b + d, a + c, b + d)$, three steps give four copies of $a + b + c + d$, and four steps give four copies of $2(a + b + c + d) \equiv 0$. So after four steps all numbers are even.

If all four numbers are even, say $2a', 2b', 2c', 2d'$, the steps from them are twice the steps from $a', b', c', d'$. Applying the last paragraph to the halves, after four more steps all numbers are divisible by 4, and after $4j$ steps they are all divisible by $2^j$. Once $2^j > M$, numbers between 0 and $M$ that are divisible by $2^j$ are all 0.
:::

::: solution exr:mono-bath-max
Let $M_n$ be the largest value of $L$ for $n$ coins. By @prop:mono-bath, a start ending in T has $L(C'\mathrm{T}) = L(C') \le M_{n-1}$, and a start ending in H has $L(C'\mathrm{H}) = L(\overline{C'}) + n \le M_{n-1} + n$. As $C'$ runs over all rows, so does $\overline{C'}$, so equality holds for some $C'$. Hence $M_n = M_{n-1} + n$, and with $M_1 = 1$ we get $M_n = n(n + 1)/2$.

Assume that one start $U_{n-1}$ reaches $M_{n-1}$. A start ending in T gives at most $M_{n-1} < M_n$. A start $C'\mathrm{H}$ reaches $M_n$ exactly when $\overline{C'} = U_{n-1}$, that is, when $C' = \overline{U_{n-1}}$. So $U_n = \overline{U_{n-1}}\,\mathrm{H}$ is the only start that reaches $M_n$. From $U_1 = \mathrm{H}$ we get TH, THH, TTHH, then $U_5 = \mathrm{TTHHH}$ and $U_6 = \mathrm{TTTHHH}$.
:::

::: solution exr:mono-signs-real
The total still rises at every move, but by an amount that may be tiny, so we argue in another way. A move changes signs only, so every entry is always $\pm$ its value at the start. A table of $mn$ entries therefore has at most $2^{mn}$ states. The total $T$ rises strictly at each move, so no state comes twice, and the process stops after fewer than $2^{mn}$ moves. When it stops, no row and no column has a negative sum. The final table is the start with the signs of some rows and columns changed, which proves the second claim.
:::

::: hint exr:mono-bulgarian
Sort the piles from the largest down, and draw pile $i$ as a column of cards at heights $1, 2, \dots$. Give a card at pile $i$ and height $j$ the energy $i + j$. Before sorting, a move puts the new pile first and shifts the other piles one place to the right; show that every card keeps its energy. Sorting can only lower the total energy, so the energy is a monovariant that settles down. When it no longer changes, no sorting moves cards, and the cards with the same $i + j$ turn round their diagonal like a wheel. Show that with $n = 1 + 2 + \dots + k$ the full diagonals must be filled, which is the partition $k, k - 1, \dots, 1$.
:::
