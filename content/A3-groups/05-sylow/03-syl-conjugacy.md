---
title: Conjugacy and the number of Sylow subgroups
---

If $P$ is a Sylow $p$-subgroup of $G$, then so is each conjugate $gPg^{-1}$, since conjugation by $g$ is an automorphism of $G$ and keeps orders. The second theorem says that there are no others: the Sylow $p$-subgroups form one class under conjugation. The third theorem counts them. Both proofs let a $p$-group act and count its fixed points modulo $p$, by @prop:act-fixed-points-mod-p.

## The second theorem

::: theorem thm:syl-second (The second Sylow theorem)
Let $G$ be a finite group, $P$ a Sylow $p$-subgroup of $G$ and $Q$ a $p$-subgroup of $G$. Then $Q \subseteq gPg^{-1}$ for some $g \in G$. In particular, any two Sylow $p$-subgroups of $G$ are conjugate.
:::

::: proof
Let $X = G/P$ be the set of the left cosets of $P$. It has $[G : P] = m$ elements, and $p \nmid m$. Let $Q$ act on $X$ by left multiplication, $q \cdot gP = qgP$. Since $Q$ is a $p$-group, @prop:act-fixed-points-mod-p gives $|X^Q| \equiv m \not\equiv 0 \pmod p$. So some coset $gP$ is fixed by every $q \in Q$.

Now $qgP = gP$ means $g^{-1} q g \in P$, that is, $q \in gPg^{-1}$. So $Q \subseteq gPg^{-1}$. If $Q$ is a Sylow $p$-subgroup as well, then $Q$ and $gPg^{-1}$ both have $p^k$ elements, so $Q = gPg^{-1}$.
:::

::: lean thm:syl-second
:::

The theorem has a second reading. Every $p$-subgroup lies in a Sylow $p$-subgroup, so the Sylow $p$-subgroups are the largest $p$-subgroups. For example, each subgroup of order 2 or 4 of $S_4$ lies in one of the three copies of $D_4$ in @fig:syl-s4-two-subgroups.

::: figure fig:syl-s4-two-subgroups {fig=a3-syl-s4-two-subgroups width=0.9}
The three Sylow 2-subgroups of $S_4$. Each is the symmetry group of a square whose corners carry the labels 1 to 4 in some order round the square, and each keeps the pair of diagonals of its square. There are three ways to split $\{1, 2, 3, 4\}$ into two pairs, so there are three squares.
:::

The three subgroups in the figure are conjugate. The permutation $(3\ 4)$ relabels the first square as the second, so it conjugates the first subgroup to the second. In the same way $(2\ 3)$ conjugates the first subgroup to the third.

## The third theorem

Write $N_G(P) = \{g \in G : gPg^{-1} = P\}$ for the normalizer of $P$, as in @def:act-centralizer. It is a subgroup that contains $P$.

::: theorem thm:syl-third (The third Sylow theorem)
Let $G$ be a finite group with $|G| = p^k m$ and $p \nmid m$, and let $P$ be a Sylow $p$-subgroup. Then:

1. $n_p = [G : N_G(P)]$;
2. $n_p$ divides $m$;
3. $n_p \equiv 1 \pmod p$.
:::

::: proof
Let $G$ act on $\operatorname{Syl}_p(G)$ by conjugation, $g \cdot Q = gQg^{-1}$. By @thm:syl-second this action has one orbit, the conjugates of $P$. The stabilizer of $P$ is $N_G(P)$, so by @prop:act-class-size the orbit has $[G : N_G(P)]$ elements. This proves part 1.

For part 2, $P \subseteq N_G(P) \subseteq G$, so the tower law (@prop:cos-index-tower) gives $m = [G : P] = [G : N_G(P)] \, [N_G(P) : P] = n_p \, [N_G(P) : P]$. So $n_p$ divides $m$.

For part 3, let the subgroup $P$ act on $\operatorname{Syl}_p(G)$ by conjugation. By @prop:act-fixed-points-mod-p, $n_p$ is congruent modulo $p$ to the number of fixed points. The subgroup $P$ is a fixed point. Let $Q$ be any fixed point, so $xQx^{-1} = Q$ for all $x \in P$, that is, $P \subseteq N_G(Q)$. Then $P$ and $Q$ are subgroups of $N_G(Q)$ of order $p^k$. Since $|N_G(Q)|$ divides $|G|$, they are Sylow $p$-subgroups of $N_G(Q)$. By @thm:syl-second, applied in the group $N_G(Q)$, there is $y \in N_G(Q)$ with $P = yQy^{-1}$. But $yQy^{-1} = Q$ by the definition of $N_G(Q)$. So $P = Q$, there is exactly one fixed point, and $n_p \equiv 1 \pmod p$.
:::

