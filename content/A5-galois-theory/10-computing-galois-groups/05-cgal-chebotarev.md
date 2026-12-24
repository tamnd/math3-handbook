---
title: Counting primes
---

Dedekind's theorem says which cycle types can occur as patterns. The next theorem, **Chebotarev's density theorem**, says how often each one occurs. For a set $S$ of primes, its *density* is the limit, if it exists, of the share of the primes $p \leq X$ that lie in $S$, as $X \to \infty$.

::: theorem thm:cgal-chebotarev (Chebotarev's density theorem) {lean="none: Chebotarev's density theorem is not in Mathlib, and its proof is beyond this volume"}
Let $f \in \mathbb{Z}[x]$ be monic and separable with group $G$ over $\mathbb{Q}$, and let $C$ be a conjugacy class of $G$. Then the primes $p \nmid \Delta(f)$ whose Frobenius class is $C$ have density $\lvert C\rvert / \lvert G\rvert$.
:::

We do not prove the theorem. Its proof uses complex analysis, through the zeta functions and $L$-functions of number fields, and it lies beyond this volume. The notes of the chapter give the sources.

A pattern sees only the cycle type of the Frobenius class, and a cycle type can contain several classes of $G$. Adding over those classes gives a coarser form. It already follows from the theorem that Frobenius proved in 1896 [@frobenius1896].

::: corollary cor:cgal-frobenius-density (The density of a pattern) {lean="none: the statement rests on Chebotarev's density theorem, which is not in Mathlib"}
In the setting of @thm:cgal-chebotarev, let $\lambda$ be a cycle type. The primes $p \nmid \Delta(f)$ with pattern $\lambda$ have density equal to the share of the elements of $G$ with cycle type $\lambda$. In particular, every cycle type that occurs in $G$ occurs as a pattern for infinitely many primes, and $f$ splits into linear factors modulo a set of primes of density $1/\lvert G\rvert$.
:::

::: proof
The primes with pattern $\lambda$ are the primes whose Frobenius class is one of the classes $C$ of $G$ that consist of elements of type $\lambda$, by @thm:cgal-dedekind. Their density is the sum of the $\lvert C\rvert / \lvert G\rvert$. A set of positive density is infinite. The pattern $1, 1, \dots, 1$ belongs only to the identity.
:::

## The cubic x³ − 2

For $x^3 - 2$ the group is $S_3$, with one identity, three transpositions and two 3-cycles. So the corollary predicts the patterns $1\,1\,1$, $1\,2$ and $3$ with the densities $1/6$, $1/2$ and $1/3$. The primes 2 and 3 divide $\Delta = -108$, and among the next 9998 primes the counts are 1634, 5010 and 3354. @fig:cgal-chebotarev follows the three shares as more primes come in.

::: figure fig:cgal-chebotarev {fig=a5-cgal-chebotarev width=0.95}
The shares of the three patterns of $x^3 - 2$ among the first $n$ primes other than 2 and 3, for $n$ up to 9998 on a log scale. The dashed lines are the densities $1/6$, $1/2$ and $1/3$ of @cor:cgal-frobenius-density.
:::

Here the theorem can be checked by hand, in part. If $p \equiv 2 \pmod 3$, then 3 does not divide $p - 1$, so $a \mapsto a^3$ is a bijection of $\mathbb{F}_p^\times$. Then 2 has exactly one cube root, and the pattern is $1\,2$. These primes have density $1/2$, by Dirichlet's theorem on primes in progressions. If $p \equiv 1 \pmod 3$, the cube roots of 2 in $\mathbb{F}_p$ number 3 or 0. The theorem gives these two cases the densities $1/6$ and $1/3$, since $S_3$ has one identity and two 3-cycles. The prime 31 has three roots, and 7 and 13 have none.

## The quintic x⁵ − 4x + 2

@ex:cgal-quintic-s5 showed that $x^5 - 4x + 2$ has group $S_5$. The cycle types of $S_5$ have the class sizes of @prop:alt-class-size. Only $p = 2$ and $p = 13259$ divide $\Delta$, so 9998 of the first 10000 primes count.

| pattern | $1^5$ | $1^3\,2$ | $1\,2^2$ | $1^2\,3$ | $2\,3$ | $1\,4$ | $5$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| elements of $S_5$ | 1 | 10 | 15 | 20 | 20 | 30 | 24 |
| predicted, $9998 \cdot k / 120$ | 83 | 833 | 1250 | 1666 | 1666 | 2500 | 2000 |
| counted | 69 | 820 | 1261 | 1667 | 1692 | 2555 | 1934 |

The opening figure of the chapter (@fig:cgal-opening) shows the same comparison for the first 200 primes. The agreement there is rougher, but the order of the seven shares is already right.

The counts can serve as a guess for $G$ when no proof is at hand. The patterns of the odd types, $1^3\,2$, $2\,3$ and $1\,4$, take $5067$ of the $9998$ primes, close to one half. For a group inside $A_5$ they would never occur. In degree 4 the five transitive groups have different shares of cycle types, so long counts point to one of them. The function `Shares` of the package returns the shares, and @exr:cgal-guess-from-shares compares the guesses with the function `Group`.

A guess is not a proof. Different groups of larger degree can have the same shares of every cycle type. For example, there are two groups of order 27 in which every element other than $e$ has order 3. Acting on themselves by left multiplication, both are transitive groups of degree 27 with the same shares. But Dedekind's theorem turns each observed pattern into a proof that $G$ contains that type. With enough types, a lemma such as the one in @ex:cgal-quintic-s5 proves that $G$ is all of $S_n$.

## Dirichlet's theorem as a special case

Take $f = \Phi_n$, with group $(\mathbb{Z}/n\mathbb{Z})^\times$ (@thm:cycl-galois-group). This group is abelian, so each class has one element. A closer look at the proof of @thm:cgal-dedekind, with the roots of $\bar\Phi_n$ numbered as the reductions of the powers of $\zeta$, shows that the Frobenius class of a prime $q \nmid n$ is the automorphism $\zeta \mapsto \zeta^q$. It matches the class of $q$ modulo $n$. So Chebotarev's theorem gives each residue class $a$ prime to $n$ the density $1/\varphi(n)$ among the primes. This is Dirichlet's theorem on primes in progressions, in the strong form. @prop:cycl-primes-1-mod-n proved the case $a = 1$ without the density.

::: check chk:cgal-chebotarev
1. What density of primes $p$ make $x^4 + 1$ split into linear factors modulo $p$? Which primes are they?
2. For an irreducible cubic with group $A_3$, which patterns occur, and with which densities?
3. The patterns of an irreducible quartic $f$ over 1000 primes include $1\,3$ and $4$. What can $G$ be?
:::
