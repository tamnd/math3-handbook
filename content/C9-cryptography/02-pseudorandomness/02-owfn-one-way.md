---
title: One-way functions
---

## One-way functions {#sec:owfn-one-way}

Multiply $1019$ by $1031$ with a pencil: it takes a minute and gives $1050589$. Now find the two factors of $1050589$ with the same pencil. For two random primes of 512 bits the first task takes a computer about $2^{18}$ bit operations. Nobody has done the second in public. Many tasks have this shape. We name it, with an adversary and a law on the inputs.

::: definition def:owfn-one-way (One-way function)
Let $f : \{0, 1\}^* \to \{0, 1\}^*$ be computed by a deterministic polynomial-time algorithm. The inversion game goes as follows. $\mathcal{C}$ draws $x \leftarrow \{0, 1\}^\lambda$ and sends $1^\lambda$ and $y = f(x)$. The adversary $\mathcal{A}$ knows $f$, sees $1^\lambda$ and $y$, and sends a word $x'$. It wins if $f(x') = y$. The function $f$ is a **one-way function** if
$$ \Pr[\mathcal{A} \text{ wins}] = \Pr[f(\mathcal{A}(1^\lambda, f(x))) = f(x)] $$ {#eq:owfn-one-way}
is negligible for each efficient adversary $\mathcal{A}$.

A family of functions works in the same way. An efficient algorithm $\mathrm{Gen}(1^\lambda)$ draws an index $i$, and a second one draws $x$ from the domain $D_i$. $\mathcal{A}$ sees $1^\lambda$, $i$ and $f_i(x)$, and wins with any $x' \in D_i$ such that $f_i(x') = f_i(x)$.
:::

Three points of the definition matter. The input is random, so the function is hard on average, not only for some inputs. The adversary may find any preimage, so a constant function is not one-way, although nobody can find *the* input. And the challenger draws the input together with its solution $x$. The end of @sec:secd-link-d12 asked for these properties.

A family gives a single function: use the random bits of the two algorithms as the input, and output $(i, f_i(x))$. Whoever finds such bits for a given output also finds a preimage $x'$. So we state results for one function and use them for families.

::: definition def:owfn-one-way-permutation (One-way permutation)
A **one-way permutation** is a one-way function $f$ that maps $\{0, 1\}^\lambda$ bijectively onto itself for each $\lambda$. A one-way family has this name too if each $f_i$ is a bijection of $D_i$ onto itself and $x$ is uniform on $D_i$.
:::

For a one-way permutation the preimage is unique, and $f(x)$ is uniform when $x$ is. These two facts make the proofs of @sec:owfn-generators short. The candidates that are in use all come from number theory.

| Function | Easy direction | Hard direction | Permutation |
| --- | --- | --- | --- |
| $(p, q) \mapsto pq$ for random primes of $\lambda$ bits | one product | factoring | no |
| $x \mapsto x^2 \bmod N$ with $N = pq$ | one product | square roots modulo $N$ | yes, on the squares |
| $x \mapsto g^x \bmod p$ with a primitive root $g$ | @alg:zn-power-mod | the index of @def:ord-index | yes, on $\{1, \ldots, p - 1\}$ |

The last line is a permutation because $g^x$ takes each value in $\{1, \ldots, p - 1\}$ one time for $1 \le x \le p - 1$ (@thm:ord-primitive-p). The second line needs a condition on the primes.

::: proposition prop:owfn-squares (Squaring permutes the squares)
Let $N = pq$ with different primes $p \equiv q \equiv 3 \pmod 4$, and let $Q_N$ be the set of squares of units modulo $N$. Each element of $Q_N$ has exactly four square roots modulo $N$, and exactly one of them lies in $Q_N$. So $x \mapsto x^2$ is a bijection of $Q_N$ onto itself.
:::

