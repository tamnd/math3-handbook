---
title: Posets
---

F1 defined a [[partial-order|partial order]] on a set as a relation that is reflexive, antisymmetric and transitive, and drew a finite poset by its [[hasse-diagram|Hasse diagram]]. This section adds the words that the rest of the chapter needs: chains and antichains, intervals, ranks and products.

We write $s \le t$ for the order of a poset $P$, where F1 writes $s \preceq t$, and $s < t$ when $s \le t$ and $s \ne t$. As in F1, $t$ covers $s$ when $s < t$ and no $u$ satisfies $s < u < t$. A least element of $P$, if there is one, is written $\hat{0}$, and a greatest element $\hat{1}$.

## Chains and antichains

::: definition def:mob-chain (Chain)
A **chain** in a poset $P$ is a subset $C \subseteq P$ in which each two elements are comparable: $s \le t$ or $t \le s$. A finite chain with $k + 1$ elements has the length $k$. A chain is maximal if no other element of $P$ can be added to it with the result still a chain.
:::

::: lean def:mob-chain
:::

::: definition def:mob-antichain (Antichain)
An **antichain** in a poset $P$ is a subset $A \subseteq P$ in which no two different elements are comparable.
:::

::: lean def:mob-antichain
:::

We write a finite chain as $u_0 < u_1 < \dots < u_k$. Its length counts the steps, not the elements. A chain and an antichain meet in at most one element, since two elements of both would be comparable and not comparable. @fig:mob-chains shows a chain and an antichain in the divisors of 36.

::: figure fig:mob-chains {fig=d2-mob-chains width=0.6}
The divisors of 36 under divisibility. The coloured path is the maximal chain $1 < 2 < 6 < 18 < 36$, of length 4. The three coloured discs in the middle row form the antichain $\{4, 6, 9\}$: no one of these numbers divides another. The chain and the antichain meet at 6.
:::

::: example ex:mob-chains-boolean (Chains and antichains of subsets)
Order the subsets of $[n]$ by inclusion. A maximal chain is $\varnothing \subset \{a_1\} \subset \{a_1, a_2\} \subset \dots \subset [n]$, where $a_1, \dots, a_n$ list $[n]$ in some order. So there are $n!$ maximal chains, each of length $n$. For each $k$, the $k$-subsets of $[n]$ form an antichain of size $\binom{n}{k}$, since two different sets of the same size do not contain each other.
:::

The largest antichain of subsets of $[n]$ has size $\binom{n}{\lfloor n/2 \rfloor}$. This is [Sperner's theorem]{.idx}, which a later volume on extremal combinatorics proves. A poset of size $n$ is a chain when its largest antichain has size 1, and an antichain when its longest chain has length 0. @exr:mob-mirsky shows how chains and antichains trade off.

## Intervals

::: definition def:mob-interval (Interval)
Let $P$ be a poset and $s \le t$ in $P$. The **interval** $[s, t]$ is the set of the $u \in P$ with $s \le u \le t$, with the order of $P$.
:::

::: lean def:mob-interval
:::

::: definition def:mob-locally-finite (Locally finite poset)
A poset is **locally finite** if each of its intervals is a finite set.
:::

::: lean def:mob-locally-finite
:::

An interval contains its ends, and $[s, s] = \{s\}$. Each interval $[s, t]$ is a poset with the least element $s$ and the greatest element $t$. Every finite poset is locally finite, and so are the next three infinite posets.

1. The numbers $0, 1, 2, \dots$ with the usual order. The interval $[s, t]$ is $\{s, s + 1, \dots, t\}$.
2. The positive integers ordered by [[divides|divisibility]]. The interval $[a, b]$ is the set of the multiples of $a$ that divide $b$.
3. The finite subsets of $\{1, 2, 3, \dots\}$ ordered by inclusion. The interval $[S, T]$ is the set of the sets between $S$ and $T$, and it has $2^{\lvert T \rvert - \lvert S \rvert}$ elements.

The rational numbers with the usual order are not locally finite, since $[0, 1]$ is infinite.

## Graded posets

The subsets of $[n]$ split into the levels of the sets of size $k$, and each step of a maximal chain goes up one level. Many posets in this chapter have such levels.

::: definition def:mob-graded (Graded poset) {lean="none: this library has only a rank function that goes up by 1 along covers, not the condition on the maximal chains"}
A finite poset $P$ with a least element $\hat{0}$ is **graded** of rank $n$ if each maximal chain of $P$ has length $n$. Its rank function $\rho$ gives to each $t \in P$ the length of a maximal chain of the interval $[\hat{0}, t]$.
:::

The rank function is well defined. Let $t \in P$, and fix a maximal chain $D$ of the elements $u \ge t$. A maximal chain of $[\hat{0}, t]$ followed by $D$ is a maximal chain of $P$, so its length is $n$ minus the length of $D$, the same for each chain of $[\hat{0}, t]$. The same argument gives $\rho(t) = \rho(s) + 1$ whenever $t$ covers $s$, and $\rho(\hat{0}) = 0$. So you read the rank of an element in the Hasse diagram as its number of steps above $\hat{0}$, along any path that goes up.

The four posets of the next section are all graded. The subsets of $[n]$ have the rank $\rho(S) = \lvert S \rvert$. The divisors of $n$ have as rank the number of prime factors of $d$, counted with repetition, so that $\rho(12) = 3$. The subspaces of $\mathbb{F}_p^n$ have their dimension as rank, and a set partition of $[n]$ into $k$ blocks has the rank $n - k$.

## Products

Let $P$ and $Q$ be posets. Their product $P \times Q$ is the set of the pairs $(s, s')$ with $s \in P$ and $s' \in Q$, ordered by $(s, s') \le (t, t')$ when $s \le t$ in $P$ and $s' \le t'$ in $Q$. This is a partial order, and the interval $[(s, s'), (t, t')]$ is the product $[s, t] \times [s', t']$. So the product of two locally finite posets is locally finite. The product of more than two posets is defined in the same way.

Write $C_k$ for the chain $\{0, 1, \dots, k\}$ with the usual order. The product $C_k \times C_m$ is a grid of $(k + 1)(m + 1)$ points. Two of the lattices of the next section are products of chains.

::: example ex:mob-divisors-product (Divisors as a product of chains)
Let $n = p_1^{a_1} \cdots p_r^{a_r}$ with different primes $p_i$. Each divisor of $n$ is $d = p_1^{e_1} \cdots p_r^{e_r}$ with $0 \le e_i \le a_i$, and $d \mid d'$ exactly when each exponent of $d$ is at most the exponent of $d'$. So $d \mapsto (e_1, \dots, e_r)$ is an isomorphism of the divisors of $n$ onto $C_{a_1} \times \dots \times C_{a_r}$. For $n = 36$ this is the grid $C_2 \times C_2$ of @fig:mob-chains. In the same way, a subset $S$ of $[n]$ is the vector of $n$ zeros and ones that marks its elements, and the subsets of $[n]$ form the product of $n$ copies of $C_1$.
:::

::: check chk:mob-posets
1. Find the length of a maximal chain in the divisors of 360, and the number of these chains.
2. Find an antichain of size 3 in the divisors of 30, and show that there is none of size 4.
3. List the interval $[2, 24]$ of the positive integers ordered by divisibility, and draw its Hasse diagram.
:::
