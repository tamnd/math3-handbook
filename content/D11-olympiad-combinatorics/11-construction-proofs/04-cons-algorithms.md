---
title: Algorithms that prove existence
---

To show that an object exists, we can describe a procedure that builds it and prove that the procedure works. The proof has the two parts of every algorithm. Each step must be allowed, and the procedure must end at the object that we want. Large numbers are no obstacle: the procedure only has to exist, and nobody has to run it.

## Six boxes of coins

::: proposition prop:cons-boxes (IMO 2010, Problem 5)
In each of six boxes $B_1, B_2, B_3, B_4, B_5, B_6$ there is initially one coin. There are two types of operation allowed:

- Type 1: Choose a nonempty box $B_j$ with $1 \le j \le 5$. Remove one coin from $B_j$ and add two coins to $B_{j+1}$.
- Type 2: Choose a nonempty box $B_k$ with $1 \le k \le 4$. Remove one coin from $B_k$ and exchange the contents of (possibly empty) boxes $B_{k+1}$ and $B_{k+2}$.

Determine whether there is a finite sequence of such operations that results in boxes $B_1, B_2, B_3, B_4, B_5$ being empty and box $B_6$ containing exactly $2010^{2010^{2010}}$ coins. (Note that $a^{b^c} = a^{(b^c)}$.)

This is Problem 5 of the olympiad held in Astana [@imo2010]. The answer is yes.
:::

Write $A = 2010^{2010^{2010}}$, and write a state as the list of the numbers of coins in the boxes. A type 1 move doubles a coin and moves it one box to the right. A type 2 move spends a coin to swap two boxes. With only type 1 moves, the six coins give at most $2^5 + 2^4 + \dots + 1 = 63$ coins in the last box. The swaps are what make the numbers grow. We build the procedure from two lemmas, each about a few consecutive boxes, and the other boxes do not change. @fig:cons-boxes shows the whole route on the left and the first lemma on the right.

::: lemma lem:cons-double (Doubling)
Let $a \ge 1$ and $k \le 4$. The state $(a, 0, 0)$ of the boxes $B_k, B_{k+1}, B_{k+2}$ can become $(0, 2^a, 0)$.
:::

::: proof
A type 1 move on $B_k$ gives $(a - 1, 2, 0)$. Now suppose the state is $(a - j, 2^j, 0)$ with $a - j \ge 1$. Use $2^j$ type 1 moves on $B_{k+1}$ to get $(a - j, 0, 2^{j+1})$. Then a type 2 move on $B_k$ swaps the last two boxes and gives $(a - j - 1, 2^{j+1}, 0)$. After $a - 1$ such rounds the state is $(0, 2^a, 0)$.
:::

::: lean lem:cons-double
:::

Let $P_1 = 2$ and $P_{j+1} = 2^{P_j}$, so $P_2 = 4$, $P_3 = 16$ and $P_4 = 65536$. The numbers $P_j$ are towers of 2s.

::: lemma lem:cons-tower (Towers)
Let $a \ge 1$ and $k \le 3$. The state $(a, 0, 0, 0)$ of the boxes $B_k, \dots, B_{k+3}$ can become $(0, P_a, 0, 0)$.
:::

::: proof
A type 1 move on $B_k$ gives $(a - 1, P_1, 0, 0)$. Suppose the state is $(a - j, P_j, 0, 0)$ with $a - j \ge 1$. @lem:cons-double on the boxes $B_{k+1}, B_{k+2}, B_{k+3}$ gives $(a - j, 0, 2^{P_j}, 0)$, which is $(a - j, 0, P_{j+1}, 0)$. A type 2 move on $B_k$ gives $(a - j - 1, P_{j+1}, 0, 0)$. After $a - 1$ such rounds the state is $(0, P_a, 0, 0)$.
:::

