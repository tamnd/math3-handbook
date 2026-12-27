---
title: A field that is made of all prime fields
---

Each prime $p$ gives a finite field $\mathbb{F}_p$. This section makes one field out of all of them, and asks which sentences are true in it.

## One residue for each prime

Let $P$ be the set of the prime numbers, and let $U$ be an ultrafilter on $P$ that is not principal. F2 defines an ultrafilter on a set through the Boolean algebra of the subsets, and F3 defines it as a filter (@def:club-ultrafilter). Both mean the same thing: a set $U$ of subsets of $P$ that does not contain $\emptyset$, is closed under finite intersections and supersets, and contains $S$ or $P \setminus S$ for each $S \subseteq P$. Such an ultrafilter exists on each infinite set (@thm:club-ultrafilter-exists). Since it is not principal, it contains no finite set, so it contains each set with a finite complement.

A statement is true *for $U$-almost all $p$* if the set of the primes for which it is true lies in $U$. Let
$$ \mathbb{K} = \prod_{p \in P} \mathbb{F}_p / U . $$
An element of $\mathbb{K}$ is the class $[a]$ of a function $a$ on $P$ with $a(p) \in \mathbb{F}_p$ for each $p$. Two functions $a$ and $b$ have the same class if $a(p) = b(p)$ for $U$-almost all $p$. We add and multiply classes at each prime: $[a] + [b] = [a + b]$ and $[a] \cdot [b] = [a \cdot b]$.

::: example ex:ulpr-five-entries (The sum of two classes, with five entries)
Let $a(p) = n$ if $p$ is the prime with number $n$ in the list $2, 3, 5, 7, 11, \dots$, and let $b(p) = p - 1$, both modulo $p$. The first five entries are as follows.

| $p$ | 2 | 3 | 5 | 7 | 11 |
| --- | --- | --- | --- | --- | --- |
| $a(p)$ | 1 | 2 | 3 | 4 | 5 |
| $b(p)$ | 1 | 2 | 4 | 6 | 10 |
| $a(p) + b(p)$ | 0 | 1 | 2 | 3 | 4 |
| $a(p) \cdot b(p)$ | 1 | 1 | 2 | 3 | 6 |

Here $[b] = -1$, because $b(p) + 1 = 0$ for each $p$. So the third line gives $[a] - 1$ and the fourth line gives $-[a]$. If we replace the first three entries of $a$ by $0$, the first three entries of the sum change to $1, 2, 4$. The class of the sum is the same, since only finitely many entries changed.

The element $[a]$ is no integer: for an integer $m$ we have $a(p) = m$ in $\mathbb{F}_p$ for finitely many $p$ only. Indeed $0 < n < p$ for the prime $p$ with number $n$. If $p > \lvert m \rvert$, then $n = m$ or $n = p + m$. The first happens for at most one $p$. The second says $p - n = -m$, and this happens for finitely many $p$, because the difference $p - n$ grows by at least 1 from each odd prime to the next.
:::

## What is true in the new field

By the theorem of Łoś (@thm:lsk-los), a sentence $\sigma$ is true in $\mathbb{K}$ if and only if the set $\{p \in P : \mathbb{F}_p \models \sigma\}$ lies in $U$. In particular, $\sigma$ is true in $\mathbb{K}$ if it is true in $\mathbb{F}_p$ for all but finitely many $p$.

::: example ex:ulpr-characteristic (Characteristic zero)
The axioms of fields are finitely many sentences in the language $\{0, 1, +, -, \cdot\}$ of rings. They are true in each $\mathbb{F}_p$, so $\mathbb{K}$ is a field.

The sentence $\exists x \, (x \cdot (1 + 1) = 1)$ is false in $\mathbb{F}_2$ and true in each other $\mathbb{F}_p$. So it is true in $\mathbb{K}$: the element $1 + 1$ has an inverse. This is the list $h$ of @fig:ulpr-opening. In the same way let $q$ be a prime, and let $\chi_q$ be the sentence that says that the sum of $q$ terms $1$ is $0$. It is true in $\mathbb{F}_q$ and in no other $\mathbb{F}_p$. The set $\{q\}$ is not in $U$, so $\chi_q$ is false in $\mathbb{K}$. This holds for each $q$, so $\mathbb{K}$ has characteristic 0, and it contains the field $\mathbb{Q}$.
:::