::: lean thm:syl-third
:::

::: corollary cor:syl-normal-iff-unique (A normal Sylow subgroup)
Let $P$ be a Sylow $p$-subgroup of $G$. Then $n_p = 1$ exactly when $P$ is normal in $G$.
:::

::: proof
By @thm:syl-second the Sylow $p$-subgroups are the conjugates $gPg^{-1}$. So $n_p = 1$ exactly when $gPg^{-1} = P$ for all $g$, which is the definition of a normal subgroup.
:::

::: lean cor:syl-normal-iff-unique
:::

::: example ex:syl-counts (The counts in S4 and A5)
1. In $S_4$, of order $24 = 8 \cdot 3$, the theorem allows $n_2 \in \{1, 3\}$ and $n_3 \in \{1, 4\}$. A copy of $D_4$ is not normal: $(3\ 4)$ conjugates it to another copy. So $n_2 = 3$, and $N_{S_4}(D_4) = D_4$, of index 3. The four subgroups of order 3 give $n_3 = 4$, and the normalizer of $\langle (1\ 2\ 3) \rangle$ is the copy of $S_3$ that fixes 4, of index 4.
2. In $A_5$, of order $60 = 4 \cdot 3 \cdot 5$, the theorem allows $n_5 \in \{1, 6\}$, $n_3 \in \{1, 4, 10\}$ and $n_2 \in \{1, 3, 5, 15\}$. The 24 elements of order 5 lie in subgroups of order 5, each with 4 of them, and two such subgroups meet only in $e$. So $n_5 = 24/4 = 6$. In the same way the 20 elements of order 3 give $n_3 = 20/2 = 10$. Last, let $V$ be the copy of $V_4$ that fixes 5. An element $g$ that normalizes $V$ conjugates its elements to elements that fix $g(5)$, so $g(5) = 5$. Hence $N_{A_5}(V)$ is the group of the 12 even permutations that fix 5, and $n_2 = 60/12 = 5$.
:::

## The allowed counts

Before you look for Sylow subgroups, the third theorem tells you what to expect. Write $|G| = p^k m$ with $p \nmid m$. Then $n_p$ is a divisor $d$ of $m$ with $d \equiv 1 \pmod p$. A short program lists these divisors.

::: algorithm alg:syl-admissible (The allowed numbers of Sylow subgroups)
Input: an order $n$ and a prime $p$. Output: the numbers $n_p$ that @thm:syl-third allows for a group of order $n$.

1. Divide $n$ by $p$ as long as the quotient is an integer, to get $n = p^k m$ with $p \nmid m$.
2. For $d = 1, 2, \dots, m$, keep $d$ when $d$ divides $m$ and $d \equiv 1 \pmod p$.
3. Return the list of the kept $d$.
:::

```go file=examples/A3/sylow/sylow.go region=admissible
_, m := Split(n, p)
var ds []int
for d := 1; d <= m; d++ {
    if m%d == 0 && d%p == 1%p {
        ds = append(ds, d)
    }
}
return ds
```

For $n = 60$ the function returns $\{1, 3, 5, 15\}$ for $p = 2$, $\{1, 4, 10\}$ for $p = 3$ and $\{1, 6\}$ for $p = 5$, as in @ex:syl-counts. The package also has a function `Subgroups` that finds the Sylow subgroups of a small group from its Cayley table. It starts from $\{e\}$ and adds one element at a time whose order is a power of $p$, with the closure of Chapter 2. The tests check the counts for $S_3$, $S_4$, $A_4$, $A_5$, $D_5$ and $\mathbb{Z}/12$, and the counts of @sec:syl-matrix for $\mathrm{GL}_3(\mathbb{F}_2)$.

::: check chk:syl-conjugacy
1. A group has exactly one subgroup of order 7 and it has order 21. Why is this subgroup normal?
2. List the values of $n_2$ and $n_3$ that @thm:syl-third allows for a group of order 48.
3. A group of order 24 has $n_3 = 4$. What is the order of the normalizer of a Sylow 3-subgroup?
4. Why are two distinct subgroups of order 5 of a group disjoint apart from $e$?
:::
