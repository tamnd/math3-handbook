---
title: m-degrees
---

A reduction compares two sets. Sets that reduce to each other are equally hard, and we group them into one class.

::: definition def:tdeg-m-degree (m-degree)
Sets $A, B \subseteq \mathbb{N}$ are *m-equivalent*, written $A \equiv_m B$, if $A \le_m B$ and $B \le_m A$. The **m-degree** of $A$ is the class $\deg_m(A) = \{ B : B \equiv_m A \}$. We write $\deg_m(A) \le \deg_m(B)$ if $A \le_m B$. In the same way $\le_1$ gives $A \equiv_1 B$ and the $1$-degrees.
:::

::: lean def:tdeg-m-degree
:::

By @prop:rice-transitive, $\equiv_m$ is reflexive and transitive, and it is symmetric by its form. So it is an equivalence relation. The order is well defined: if $A \equiv_m A'$, $B \equiv_m B'$ and $A \le_m B$, then $A' \le_m A \le_m B \le_m B'$. For example, $K \equiv_1 K_0$ by @prop:rice-k-k0, so $\deg_m(K) = \deg_m(K_0)$.

The *join* of $A$ and $B$ is $A \oplus B = \{ 2x : x \in A \} \cup \{ 2x + 1 : x \in B \}$. It holds a copy of $A$ on the even numbers and a copy of $B$ on the odd numbers.

::: proposition prop:tdeg-m-order (The order of the m-degrees)
1. The relation $\le$ is a partial order on the m-degrees.
2. $\deg_m(A \oplus B)$ is the least upper bound of $\deg_m(A)$ and $\deg_m(B)$.
3. $\deg_m(\emptyset) = \{ \emptyset \}$ and $\deg_m(\mathbb{N}) = \{ \mathbb{N} \}$. If $A$ is decidable and $B \ne \emptyset, \mathbb{N}$, then $A \le_m B$.
4. A set that is m-equivalent to a c.e. set is c.e. Among the m-degrees of c.e. sets, $\deg_m(K)$ is the largest.
:::

::: proof
1. Reflexivity and transitivity come from @prop:rice-transitive. If $\deg_m(A) \le \deg_m(B) \le \deg_m(A)$, then $A \equiv_m B$, so the two degrees are equal.
2. The maps $x \mapsto 2x$ and $x \mapsto 2x + 1$ reduce $A$ and $B$ to $A \oplus B$. Let $f$ reduce $A$ to $C$ and $g$ reduce $B$ to $C$. Set $h(2x) = f(x)$ and $h(2x + 1) = g(x)$. Then $h$ is total and computable, and $h$ reduces $A \oplus B$ to $C$.
3. If $f$ reduces $B$ to $\emptyset$, then $x \in B \iff f(x) \in \emptyset$, so $B = \emptyset$. The case of $\mathbb{N}$ is the same. Now let $b \in B$ and $c \notin B$. The map $f(x) = b$ for $x \in A$ and $f(x) = c$ for $x \notin A$ is computable, since $A$ is decidable, and it reduces $A$ to $B$.
4. The first claim is @prop:cenum-union. Every c.e. set is $\le_1 K$ by @exr:rice-k-complete, and $K$ is c.e. (@prop:cenum-k-ce).
:::

::: lean prop:tdeg-m-order
:::

So the m-degrees of the decidable sets are $\{ \emptyset \}$, $\{ \mathbb{N} \}$ and one degree for all the others, which lies below every degree except the first two. @fig:tdeg-m-degrees draws some degrees of the volume. $K$ and $\overline{K}$ are incomparable. If $K \le_m \overline{K}$, then $\overline{K} \le_m K$ by @prop:rice-transitive, so $\overline{K}$ would be c.e. by @prop:cenum-union, against @prop:cenum-k-ce. The case $\overline{K} \le_m K$ is the same.

::: figure fig:tdeg-m-degrees {fig=f5-tdeg-m-degrees width=0.85}
Some m-degrees, with an arrow from $\deg_m(A)$ up to $\deg_m(B)$ when $A \le_m B$. Arrows that follow from others by transitivity are left out. The degrees of $\emptyset$ and $\mathbb{N}$ sit at the bottom and are incomparable. The even numbers stand for the other decidable sets. $K$ and $\overline{K}$ are incomparable, $K \oplus \overline{K}$ is their join, and $\mathrm{Tot}$ lies above all of them by @thm:ahier-tot.
:::

::: check chk:tdeg-m-degrees
1. Is $\{ 0 \}$ m-equivalent to the set of even numbers?
2. Is $K \oplus \overline{K}$ c.e.?
3. Why does part 3 of @prop:tdeg-m-order need $B \ne \emptyset, \mathbb{N}$?
:::
