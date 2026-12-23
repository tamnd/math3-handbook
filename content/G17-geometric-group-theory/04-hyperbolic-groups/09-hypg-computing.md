---
title: Computing
---

The next function runs @alg:hypg-dehn-algorithm with the two stacks of Section 4.4 and one relator. A letter is a byte, and `s^0x20` changes a small letter to a capital one and back, which stands for the inverse. The look-up in the table is a search in the word $rr$ and its inverse.

```go file=examples/G17/hyperbolic/dehn.go region=dehn
@@DEHN@@
```

For the surface group take $r = $ `abABcdCD` and `run` $= 5$. A test makes $1000$ random products of conjugates of $r$ and $r^{-1}$, and each becomes empty. By @lem:hypg-surface-dehn this holds even for `run` $= 6$, and the test confirms it. The word of @ex:hypg-dehn-run becomes empty after two replacements.

The second program finds the least $\eta$ of @prop:hypg-four-points for a finite metric space.

::: algorithm alg:hypg-four-points (The constant of the condition with four points)
Input: the distances between the points of a finite metric space. Output: the least $\eta$ in @eq:hypg-four-sums.

1. For each set of four points compute the three sums of distances for the three ways to make two pairs.
2. Subtract the second largest sum from the largest one.
3. Return half of the largest difference found in step 2.
:::

```go file=examples/G17/hyperbolic/fourpoints.go region=fourpoints
@@FOUR@@
```

The time grows like the fourth power of the number of points. Some values:

| Space | Points | Least $\eta$ |
| --- | --- | --- |
| a random tree | $40$ | $0$ |
| the grid of $n \times n$ points, $n = 2, \dots, 7$ | $n^2$ | $n - 1$ |
| a cycle of $12$ and of $24$ edges | $12$, $24$ | $3$, $6$ |
| the ball $B(1)$ in the octagon group | $9$ | @@B1@@ |
| the ball $B(2)$ in the octagon group | $65$ | @@B2@@ |

The octagon group is $\Gamma$ of @thm:qiso-octagon with the eight side pairings $t_k$ as generators. The distances are word lengths, found with the matrices of the motions. For the grids the constant grows with the diameter, as it must by @ex:hypg-lattice. A finite part of a group gives only a lower bound for the $\eta$ of the whole group.

::: check chk:hypg-computing
1. How many sets of four points does the program check for the $65$ points of $B(2)$?
2. The program returns $\eta = 1$ for the grid of $2 \times 2$ points. Which four points give it?
3. What does the function `Dehn` return for the word `acAC` and `run` $= 5$? What does this say about $a$ and $c$?
:::