::: proof
Let $d \in Q_N$. It has four roots by @prop:qres-mod-n-count. Modulo $p$ and $q$ they are the pairs $(\pm a, \pm b)$, with all four choices of signs. By Euler's criterion $-1$ is not a square modulo $p$, since $(p - 1)/2$ is odd. So exactly one of $a$ and $-a$ is a square modulo $p$, and in the same way exactly one of $b$ and $-b$ is a square modulo $q$. A unit is a square modulo $N$ exactly when it is one modulo $p$ and modulo $q$, by the Chinese remainder theorem. So one root of the four is in $Q_N$. The map is then onto and injective.
:::

How large is the gap between the two directions? @fig:owfn-one-way compares them for squaring. The best known way to find square roots modulo $N$ is to factor $N$, and Chapter 5 shows that this is no accident: roots give factors. The upper curve is an estimate for the number field sieve and no theorem [@katzlindell2020, Chapter 10].

::: figure fig:owfn-one-way {fig=c9-owfn-one-way width=0.86}
The base 2 logarithm of the number of steps against the number $n$ of bits of $N$. The lower curve is $2n^2$, one product and one reduction by the school method. The upper curve is the heuristic cost $\exp\bigl((64/9)^{1/3} (\ln N)^{1/3} (\ln \ln N)^{2/3}\bigr)$ of factoring, without its lower-order factor.
:::

From 1024 to 2048 bits the easy direction costs 4 times more. The hard direction goes from about $2^{87}$ to about $2^{117}$ steps. The user chooses $n$ so that one side is cheap and the other is out of reach.

No candidate is proved to be one-way, and here is the reason. Given $y$ and a word $u$, does some $x \in \{0, 1\}^\lambda$ that starts with $u$ satisfy $f(x) = y$? This question is in NP, with $x$ as the certificate. If $\mathrm{P} = \mathrm{NP}$, an adversary answers it in polynomial time and finds a preimage bit by bit, with $\lambda$ questions. So if $\mathrm{P} = \mathrm{NP}$, no one-way function exists. The other direction is open: $\mathrm{P} \ne \mathrm{NP}$ speaks of the worst case, and one-way functions need hardness on average.

The definition asks that every efficient adversary fails nearly always. A weaker demand is often easier to believe. Take the product of two random numbers of $\lambda$ bits that need not be prime. Many such products are easy to factor. But both numbers are prime with a probability of order $1/\lambda^2$, so if products of primes are hard, each adversary fails with at least about this probability. Repetition turns this into full strength.

::: proposition prop:owfn-weak-strong (Weak one-way functions give strong ones)
Let $f$ be computed by a deterministic polynomial-time algorithm, and let $p$ be a polynomial with positive integer values. Suppose that for each efficient $\mathcal{A}$ the probability @eq:owfn-one-way is at most $1 - 1/p(\lambda)$ for all large $\lambda$. Put $t = \lambda\, p(\lambda)$. Then
$$ g(x_1, \ldots, x_t) = (f(x_1), \ldots, f(x_t)), \qquad x_i \in \{0, 1\}^\lambda \text{ independent}, $$
is a one-way function.
:::

We use this result nowhere, and the text states it without proof. An adversary against $g$ need not treat the $t$ parts independently, so the bound $(1 - 1/p)^t$ does not follow at once. @exr:owfn-weak-strong asks for the full proof and gives a hint, and [@goldreich2001, Section 2.3] has it too.

::: pitfall pit:owfn-hides (One-way does not mean that the input is hidden)
A one-way function may show a large part of its input. If $h$ is one-way, then $f(x_1, x_2) = (x_1, h(x_2))$, with halves of the same length, is one-way, and it prints half of the input. An encryption of $x$ as $f(x)$ is therefore not safe. The next section finds one bit that is hidden.
:::

::: check chk:owfn-one-way
1. Is $f(x) = 0^{\lvert x \rvert}$, the word of zeros of the length of $x$, one-way?
2. Find the four square roots of $4$ modulo $77 = 7 \cdot 11$, and the one that is a square itself.
3. An adversary inverts $f$ with probability $2^{-20}$ for each $\lambda$. Is $f$ one-way?
:::
