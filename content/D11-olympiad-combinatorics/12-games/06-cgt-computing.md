---
title: Computing Grundy values
---

The Sprague-Grundy theorem turns a game into a list of numbers. To use it we must find the values, and for most games no formula is known. This section shows three common outcomes. The values of a subtraction game always repeat with a period. The values of Kayles repeat after a long irregular start. The P-positions of Wythoff's game follow a formula with the golden ratio, although the values themselves do not.

## Subtraction games are periodic

In Section 1 the P-positions of the subtraction game with $S = \{1, 3, 4\}$ repeated with period 7. The values repeat too: they are $0, 1, 0, 1, 2, 3, 2$ and then the same again. The next lemma shows that every finite $S$ gives values that repeat from some point on.

::: lemma lem:cgt-subtraction-period (Subtraction games are periodic)
Let $S$ be a finite nonempty set of positive integers, and let $m$ be its largest element. The Grundy values of the subtraction game with $S$ are eventually periodic: there are $n_0 \ge 0$ and $p \ge 1$ with $\mathcal{G}(n + p) = \mathcal{G}(n)$ for all $n \ge n_0$.
:::

::: proof
A heap has at most $|S|$ options, so the mex in @eq:cgt-grundy is at most $|S|$. Hence every value lies in $\{0, 1, \dots, |S|\}$.

For $n \ge 0$ let the window $w_n$ be the list $(\mathcal{G}(n), \mathcal{G}(n + 1), \dots, \mathcal{G}(n + m - 1))$. The options of the heap $n + m$ are the heaps $n + m - s$ for $s \in S$, and they all lie in the window $w_n$. So $\mathcal{G}(n + m)$ is a function of $w_n$, the same function for every $n$. As a result, the window $w_{n + 1}$ is a function of $w_n$.

There are at most $(|S| + 1)^m$ windows, so by the pigeonhole principle $w_i = w_j$ for some $i < j$. Let $p = j - i$. By induction on $t$, $w_{i + t} = w_{j + t}$ for all $t \ge 0$, since each window is the same function of the one before. Comparing first entries gives $\mathcal{G}(n + p) = \mathcal{G}(n)$ for all $n \ge i$.
:::

The proof gives a large bound on the period, but it also gives a test. Once two windows of length $m$ agree, the values repeat from there on. For $S = \{1, 3, 4\}$ the windows $w_0$ and $w_7$ are both $(0, 1, 0, 1)$, so the period 7 holds for all heaps, and the check in Section 1 was complete. @exr:cgt-sub-25 and @exr:cgt-grundy-code use the same test, and @exr:cgt-two-moves finds the P-positions of every game with two moves.

## Kayles

In Kayles a row of $n$ pins stands in a line. A move knocks down one pin, or two pins that stand next to each other. The player who knocks down the last pin wins. A move can split the row into two shorter rows, so a position is a sum of rows, and the Sprague-Grundy theorem applies.

