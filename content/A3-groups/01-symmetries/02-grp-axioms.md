---
title: The axioms
---

The four rules of the triangle table make sense for any set with a way to combine two elements. This section states them as axioms, gives the first consequences, and shows that a product of many factors needs no brackets.

## Groups

::: definition def:grp-binary-operation (Binary operation)
A **binary operation** on a set $G$ is a function $G \times G \to G$. We write its value at the pair $(a, b)$ as $ab$, or as $a \cdot b$, $a + b$ or $a \circ b$ when another symbol is the custom.
:::

::: lean def:grp-binary-operation
:::

A binary operation is a function on the Cartesian product of F1, so it gives exactly one value for each ordered pair, and the value lies in $G$. Addition and multiplication are binary operations on $\mathbb{Z}$, and composition is a binary operation on the symmetries of a figure. Subtraction is a binary operation on $\mathbb{Z}$ but not on the natural numbers, since $2 - 3$ is not a natural number. Division is not a binary operation on $\mathbb{Q}$, since $1/0$ has no value.

::: definition def:grp-group (Group)
A **group** is a set $G$ with a binary operation such that:

1. (associativity) $(ab)c = a(bc)$ for all $a, b, c$ in $G$;
2. (identity) there is an element $e$ in $G$ with $ea = a = ae$ for all $a$ in $G$;
3. (inverses) for each $a$ in $G$ there is an element $b$ in $G$ with $ab = e = ba$.
:::

::: lean def:grp-group
:::

Closure is part of the definition of a binary operation: the product $ab$ lies in $G$. When you test whether a set with an operation is a group, test closure first. The element $e$ is the [identity]{.idx} of the group, and the element $b$ of the third rule is an [inverse]{.idx} of $a$.

::: definition def:grp-abelian (Abelian group)
A group $G$ is an **abelian group** if $ab = ba$ for all $a$ and $b$ in $G$.
:::

::: lean def:grp-abelian
:::

Abelian groups are named after Niels Henrik Abel. In an abelian group we often write the operation as $a + b$, the identity as $0$ and the inverse of $a$ as $-a$. The integers under addition form an abelian group. The six symmetries of a triangle form a group that is not abelian, since $rs \neq sr$.

::: definition def:grp-group-order (Order of a group)
The **order** of a group $G$ is the number of its elements, written $|G|$. A group is finite when its order is finite, and infinite otherwise.
:::

::: lean def:grp-group-order
:::

The symmetries of a square form a group of order 8, those of a triangle a group of order 6, and those of a snowflake a group of order 12. The integers under addition form an infinite group.

## The table of a finite group

::: definition def:grp-cayley-table (Cayley table)
Let $G$ be a finite group with the elements $g_1, \dots, g_n$. The **Cayley table** of $G$ is the square array with $n$ rows and $n$ columns whose entry in the row $i$ and the column $j$ is the product $g_i g_j$.
:::

::: lean def:grp-cayley-table
:::

@fig:grp-triangle-table is the Cayley table of the six symmetries of a triangle. A Cayley table contains the whole group: every product can be read from it. In the next part we prove that each element appears exactly once in each row and once in each column. A square array with this property is a [Latin square]{.idx}. Associativity is harder to see in a table, since it relates three elements at a time.

## First consequences

::: proposition prop:grp-unique-identity (The identity and inverses are unique)
A group has exactly one identity. Each element $a$ of a group has exactly one inverse, written $a^{-1}$.
:::

::: proof
Let $e$ and $e'$ both be identities. Then $e = ee'$, since $e'$ is an identity, and $ee' = e'$, since $e$ is an identity. So $e = e'$.

Let $b$ and $c$ both be inverses of $a$. Then
$$ b = be = b(ac) = (ba)c = ec = c , $$
where the third step is associativity.
:::

::: lean prop:grp-unique-identity
:::

In an abelian group written with $+$, the inverse of $a$ is $-a$, and we write $a - b$ for $a + (-b)$.

::: proposition prop:grp-cancellation (Cancellation)
Let $a$, $b$, $c$ be elements of a group. If $ab = ac$, then $b = c$. If $ba = ca$, then $b = c$. For each $a$ and $b$ the equation $ax = b$ has exactly one solution $x = a^{-1}b$, and $ya = b$ has exactly one solution $y = ba^{-1}$.
:::

::: proof
Multiply $ab = ac$ on the left by $a^{-1}$: then $a^{-1}(ab) = a^{-1}(ac)$, so $(a^{-1}a)b = (a^{-1}a)c$ by associativity, and $b = c$. The right cancellation is the same with $a^{-1}$ on the right. The element $x = a^{-1}b$ solves $ax = b$, since $a(a^{-1}b) = (aa^{-1})b = b$. If $x'$ is another solution, then $ax = ax'$, and $x = x'$ by cancellation. The equation $ya = b$ is the same with the sides exchanged.
:::

::: lean prop:grp-cancellation
:::

