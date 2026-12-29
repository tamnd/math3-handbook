---
title: Realizers
---

This section defines the dimension and proves that it is also the least number of chains whose product contains a copy of the poset. A linear extension $L$ of $P$ is a list of the elements (@def:lnx-extension). We write $x <_L y$ when $x$ comes before $y$ in $L$.

::: definition def:odm-dimension (Realizer and dimension) {lean="none: Mathlib has LinearExtension but no order dimension; planned for Math3/D13/Ch03Dimension.lean, which is not written yet"}
Let $P$ be a finite poset. A family $L_1, \dots, L_t$ of linear extensions of $P$ is a **realizer** of $P$ when it has the following property. For all $x, y \in P$, we have $x \le y$ in $P$ if and only if $x = y$ or $x <_{L_i} y$ for each $i$. The **dimension of a poset** $P$ that is not empty, written $\dim P$, is the least $t \ge 1$ such that $P$ has a realizer with $t$ linear extensions. The empty poset has dimension $0$.
:::

In other words, a realizer is a family of linear extensions whose intersection is the order of $P$. By @cor:lnx-intersection, the family of all linear extensions is a realizer, so the dimension exists and $\dim P \le e(P)$. The same extension may appear twice in a realizer. So if $P$ has a realizer with $t$ extensions, it has one with each larger number of extensions, and $\dim P \le t$.

If $x < y$, then each linear extension puts $x$ before $y$. So a family of linear extensions is a realizer exactly when it does the following: for each ordered pair $(x, y)$ with $x \parallel y$, some $L_i$ puts $y$ before $x$. We use this form in each proof below.

Here are the first cases. Let $P$ be a nonempty poset.

- $\dim P = 1$ if and only if $P$ is a chain. Indeed, a realizer with one extension $L$ gives $x \le y$ exactly when $x = y$ or $x <_L y$, so any two elements are comparable. A chain is its own unique linear extension.
- An antichain $x_1, \dots, x_n$ with $n \ge 2$ has dimension $2$. The list $x_1, \dots, x_n$ and the reversed list put each pair in both orders, and the antichain is not a chain.
- Let $Q$ be a nonempty subset of $P$ with the order of $P$. Then $\dim Q \le \dim P$. Delete the elements outside $Q$ from each list of a realizer of $P$. The results are linear extensions of $Q$, and they still put each incomparable pair of $Q$ in both orders.

::: example ex:odm-two-plus-one (A realizer of $2 + 1$)
Let $P = 2 + 1$, with $a < b$ and a third element $c$ that is incomparable to $a$ and to $b$. Take the two linear extensions
$$ L_1 = a \, b \, c, \qquad L_2 = c \, a \, b . $$
The incomparable ordered pairs are $(a, c)$, $(c, a)$, $(b, c)$ and $(c, b)$. The extension $L_2$ puts $c$ before $a$ and before $b$, and $L_1$ puts $a$ and $b$ before $c$. So $L_1, L_2$ is a realizer. Since $P$ is not a chain, $\dim (2 + 1) = 2$. @fig:odm-realizer shows the two lists.
:::

::: figure fig:odm-realizer {fig=d13-odm-realizer width=0.6}
Left: the poset $2 + 1$. Middle and right: the linear extensions $L_1 = a \, b \, c$ and $L_2 = c \, a \, b$, each read from the bottom up. The pair $a, c$ is in one order in $L_1$ and in the other order in $L_2$, and so is the pair $b, c$. The pair $a, b$ has $a$ first in both.
:::

The second form of the dimension uses products. The *product* of posets $P_1, \dots, P_d$ is the set $P_1 \times \dots \times P_d$ of the tuples $(u_1, \dots, u_d)$, with $(u_1, \dots, u_d) \le (v_1, \dots, v_d)$ when $u_i \le v_i$ for each $i$. A map $f \colon P \to Q$ between posets is an *order embedding* when $x \le y$ holds exactly when $f(x) \le f(y)$. An order embedding is injective: $f(x) = f(y)$ gives $x \le y$ and $y \le x$.

::: proposition prop:odm-embedding (Dimension by products of chains) {lean="none: Mathlib has OrderEmbedding and Pi.partialOrder; planned for Math3/D13/Ch03Dimension.lean, which is not written yet"}
Let $P$ be a nonempty finite poset and $d \ge 1$. Then $\dim P \le d$ if and only if there are chains $C_1, \dots, C_d$ and an order embedding $f \colon P \to C_1 \times \dots \times C_d$. So $\dim P$ is the least $d \ge 1$ for which such an embedding exists.
:::

::: proof
Let $L_1, \dots, L_d$ be a realizer of $P$, with repetitions if $\dim P < d$. Let $f_i(x)$ be the position of $x$ in $L_i$, a number in the chain $1 < 2 < \dots < n$, and let $f(x) = (f_1(x), \dots, f_d(x))$. If $x \le y$, then $f_i(x) \le f_i(y)$ for each $i$. If $f(x) \le f(y)$ and $x \ne y$, then the positions of $x$ and $y$ differ in each list, so $x <_{L_i} y$ for each $i$, and $x < y$ because the lists form a realizer. So $f$ is an order embedding into a product of $d$ chains.

Conversely, let $f = (f_1, \dots, f_d)$ be an order embedding into $C_1 \times \dots \times C_d$. Fix one linear extension $M$ of $P$. For each $i$, let $L_i$ list the elements of $P$ so that $x$ comes before $y$ when $f_i(x) < f_i(y)$, or when $f_i(x) = f_i(y)$ and $x <_M y$. This sorts $P$ by $f_i$ and breaks ties with $M$, so $L_i$ is a list of all elements. It is a linear extension: if $x < y$, then $f_i(x) \le f_i(y)$, and in the case of equality $x <_M y$. Now let $x \ne y$ with $x <_{L_i} y$ for each $i$. Then $f_i(x) \le f_i(y)$ for each $i$, so $f(x) \le f(y)$, and $x < y$ since $f$ is an order embedding. So $L_1, \dots, L_d$ is a realizer, and $\dim P \le d$.
:::

The second half of this proof turns an embedding into a realizer.

::: example ex:odm-twelve (The divisors of $12$ in the plane)
Each divisor of $12$ is $2^a 3^b$ with $0 \le a \le 2$ and $0 \le b \le 1$, and $2^a 3^b$ divides $2^{a'} 3^{b'}$ exactly when $a \le a'$ and $b \le b'$. So the map $2^a 3^b \mapsto (a, b)$ is an order embedding into the product of the chains $0 < 1 < 2$ and $0 < 1$. By @prop:odm-embedding the dimension is at most $2$, and it is $2$ since $2 \parallel 3$. Take $M = 1 \, 2 \, 3 \, 4 \, 6 \, 12$ to break ties. Sorting by $a$ and then by $b$ gives the realizer
$$ L_1 = 1 \, 3 \, 2 \, 6 \, 4 \, 12, \qquad L_2 = 1 \, 2 \, 4 \, 3 \, 6 \, 12 . $$
:::

::: check chk:odm-realizers

1. Let $P$ have three elements $a$, $b$ and $c$, with $a < c$ and $b < c$ only. Find $\dim P$ and a realizer.
2. Find an order embedding of the divisors of $18$ into a product of two chains, and a realizer with two extensions.
3. Why does a realizer of a poset with $n \ge 2$ elements never consist of one extension repeated, unless the poset is a chain?
:::
