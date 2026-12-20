---
title: Sum-free subsets
---

A set $A$ of integers is [[sum-free-set|sum-free]] if there are no $x, y \in A$ with $x + y \in A$, where $x = y$ is allowed (@def:sum-free). D1 used sum-free sets for Schur's theorem, which says that the numbers $1, \dots, N$ cannot be split into $r$ sum-free sets once $N$ is large (@thm:schur). Here we ask the opposite question. Given $n$ nonzero integers, how large a sum-free subset must they contain?

The numbers $1, \dots, n$ contain the sum-free set of the numbers above $n/2$, about half of them. For an arbitrary set no such interval need exist. A random multiplier moves the set into a sum-free interval modulo a prime, and the mean of a count does the rest.

## The middle third

Let $p = 3k + 2$ be a prime, and let $C = \{k + 1, \dots, 2k + 1\}$, a set of $k + 1$ residues modulo $p$. The sum of two elements of $C$ lies between $2k + 2$ and $4k + 2$. Modulo $p$, the numbers $2k + 2, \dots, 3k + 1$ stay above $2k + 1$, the number $3k + 2$ becomes $0$, and the numbers $3k + 3, \dots, 4k + 2$ become $1, \dots, k$. None of them lies in $C$. So $C$ is sum-free modulo $p$: there are no $x, y \in C$ with $x + y \equiv z \pmod p$ for some $z \in C$.

The set $C$ holds $k + 1$ of the $3k + 1$ nonzero residues, a little more than a third.

## The theorem

::: theorem thm:fmm-sum-free (Erdős)
Every set $B$ of $n$ nonzero integers contains a sum-free subset of more than $n/3$ elements.
:::

::: proof
First we find a prime $p \equiv 2 \pmod 3$ with $p > |b|$ for all $b \in B$. Let $M = \max_{b \in B} |b|$ and $N = 3 \cdot M! - 1$. Then $N > 1$, and no prime $q \le M$ divides $N$, since $q$ divides $M!$. Also $3$ does not divide $N$. If every prime factor of $N$ were $\equiv 1 \pmod 3$, then $N \equiv 1 \pmod 3$; but $N \equiv 2 \pmod 3$. So some prime factor $p$ of $N$ has $p \equiv 2 \pmod 3$ and $p > M$. Write $p = 3k + 2$, and let $C$ be the middle third above.

Choose $x$ uniformly from $\{1, \dots, p - 1\}$. Fix $b \in B$. Since $0 < |b| < p$, the residue of $b$ is nonzero, and $x \mapsto xb$ is a bijection of the nonzero residues modulo $p$. So the residue of $xb$ is uniform among them, and
$$
P(xb \bmod p \in C) = \frac{k + 1}{3k + 1} > \frac13.
$$
Let $A_x = \{b \in B : xb \bmod p \in C\}$. By @eq:fmm-mean-count,
$$
\mathbb{E}|A_x| = \sum_{b \in B} P(xb \bmod p \in C) = n \, \frac{k + 1}{3k + 1} > \frac{n}{3},
$$
and by @prop:dp-first-moment some $x$ has $|A_x| \ge \mathbb{E}|A_x| > n/3$.

The set $A_x$ is sum-free. If $b, b', b'' \in A_x$ had $b + b' = b''$, then $xb + xb' \equiv xb'' \pmod p$, with all three residues in $C$. This is impossible, since $C$ is sum-free modulo $p$.
:::

@fig:fmm-sum-free shows the proof at work on six numbers.

::: figure fig:fmm-sum-free {fig=d4-fmm-sum-free width=0.95}
A random multiplier for $B = \{2, 3, 5, 7, 11, 13\}$ with $p = 17 = 3 \cdot 5 + 2$ and the middle third $C = \{6, \dots, 11\}$. (a) The residues $2b$ modulo 17 on a circle, with $C$ as a thick arc. Three of them, $6$, $10$ and $9$, fall in $C$; they come from the sum-free set $\{3, 5, 13\}$. (b) The number of $b \in B$ with $xb \bmod 17 \in C$ for each $x = 1, \dots, 16$. The mean over $x$, dashed, is $6 \cdot 6/16 = 2.25$, above the dotted level $n/3 = 2$.
:::

The proof works modulo $p$ and returns to the integers at the end. A relation $b + b' = b''$ among integers survives reduction modulo $p$, but a relation modulo $p$ need not come from one among integers. So the set $A_x$ may be sum-free for a stronger reason than we need. The choice of a prime matters too. It makes $x \mapsto xb$ a bijection of the nonzero residues, so that each $b$ falls into $C$ with the same probability.

## The constant $1/3$

Is $1/3$ the right constant? For the set $\{1, \dots, n\}$ we found about $n/2$. Bourgain improved the bound to $(n + 2)/3$ with Fourier analysis. In the other direction, Eberhard, Green and Manners proved that the constant cannot be raised.

::: remark rem:fmm-sum-free-sharp
For every $\varepsilon > 0$ and every large $n$ there is a set of $n$ positive integers whose largest sum-free subset has fewer than $(1/3 + \varepsilon) n$ elements [@eberhard2014]. So $1/3$ is the best constant in @thm:fmm-sum-free. The proof uses the structure of sets with many additive relations and is far beyond this chapter.
:::

The random multiplier is a common tool. It replaces an arbitrary set by a well spread set, and the mean of the count then sees only the size of the target, here the middle third. The same idea works in any finite abelian group that has a large sum-free subset.

::: check chk:fmm-sum-free
1. Find a sum-free subset of $\{1, 2, 3, 4\}$ with more than $4/3$ elements.
2. Why is $C = \{2, 3\}$ sum-free modulo 5?
3. In @fig:fmm-sum-free, which numbers of $B$ fall in $C$ for $x = 1$?
:::