::: figure fig:cons-boxes {fig=d11-cons-boxes}
Left: the route from one coin in each box to $A$ coins in $B_6$; the boxes that change at each step are shaded. Five single moves give $(0, 3, 0, 0, 0, 0)$. Two uses of @lem:cons-tower give 16 coins in $B_3$ and then $P_{16}$ coins in $B_4$. Type 2 moves on $B_4$ remove coins until $A/4$ remain, and type 1 moves double them twice. Right: @lem:cons-double for $a = 3$, from $(3, 0, 0)$ to $(0, 8, 0)$.
:::

::: proof (Proof of @prop:cons-boxes)
Start with a type 1 move on $B_5$, then type 2 moves on $B_4$, $B_3$, $B_2$ and $B_1$:

$$
(1, 1, 1, 1, 1, 1) \to (1, 1, 1, 1, 0, 3) \to (1, 1, 1, 0, 3, 0) \to (1, 1, 0, 3, 0, 0) \to (1, 0, 3, 0, 0, 0) \to (0, 3, 0, 0, 0, 0).
$$

@lem:cons-tower on $B_2, \dots, B_5$ gives $(0, 0, P_3, 0, 0, 0) = (0, 0, 16, 0, 0, 0)$. @lem:cons-tower on $B_3, \dots, B_6$ gives $(0, 0, 0, P_{16}, 0, 0)$.

Now we compare $A$ with $P_{16}$. As $2010 < 2^{11}$, we get $A < 2^{11 \cdot 2010^{2010}}$. Also $11 \cdot 2010^{2010} < 2^4 \cdot 2^{11 \cdot 2010} = 2^{22114}$. So $A < 2^{2^{22114}}$. The numbers $P_j$ increase, so $P_{14} \ge P_4 = 65536 > 22114$, and then $P_{15} = 2^{P_{14}} > 2^{22114}$ and $P_{16} = 2^{P_{15}} > 2^{2^{22114}} > A$.

The number $A$ is divisible by 4, since 2010 is even and the exponent is at least 2. A type 2 move on $B_4$ removes one coin from $B_4$ and swaps the empty boxes $B_5$ and $B_6$. Use $P_{16} - A/4$ such moves to reach $(0, 0, 0, A/4, 0, 0)$. Then $A/4$ type 1 moves on $B_4$ give $(0, 0, 0, 0, A/2, 0)$, and $A/2$ type 1 moves on $B_5$ give $(0, 0, 0, 0, 0, A)$.
:::

The proof is an algorithm with two parts. The lemmas make more coins than we need, and the last part brings it down to the exact number. The coins of the first box drive the rounds of a lemma, in the same way as the counter of a loop. @exr:cons-boxes-finite shows that every sequence of moves must stop, so the large numbers come from the order of the moves and not from a process that runs forever.

## The cards of the magician

The next problem asks for a count. To count the good objects, we must find them all, and the search is a procedure: one choice forces the next, until the whole object is fixed.

::: proposition prop:cons-magician (IMO 2000, Problem 4)
The cards numbered 1 to 100 are placed in three boxes, each box receiving at least one card. Then two of the boxes are chosen, a card is taken from each, and their sum is announced. In how many ways can the cards be placed so that this sum always tells which box was not chosen?

This is Problem 4 of the olympiad held in Taejon [@imo2000], in our words. The answer is 12.
:::

Write $X + Y$ for the set of sums $x + y$ with $x$ in $X$ and $y$ in $Y$. A placement into the boxes $X$, $Y$, $Z$ is good exactly when the three sets $X + Y$, $Y + Z$ and $X + Z$ have no element in common, two by two. Each sum then names its pair of boxes, and so the third box. We call two consecutive cards $t$ and $t + 1$ a change when they lie in different boxes. @fig:cons-magician shows the two kinds of good placement that the proof finds.

::: figure fig:cons-magician {fig=d11-cons-magician}
Left: the cards 1 to 15 placed by their remainder modulo 3, with three kinds of dot for the three boxes. Right: the placement $\{1\}$, $B = \{2, \dots, 99\}$, $\{100\}$. The sums from the three pairs of boxes fill three pieces of the number line that do not meet: 3 to 100, then 101, then 102 to 199.
:::

