---
title: A long sum with a short answer
---

In this chapter each lattice is finite. So it has a least element $\hat{0}$ and a greatest element $\hat{1}$, and the [[mobius-function-poset|Möbius function]] $\mu = \zeta^{-1}$ of D2 Chapter 9 is defined on it (@def:mob-mobius). The values $\mu(s, t)$ are given for $s \le t$, and we work over the rational numbers. This section computes one value in two ways, a long way and a short way.

## The recursion on the partitions of four points

Take the [[partition-lattice|partition lattice]] $\Pi_4$ of the set $\{1, 2, 3, 4\}$, ordered by refinement (@def:mob-partition-lattice). We name a partition by its blocks with more than one element. So $12$ is the partition $\{\{1, 2\}, \{3\}, \{4\}\}$, and $13|24$ has the two blocks $\{1, 3\}$ and $\{2, 4\}$. The bottom $\hat{0}$ is the partition into single points, and the top $\hat{1}$ is the partition $1234$ with one block. @fig:mfl-partitions draws the 15 partitions.

The first form of @eq:mob-recursion gives $\mu(\hat{0}, x)$ as minus the sum of the values below $x$. We go up rank by rank.

- At the bottom, $\mu(\hat{0}, \hat{0}) = 1$.
- Each of the six partitions with one pair, such as $12$, covers only $\hat{0}$. So its value is $-1$.
- Below a block of three, such as $123$, lie $\hat{0}$ and the three pairs $12$, $13$, $23$. So $\mu(\hat{0}, 123) = -(1 - 3) = 2$. There are four such partitions.
- Below two pairs, such as $12|34$, lie $\hat{0}$, $12$ and $34$. So $\mu(\hat{0}, 12|34) = -(1 - 2) = 1$. There are three such partitions.
- Below $\hat{1}$ lie all the other 14 partitions, and

$$ \mu(\hat{0}, \hat{1}) = -(1 - 6 + 4 \cdot 2 + 3 \cdot 1) = -6 . $$ {#eq:mfl-long-sum}

So the long way needs 14 values and a sum over 14 terms. The result agrees with @thm:mob-partition-lattice, which gives $(-1)^3 \, 3! = -6$.

## A sum with five terms

Now fix the pair $a = 12$. The join $x \vee a$ in $\Pi_4$ is the partition that we get from $x$ when we merge the block of $1$ and the block of $2$. So $x \vee a = \hat{1}$ exactly when $x = \hat{1}$, or when $x$ has two blocks, one with $1$ and one with $2$. Besides $\hat{1}$ there are four such partitions: $134$, $234$, $13|24$ and $14|23$. They are the marked elements in the top half of @fig:mfl-partitions. Their values are $2$, $2$, $1$ and $1$. Now look at the sum of $\mu(\hat{0}, x)$ over the five partitions $x$ with $x \vee a = \hat{1}$:

$$ \mu(\hat{0}, \hat{1}) + 2 + 2 + 1 + 1 = -6 + 6 = 0 . $$

If we know in advance that this sum is $0$, then we get $\mu(\hat{0}, \hat{1}) = -6$ from four values and not from fourteen. The values $\mu(\hat{0}, 134)$ and the others are values in smaller lattices, the intervals $[\hat{0}, x]$. So a rule of this kind lets us compute $\mu$ by induction with few terms.

Why is the sum $0$? The partition lattice is not special here. In @sec:mfl-weisner we prove that for each finite lattice and each $a \ne \hat{0}$, the values $\mu(\hat{0}, x)$ over the elements $x$ with $x \vee a = \hat{1}$ have the sum $0$. That is Weisner's theorem. For $a = \hat{0}$ the rule fails: only $x = \hat{1}$ has $x \vee \hat{0} = \hat{1}$, and $\mu(\hat{0}, \hat{1}) = -6$ is not $0$.

## The plan of the chapter

1. @sec:mfl-mobius-algebra builds an algebra from the lattice, in which the Möbius function gives a basis of idempotents.
2. @sec:mfl-weisner uses this algebra to prove Weisner's theorem, and gets $\mu$ of the Boolean lattice in a few lines.
3. @sec:mfl-signs proves that the signs of $\mu$ alternate with the rank in a semimodular lattice.
4. @sec:mfl-crosscuts writes $\mu(\hat{0}, \hat{1})$ as a signed count of sets of atoms. So $\mu(\hat{0}, \hat{1}) = 0$ when $\hat{1}$ is not a join of atoms.
5. @sec:mfl-crapo writes $\mu(\hat{0}, \hat{1})$ as a sum over the complements of one element. So $\mu(\hat{0}, \hat{1}) = 0$ when an element has no complement.
6. @sec:mfl-closures moves $\mu$ through a closure operator, finds $\mu$ on the lattice of down-sets, and proves the reciprocity of the order polynomial.
7. @sec:mfl-determinant computes a determinant with $\mu$.

The Go package `examples/D13/mobiuslat` computes $\mu$ of a lattice in four ways: by the recursion, by Weisner's theorem, by the sets of atoms and by Crapo's theorem. Its tests compare the four results on all 78 lattices with at most 7 elements, and on $\Pi_n$ for $n \le 7$. Each theorem of this chapter was tested in this way before its proof was written.

::: check chk:mfl-opening

1. Compute $\mu(\hat{0}, \hat{1})$ in $\Pi_3$ with the recursion. Then compute it with the short sum for $a = 12$.
2. In $\Pi_4$, let $a = 12|34$. List the partitions $x$ with $x \vee a = \hat{1}$, and show that their values $\mu(\hat{0}, x)$ have the sum $0$.
:::
