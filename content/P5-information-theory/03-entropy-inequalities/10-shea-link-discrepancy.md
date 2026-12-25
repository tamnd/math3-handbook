---
title: Partial colorings in D4
---

## Partial colorings with entropy {#sec:shea-link-partial-coloring link=D4}

D4 colors the elements $1, \ldots, n$ with $+1$ and $-1$ such that each of many sets gets nearly the same number of both signs. An important step gives a [[partial-coloring|partial coloring]]: at least a fixed part of the elements has a sign, and the others have 0. The step takes two colorings with nearly the same sums on all sets, and half of their difference is a partial coloring. So D4 needs many colorings whose sums lie in the same small boxes. Its @prop:dsc-box-count finds them with weights and a count.

Entropy gives the same count. Let $\chi$ be a uniform random coloring, so $H(\chi) = n$. Let $B_j$ be the number of the box in which the sum over the $j$-th set lies, and let $B = (B_1, \ldots, B_m)$. The list $B$ is a function of $\chi$, so $n = H(B) + H(\chi \mid B)$. Subadditivity gives $H(B) \le H(B_1) + \cdots + H(B_m)$. Suppose that the sum on the right side is at most $c n$ for some $c < 1$. Then $H(\chi \mid B) \ge (1 - c) n$. This is a mean over the values $b$ of $B$. So some value $b$ has $H(\chi \mid B = b) \ge (1 - c) n$, and by @thm:entr-bounds at least $2^{(1 - c) n}$ colorings have the list $b$.

Neither the sets nor the boxes need any independence here, since subadditivity holds for all variables. What remains is to bound the entropy of one box number $B_j$. A set with $s$ elements has a sum of the size $\sqrt s$, and boxes that are much wider than $\sqrt s$, with the middle of one box at 0, make $H(B_j)$ small. D4 also needs two of these colorings that differ at many places, and it proves this from their large number.
