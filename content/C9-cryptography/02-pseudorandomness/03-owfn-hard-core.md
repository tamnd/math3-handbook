---
title: Hard-core bits
---

Let $p$ be an odd prime with a primitive root $g$. The function $x \mapsto g^x \bmod p$ is believed to be one-way. Still, the lowest bit of $x$ is public: $x$ is even exactly when $g^x$ is a square, and Euler's criterion decides that. So some bits of $x$ leak. Something about $x$ must stay hidden, or else $x$ could be found. Which bit is it?

::: definition def:owfn-hard-core (Hard-core bit)
Let $f$ be a function and $b : \{0, 1\}^* \to \{0, 1\}$ a bit, both computed by deterministic polynomial-time algorithms. $\mathcal{C}$ draws $x \leftarrow \{0, 1\}^\lambda$. The adversary $\mathcal{A}$ sees $1^\lambda$ and $f(x)$, and returns a bit. It wins if this bit is $b(x)$. Its advantage is $\lvert \Pr[\mathcal{A}(1^\lambda, f(x)) = b(x)] - \frac12 \rvert$. The function $b$ is a **hard-core bit** of $f$, or a hard-core predicate, if this advantage is negligible for each efficient $\mathcal{A}$.
:::

The first bit of $x$ need not be hard-core (@exr:owfn-first-bit). Goldreich and Levin found a bit that works for every one-way function, at the price of a random public word $r$. For $x, r \in \{0, 1\}^n$ let
$$ \langle x, r \rangle = x_1 r_1 + x_2 r_2 + \cdots + x_n r_n \bmod 2 , $$ {#eq:owfn-inner}
the xor of the bits of $x$ at the places where $r$ has a 1.

Suppose that an adversary computes $\langle x, r \rangle$ from $f(x)$ and $r$. Fix $x$ and call the adversary an oracle for $x$: a question $r$ gets an answer that should be $\langle x, r \rangle$. Let $e_i$ be the word with a single 1 at place $i$.

- If the oracle is always right, the questions $e_1, \ldots, e_n$ give the bits $x_1, \ldots, x_n$.
- If it is right for 90 percent of the words $r$, the question $e_i$ may be one of the bad ones. Ask $r$ and $r \oplus e_i$ for a random $r$. Both words are uniform, and $\langle x, r \rangle \oplus \langle x, r \oplus e_i \rangle = x_i$. The xor of the answers is right with probability at least $0.8$, and a majority vote finds $x_i$ (@exr:owfn-inner-loop).
- If it is right for $\frac12 + \varepsilon$ of the words, two answers are too many: one of them may be wrong with probability $1 - 2\varepsilon$, and the vote says nothing for $\varepsilon \le 1/4$.

The way out is to ask only for $r \oplus e_i$, and to *guess* $\langle x, r \rangle$. A guess for each of many words $r$ would be right with a tiny probability. So we make many words from few. Draw $\ell$ words $r_1, \ldots, r_\ell$ and guess their $\ell$ products. For a nonempty set $J \subseteq \{1, \ldots, \ell\}$ let $r_J$ be the xor of the $r_j$ with $j \in J$. Then
$$ \langle x, r_J \rangle = \bigoplus_{j \in J} \langle x, r_j \rangle , $$ {#eq:owfn-linear}
so $\ell$ right guesses give $2^\ell - 1$ right products. The words $r_J$ are not independent, but they are pairwise independent, and Chebyshev's inequality needs no more. There are only $2^\ell$ guesses, a polynomial number, so we try them all.

::: algorithm alg:owfn-goldreich-levin (The decoder of Goldreich and Levin)
Input: $y = f(x)$ for a hidden $x \in \{0, 1\}^n$, a number $\ell \ge 1$, and an oracle $\mathcal{O}$ that guesses $\langle x, r \rangle$ from $r$.

1. draw $r_1, \ldots, r_\ell \leftarrow \{0, 1\}^n$ independently
2. for each nonempty $J \subseteq \{1, \ldots, \ell\}$ and each $i$: $a_{J,i} \gets \mathcal{O}(r_J \oplus e_i)$
3. for each $\sigma \in \{0, 1\}^\ell$:
4. $\quad$ for each $J$: $\sigma_J \gets \bigoplus_{j \in J} \sigma_j$
5. $\quad$ for $i = 1, \ldots, n$: $z_i \gets$ the majority of the bits $\sigma_J \oplus a_{J,i}$ over all $J$
6. $\quad$ if $f(z) = y$, return $z$
7. return failure
:::

The number of votes for a bit is $2^\ell - 1$, which is odd, so there is no tie.

::: theorem thm:owfn-goldreich-levin (Goldreich and Levin)
Let $f$ be computed by a deterministic polynomial-time algorithm.

1. Let $n \ge 1$ and $0 < \varepsilon \le \frac12$, and let $\mathcal{A}$ be an algorithm with
$$ \Pr[\mathcal{A}(f(x), r) = \langle x, r \rangle] \ge \tfrac12 + \varepsilon $$ {#eq:owfn-gl-oracle}
for independent $x, r \leftarrow \{0, 1\}^n$. Let $\ell = \lceil \log_2(2n/\varepsilon^2 + 1) \rceil$. Then @alg:owfn-goldreich-levin with the oracle $r \mapsto \mathcal{A}(y, r)$, on the input $y = f(x)$ for $x \leftarrow \{0, 1\}^n$, returns a preimage of $y$ with probability at least $\varepsilon/2$. It asks the oracle $n(2^\ell - 1)$ questions and tests at most $2^\ell$ words, where $2^\ell < 4n/\varepsilon^2 + 2$.
2. If $f$ is a one-way function, then $g(x, r) = (f(x), r)$ with $\lvert x \rvert = \lvert r \rvert$ is a one-way function, and $\langle x, r \rangle$ is a hard-core bit of $g$. If $f$ is a one-way permutation, so is $g$.
:::

::: proof
The plan for part 1:

1. find many $x$ for which the oracle is good;
2. for such an $x$ and the right guess $\sigma$, bound the probability that the vote for one bit is wrong;
3. add these probabilities over the bits.

*Step 1.* By @pit:secd-average, applied to the instances $x$, a fraction of at least $\varepsilon$ of the words $x$ satisfies $\Pr[\mathcal{A}(f(x), r) = \langle x, r \rangle] \ge \frac12 + \frac{\varepsilon}{2}$, where the probability is over $r$ and the random choices of $\mathcal{A}$. Fix such an $x$.

*Step 2.* Let $m = 2^\ell - 1$, so $m \ge 2n/\varepsilon^2$. One of the words $\sigma$ in the loop has $\sigma_j = \langle x, r_j \rangle$ for all $j$. Look at this $\sigma$. By @eq:owfn-linear, $\sigma_J = \langle x, r_J \rangle$ for all $J$. Fix $i$. The vote of $J$ is right exactly when $\mathcal{O}(r_J \oplus e_i) = \langle x, r_J \oplus e_i \rangle$, since $\langle x, r_J \rangle \oplus \langle x, r_J \oplus e_i \rangle = x_i$. Let $V_J = 1$ if the vote of $J$ is wrong, and $V_J = 0$ otherwise.

Each $r_J$ is uniform, so $\mathbb{E}[V_J] \le \frac12 - \frac{\varepsilon}{2}$. Now let $J \ne J'$. After an exchange of the two sets if necessary, there is a $j$ in $J'$ that is not in $J$. Fix all samples except $r_j$. Then $r_J$ is fixed and $r_{J'}$ is still uniform. So $r_J$ and $r_{J'}$ are independent. The oracle uses new random choices for each question, so $V_J$ and $V_{J'}$ are independent too.

Let $V = \sum_J V_J$. The variance of a sum of pairwise independent variables is the sum of their variances, and a variable with values 0 and 1 has variance at most $\frac14$. So $\operatorname{Var}(V) \le m/4$. The majority is wrong only if $V \ge m/2$, that is, if $V$ exceeds its mean by at least $m\varepsilon/2$. By Chebyshev's inequality (@thm:chebyshev-inequality) this has probability at most
$$ \frac{m/4}{(m\varepsilon/2)^2} = \frac{1}{m\varepsilon^2} \le \frac{1}{2n} . $$ {#eq:owfn-gl-bit}

*Step 3.* By the union bound (@thm:union-bound) all $n$ bits are right with probability at least $\frac12$. Then $z = x$ for this $\sigma$. The algorithm returns $x$, or it stops earlier with another preimage of $y$. Together with step 1 it succeeds with probability at least $\varepsilon \cdot \frac12$. The bound on $2^\ell$ follows from $\ell < \log_2(2n/\varepsilon^2 + 1) + 1$.

*Part 2.* An inverter for $g$ inverts $f$ with the same probability: it gets $y$, draws $r$ and asks for a preimage of $(y, r)$. Now let an efficient $\mathcal{A}$ guess $\langle x, r \rangle$ with an advantage that is not negligible. Then for some $c$ the advantage is at least $\lambda^{-c}$ for infinitely many $\lambda$. For infinitely many of these the sign is the same, so $\mathcal{A}$ or its negation satisfies @eq:owfn-gl-oracle with $\varepsilon = \lambda^{-c}$ and $n = \lambda$. Part 1 with these values is an efficient algorithm, and for infinitely many $\lambda$ it inverts $f$ with probability at least $\lambda^{-c}/2$. This contradicts that $f$ is one-way. The last claim holds because $g$ is a bijection when $f$ is one.
:::

The proof pays for the guess with time and not with probability: a wrong $\sigma$ gives a wrong $z$, and the test $f(z) = y$ removes it. The loss in the advantage is only the factor 2, and the cost is of order $n^2/\varepsilon^2$ runs of $\mathcal{A}$, together with at most $2^\ell$ runs of $f$ and the count of the votes.

::: example ex:owfn-goldreich-levin (Eight bits and an oracle with 80 percent)
Let $x = 10110010$ be hidden, and let the oracle be wrong on 51 of the 256 words $r$, spread by a hash function. It is right for a fraction $205/256 = 0.801$, which is $\frac12 + 0.301$. With $\ell = 6$ samples there are 63 votes for each bit. As in @eq:owfn-gl-bit, with $0.301$ in the place of $\varepsilon/2$, one vote fails with probability at most $1/(4 \cdot 63 \cdot 0.301^2) = 0.044$, and one of the eight with probability at most $0.351$. In the run of `examples/C9/prng` the right guess gets between 48 and 54 right votes for each of the eight bits, and the word is found. @fig:owfn-goldreich-levin shows the votes for one of the bits.
:::

::: figure fig:owfn-goldreich-levin {fig=c9-owfn-goldreich-levin width=0.92}
The 63 votes for the fourth bit from the left of $x = 10110010$, one for each nonempty set $J$ of the six samples, with the right guess $\sigma$. The bit is 1.
:::

In the program a word is an integer, a set $J$ is the integer with the bits $j \in J$, and `Dot` is @eq:owfn-inner. The tests recover 100 hidden words of 16 bits from an oracle that lies in 20 percent of its answers, with 7 samples.

```go file=examples/C9/prng/prng.go region=decode
// Decode looks for a word x of n bits that passes check. The oracle guesses
// Dot(x, r) for a word r, and it is right for more than half of the words r.
// sample holds l random words. It returns false when no candidate passes.
func Decode(n int, sample []uint32, oracle func(r uint32) int, check func(x uint32) bool) (uint32, bool) {
    l := len(sample)
    point := make([]uint32, 1<<l) // point[J] is the sum of the samples in J
    for J := 1; J < 1<<l; J++ {
        low := bits.TrailingZeros(uint(J))
        point[J] = point[J&(J-1)] ^ sample[low]
    }
    answer := make([]uint32, 1<<l) // bit i of answer[J]: the oracle at point[J] + e_i
    for J := 1; J < 1<<l; J++ {
        for i := 0; i < n; i++ {
            answer[J] |= uint32(oracle(point[J]^1<<i)) << i
        }
    }
    for s := uint32(0); s < 1<<l; s++ { // bit j of s: the guess for Dot(x, sample[j])
        x := uint32(0)
        for i := 0; i < n; i++ {
            ones := 0
            for J := 1; J < 1<<l; J++ {
                ones += Dot(s, uint32(J)) ^ int(answer[J]>>i&1)
            }
            if 2*ones > 1<<l-1 {
                x |= 1 << i
            }
        }
        if check(x) {
            return x, true
        }
    }
    return 0, false
}
```

::: pitfall pit:owfn-fixed-bit (The public word is part of the statement)
The theorem does not say that some fixed bit of $x$ is hidden. If one-way functions exist, then there is one whose value gives away each single bit $x_i$ of a part $x \in \{0, 1\}^n$ of its input with advantage $1/(2n)$ (@exr:owfn-first-bit). The theorem says that the xor of a random half of the bits is hidden, even when the adversary knows which bits enter.
:::

::: check chk:owfn-hard-core
1. Let $f(x) = x_1 x_2 \cdots x_{\lambda - 1}$ drop the last bit of $x$. Show that $b(x) = x_\lambda$ is a hard-core bit. Is $f$ one-way?
2. How many samples $\ell$ and how many votes for one bit does @thm:owfn-goldreich-levin use for $n = 256$ and $\varepsilon = 0.01$?
3. Are $r_1$, $r_2$ and $r_1 \oplus r_2$ independent? Are they pairwise independent?
:::
