---
title: Nim
---

In **Nim** there are several heaps of stones. A move chooses one heap and takes any positive number of stones from it, up to the whole heap. The player who takes the last stone wins. Nim is an impartial game under normal play, and its position is the list of the sizes of the heaps. With one heap the first player takes everything. With two heaps the second player wins exactly when the heaps are equal, by the copying strategy of Section 2. With three heaps no such pattern is in sight, and the answer needs the binary digits of the heaps.

## The nim-sum

::: definition def:cgt-nim-sum (Nim-sum)
Let $a$ and $b$ be natural numbers, written in binary. Their **nim-sum** $a \oplus b$ is the number whose binary digit in each place is 1 when exactly one of $a$ and $b$ has the digit 1 there, and 0 otherwise.
:::

::: lean def:cgt-nim-sum
:::

The nim-sum adds the digits in each place modulo 2 and carries nothing. For example, $7 = 0111$ and $9 = 1001$ in binary, so $7 \oplus 9 = 1110 = 14$. In each place the digit of $a \oplus b$ is the sum of the two digits modulo 2. So the rules of the sum modulo 2 carry over, place by place:

- $a \oplus b = b \oplus a$ and $(a \oplus b) \oplus c = a \oplus (b \oplus c)$;
- $a \oplus 0 = a$ and $a \oplus a = 0$;
- if $a \oplus b = c$, then $b = a \oplus c$.

The last rule follows from the others: add $a$ to both sides. By the first rule we can write $a_1 \oplus a_2 \oplus \dots \oplus a_k$ with no brackets, and its digit in a place is 1 exactly when an odd number of the $a_i$ have the digit 1 there. Programs write $a \oplus b$ as `a ^ b`, the exclusive or.

## Bouton's theorem

::: theorem thm:cgt-bouton (Bouton's theorem)
A position of Nim with heaps of sizes $a_1, \dots, a_k$ is a P-position exactly when
$$ a_1 \oplus a_2 \oplus \dots \oplus a_k = 0 . $$
:::

::: proof
Let $P$ be the set of positions with nim-sum 0. We check the two conditions of Section 1.

*No move leads from $P$ to $P$.* A move changes one heap, say from $a_i$ to $a_i' < a_i$. The new nim-sum is $s' = s \oplus a_i \oplus a_i'$, where $s$ is the old one. If $s = 0$ and $s' = 0$, then $a_i \oplus a_i' = 0$, so $a_i = a_i'$, and the move took nothing. So a move from $P$ leaves $P$.

*From each position outside $P$, some move leads into $P$.* Let $s \ne 0$, and let $2^d$ be the place of the leading digit 1 of $s$. An odd number of heaps have the digit 1 in the place $2^d$, so at least one heap $a_i$ has it. Put $a_i' = a_i \oplus s$. In the places above $2^d$ the number $s$ has the digit 0, so $a_i'$ agrees with $a_i$ there. In the place $2^d$ the digit 1 of $a_i$ becomes 0. So $a_i' < a_i$, and the move from $a_i$ to $a_i'$ is legal. The new nim-sum is $s \oplus a_i \oplus a_i' = s \oplus s = 0$.

The terminal position, with all heaps empty, has nim-sum 0, and it lies in $P$. By the argument of Section 1, $P$ is the set of P-positions.
:::

::: lean thm:cgt-bouton
:::

C. L. Bouton proved this theorem and named the game in 1901 [@bouton1901]. The proof is also an algorithm. From an N-position, find the leading digit of the nim-sum $s$, choose a heap with the digit 1 in that place, and reduce it to $a_i \oplus s$.

::: example ex:cgt-nim-move (Heaps of 7, 9 and 12)
In binary the heaps are $0111$, $1001$ and $1100$. The digits in the place 8 are $0, 1, 1$, in the place 4 they are $1, 0, 1$, in the place 2 they are $1, 0, 0$, and in the place 1 they are $1, 1, 0$. So the nim-sum is $0010 = 2$, and the position is an N-position. The leading digit of 2 is in the place 2, and only the heap of 7 has the digit 1 there. The winning move reduces it to $7 \oplus 2 = 5$, so it takes 2 stones. Then $5 \oplus 9 \oplus 12 = 0$. @fig:cgt-nim shows the heaps and the table of digits.
:::

::: figure fig:cgt-nim {fig=d11-cgt-nim}
Left: Nim with heaps of 7, 9 and 12 stones. The two hollow stones of the first heap are the ones that the winning move takes. Right: the heaps in binary, in the columns 8, 4, 2 and 1, and their nim-sum in the last row. The shaded column holds the leading digit of the nim-sum. The first heap is the only heap with the digit 1 in that column.
:::

A position may have several winning moves: one for each heap with the digit 1 in the leading place of $s$. With heaps of 1, 2 and 4 the nim-sum is 7, and only the heap of 4 has the digit in the place 4. So the only winning move takes 1 stone from it, to 3, and leaves $1 \oplus 2 \oplus 3 = 0$.

The program examples/D11/grundy finds the move in a few lines. The loop tests $h \oplus s < h$, which holds exactly when $h$ has the digit 1 in the leading place of $s$.

::: algorithm alg:cgt-nim-move (A winning move in Nim)
1. compute the nim-sum $s$ of the heaps
2. if $s = 0$, report that no move wins
3. find a heap $h$ with $h \oplus s < h$
4. reduce this heap to $h \oplus s$
:::

```go file=examples/D11/grundy/grundy.go region=nimmove
s := NimSum(heaps)
if s == 0 {
    return 0, 0, false // a P-position: every move loses
}
for i, h := range heaps {
    if h^s < h { // h has a 1 in the leading digit of s
        return i, h ^ s, true
    }
}
panic("unreachable: some heap has the leading digit of s")
```

The tests compare the theorem with a search of the game tree for all positions with three heaps of at most 12 stones, and check that each move of the program leaves the nim-sum 0.

## Games that are Nim in disguise

Many games turn into Nim when we find the right heaps. Here is an example. A row of squares holds some coins, at most one on each square. A move takes one coin and slides it to the left, to a free square, without passing over another coin. The player who cannot move loses. Number the coins from the right, and let $g_i$ be the number of free squares between coin $i$ and the coin, or the left end, to its left. A move of coin $i$ by $t$ squares lowers $g_i$ by $t$, and for $i \ge 2$ it raises $g_{i-1}$ by $t$. The heaps are the gaps $g_1, g_3, g_5, \dots$ in the odd places. A move of a coin with an odd number is a move of Nim on one heap. A move of a coin $i$ with an even number raises the odd gap $g_{i-1}$, and the other player can then move coin $i - 1$ by the same $t$ squares and restore all odd gaps. This game is a form of staircase Nim, and @exr:cgt-staircase asks for the details.

::: check chk:cgt-nim
1. Compute $5 \oplus 6$, $12 \oplus 10$ and $1 \oplus 2 \oplus 3$.
2. Is Nim with heaps of 3, 4 and 5 a P-position? Find all winning moves.
3. Why is $a_i \oplus s < a_i$ when $a_i$ has the digit 1 in the place of the leading digit of $s$?
4. Show that the second player wins Nim with heaps of $a$, $b$ and $a \oplus b$, for all $a$ and $b$.
:::
