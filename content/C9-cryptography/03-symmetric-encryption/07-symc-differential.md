---
title: Differences that survive
---

Biham and Shamir published a new way to attack ciphers around 1990 [@bihamshamir1991]. It does not look at one block, but at two blocks with a fixed difference $x \oplus x' = a$. The round key drops out of the difference, since $(x \oplus k) \oplus (x' \oplus k) = a$. So the adversary can follow the difference through the cipher without the key. This is **differential cryptanalysis**. Only the S-boxes stand in the way, and we saw in @sec:symc-aes how AES chooses its S-box against it. Now we look at the attack itself.

::: definition def:symc-difference-table (Table of differences)
Let $S$ be a permutation of $\{0, 1\}^s$. Its table of differences has the entries
$$ D_S(a, b) = \#\{x \in \{0, 1\}^s : S(x \oplus a) \oplus S(x) = b\} \qquad (a, b \in \{0, 1\}^s) . $$ {#eq:symc-difference-table}
For a uniform $x$ the input difference $a$ gives the output difference $b$ with probability $D_S(a, b)/2^s$.
:::

Each row has the sum $2^s$, and the row $a = 0$ has only the entry $D_S(0, 0) = 2^s$. All entries are even, because $x$ and $x \oplus a$ count together. A linear map across the S-boxes sends a difference to one fixed difference.

## A small cipher

Our cipher has blocks of 16 bits, written as four hexadecimal digits. The S-box works on each digit:

| $x$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | a | b | c | d | e | f |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $S(x)$ | e | 4 | d | 1 | 2 | f | b | 8 | 3 | a | 6 | c | 5 | 9 | 0 | 7 |

It is the first row of the first S-box of DES. A round adds a round key, applies $S$ to the four digits, and moves the bits. We number the digits and the bits of a digit from the right, starting at 0. Then bit $i$ of digit $j$ goes to bit $j$ of digit $i$. There are four rounds. The last one has no moving of bits, and it ends with a fifth round key. The five round keys are independent and uniform, 80 bits in all.

Which differences pass well? The row $a = \texttt{b}$ of the table has the entry $D_S(\texttt{b}, \texttt{2}) = 8$. So the difference $\texttt{b}$ becomes $\texttt{2}$ with probability $1/2$. Other good entries are $D_S(\texttt{a}, \texttt{8}) = 6$ and $D_S(\texttt{2}, \texttt{5}) = 6$, with probability $3/8$. We put such steps together.

