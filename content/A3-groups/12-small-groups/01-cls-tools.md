---
title: The tools and the plan
---

Compare $D_4$ and $Q_8$. Both have 8 elements, and neither is abelian. In $D_4$ the turns $r$ and $r^3$ have order 4, while the half turn $r^2$ and the four reflections have order 2. In $Q_8$ the element $-1$ has order 2, and the six elements $\pm i$, $\pm j$, $\pm k$ have order 4, since $i^2 = j^2 = k^2 = -1$. So $D_4$ has five elements of order 2 and $Q_8$ has one. An isomorphism sends an element of order 2 to an element of order 2, so $D_4$ and $Q_8$ are not isomorphic. This count is the main invariant of the chapter.

## The order profile

::: definition def:cls-order-profile (Order profile)
Let $G$ be a finite group. The **order profile** of $G$ is the function that sends each integer $d \geq 1$ to the number of elements of order $d$ in $G$. We write it as a list of pairs $d{:}c$, one for each $d$ with $c \neq 0$ elements of order $d$.
:::

::: lean def:cls-order-profile
:::

So $D_4$ has the profile $1{:}1 \ 2{:}5 \ 4{:}2$, and $Q_8$ has the profile $1{:}1 \ 2{:}1 \ 4{:}6$. In every profile the counts add up to $|G|$, the count for $d = 1$ is 1, and each $d$ that occurs divides $|G|$, by Lagrange's theorem (@thm:cos-lagrange).

By @prop:grp-isomorphism-invariants, isomorphic groups have the same number of elements of each order. So isomorphic groups have the same [order profile]{.idx}, and two groups with different profiles are not isomorphic. The converse is false in general: @sec:cls-beyond shows two groups of order 16 with the same profile. Up to order 15 the converse is true, and @prop:cls-profiles-differ proves it.

Three kinds of groups have profiles that you can write down at once.

1. *Cyclic groups.* In $\mathbb{Z}/n$ the elements of order $d$ are the generators of the one subgroup of order $d$. So for each divisor $d$ of $n$ there are $\varphi(d)$ of them, as the proof of @prop:cos-phi-sum shows. For $n = 8$ the profile is $1{:}1 \ 2{:}1 \ 4{:}2 \ 8{:}4$.
2. *Products.* The order of $(a, b)$ in $A \times B$ is the least common multiple of the orders of $a$ and $b$. In $\mathbb{Z}/4 \times \mathbb{Z}/2$ the elements $(2, 0)$, $(0, 1)$ and $(2, 1)$ have order 2, and the four elements with first entry 1 or 3 have order 4. The profile is $1{:}1 \ 2{:}3 \ 4{:}4$.
3. *Dihedral groups.* In $D_n$ the $n$ reflections have order 2, and the turns form a cyclic group of order $n$. For odd $n$ the profile of $D_n$ is the profile of $\mathbb{Z}/n$ with $2{:}n$ added.

A program finds the profile of a group from its table. It computes the order of each element by repeated multiplication and counts.

::: algorithm alg:cls-order-profile (Order profile)
Input: the multiplication table of a finite group $G$, with the identity as element 0. Output: the order profile of $G$.

1. For each element $a$, multiply $a$ by itself until the product is the identity. The number of factors is the order of $a$.
2. Count the elements of each order.
:::

The package `smallgroups` does this in a few lines.

```go file=examples/A3/smallgroups/smallgroups.go region=profile
prof := map[int]int{}
for a := range t {
    prof[ElementOrder(t, a)]++
}
```

Each order takes at most $|G|$ products, so the work is at most $|G|^2$ products, a few hundred for the groups of this chapter.

## The tools

The proofs of this chapter use these results from earlier chapters.

1. *Lagrange.* The order of each element divides $|G|$ (@thm:cos-lagrange). A group of prime order is cyclic (@cor:cos-prime-order).
2. *Cauchy.* If a prime $p$ divides $|G|$, then $G$ has an element of order $p$ (@thm:act-cauchy).
3. *Sylow.* If $|G| = p^a m$ with $p \nmid m$, the number $n_p$ of Sylow $p$-subgroups divides $m$ and is 1 modulo $p$ (@thm:syl-third). All Sylow $p$-subgroups are conjugate (@thm:syl-second), so $n_p = 1$ exactly when the Sylow $p$-subgroup is normal.
4. *Index 2.* A subgroup of index 2 is normal (@prop:hom-index-two) and contains the square of every element (@lem:cos-index-two-squares).
5. *Semidirect products.* If $N$ is normal in $G$ and $H$ is a complement of $N$, then $G \cong N \rtimes_\varphi H$, where $\varphi$ is conjugation (@thm:sdp-internal-semidirect). Twists that differ by automorphisms give isomorphic groups (@prop:sdp-isomorphic-twists).
6. *Abelian groups.* If $n = p_1^{e_1} \cdots p_r^{e_r}$, there are $p(e_1) \cdots p(e_r)$ abelian groups of order $n$, where $p(e)$ is the number of partitions of $e$ (@prop:fab-count-p-power).
7. *Presentations.* If elements of a group satisfy the relators of a presentation, von Dyck's theorem gives a homomorphism from the presented group (@thm:pres-dyck).

The sixth tool settles the abelian groups. Since $p(1) = 1$, $p(2) = 2$ and $p(3) = 3$, the orders up to 15 have one abelian group each, except for 4, 9 and 12 with two each and 8 with three. That makes 20 abelian groups. The work of the chapter is to find the groups that are not abelian, and to show that there are no others.

## The plan

We sort the orders up to 15 by the shape of their factorization into primes:

| shape | orders | section |
| --- | --- | --- |
| $1$ and $p$ | 1, 2, 3, 5, 7, 11, 13 | @sec:cls-prime-squares |
| $p^2$ | 4, 9 | @sec:cls-prime-squares |
| $pq$ | 6, 10, 14, 15 | @sec:cls-pq |
| $p^3$ | 8 | @sec:cls-order-eight |
| $p^2 q$ | 12 | @sec:cls-order-twelve |

For each order we first show that every group of that order is isomorphic to one on a short list, and then we show that the groups on the list have different profiles. @sec:cls-table collects the results in one table.

::: check chk:cls-tools
1. Find the order profiles of $\mathbb{Z}/6$ and of $S_3$.
2. Find the order profile of $\mathbb{Z}/2 \times \mathbb{Z}/2 \times \mathbb{Z}/2$.
3. Use @prop:fab-count-p-power to count the abelian groups of order 8 and of order 12, and list them.
:::
