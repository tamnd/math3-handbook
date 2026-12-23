---
title: New codes from old
---

Three simple operations change the length of a code by 1. They lead from the Golay code of length 24, which is easy to study, to the perfect code of length 23.

## Three operations

::: definition def:hgol-extended (Extended code)
The **extended code** of a linear code $C \subseteq \mathbb{F}_q^n$ is the code of length $n + 1$
$$ \widehat{C} = \{ (c_1, \dots, c_n, c_{n+1}) : c \in C, \ c_1 + \dots + c_n + c_{n+1} = 0 \} . $$
:::

::: lean def:hgol-extended
:::

The new letter is $c_{n+1} = -(c_1 + \dots + c_n)$. For $q = 2$ it is the parity bit of $c$.

::: definition def:hgol-punctured (Punctured code)
Let $n \ge 2$ and $1 \le i \le n$. The **punctured code** of $C$ at position $i$ consists of the codewords of $C$ with the letter at position $i$ deleted.
:::

::: lean def:hgol-punctured
:::

::: definition def:hgol-shortened (Shortened code)
Let $n \ge 2$ and $1 \le i \le n$. The **shortened code** of $C$ at position $i$ consists of the codewords $c \in C$ with $c_i = 0$, with the letter at position $i$ deleted.
:::

::: lean def:hgol-shortened
:::

All three codes are linear. Puncturing at position $n + 1$ undoes the extension. @fig:hgol-modify shows the operations on a generator matrix.

::: figure fig:hgol-modify {fig=d5-hgol-modify width=1}
The $[7, 4, 3]$ code with a generator matrix in systematic form, and the three operations. Extending adds the column that makes each row sum 0. Puncturing at position 7 deletes a column. Shortening at position 1 deletes the first column and the only row with a 1 there. Deleted cells are gray.
:::

::: proposition prop:hgol-modify (Parameters of the new codes) {lean="none: the parameters of three new codes with several cases for the dimension and the distance; the proof is long"}
Let $C$ be an $[n, k, d]_q$ code with $k \ge 1$, and let $1 \le i \le n$.

1. The extended code is an $[n + 1, k, \widehat{d}\,]_q$ code with $\widehat{d} = d$ or $\widehat{d} = d + 1$.
2. Let $d \ge 2$. The punctured code at $i$ is an $[n - 1, k]_q$ code. Its minimum distance is $d - 1$ if some codeword of weight $d$ is nonzero at position $i$, and $d$ if there is none.
3. Let $k \ge 2$, and let some codeword be nonzero at position $i$. The shortened code at $i$ is an $[n - 1, k - 1]_q$ code with minimum distance at least $d$.
:::

::: proof
For part 1, the map $c \mapsto (c, c_{n+1})$ is linear and one to one, so the dimension is $k$. The new letter adds 0 or 1 to the weight of each codeword. So $\widehat{d} \ge d$, and a word of weight $d$ gives $\widehat{d} \le d + 1$.

For part 2, the deletion is a linear map from $C$ to the punctured code. If $c$ goes to zero, then $c$ is zero outside $i$ and has weight at most 1, so $c = 0$ because $d \ge 2$. So the dimension is $k$. Each weight drops by 1 when $c_i \ne 0$ and stays the same when $c_i = 0$. So a nonzero word gets a weight of at least $d - 1$, with equality exactly for the words of weight $d$ with $c_i \ne 0$. If there is no such word, a word of weight $d$ keeps its weight, and all other weights are at least $(d + 1) - 1 = d$.

For part 3, the map $c \mapsto c_i$ is linear from $C$ onto $\mathbb{F}_q$, since it is not zero. So the codewords with $c_i = 0$ form a subspace $C_0$ of dimension $k - 1 \ge 1$. The deleted letter is 0, so no weight changes, and no nonzero word goes to zero. The nonzero words of $C_0$ are nonzero words of $C$, so their weights are at least $d$.
:::

