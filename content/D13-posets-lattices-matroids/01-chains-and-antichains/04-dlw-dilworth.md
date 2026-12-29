---
title: Dilworth's theorem
---

The chains of @eq:dlw-five-chains came from a search, not from a rule. This section proves that a chain cover of size $w(P)$ always exists. The proof is the short induction of F. Galvin [@galvin1994]. At the end we see why the simple rule of @sec:dlw-mirsky has no mirror image.

::: theorem thm:dlw-dilworth (Dilworth's theorem) {lean="none: Mathlib has no theorem of Dilworth at commit fc4f59e577f; planned for Math3/D13/Ch01Dilworth.lean"}
Let $P$ be a finite poset. The least size of a chain cover of $P$ is $w(P)$, and $P$ has a chain partition with $w(P)$ members.
:::

This is **Dilworth's theorem**, published by R. P. Dilworth in 1950 [@dilworth1950]. Here is the plan of the proof, by induction on the number of elements.

1. Remove a maximal element $a$, and cover the rest by $w'$ disjoint chains.
2. In each chain, take the highest element that lies in some antichain with $w'$ elements. These elements form an antichain $X$.
3. If $a$ is above no element of $X$, then $X \cup \{a\}$ is a larger antichain, and $a$ gets a chain of its own.
4. If $a$ is above an element $x_i$ of $X$, remove $a$ and the part of the chain of $x_i$ up to $x_i$. The rest has width less than $w'$, and the induction covers it.

::: proof
By @prop:dlw-easy, each chain cover has at least $w(P)$ members, and by @prop:dlw-partition each chain cover gives a chain partition with no more members. So it is sufficient to prove that $P$ is the union of $w(P)$ chains. We prove this by induction on $\lvert P \rvert$, and we assume it for all posets with fewer elements. If $P$ is empty, the empty family is a cover of size $0 = w(P)$.

Let $P$ be nonempty, and let $a$ be a maximal element of $P$. Put $P' = P \setminus \{a\}$ and $w' = w(P')$. By the induction hypothesis and @prop:dlw-partition, $P'$ has a chain partition $C_1, \dots, C_{w'}$. Let $A$ be an antichain of $P'$ with $w'$ elements. It meets each $C_i$ at most once, and it has $w'$ elements in $w'$ disjoint chains. So it meets each $C_i$ in exactly one element.

So, for each $i$, some element of $C_i$ lies in an antichain of $P'$ with $w'$ elements. Let $x_i$ be the greatest such element of $C_i$; it exists since $C_i$ is a finite chain. Put $X = \{x_1, \dots, x_{w'}\}$.

*The set $X$ is an antichain.* Let $i \ne j$, and let $A$ be an antichain of $P'$ with $w'$ elements that contains $x_j$. Then $A$ meets $C_i$ in one element $y$, and $y \le x_i$ by the choice of $x_i$. Suppose that $x_i \le x_j$. Then $y \le x_i \le x_j$. But $y$ and $x_j$ are different elements of $A$, since they lie in the disjoint chains $C_i$ and $C_j$, so they are incomparable. This is a contradiction, so $x_i \not\le x_j$. We exchange $i$ and $j$ and find $x_j \not\le x_i$.

*Case 1: $a > x_i$ for no $i$.* The element $a$ is maximal in $P$, so $a < x_i$ is impossible, and $a \ne x_i$ since $x_i \in P'$. So the only way in which $a$ could be comparable with some $x_i$ is $a > x_i$, and this case excludes it. So $a$ is incomparable with each element of $X$, and $X \cup \{a\}$ is an antichain with $w' + 1$ elements. Each antichain of $P$ without $a$ lies in $P'$, so $w(P) \le w' + 1$, and so $w(P) = w' + 1$. The chains $C_1, \dots, C_{w'}$ and $\{a\}$ cover $P$ with $w(P)$ chains.

*Case 2: $a > x_i$ for some $i$.* Put $K = \{a\} \cup \{z \in C_i : z \le x_i\}$. The elements $z$ form a chain, and $a > x_i \ge z$ for each of them, so $K$ is a chain. We show that $w(P \setminus K) \le w' - 1$. Suppose that $P \setminus K$ has an antichain $A$ with $w'$ elements. Then $A \subseteq P'$, so $A$ meets $C_i$ in one element $z$. Since $z \notin K$, we have $z \not\le x_i$, so $z > x_i$, because $C_i$ is a chain. But $z$ lies in the antichain $A$ with $w'$ elements, and this contradicts the choice of $x_i$ as the greatest such element of $C_i$.

The poset $P \setminus K$ has fewer elements than $P$. By the induction hypothesis, it is the union of $w(P \setminus K) \le w' - 1$ chains. With the chain $K$, the poset $P$ is the union of at most $w'$ chains. The antichain $X$ lies in $P$, so $w' \le w(P)$, and by @prop:dlw-easy no cover has fewer than $w(P)$ chains. So $P$ is the union of exactly $w(P) = w'$ chains.
:::

In Case 2 the new cover does not keep the old chains. The elements of $C_i$ above $x_i$ leave the chain $C_i$, and the induction puts them into other chains. The next example shows this.

::: example ex:dlw-galvin (The two cases on six elements)
Let $P'$ have the five elements $b_1, b_2, b_3, c_1, c_2$ with $b_1 < b_2 < b_3 < c_2$ and $c_1 < b_3$, and the relations that follow from these. It has the chain partition $C_1 = \{b_1, b_2, b_3\}$ and $C_2 = \{c_1, c_2\}$. The element $c_1$ is incomparable with $b_1$ and $b_2$ and below all other elements, and $c_2$ is above all other elements. So the antichains with two elements are $\{b_1, c_1\}$ and $\{b_2, c_1\}$, and $w' = 2$. The rule of the proof gives $x_1 = b_2$ and $x_2 = c_1$, since no maximum antichain contains $b_3$ or $c_2$.

Now add a maximal element $a$. @fig:dlw-galvin shows the two cases.

1. Let $a > b_1$, and no other relation for $a$. Then $a$ is above neither $b_2$ nor $c_1$, so Case 1 applies. The set $\{b_2, c_1, a\}$ is an antichain, $w(P) = 3$, and $C_1$, $C_2$, $\{a\}$ is a least cover.
2. Let $a > b_2$, and so $a > b_1$. Then $a > x_1$, so Case 2 applies with $K = \{b_1, b_2, a\}$. The rest $\{c_1, b_3, c_2\}$ is a chain, since $c_1 < b_3 < c_2$. So $w(P) = 2$, and the least cover is $K$ and $\{c_1, b_3, c_2\}$. The element $b_3$ has moved from the chain of $b_1$ and $b_2$ to the chain of $c_1$.
:::

::: figure fig:dlw-galvin {fig=d13-dlw-galvin width=0.9}
Galvin's induction on the poset $P'$ of @ex:dlw-galvin with a new maximal element $a$. Left, Case 1: $a$ is above $b_1$ only, and the ringed antichain $\{b_2, c_1, a\}$ has three elements. Right, Case 2: $a$ is above $b_2$. The chain $K = \{b_1, b_2, a\}$ is removed, and the rest $c_1, b_3, c_2$ is one chain.
:::

## Why the proof of Mirsky does not turn over

For antichains, the heights gave a rule: put $x$ and $y$ together when $h(x) = h(y)$. A mirror rule for chains would put $x$ and $y$ together when $a(x) = a(y)$, where $a(x)$ is the size of a largest antichain that contains $x$. For the numbers 1 to 10, a program gives $a(1) = 1$, $a(2) = a(3) = 4$, and $a(x) = 5$ for $x = 4, \dots, 10$. The class of the value $5$ is $\{4, 5, \dots, 10\}$, and it is not a chain, since $4$ and $5$ are incomparable.

A second try is greedy: remove a longest chain, and repeat with the rest. This fails too. @exr:dlw-six asks for a poset with six elements in which no least chain cover contains a longest chain.

The two proofs differ for a reason. Mirsky's proof uses one fact about each pair: $x < y$ forces $h(x) < h(y)$. So a number that grows along each chain sorts the elements into antichains, and the numbers can be computed one element at a time. A chain partition needs the opposite: the elements of one class must be pairwise comparable. Comparability is not transitive: $2$ and $1$ are comparable, and $1$ and $3$ are comparable, but $2$ and $3$ are not. So $1$ can join the chain of $2$ or the chain of $3$, but not both, and the right choice depends on the other elements. So the proof of Dilworth must build the chains and change them as it goes, as in Case 2.

::: check chk:dlw-dilworth

1. In Case 1 of @ex:dlw-galvin, which antichain shows that $w(P) = 3$? Which elements does each of the three chains of the cover contain?
2. In the proof, why does each antichain of $P'$ with $w'$ elements meet each chain $C_i$?
3. Find a chain cover of the divisors of $12$ of size $2$, and an antichain with two elements.
:::