A trail is a choice of one difference before each round, such that each step has a positive probability. An S-box is active in a trail if its input difference is not 0. The round keys are uniform and independent, so the inputs of all active S-boxes are uniform and independent. Hence the pair follows the trail with probability
$$ p = \prod_{\text{active S-boxes}} \frac{D_S(a, b)}{2^s} . $$ {#eq:symc-trail}

::: example ex:symc-trail (The best trail over three rounds)
Start with the difference $\texttt{b0b0}$ (@fig:symc-trail). In round 1 two S-boxes are active. With probability $\frac12 \cdot \frac12$ the difference after them is $\texttt{2020}$. Bit 1 of digits 3 and 1 moves to bits 3 and 1 of digit 1, so the next difference is $\texttt{00a0}$. In round 2 one S-box is active and gives $\texttt{0080}$ with probability $\frac38$. The bit moves to $\texttt{2000}$. In round 3 one S-box gives $\texttt{5000}$ with probability $\frac38$, and the bits move to $\texttt{0808}$. Altogether
$$ p = \frac12 \cdot \frac12 \cdot \frac38 \cdot \frac38 = \frac{9}{256} \approx 0.035 . $$
A search through all trails by program shows that no trail over three rounds has a larger probability. For a random permutation a given output difference has the probability $1/65535$.
:::

::: figure fig:symc-trail {fig=c9-symc-trail width=0.95}
The best trail over three rounds of the small cipher. Active S-boxes are shaded and carry their probabilities. The numbers on the right are the differences before each round. The attack guesses key bits behind the two active S-boxes of round 4.
:::

## From a trail to the key

The trail ends before the last S-boxes. The adversary knows the ciphertexts, and behind the last S-boxes there is only the last round key. If it guesses the right digits of this key, it can go back through the last S-boxes and see whether the difference $\texttt{0808}$ was there.

::: algorithm alg:symc-differential (The differential attack)
1. input: a trail over all rounds but the last, from difference $a$ to difference $d$, with probability $p$
2. choose $M$ uniform blocks $x$ and get the ciphertexts $c$ of $x$ and $c'$ of $x \oplus a$
3. drop each pair whose $c \oplus c'$ is not 0 at the S-boxes where $d$ is 0
4. for each guess $g$ of the last round key at the active S-boxes, count the pairs for which going back with $g$ gives the difference $d$
5. return the guess with the largest count
:::

The right guess counts each pair that follows the trail, so its count is about $pM$ or more. A wrong guess goes back to a more or less random difference. The number $M$ of pairs should be a small multiple of $1/p$. So the inverse of the best probability is the price of the attack in chosen plaintexts.

```go file=examples/C9/symmetric/differential.go region=recover
// Count returns, for each guess g of the last round key inside mask, the
// number of pairs whose difference before the last S-boxes is d.
func Count(pairs [][2]uint16, d, mask uint16) map[uint16]int {
    count := make(map[uint16]int)
    for _, c := range pairs {
        if (c[0]^c[1])&^mask != 0 {
            continue // the pair cannot have followed the trail
        }
        for g := mask; ; g = (g - 1) & mask {
            u := Sub(Box4Inv, c[0]^g) ^ Sub(Box4Inv, c[1]^g)
            if u&mask == d {
                count[g]++
            }
            if g == 0 {
                break
            }
        }
    }
    return count
}
```

::: example ex:symc-last-key (Eight bits of the last round key)
We take 400 pairs with the difference $\texttt{b0b0}$ and expect $400 \cdot 9/256 \approx 14$ pairs that follow the trail. The active digits are 2 and 0, so there are 256 guesses. For the last round key $\texttt{5b2c}$ the program counts 10 pairs for the right guess $\texttt{0b0c}$ and 7 for the next one, $\texttt{0d0c}$. In 200 runs with random keys the right guess was first in all of them. With 100 pairs it was first in 128 of 200 runs.

Other trails reach the other digits of the last round key. When it is known, the adversary takes off the last round and attacks a cipher with three rounds. So the 80 bits of key fall in small pieces.
:::

Real ciphers have more rounds, and each round multiplies $p$ by a small number. Against DES the attack with chosen plaintexts is a success only in theory, because it needs an enormous number of pairs. For a new cipher the designer must show that each trail has a probability far below $2^{-n}$.

## Why AES resists

By @prop:symc-sbox an active S-box of AES has a probability of at most $4/256 = 2^{-6}$. So the question is how many S-boxes must be active. Here MixColumns and ShiftRows work together.

::: proposition prop:symc-active-boxes (Four rounds of AES)
Each trail over four rounds of AES that starts with a difference other than 0 has at least 25 active S-boxes.
:::

::: proof
Only the pattern of nonzero bytes matters. AddRoundKey does not change the difference, and SubBytes does not change its pattern. Let $A_r$ be the pattern before round $r$, and let $B_r$ be the pattern after ShiftRows in round $r$. We write $\lvert A \rvert$ for the number of nonzero bytes and $c(A)$ for the number of columns that are not zero. ShiftRows gives $\lvert B_r \rvert = \lvert A_r \rvert$. The number of active S-boxes is $\lvert A_1 \rvert + \lvert A_2 \rvert + \lvert A_3 \rvert + \lvert A_4 \rvert$. MixColumns takes each column of $B_r$ to the same column of $A_{r+1}$, and it is invertible, so $c(B_r) = c(A_{r+1})$.

First take two rounds. By @prop:symc-mixcolumns each nonzero column of $B_r$ and its image in $A_{r+1}$ have together at least 5 nonzero bytes. The sum over the columns gives
$$ \lvert A_r \rvert + \lvert A_{r+1} \rvert \ge 5\, c(B_r) . $$ {#eq:symc-two-rounds}
For $r = 1$ and $r = 3$ this shows that the number of active S-boxes is at least $5\,(c(B_1) + c(B_3)) = 5\,(c(A_2) + c(B_3))$. It remains to show $c(A_2) + c(B_3) \ge 5$.

Take a column that is not zero in $B_2$, and let it have $u$ nonzero bytes in $B_2$ and $v$ nonzero bytes in $A_3$. Then $u + v \ge 5$. ShiftRows moves the four bytes of a column into four different columns. The $u$ bytes in $B_2$ thus come from $u$ different columns of $A_2$, so $c(A_2) \ge u$. The $v$ bytes in $A_3$ go to $v$ different columns of $B_3$, so $c(B_3) \ge v$. Together $c(A_2) + c(B_3) \ge 5$.
:::

So a trail over four rounds has a probability of at most $2^{-6 \cdot 25} = 2^{-150}$. There are only $2^{128}$ blocks, so no trail over four rounds is of any use, and AES-128 has ten rounds. Daemen and Rijmen chose the parts of AES so that this short proof works [@daemen2002]. @exr:symc-wide-trail generalizes it.

::: pitfall pit:symc-trail-proof (What the bound does not prove)
The bound speaks about one trail. The adversary only sees the first and the last difference, and many trails can have the same ends. Their probabilities add up. The formula @eq:symc-trail also uses independent round keys, and the round keys of AES come from one key. So the proposition is strong evidence and not a proof that AES is a pseudorandom permutation.
:::

::: check chk:symc-differential
1. Compute the row $a = \texttt{f}$ of the table of differences for $x = \texttt{0}$ and $x = \texttt{1}$: which two values of $b$ appear?
2. The adversary uses the trail of @ex:symc-trail with the first round left out, starting from $\texttt{00a0}$. What is its probability?
3. Find a pattern with 25 active S-boxes in the counts $\lvert A_1 \rvert, \ldots, \lvert A_4 \rvert$ that the proof allows.
:::