Write $K(n)$ for the value of a row of $n$ pins. A move that knocks down $t$ pins, with $t \in \{1, 2\}$, leaves a row of $a$ pins and a row of $n - t - a$ pins, where $0 \le a \le n - t$. So
$$ K(n) = \operatorname{mex} \{ K(a) \oplus K(n - t - a) : t \in \{1, 2\}, \ 0 \le a \le n - t \} . $$ {#eq:cgt-kayles}
This is the rule that the Go function Kayles gives to @alg:cgt-grundy. The first values are
$$ 0, 1, 2, 3, 1, 4, 3, 2, 1, 4, 2, 6, 4, 1, 2, 7, 1, 4, 3, 2, 1, 4, 6, 7 , $$
for $n = 0, 1, \dots, 23$. Every $K(n)$ with $n \ge 1$ is positive, so the first player wins every row. This also has a short proof by a pairing strategy, @exr:cgt-kayles-first. The values say more: they tell us how to win a position with several rows, and they show winning moves that the pairing strategy misses.

@fig:cgt-kayles shows a row of 11 pins. Here $K(11) = 6$. The symmetric move knocks down the middle pin and leaves two rows of 5. The figure shows another winning move: it knocks down the pins 4 and 5 and leaves rows of 3 and 6, with $K(3) \oplus K(6) = 3 \oplus 3 = 0$.

::: figure fig:cgt-kayles {fig=d11-cgt-kayles}
Top: a row of 11 pins. The move knocks down the pins 4 and 5, which are next to each other, and leaves rows of 3 and 6 pins. Bottom: the values $K(n)$ for $n = 0$ to $83$, written in rows of 12, so that $K(n)$ and $K(n + 12)$ stand one above the other. A cell is shaded when its value differs from the value in the last row of its column. There are 14 shaded cells, and the last of them is $n = 70$.
:::

R. K. Guy and C. A. B. Smith computed these values in 1956 [@guy1956]. In the figure the values settle into a period of 12, and they proved that this goes on for ever: $K(n + 12) = K(n)$ for all $n \ge 71$. A finite computation can prove such a statement. The reason is that a long row splits into two rows, and at least one of them is still long. So once the period holds over a long enough stretch, it carries on to the next row. @exr:cgt-kayles-period states the test and asks for its proof. The program in examples/D11/grundy computes the values up to 2000 and checks the period over that range.

Not every game of this kind is known to be periodic. For many games of the same type, people have computed millions of values without finding a period, and no one has proved that the values are not periodic.

## Wythoff's game

In Wythoff's game there are two heaps. A move takes any positive number of stones from one heap, or the same positive number from both heaps. The player who takes the last stone wins. We write a position as a pair $(a, b)$ and draw it as a point of the grid. A move goes left, down, or diagonally down and to the left, as on the right of @fig:cgt-wythoff.

By hand the first P-positions are $(0, 0)$, $(1, 2)$, $(3, 5)$, $(4, 7)$, $(6, 10)$ and $(8, 13)$, and their mirror images. In each pair the two entries differ by $k$, the number of the pair, and the smaller entry is the least number not used before. W. A. Wythoff found a formula for these pairs in 1907 [@wythoff1907]. It uses the [[golden-ratio|golden ratio]] $\phi = (1 + \sqrt{5})/2$ of @def:golden-ratio, with $\phi^2 = \phi + 1$.

::: lemma lem:cgt-beatty (Two sequences that fill the positive integers)
Let $a_k = \lfloor k \phi \rfloor$ and $b_k = \lfloor k \phi^2 \rfloor$. Then $b_k = a_k + k$, and each positive integer is equal to exactly one of the numbers $a_k$ and $b_k$ with $k \ge 1$.
:::

::: proof
Since $\phi^2 = \phi + 1$ and $k$ is an integer, $\lfloor k \phi^2 \rfloor = \lfloor k \phi \rfloor + k$.

For the second claim we count. Let $N \ge 1$. As $\phi$ is irrational, $k \phi \ne N$ for $k \ge 1$, so $\lfloor k \phi \rfloor < N$ exactly when $k \phi < N$, that is, when $k < N / \phi$. There are $\lfloor N / \phi \rfloor$ such $k \ge 1$. In the same way, $\lfloor N / \phi^2 \rfloor$ numbers $b_k$ with $k \ge 1$ are below $N$. Now $1/\phi + 1/\phi^2 = (\phi + 1)/\phi^2 = 1$. The numbers $N/\phi$ and $N/\phi^2$ are irrational and add to $N$, so their fractional parts add to 1. So the count of terms below $N$ is
$$ \lfloor N / \phi \rfloor + \lfloor N / \phi^2 \rfloor = N - 1 . $$
This holds for every $N \ge 1$. Comparing $N$ and $N + 1$ shows that exactly one term, counted with repeats, is equal to $N$.
:::

::: proposition prop:cgt-wythoff (The P-positions of Wythoff's game)
The P-positions of Wythoff's game are the pairs $(a_k, b_k)$ and $(b_k, a_k)$ for $k \ge 0$.
:::

::: proof
Let $W$ be the set of these pairs. We check the two conditions of Section 1. We use three facts. The pair number $k$ has the difference $b_k - a_k = k$, so different pairs have different differences. Each positive integer appears in exactly one pair of $W$ up to order, by @lem:cgt-beatty. And 0 appears only in $(0, 0)$.

*No move leads from $W$ to $W$.* A move from $(a_k, b_k)$ that takes from one heap keeps the other entry. If the kept entry is positive, the only pair of $W$ with this entry in this place is $(a_k, b_k)$ itself. A move that takes from both heaps keeps the difference $k$, and the only pair of $W$ with the difference $b - a = k$ is again $(a_k, b_k)$. If $k = 0$ there is no move. The pairs $(b_k, a_k)$ are the same with the heaps exchanged.

*From each position outside $W$ some move leads into $W$.* Let $(x, y) \notin W$. As $W$ is symmetric, we may assume that $x \le y$. If $x = 0$, then $y > 0$, and we take all of $y$. Otherwise $x$ is equal to $a_k$ or to $b_k$ for one $k \ge 1$.

- If $x = b_k$, take $y$ down to $a_k$. This is a move, because $a_k < b_k \le y$, and it reaches $(b_k, a_k)$.
- If $x = a_k$ and $y > b_k$, take $y$ down to $b_k$.
- If $x = a_k$ and $y < b_k$, let $d = y - x$. Then $0 \le d < k$, so $a_d < a_k$. Take $a_k - a_d$ from both heaps. This reaches $(a_d, a_d + d) = (a_d, b_d)$.

The case $x = a_k$ and $y = b_k$ cannot occur, since $(x, y) \notin W$.
:::

::: figure fig:cgt-wythoff {fig=d11-cgt-wythoff}
Left: the P-positions of Wythoff's game with both heaps at most 20. They lie close to the two dashed lines of slopes $\phi$ and $1/\phi$ through the origin. Right: the position $(6, 5)$ and its three directions of move. The hollow dots are P-positions. The move to the left reaches $(3, 5)$ and wins, and so does the diagonal move to $(2, 1)$.
:::

The proposition gives the P-positions but not the other values. A position of Wythoff's game is not one heap of Nim, and the Grundy values of the grid have no known formula. @exr:cgt-wythoff-mex computes a corner of the table.

::: check chk:cgt-computing
1. In the subtraction game with $S = \{1, 2, 3\}$, find the values of the heaps 0 to 8, and two equal windows of length 3.
2. Use the values of Kayles to find a winning move in a position with two rows, of 4 and 7 pins.
3. Compute $a_k$ and $b_k$ for $k = 6$ and $k = 7$, and check that $b_k - a_k = k$.
4. In Wythoff's game, find a winning move from $(4, 6)$.
:::
