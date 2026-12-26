---
title: When are -1 and 2 squares?
---

By @prop:qres-multiplicative, the symbol of any $a$ is a product of the symbols of $-1$ and of primes. This section finds the first two, $\left(\frac{-1}{p}\right)$ and $\left(\frac{2}{p}\right)$, for all $p$ at once.

## The residue -1

Euler's criterion gives $\left(\frac{-1}{p}\right) \equiv (-1)^{(p-1)/2}$, and both sides are $\pm 1$, so they are equal. The exponent $(p - 1)/2$ is even exactly when $p \equiv 1 \pmod 4$. So $-1$ is a square modulo 5, 13, 17, 29, and not modulo 3, 7, 11, 19.

Wilson's theorem even gives a square root of $-1$. Pair each $k$ with $p - k \equiv -k$ in $(p - 1)! \equiv -1$ (@thm:zn-wilson):
$$
-1 \equiv (p - 1)! = \prod_{k=1}^{(p-1)/2} k (p - k) \equiv (-1)^{(p-1)/2} \Bigl( \bigl(\tfrac{p-1}{2}\bigr)! \Bigr)^2 \pmod p.
$$
For $p \equiv 1 \pmod 4$ the sign is $+1$, so $x = \bigl(\frac{p-1}{2}\bigr)!$ satisfies $x^2 \equiv -1$. For $p = 13$, $6! = 720 \equiv 5$, and $5^2 = 25 \equiv -1$. For large $p$ this root costs $p/2$ multiplications, and @sec:qres-roots finds one faster.

The residue $-1$ gives the first new result on primes.

::: proposition prop:qres-primes-4k1 (Primes of the form 4k + 1)
There are infinitely many primes $p \equiv 1 \pmod 4$.
:::

::: proof
Let $p_1, \dots, p_r$ be any finite list of primes $\equiv 1 \pmod 4$, and let $N = (2 p_1 \cdots p_r)^2 + 1$. Then $N > 1$ is odd, so it has an odd prime factor $q$. Since $(2 p_1 \cdots p_r)^2 \equiv -1 \pmod q$, $-1$ is a residue modulo $q$, and so $q \equiv 1 \pmod 4$. If $q$ were one of the $p_i$, it would divide $N - (2 p_1 \cdots p_r)^2 = 1$. So $q$ is a new prime $\equiv 1 \pmod 4$, and no finite list contains them all.
:::

::: lean prop:qres-primes-4k1
:::

For primes $\equiv 3 \pmod 4$ a simpler argument works, with the number $4 p_1 \cdots p_r - 1$: it is $\equiv 3 \pmod 4$, so one of its prime factors is $\equiv 3 \pmod 4$. For $1 \pmod 4$ this fails, since a product of primes $\equiv 3 \pmod 4$ can be $\equiv 1$, and we need the residue $-1$.

## Gauss's lemma

For the residue 2, Euler's criterion asks for $2^{(p-1)/2} \bmod p$, and no formula is visible. Gauss found another way to compute a symbol, by counting. It is called **Gauss's lemma**.

