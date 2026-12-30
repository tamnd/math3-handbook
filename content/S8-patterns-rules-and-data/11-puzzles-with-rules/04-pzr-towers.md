---
title: The towers of Hanoi
---

The puzzle has 3 pegs, A, B and C. On peg A there are some discs of different sizes, with the largest at the bottom. Move all the discs to peg C. There are two rules:

1. Move one disc at a time, from one peg to another.
2. Never put a larger disc on a smaller one.

With 1 disc, 1 move is enough. With 2 discs, you need 3 moves, as in @fig:pzr-two.

::: figure fig:pzr-two {fig=s8-pzr-two width=0.85}
Two discs move from peg A to peg C in 3 moves.
:::

With 3 discs, use the 2-disc moves. Move the top 2 discs to peg B: 3 moves. Move the large disc to peg C: 1 move. Move the top 2 discs from B onto it: 3 moves. This is $3 + 1 + 3 = 7$ moves, as in @fig:pzr-three.

::: figure fig:pzr-three {fig=s8-pzr-three width=0.85}
Three discs: the top 2 move to peg B, the large disc moves to peg C, and the top 2 move onto it.
:::

Each new disc works in the same way. Move the discs above it, then the new disc, then the discs above it again. So the number of moves doubles and adds 1.

| Discs | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| Moves | 1 | 3 | 7 | 15 | 31 | 63 |

::: proposition prop:pzr-moves (The moves of the towers)
The rule from one number to the next is "double and add 1". Add 1 to each number of moves: you get 2, 4, 8, 16, 32 and 64, in which each number is double the one before. So with $n$ discs, the moves are $2 \times 2 \times \dots \times 2 - 1$, with $n$ twos.
:::

::: example ex:pzr-ten (Ten discs)
With 10 discs, multiply 10 twos: $2 \times 2 \times \dots \times 2 = 1024$. The puzzle takes $1024 - 1 = 1023$ moves.
:::

::: pitfall pit:pzr-add-two (The moves do not grow by the same jump)
Lan sees 1, 3 and guesses 5 for 3 discs, with a jump of 2 each time. But the jumps are 2, 4, 8, 16: they double. Use the rule "double and add 1", not "add 2".
:::

::: check chk:pzr-towers
1. How many moves do 7 discs need?
2. With 4 discs, how many times does the largest disc move?
3. With 3 discs, the smallest disc moves on moves 1, 3, 5 and 7. With 4 discs, on which moves does the smallest disc move?
:::
