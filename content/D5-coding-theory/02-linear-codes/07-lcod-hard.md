---
title: Decoding is hard in general
---

There is a better method than the search over all codewords and the table of @sec:lcod-syndrome. It works for every linear code, but it is still slow.

## Guess where the errors are not

Let $c$ be sent and $y = c + e$ received, with few errors. If we guess $k$ positions without errors, and they form an information set, then $y$ and $c$ agree there and the codeword is determined. This is information set decoding.

::: algorithm alg:lcod-isd (Information set decoding)
Input: a generator matrix $G$ of an $[n, k]_q$ code, a word $y$, a bound $t$ on the number of errors, and a limit on the number of guesses.

1. repeat up to the limit
2. | choose a set $I$ of $k$ positions uniformly at random
3. | if $G_I$ is singular, go to the next guess
4. | compute $c' = y_I G_I^{-1} G$, the codeword that agrees with $y$ on $I$
5. | if $d(y, c') \le t$, return $c'$
6. return "not found"
:::

```go file=examples/D5/linear/linear.go region=isd
k := len(g)
for guess := 1; guess <= limit; guess++ {
    set := rng.Perm(n)[:k]
    c, ok := Agree(g, y, set) // the codeword that equals y on set
    if ok && bits.OnesCount64(c^y) <= t {
        return c, guess, true
    }
}
return 0, limit, false
```

The function `Agree` does Gaussian elimination on the columns in $I$, so one guess costs about $k^2 n$ operations in $\mathbb{F}_q$.

::: proposition prop:lcod-information-set-decoding (Information set decoding) {lean="none: the expected number of tries over random information sets; there is no probability model of the algorithm in the module"}
Let $C$ be an $[n, k, d]_q$ code with $d \ge 2t + 1$, let $c \in C$ and let $y = c + e$ with $w = \operatorname{wt}(e) \le t$.

1. If @alg:lcod-isd returns a word, it is $c$. A guess $I$ returns $c$ exactly when $I$ is an information set and $e$ is zero on $I$.
2. Let $P$ be the probability of such a guess. Then $P > 0$. With at most $m$ guesses the algorithm fails with probability $(1 - P)^m$, and the mean number of guesses is $(1 - (1 - P)^m)/P \le 1/P$.
3. We have
$$ P \le \binom{n - w}{k} \Big/ \binom{n}{k} , $$ {#eq:lcod-isd-bound}
with equality when every set of $k$ positions is an information set.
:::

::: proof
For part 1, a returned word $c'$ is a codeword with $d(y, c') \le t$. By @thm:chan-correct-detect, $c$ is the only codeword within distance $t$ of $y$, so $c' = c$. Let $I$ be an information set. If $e$ is zero on $I$, then $c$ agrees with $y$ on $I$, and it is the only codeword that does, so $c' = c$, and $c$ passes the test. If $c' = c$, then $c$ agrees with $y$ on $I$, so $e$ is zero on $I$.

For part 2, we must find one good set. Let $S$ be the set of the $n - w$ positions where $e$ is zero. A codeword that vanishes on $S$ has weight at most $w \le t < d$, so it is zero. So the map $u \mapsto u G_S$ is one to one, the matrix $G_S$ has rank $k$, and some $k$ of its columns are independent. Their positions are an information set inside $S$. So $P > 0$. The guesses are independent. The first $j$ guesses all fail with probability $(1 - P)^j$, and guess $j + 1$ is made exactly in that case. The mean number of guesses is the sum of these probabilities for $j = 0, \dots, m - 1$ (@thm:linearity-expectation-finite), a geometric sum with the value $(1 - (1 - P)^m)/P$.

For part 3, of the $\binom{n}{k}$ sets, $\binom{n - w}{k}$ avoid the $w$ error positions, and a good guess is one of these.
:::

For a random binary generator matrix each $G_I$ is a uniformly random $k \times k$ matrix. By @eq:lcod-full-rank it is invertible with probability about $0.29$ for large $k$. So for a typical binary code $P$ is about $0.29$ times the bound @eq:lcod-isd-bound.

::: example ex:lcod-isd (The number of guesses)
Take $n = 100$ and $k = 50$. For $w = 5$ errors the bound is $\binom{95}{50}/\binom{100}{50} = 0.0281$. With the factor $0.2888$ the mean is about 123 guesses, against $2^{50}$ codewords. For 10 errors it is about 5800 guesses. For 20 errors a guess that finds the codeword sent comes after about 39 million guesses on average, but the algorithm returns a wrong word long before that. No $[100, 50]$ code has $d \ge 41$, since the balls of radius 20 around the codewords would not fit into $\mathbb{F}_2^{100}$. For a random code many other codewords lie within distance 20 of $y$, and with $t = 20$ one of them soon passes the test. @fig:lcod-isd shows the bound for up to 25 errors.

We also ran the program 1000 times on a random $[60, 20]$ code with $d = 12$ and 5 random errors. It always found the codeword that was sent, after $28.9$ guesses on average. The formula $1/P$ gives $28.7$.
:::

::: figure fig:lcod-isd {fig=d5-lcod-isd width=1}
The probability that a random set of 50 of the 100 positions avoids $e$ errors, for $n = 100$ and $k = 50$ (dots). The scale is logarithmic. Each error costs a factor of at least 2, so no dot lies above the line $2^{-e}$.
:::

The bound @eq:lcod-isd-bound is the product of the factors $(n - k - i)/(n - i)$ for $i = 0, \dots, w - 1$. Each factor is at most the first one, so the bound is at most $(1 - k/n)^w$. For a fixed rate $R = k/n$ the mean number of guesses until one finds $c$ is at least $(1 - R)^{-w}$. If $w$ grows in proportion to $n$, this is exponential in $n$. No known method for general codes removes the exponential.

## NP-hard

A decision problem is in the class NP when each "yes" has a proof that can be checked in polynomial time. A problem is NP-hard when a polynomial time algorithm for it would give one for every problem in NP. No such algorithm is known for any NP-hard problem [@garey1979].

::: proposition prop:lcod-hard (Decoding is NP-hard) {lean="none: Mathlib has no NP-hardness"}
The following decision problem is NP-hard. Given an $r \times n$ matrix $H$ over $\mathbb{F}_2$, a column $s \in \mathbb{F}_2^r$ and an integer $w \ge 0$, is there a word $e \in \mathbb{F}_2^n$ with $H e^{\mathsf T} = s$ and $\operatorname{wt}(e) \le w$?
:::

This is a theorem of Berlekamp, McEliece and van Tilborg [@berlekamp1978], and @exr:lcod-hardness gives the main step of a proof. The problem asks for the weight of a coset leader. A decoder that finds a nearest codeword for every linear code would solve it: look for a solution $y$ of $H y^{\mathsf T} = s$ by elimination. If there is none, the answer is no. Otherwise decode $y$ to $D(y)$, and compare the weight of $y - D(y)$ with $w$.

::: remark rem:lcod-hard-limits (What the statement does not say)
The problem is hard when the matrix is part of the input. For one fixed family of codes there can be a fast decoder, as for the Hamming codes. The statement is also about the worst case, and it says nothing about random codes.
:::

## Hard problems keep secrets {#sec:lcod-link-d12 link=D12}

In 1978 McEliece proposed a cryptosystem based on this hard problem. The receiver chooses a code with a fast decoder and keeps it secret. The public sees only a generator matrix mixed by an invertible matrix and a permutation. The sender encodes the message with it and adds errors on purpose. The natural attack is information set decoding. D12 defines what it means for such a system to be secure.

::: check chk:lcod-hard
1. For $n = 7$, $k = 4$ and one error, compute the bound @eq:lcod-isd-bound. For the Hamming code and an error at position 1, compute $P$ itself.
2. Why does @alg:lcod-isd need a generator matrix but no table of syndromes?
3. The Hamming codes have a fast decoder. Why is this no contradiction to @prop:lcod-hard?
:::