::: theorem thm:qres-gauss-lemma (Gauss's lemma)
Let $p$ be an odd prime, $p \nmid a$, and $h = (p - 1)/2$. Reduce the multiples $a, 2a, \dots, ha$ modulo $p$ to $0, \dots, p - 1$, and let $\mu$ be the number of them that are greater than $p/2$. Then
$$
\left(\frac{a}{p}\right) = (-1)^{\mu}.
$$
:::

::: proof
Let $r_k$ be the remainder of $ka$, for $k = 1, \dots, h$. Put $s_k = r_k$ if $r_k < p/2$ and $s_k = p - r_k$ otherwise. Then $1 \leq s_k \leq h$ and $ka \equiv \pm s_k$, with the sign $-$ exactly $\mu$ times. The $s_k$ are different: if $s_j = s_k$, then $ja \equiv \pm ka$, so $j \equiv \pm k$, and $j = k$, since $2 \leq j + k \leq p - 1$. So $s_1, \dots, s_h$ are the numbers $1, \dots, h$ in some order. Multiply the $h$ congruences $ka \equiv \pm s_k$:
$$
a^h \cdot h! \equiv (-1)^{\mu} \cdot h! \pmod p.
$$
Cancel the unit $h!$ to get $a^h \equiv (-1)^{\mu}$, and apply Euler's criterion.
:::

::: lean thm:qres-gauss-lemma
:::

The proof is the same idea as Fermat's theorem, where the multiples $a, 2a, \dots, (p - 1)a$ are the units in another order. Here only half of the multiples are used, and the signs are kept. @fig:qres-gauss-lemma shows $p = 13$ and $a = 5$: three of the six remainders lie above $13/2$, so $\left(\frac{5}{13}\right) = -1$.

::: figure fig:qres-gauss-lemma {fig=t1-qres-gauss-lemma width=0.95}
Gauss's lemma for $p = 13$ and $a = 5$. The remainders of $1 \cdot 5, \dots, 6 \cdot 5$ modulo 13 are 5, 10, 2, 7, 12, 4. Three of them (orange) lie above $p/2$, so $\mu = 3$ and $\left(\frac{5}{13}\right) = -1$.
:::

## The residue 2

For $a = 2$ the multiples $2, 4, \dots, 2h = p - 1$ are all below $p$, so no reduction is needed, and $\mu$ is the number of even numbers between $p/2$ and $p$.

::: theorem thm:qres-supplements (The supplementary laws)
Let $p$ be an odd prime. Then
$$
\left(\frac{-1}{p}\right) = (-1)^{(p-1)/2}, \qquad \left(\frac{2}{p}\right) = (-1)^{(p^2-1)/8}.
$$
So $-1$ is a residue exactly when $p \equiv 1 \pmod 4$, and $2$ is a residue exactly when $p \equiv \pm 1 \pmod 8$.
:::

::: proof
The first formula was proved above. For the second, $2k > p/2$ exactly when $k > p/4$, so $\mu = h - \lfloor p/4 \rfloor$. Write $p = 8m + r$ with $r \in \{1, 3, 5, 7\}$:

1. $r = 1$: $\mu = 4m - 2m = 2m$, even;
2. $r = 3$: $\mu = (4m + 1) - 2m$, odd;
3. $r = 5$: $\mu = (4m + 2) - (2m + 1)$, odd;
4. $r = 7$: $\mu = (4m + 3) - (2m + 1)$, even.

So $\left(\frac{2}{p}\right) = 1$ exactly when $p \equiv \pm 1 \pmod 8$. The exponent $(p^2 - 1)/8$ has the same parity: it is $8m^2 \pm 2m$ for $p = 8m \pm 1$, which is even, and $8m^2 \pm 6m + 1$ for $p = 8m \pm 3$, which is odd.
:::

::: lean thm:qres-supplements
:::

Multiplying the two laws gives $\left(\frac{-2}{p}\right) = 1$ exactly when $p \equiv 1$ or $3 \pmod 8$. @fig:qres-two collects the three symbols. For example, 2 is a square modulo 7, 17, 23 and 31: $3^2 \equiv 2 \pmod 7$ and $6^2 = 36 \equiv 2 \pmod{17}$.

::: figure fig:qres-two {fig=t1-qres-two width=0.95}
The symbols of $-1$, $2$ and $-2$ modulo $p$ depend only on $p \bmod 8$. Under each class are the primes below 60 in it.
:::

The same method as @prop:qres-primes-4k1 now gives more progressions. Let $P$ be the product of a finite list of primes in one class.

- Primes $p \equiv 3 \pmod 8$: let $N = P^2 + 2$ with $P$ odd. Then $N \equiv 3 \pmod 8$. Each prime $q \mid N$ has $\left(\frac{-2}{q}\right) = 1$, so $q \equiv 1$ or $3 \pmod 8$. They cannot all be $\equiv 1$, since then $N \equiv 1$. So some $q \equiv 3 \pmod 8$ divides $N$, and $q$ is not in the list.
- Primes $p \equiv 5 \pmod 8$: let $N = P^2 + 4 \equiv 5 \pmod 8$. Each prime $q \mid N$ has $\left(\frac{-1}{q}\right) = \left(\frac{-4}{q}\right) = 1$, so $q \equiv 1$ or $5 \pmod 8$, and as before some $q \equiv 5 \pmod 8$.
- Primes $p \equiv 1 \pmod 8$: let $N = (2P)^4 + 1$. For a prime $q \mid N$, $x = 2P$ has $x^4 \equiv -1$ and $x^8 \equiv 1$, so $\operatorname{ord}_q(x) = 8$, and $8 \mid q - 1$ by @prop:ord-divides.

@exr:qres-8k7 treats the last class, $7 \pmod 8$. Dirichlet proved that every progression $a, a + n, a + 2n, \dots$ with $\gcd(a, n) = 1$ has infinitely many primes, but his proof needs analysis. Chapter 10 says more.

::: check chk:qres-minus-one-two
1. For which of the primes 37, 43, 73, 79 is $-1$ a square? For which is 2 a square?
2. Use Gauss's lemma to compute $\left(\frac{3}{11}\right)$: reduce $3, 6, 9, 12, 15$ modulo 11 and count.
3. Find a square root of $-1$ modulo 17 from $8!$.
:::
