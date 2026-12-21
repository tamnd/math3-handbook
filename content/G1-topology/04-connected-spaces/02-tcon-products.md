---
title: Products
---

The plane is connected, and so is each $\mathbb{R}^n$. The reason is a property of products, and it holds for any family of connected spaces in the product topology of @def:spq-product.

::: theorem thm:tcon-products (Products of connected spaces)
Let $(X_i)_{i \in I}$ be connected spaces. Then $\prod_i X_i$ is connected.
:::

::: proof
If some $X_i$ is empty, the product is empty and connected. Otherwise let $X = \prod_i X_i$.

*Two factors.* Fix $b \in X_2$. For $x \in X_1$, the set $T_x = (X_1 \times \{ b \}) \cup (\{ x \} \times X_2)$ is the union of two connected sets that meet at $(x, b)$. Each of them is a homeomorphic copy of a factor, since the map $y \mapsto (x, y)$ is an embedding. So $T_x$ is connected by @thm:tcon-union. All the sets $T_x$ contain the line $X_1 \times \{ b \}$, and their union is $X_1 \times X_2$. So $X_1 \times X_2$ is connected. By induction, each finite product is connected.

*Any family.* Fix a point $a \in X$. For a finite set $F \subseteq I$, let $X_F$ be the set of the points $x \in X$ with $x_i = a_i$ for each $i \notin F$. This is a homeomorphic copy of $\prod_{i \in F} X_i$, so it is connected, and it contains $a$. By @thm:tcon-union the union $D$ of all the sets $X_F$ is connected. A basic open set $\prod_i U_i$ restricts the coordinates in a finite set $F$, and it meets $X_F$, so it meets $D$. So $D$ is dense in $X$, and $X = \overline{D}$ is connected by @thm:tcon-closure.
:::

::: lean thm:tcon-products
:::

The last step used the product topology: a basic open set restricts only finitely many coordinates. In the box topology of @def:spq-box this fails, and so does the theorem.

::: proposition prop:tcon-box (The box topology)
The space $\mathbb{R}^\omega$ with the box topology is not connected.
:::

::: proof
Let $U$ be the set of the bounded sequences and $V$ the set of the unbounded ones. They are disjoint, nonempty and cover $\mathbb{R}^\omega$. For $x \in \mathbb{R}^\omega$, the box $B = \prod_n (x_n - 1, x_n + 1)$ is open. Each $y \in B$ has $\lvert y_n - x_n \rvert < 1$ for all $n$, so $y$ is bounded exactly when $x$ is. So $B \subseteq U$ when $x \in U$, and $B \subseteq V$ when $x \in V$, and $U$ and $V$ are open.
:::

In the product topology the same sets are not open: a basic open set about $0$ holds sequences that are unbounded, since it leaves all but finitely many coordinates free.

::: check chk:tcon-products
1. Show that the product of the Sierpiński space with $[0, 1]$ is connected.
2. Is $X \times Y$ connected when $X$ is connected and $Y$ is a discrete space with two points?
3. Show that the set of the sequences that are $0$ from some index on is dense in $\mathbb{R}^\omega$ with the product topology, and that it is not dense with the box topology.
:::