::: lemma lem:cons-change (A change forces its neighbours)
Let a placement be good, let $n$ be in $X$ and $n + 1$ in $Y$, and let $Z$ be the third box. Then for each $z$ in $Z$ with $2 \le z \le 99$, the card $z - 1$ is in $Y$ and the card $z + 1$ is in $X$.
:::

::: proof
The sum $n + z$ lies in $X + Z$, and $n + z = (n + 1) + (z - 1)$. If $z - 1$ were in $X$, this sum would also lie in $Y + X$. If $z - 1$ were in $Z$, it would also lie in $Y + Z$. Both are impossible, so $z - 1$ is in $Y$. In the same way $(n + 1) + z$ lies in $Y + Z$, and it equals $n + (z + 1)$. If $z + 1$ were in $Y$, this sum would lie in $X + Y$, and if $z + 1$ were in $Z$, it would lie in $X + Z$. So $z + 1$ is in $X$.
:::

::: proof (Proof of @prop:cons-magician)
*Two families of good placements.* Put each card in the box of its remainder modulo 3. Two cards from the boxes of the remainders 1 and 2 add up to a multiple of 3. The pairs of remainders 0 and 1, and 0 and 2, give sums with the remainders 1 and 2. So the remainder of the sum names the pair. The three remainders can go to the three boxes in $3! = 6$ ways. Next, put the card 1 in one box, the cards 2 to 99 in a second box, and the card 100 in the third. The sums are 3 to 100, then 101, then 102 to 199, as in @fig:cons-magician, so the placement is good. This gives 6 more placements, different from the first 6.

*There are no others.* Take a good placement. The boxes are not empty, so there is a change. There are two cases.

Case 1: some change $n, n + 1$ has a card $z$ of its third box with $2 \le z \le 99$. Name the boxes so that $n$ is in $X$, $n + 1$ is in $Y$ and $z$ is in $Z$. By @lem:cons-change, $z - 1$ is in $Y$ and $z + 1$ is in $X$. So the cards $z - 1, z$ are a change from $Y$ to $Z$, and the card $z + 1$ of $X$ lies in the range from 2 to 99. Also the cards $z, z + 1$ are a change from $Z$ to $X$, and the card $z - 1$ of $Y$ lies in that range. We apply the lemma to all three changes, $X$ to $Y$, $Y$ to $Z$ and $Z$ to $X$. This gives a rule for each card $t$ with $2 \le t \le 99$: the box of $t + 1$ comes after the box of $t$ in the cycle $X \to Y \to Z \to X$, and the box of $t - 1$ comes before it. The first part of the rule for $t = 2, \dots, 99$ fixes the boxes of $3, \dots, 100$ from the box of 2. The second part for $t = 2$ fixes the box of 1. So the boxes of $1, 2, \dots, 100$ follow the cycle, and the placement is one of the six by remainders.

Case 2: for every change, the third box holds no card from 2 to 99. Suppose that two cards from 2 to 99 lie in different boxes. Then some change $t, t + 1$ has $2 \le t < t + 1 \le 99$, say from $X$ to $Y$, and the third box $Z$ is a subset of $\{1, 100\}$. If 1 is in $Z$, the cards 1 and 2 form a change, and its third box holds $t$ or $t + 1$, a card from 2 to 99. If 100 is in $Z$, the cards 99 and 100 form a change with the same problem. Both contradict Case 2. So the cards 2 to 99 lie in one box. The other two boxes are not empty and use only the cards 1 and 100, so one holds 1 and the other holds 100. This is one of the six placements of the second family.
:::

The figure script also counts the good placements of the cards 1 to $n$ by trying all of them, and finds 12 for each $n$ from 4 to 10. For $n = 3$ the two families coincide and there are 6.

::: check chk:cons-algorithms
1. With only type 1 moves, why can $B_6$ never hold more than 63 coins?
2. Follow @lem:cons-double for $a = 2$, and list the states.
3. In the placement by remainders, which pair of boxes does the sum 100 name?
4. In Case 1 of the proof of @prop:cons-magician, why are the boxes of $z - 1$, $z$ and $z + 1$ all different?
:::