The conditions are needed. If $C$ contains the word $e_i$, puncturing at $i$ sends it to zero, and the dimension drops. If all codewords are zero at $i$, shortening at $i$ keeps the dimension $k$.

::: example ex:hgol-three-ways (Three relatives of the [7,4] code)
The $[7, 4, 3]$ code has the weights $0, 3, 4, 7$ with the counts $1, 7, 7, 1$.

1. The extended code has the weights $0, 4, 8$ with the counts $1, 14, 1$, since each odd weight grows by 1. It is an $[8, 4, 4]$ code.
2. By @fig:hgol-lines each position lies in three words of weight 3. So puncturing at any position gives a $[6, 4, 2]$ code with three words of weight 2.
3. The other four words of weight 3 are zero at the position. So shortening gives a $[6, 3, 3]$ code. It has four words of weight 3 and three of weight 4.
:::

## The parity bit

::: proposition prop:hgol-extend-odd (Extending a binary code)
Let $C$ be a binary $[n, k, d]$ code with $k \ge 1$. All weights of $\widehat{C}$ are even. If $d$ is odd, then $\widehat{d} = d + 1$. If $d$ is even, then $\widehat{d} = d$.
:::

::: proof
The letters of a word of $\widehat{C}$ add to 0 in $\mathbb{F}_2$, so the number of 1s is even. So $\widehat{d}$ is even. By @prop:hgol-modify it is $d$ or $d + 1$, and it is the even one of the two.
:::

::: lean prop:hgol-extend-odd
:::

An $[n, k, d]$ code and an $[n + 1, k, d + 1]$ code with $d$ odd correct the same number $(d - 1)/2$ of errors. The longer one also detects $(d + 1)/2$ errors in every case. In the extended Hamming code, one error makes the parity of the word odd, and two errors make it even with a nonzero syndrome. So a decoder can correct every single error and report every double error, which the perfect code cannot do (@pit:hgol-two-errors).

::: example ex:hgol-memory (A code for 64 data bits)
The extended code of $\operatorname{Ham}(7, 2)$ is a $[128, 120, 4]$ code. Shorten it 56 times. Each step lowers $n$ and $k$ by 1 as long as some codeword is nonzero at the chosen position. A systematic generator matrix has such a position in each step. So we get a $[72, 64]$ code with $d \ge 4$. It protects a word of 64 bits with 8 check bits, corrects one error and detects two.
:::

::: pitfall pit:hgol-extend-q (No parity for q > 2)
For $q \ge 3$ the sum of the letters says nothing about the weight, and $\widehat{d} = d$ can happen for odd $d$. The tetracode of @ex:lcod-first has $d = 3$ and contains the word $(1, 0, 1, 1)$. The letters of this word add to 0 in $\mathbb{F}_3$, so the new letter is 0 and $\widehat{d} = 3 = d$. A check with a coefficient for each position can help where the plain sum does not (@ex:hgol-ternary-extend).
:::

## The extended Hamming code is self-dual

The weights $0, 4, 8$ of the $[8, 4, 4]$ code are divisible by 4. By @eq:lcod-weight-sum, $2 \operatorname{wt}(x \wedge y) = \operatorname{wt}(x) + \operatorname{wt}(y) - \operatorname{wt}(x + y)$ is divisible by 4 for all codewords $x$ and $y$. So $\operatorname{wt}(x \wedge y)$ is even, and $x \cdot y = 0$. The code is self-orthogonal, and $k = 4 = 8/2$, so it is self-dual. Up to the order of the positions it is the code of @ex:lcod-extended.

The Golay code follows this pattern. It is a self-dual code of length 24 with weights divisible by 4. It has no word of weight 4, so it gives a perfect code when one position is deleted.

::: check chk:hgol-modify
1. Give the parameters of the extended, punctured and shortened codes of the binary repetition code of length 5.
2. A binary $[15, 7, 5]$ code exists (Chapter 7). What does extending it give?
3. Let $C$ be the binary code $\{000, 001, 110, 111\}$. Puncture it at position 3 and at position 1. Which dimensions do you get?
:::