The proposition explains the Latin square. The row of $a$ in the Cayley table lists the products $ag$ for all $g$. If two of them were equal, cancellation would make the two $g$ equal. So the $n$ entries of the row are $n$ distinct elements, and each element appears once. The same holds for the columns.

::: pitfall pit:grp-no-division
Do not write $b/a$ in a group that is not abelian. The equation $ax = b$ has the solution $a^{-1}b$, and $ya = b$ has the solution $ba^{-1}$, and these two can differ. In the triangle group, take $a = r$ and $b = s$. Then $r^{-1}s = r^2 s$, while $sr^{-1} = sr^2 = rs$.
:::

::: proposition prop:grp-inverse-of-product (The inverse of a product)
For elements $a$ and $b$ of a group, $(ab)^{-1} = b^{-1}a^{-1}$ and $(a^{-1})^{-1} = a$.
:::

::: proof
We check that $b^{-1}a^{-1}$ is an inverse of $ab$:
$$ (ab)(b^{-1}a^{-1}) = a(bb^{-1})a^{-1} = aea^{-1} = e , $$
and in the same way $(b^{-1}a^{-1})(ab) = e$. By @prop:grp-unique-identity it is the inverse. The equations $a^{-1}a = e = aa^{-1}$ say that $a$ is an inverse of $a^{-1}$, so $(a^{-1})^{-1} = a$.
:::

::: lean prop:grp-inverse-of-product
:::

The order of the factors turns around, as for socks and shoes: you put on the socks first and the shoes second, and you take off the shoes first. For functions this is F1's rule for the inverse of a composite (@prop:fun-inverse-composite).

## Products of many factors

Associativity speaks of three factors. With four factors there are five ways to place brackets:
$$ ((ab)c)d, \quad (a(bc))d, \quad (ab)(cd), \quad a((bc)d), \quad a(b(cd)) . $$
Two uses of associativity turn each of them into each other one. For $n$ factors we want the same result without a check for each case. Define the [standard product]{.idx} of $a_1, \dots, a_n$ by
$$ [a_1] = a_1, \qquad [a_1 a_2 \cdots a_n] = a_1 [a_2 \cdots a_n] \quad (n \geq 2) , $$
so that $[abcd] = a(b(cd))$.

::: proposition prop:grp-general-associativity (General associativity)
In a set with an associative binary operation, every way of placing brackets in a product $a_1 a_2 \cdots a_n$ gives the standard product $[a_1 a_2 \cdots a_n]$.
:::

::: proof
We first prove, by induction on $k \geq 1$, that
$$ [a_1 \cdots a_k][a_{k+1} \cdots a_n] = [a_1 \cdots a_n] \quad \text{for all } n > k \text{ and all } a_i . $$ {#eq:grp-split}
For $k = 1$ this is the definition. For $k \geq 2$,
$$ [a_1 \cdots a_k][a_{k+1} \cdots a_n] = (a_1 [a_2 \cdots a_k])[a_{k+1} \cdots a_n] = a_1 ([a_2 \cdots a_k][a_{k+1} \cdots a_n]) , $$
by the definition and associativity. By the case $k - 1$, applied to the $n - 1$ factors $a_2, \dots, a_n$, the last bracket is $[a_2 \cdots a_n]$, and $a_1 [a_2 \cdots a_n] = [a_1 \cdots a_n]$.

Now we prove the proposition by strong induction on $n$ (@thm:strong-induction). For $n \leq 2$ there is only one way to place brackets. For $n \geq 3$, a bracketed product has an outer multiplication, so it is $XY$, where $X$ is a bracketed product of $a_1, \dots, a_k$ and $Y$ one of $a_{k+1}, \dots, a_n$ for some $k$ with $1 \leq k < n$. Both have fewer than $n$ factors, so by the induction hypothesis $X = [a_1 \cdots a_k]$ and $Y = [a_{k+1} \cdots a_n]$. By @eq:grp-split, $XY = [a_1 \cdots a_n]$.
:::

::: lean prop:grp-general-associativity
:::

From now on we write products of many factors without brackets. The order of the factors still matters, unless the group is abelian. In an abelian group, a product of $n$ factors does not depend on their order either: any order can be reached by swapping neighbours, and each swap leaves the product the same.

::: example ex:grp-not-a-group (Sets that are not groups)
The natural numbers under addition have the identity $0$, but $1$ has no inverse. The integers under subtraction fail associativity: $(1 - 1) - 1 = -1$, while $1 - (1 - 1) = 1$. The integers under multiplication have the identity $1$, but $2$ has no inverse in $\mathbb{Z}$. The odd integers under addition fail closure, since $1 + 1 = 2$.
:::

::: check chk:grp-axioms
1. Is the set $\{1, -1\}$ under multiplication a group? Write its Cayley table.
2. Which of the four rules (closure, associativity, identity, inverses) fails for the real numbers under multiplication?
3. In a group, solve $axb = c$ for $x$.
:::