So a field of characteristic 0 can satisfy each sentence that all finite fields satisfy. For example, a finite field has exactly one extension of each degree, up to isomorphism, and Section 3.7 writes this fact as a list of sentences. So $\mathbb{K}$ has exactly one extension of each degree. The field $\mathbb{Q}$ is different: it has infinitely many extensions of degree 2.

## A sentence that depends on the ultrafilter

Is $-1$ a square in $\mathbb{K}$? In $\mathbb{F}_p$ the answer changes with $p$, as in @fig:ulpr-squares.

::: figure fig:ulpr-squares {fig=f8-ulpr-squares width=0.9}
The primes below 60. The filled boxes contain the primes $p$ for which $-1$ is a square in $\mathbb{F}_p$: the prime 2 and the primes that have the form $4k + 1$. The hollow boxes contain the primes that have the form $4k + 3$. Both kinds go on without end, and the picture does not say which kind lies in $U$.
:::

::: proposition prop:ulpr-minus-one (The square root of $-1$)
1. $-1$ is a square in $\mathbb{F}_p$ if and only if $p = 2$ or $p$ has the form $4k + 1$.
2. The set $S$ of these primes and its complement in $P$ are infinite.
3. There are nonprincipal ultrafilters $U$ and $V$ on $P$ such that $-1$ is a square in $\prod_p \mathbb{F}_p / U$ and is not a square in $\prod_p \mathbb{F}_p / V$.
:::

::: proof
1. In $\mathbb{F}_2$ we have $-1 = 1 = 1^2$. Let $p$ be odd. The group $\mathbb{F}_p^\times$ is cyclic of the even order $p - 1$ (@prop:ffld-generators), and $-1$ is its only element of order 2. If $s^2 = -1$, then $s$ has order 4, so 4 divides $p - 1$. Conversely, let $p = 4k + 1$ and let $g$ be a generator. Then $g^{2k}$ has order 2, so $(g^k)^2 = -1$.
2. Let $n \geq 2$. The number $(n!)^2 + 1$ has a prime factor $p$. Then $p > n$, and $n!$ is a square root of $-1$ modulo $p$, so $p \in S$. The number $4 \cdot n! - 1$ is odd. If all its prime factors had the form $4k + 1$, their product would have this form too, but $4 \cdot n! - 1$ has the form $4k + 3$. So it has a prime factor $p$ of the form $4k + 3$, and $p > n$. Since $n$ was arbitrary, both sets are infinite.
3. Let $\mathcal{X}$ contain $S$ and all subsets of $P$ with a finite complement. An intersection of finitely many members of $\mathcal{X}$ contains $S$ without finitely many points, so it is not empty. By @lem:lsk-fip there is an ultrafilter $U \supseteq \mathcal{X}$. It contains the complement of each point, so it is not principal. By the theorem of Łoś and $S \in U$, the sentence $\exists x \, (x \cdot x + 1 = 0)$ is true in the ultraproduct. The same argument with $P \setminus S$ in place of $S$ gives $V$.
:::

So "the ultraproduct of all $\mathbb{F}_p$" has no meaning without $U$, and the two fields of part 3 are not isomorphic. We cannot say which of the two fields belongs to a given $U$ before we know if $S \in U$. The proof that $U$ exists uses the axiom of choice, and it gives no rule that decides this for each set of primes.

::: pitfall pit:ulpr-infinite-not-large (An infinite set need not be large)
A sentence that is true in infinitely many $\mathbb{F}_p$ need not be true in $\mathbb{K}$. "All but finitely many $p$" is enough, and "infinitely many $p$" is necessary, for a nonprincipal $U$. Between the two, the ultrafilter decides.
:::

::: check chk:ulpr-opening
1. Let $a(p) = 1$ for $p < 100$ and $a(p) = 0$ for $p > 100$. Which element of $\mathbb{K}$ is $[a]$?
2. How many solutions can the equation $x^2 = -1$ have in $\mathbb{K}$?
3. Let $W$ be the principal ultrafilter of the prime 5. Which field is $\prod_p \mathbb{F}_p / W$? Is $-1$ a square in it?
:::
