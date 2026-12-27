---
title: Which subgroups must exist?
---

By Lagrange's theorem the order of a subgroup divides the order of the group. The converse is false. The alternating group $A_5$ has order 60, and it has subgroups of the orders 1, 2, 3, 4, 5, 6, 10, 12 and 60. The divisors 15, 20 and 30 are missing. Sylow's theorem explains why 3, 4 and 5 are on the list. These numbers are the full powers of the primes in 60. But it says nothing on 12, 15 and 20, which are products of two such powers.

Now take another group of order 60, the product $S_3 \times D_5$ of the symmetry groups of a triangle and a pentagon. It has all of them: $S_3 \times \langle s \rangle$ of order 12 for a reflection $s$ of the pentagon, $\mathbb{Z}/3 \times \mathbb{Z}/5$ of order 15, and $\langle t \rangle \times D_5$ of order 20 for a reflection $t$ of the triangle. @fig:schz-opening compares the two groups.

::: figure fig:schz-opening {fig=a15-schz-opening width=0.95}
The twelve divisors of 60. A line goes up from a divisor to its product with one prime. A thick frame marks the divisors $d$ that are prime to $60/d$. Filled boxes are orders of subgroups, on the left for $A_5$ and on the right for $S_3 \times D_5$. On the left two thick frames are empty.
:::

The difference is that $S_3 \times D_5$ is [[solvable-group|solvable]] and $A_5$ is not. This chapter shows that solvable groups behave towards sets of primes as all groups behave towards one prime. Even more, this behavior is what makes a group solvable.

## Sets of primes

Let $\pi$ be a set of primes, and let $\pi'$ be the set of all other primes. A positive integer is a *$\pi$-number* if all its prime divisors lie in $\pi$. So 1 is a $\pi$-number for every $\pi$. A *$\pi$-group* is a group whose order is a $\pi$-number. For $\pi = \{p\}$ this is a [[p-group]], and we write $p'$ for $\{p\}'$. Two positive integers are *prime to each other* if they have no prime divisor in common.

The proofs of this chapter count orders again and again. Two lemmas collect what they need.

::: lemma lem:schz-dedekind (Dedekind's rule) {lean="none: Mathlib has it as the modular law of the lattice of subgroups"}
Let $A$, $B$ and $C$ be subgroups of $G$ with $A \le C$. Then $AB \cap C = A(B \cap C)$.
:::

::: proof
The right side lies in $AB$ and in $C$. Conversely let $c = ab$ with $c \in C$, $a \in A$ and $b \in B$. Then $b = a^{-1}c \in C$, so $c \in A(B \cap C)$.
:::

::: lemma lem:schz-coprime-index (Coprime orders and indices) {lean="none: small counting facts, Mathlib has parts of them under several names"}
Let $H$, $K$ and $N$ be subgroups of a finite group $G$.

1. If $|H|$ and $|K|$ are prime to each other, then $H \cap K = 1$ and $|HK| = |H|\,|K|$.
2. If $|G : H|$ and $|G : K|$ are prime to each other, then $G = HK$ and $|G : H \cap K| = |G : H|\,|G : K|$.
3. Let $N$ be normal, and let $|N|$ be prime to $|G : N|$. Then $N$ contains each subgroup of $G$ whose order divides $|N|$. A subgroup $H$ is a complement of $N$ if and only if $|H| = |G : N|$.
:::

::: proof
We use the product formula $|HK| = |H|\,|K|/|H \cap K|$, see @eq:cos-product-formula.

1. The order of $H \cap K$ divides $|H|$ and $|K|$, so it is 1.
2. The index $|G : H \cap K|$ is a multiple of $|G : H|$ and of $|G : K|$, and hence of their product. So $|H \cap K| \le |H|\,|K|/|G|$. The product formula gives $|HK| \ge |G|$. So $HK = G$, and equality holds everywhere.
3. Let $|U|$ divide $|N|$. The image of $U$ in $G/N$ has an order that divides $|N|$ and $|G : N|$. So the image is trivial, and $U \le N$. If $H$ is a complement, then $H \cong G/N$ has the order $|G : N|$. Conversely, if $|H| = |G : N|$, then $N \cap H = 1$ and $|NH| = |G|$ by part 1.
:::

Part 3 says that a complement of such an $N$ is a subgroup of the right order, no more. It does not say that there is one.

::: example ex:schz-no-fifteen (The missing orders of $A_5$)
Let $H \le A_5$ have index 3 or 4. The action on the cosets of $H$ is a homomorphism from $A_5$ to $S_3$ or $S_4$ (@prop:act-coset-action). It is not trivial, because the action is transitive. As $A_5$ is simple, the kernel is 1. But 60 is larger than $|S_4| = 24$. So $A_5$ has no subgroup of order 20 or 15. A subgroup of index 2 would be normal, so there is none of order 30.
:::

The sections go from one normal subgroup to all sets of primes. Sections 3.2 and 3.3 find a complement of $N$ when $|N|$ is prime to $|G : N|$. Section 3.4 turns this into a tool for groups of automorphisms. Sections 3.5 to 3.7 treat solvable groups, and Section 3.8 a class between the nilpotent and the solvable ones. Section 3.9 computes.

::: check chk:schz-opening
1. For which divisors $d$ of 168 is $d$ prime to $168/d$?
2. A group of order 60 has subgroups $H$ of order 12 and $K$ of order 20. Find $|H \cap K|$ and $HK$.
3. Let $N \trianglelefteq G$ with $|N|$ prime to $|G : N|$. Show that $N$ is the set of all $x \in G$ with $x^{|N|} = 1$.
:::
