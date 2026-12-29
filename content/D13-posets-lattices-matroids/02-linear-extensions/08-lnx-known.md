---
title: What is known
---

This section gives the results on the conjecture without proofs. It ends with the claims of 2026, each with its date. None of these results is used in a proof of this book.

In 1984, J. Kahn and M. Saks proved a lower bound for $\delta(P)$ with geometric inequalities [@kahnsaks1984]. G. Brightwell, S. Felsner and W. T. Trotter raised it in 1995 [@brightwellfelsnertrotter1995]. In 1991, J. Kahn and N. Linial gave an easier proof of the weaker bound $1/(2e) \approx 0.1839$ [@kahnlinial1991; @chanpak2025, Section 13]. It uses the Brunn-Minkowski inequality, and @exr:lnx-centroid follows one step of it. The table lists the two best bounds and some classes of posets for which the conjecture is proved.

| Statement | Year | Source |
| --- | --- | --- |
| $\delta(P) \ge 3/11 \approx 0.2727$ for each finite poset that is not a chain | 1984 | [@kahnsaks1984] |
| $\delta(P) \ge (5 - \sqrt{5})/10 \approx 0.2764$ for each finite poset that is not a chain | 1995 | [@brightwellfelsnertrotter1995] |
| the conjecture for posets of width $2$ (@thm:lnx-width-two) | 1984 | [@linial1984] |
| the conjecture for semiorders | 1989 | [@brightwell1989] |
| the conjecture for posets with at most $14$ elements, by computer | 2026, not refereed | [@gupta2026] |

@fig:lnx-constants puts the two bounds on a line. Both are less than $1/3$, and the gap is still about $0.057$. In 1999 G. Brightwell published a paper with the title "Balanced pairs in partial orders" [@brightwell1999]. The preprint [@aireschanpakpanova2026, Section 1] lists more classes for which the conjecture is proved. Among them are the posets whose cover graph is a forest (2019). Another class is the N-free posets (2012). In an N-free poset, there are no four elements $a, b, c, d$ such that $c$ covers $a$ and $b$, $d$ covers $b$, and no other two of them are comparable. The condition is on covers, so an N-free poset can still contain the relations of such an $N$.

::: figure fig:lnx-constants {fig=d13-lnx-constants width=0.85}
The proved lower bounds for $\delta(P)$ on the line from $0$ to $1/2$, for posets that are not chains: $3/11$ from 1984 and $(5 - \sqrt{5})/10$ from 1995. The conjectured value $1/3$ is to the right of both. The value $1/2$ is the largest possible.
:::

A semiorder is a poset of a special kind: its elements can be given numbers $f(x)$ such that $x < y$ exactly when $f(x) + 1 < f(y)$. Some symmetries of a poset also give the bound $1/3$, and @exr:lnx-automorphism proves one such case.

Counting is hard in general. G. Brightwell and P. Winkler proved in 1991 that the computation of $e(P)$ is #P-complete [@brightwellwinkler1991]. So an algorithm that computes $e(P)$ in a time polynomial in $n$ would count the solutions of each problem in #P in polynomial time, and no such algorithm is known. The table of @alg:lnx-count works when the number of down-sets is small, for example when the width is small.

Three preprints of 2026 make claims about the conjecture. On 29 December 2026 none of them was refereed, and this chapter uses none of them in a proof.

- On 27 July 2026, A. Gupta reported a check by computer of Peczarski's gold partition conjecture for the posets with at most $14$ elements [@gupta2026]. That conjecture implies the $1/3$-$2/3$ conjecture [@gupta2026, Section 1.3]. The version of 30 July 2026 adds the balance constants of all $1338193159771$ posets with $14$ elements, up to isomorphism. The least value above $1/3$ is $37/106$, and exactly $128$ classes have the value $1/3$.
- On 25 September 2026, M. Aires, S. H. Chan, I. Pak and G. Panova claimed a bound $(5 - \sqrt{5})/10 + \varepsilon$ for some small $\varepsilon > 0$ [@aireschanpakpanova2026]. The abstract calls it the first general result towards the conjecture in over thirty years.
- On 16 December 2026, A. Aguilera claimed a proof of the conjecture with the cases of equality [@aguilera2026]. The claim is that $\delta(P) = 1/3$ exactly for the ordinal sums of single elements and copies of $2 + 1$ that are not chains, and $\delta(P) > 1/3 + 10^{-8}$ for each other poset that is not a chain. This is more than the conjecture. The abstract says that "a formal proof in Lean includes the finite calculations". The paper cites another claimed proof of December 2026 on the site Hexagon, and we know this second claim only from that citation.

On the same day as the bound above, 25 September 2026, M. Aires claimed a proof of a conjecture of Kahn and Saks [@aires2026]. The claim is that a sufficiently large width forces $\delta(P)$ to be arbitrarily close to $1/2$.

The count $128$ fits the claim of A. Aguilera above. The abstract of A. Gupta also says that each of the $128$ classes is such an ordinal sum. An ordinal sum of single elements and copies of $2 + 1$ with $14$ elements is a sequence of parts of sizes $1$ and $3$ with the sum $14$. There are $129$ such sequences, and one of them is the chain. The sequence can be read off the poset, so different sequences give posets that are not isomorphic. @exr:lnx-sums-of-two-one proves that the other $128$ posets have $\delta = 1/3$.

What comes next? @cor:lnx-intersection says that a poset is the intersection of all its linear extensions. Chapter 3 asks how few linear extensions are sufficient. This least number is the dimension of the poset.

::: check chk:lnx-known

1. Which is larger, $3/11$ or $(5 - \sqrt{5})/10$? Compute both to four places.
2. Why does each ordinal sum of single elements and copies of $2 + 1$ with at least one copy of $2 + 1$ show that the constant $1/3$ of the conjecture cannot be raised?
3. Count the sequences of parts $1$ and $3$ with the sum $7$. How many posets with $7$ elements have the form of the second question?
:::
