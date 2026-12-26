---
title: Sums and multiples
---

Walk the move $\mathbf{u} = (2, 1)$ and then the move $\mathbf{v} = (1, 3)$. You end $2 + 1 = 3$ units east and $1 + 3 = 4$ units north of the start, at $(3, 4)$. If you walk $\mathbf{v}$ first and $\mathbf{u}$ second, you end at the same place. @fig:vector-sum-parallelogram draws both routes. Together they are the sides of a parallelogram, and the result is its diagonal.

::: figure fig:vector-sum-parallelogram {fig=a1-parallelogram width=0.6}
The parallelogram rule for $\mathbf{u} = (2, 1)$ and $\mathbf{v} = (1, 3)$. In (a) the tail of $\mathbf{v}$ sits at the tip of $\mathbf{u}$; in (b) the order is the other way round. Both routes end at $(3, 4)$. In (c) the two routes are the sides of a parallelogram, and its diagonal is $\mathbf{u} + \mathbf{v}$.
:::

Now walk $\mathbf{v}$ twice. You go $2 \cdot 1 = 2$ east and $2 \cdot 3 = 6$ north: the arrow keeps its direction and doubles its length. Walking $\mathbf{v}$ backwards gives $(-1, -3)$. Both moves multiply each entry by one number.

::: definition def:sum-and-multiple (Sum and scalar multiple)
Let $\mathbf{u} = (u_1, \dots, u_n)$ and $\mathbf{v} = (v_1, \dots, v_n)$ be vectors in $\mathbb{R}^n$ and let $c$ be a real number. The sum of $\mathbf{u}$ and $\mathbf{v}$ and the **scalar multiple** of $\mathbf{v}$ by $c$ are the vectors
$$ \mathbf{u} + \mathbf{v} = (u_1 + v_1, \dots, u_n + v_n), \qquad c\mathbf{v} = (c v_1, \dots, c v_n). $$
:::

::: lean def:sum-and-multiple
:::

In linear algebra a real number that multiplies a vector is a [scalar]{.idx}. The vector with all entries 0 is the **zero vector** $\mathbf{0}$; its arrow has no length and no direction. The negative of $\mathbf{v}$ is $-\mathbf{v} = (-1)\mathbf{v}$, and the difference is $\mathbf{u} - \mathbf{v} = \mathbf{u} + (-\mathbf{v})$.

The difference has a picture too. Since $\mathbf{v} + (\mathbf{u} - \mathbf{v}) = \mathbf{u}$, the vector $\mathbf{u} - \mathbf{v}$ is the move from the tip of $\mathbf{v}$ to the tip of $\mathbf{u}$. This is the rule of @sec:arrows-and-lists again: the arrow from $P$ to $Q$ shows $Q - P$.

::: example ex:sums-and-multiples (Sums and multiples)
For $\mathbf{u} = (2, 1)$ and $\mathbf{v} = (1, 3)$:
$$ \mathbf{u} + \mathbf{v} = (3, 4), \quad \mathbf{u} - \mathbf{v} = (1, -2), \quad 2\mathbf{u} = (4, 2), \quad -\tfrac12 \mathbf{v} = (-\tfrac12, -\tfrac32). $$
In $\mathbb{R}^3$, $(1, 0, 2) + 3(0, 1, -1) = (1, 3, -1)$.
:::

@fig:scalar-multiples shows the multiples of one vector. Positive multiples point the same way, negative multiples point the opposite way, and $0\mathbf{v} = \mathbf{0}$. Together the multiples fill the line through the origin in the direction of $\mathbf{v}$.

::: figure fig:scalar-multiples {fig=a1-scalar-multiples width=0.75}
The multiples $c\mathbf{v}$ of $\mathbf{v} = (2, 1)$ for $c = -2, -1, 0, \tfrac12, 1, 2, \tfrac52$. Each tip lies on one line through the origin; a negative $c$ turns the arrow around.
:::

You cannot add $(1, 2)$ and $(1, 2, 3)$: the definition asks for two vectors with the same number of entries, and there is no third entry of $(1, 2)$ to add to 3.

## The rules of vector arithmetic

Sums and multiples work entry by entry, so they obey the rules of the arithmetic of numbers. We collect eight rules. Chapter 4 takes these eight rules as the definition of a vector space, so it pays to know them by name.

::: proposition prop:vector-arithmetic (Rules of vector arithmetic)
Let $\mathbf{u}$, $\mathbf{v}$, $\mathbf{w}$ be vectors in $\mathbb{R}^n$ and let $c$, $d$ be real numbers. Then:

1. $\mathbf{u} + \mathbf{v} = \mathbf{v} + \mathbf{u}$;
2. $(\mathbf{u} + \mathbf{v}) + \mathbf{w} = \mathbf{u} + (\mathbf{v} + \mathbf{w})$;
3. $\mathbf{v} + \mathbf{0} = \mathbf{v}$;
4. $\mathbf{v} + (-\mathbf{v}) = \mathbf{0}$;
5. $1\mathbf{v} = \mathbf{v}$;
6. $(cd)\mathbf{v} = c(d\mathbf{v})$;
7. $c(\mathbf{u} + \mathbf{v}) = c\mathbf{u} + c\mathbf{v}$;
8. $(c + d)\mathbf{v} = c\mathbf{v} + d\mathbf{v}$.
:::

::: proof
Two vectors are equal when their entries are equal in each place (@def:vector), so we compare entry $i$ of the two sides, for each $i$ from 1 to $n$. For rule 1, entry $i$ of $\mathbf{u} + \mathbf{v}$ is $u_i + v_i$ and entry $i$ of $\mathbf{v} + \mathbf{u}$ is $v_i + u_i$; these are equal because the addition of real numbers is commutative. For rule 7, entry $i$ of $c(\mathbf{u} + \mathbf{v})$ is $c(u_i + v_i)$, and entry $i$ of $c\mathbf{u} + c\mathbf{v}$ is $c u_i + c v_i$; these are equal by the distributive law of real numbers. The other six rules work in the same way, each with one rule of real numbers in each entry. Rule 2 uses the associativity of addition, rule 3 uses $v_i + 0 = v_i$, and rule 4 uses $v_i + (-v_i) = 0$. Rule 5 uses $1 \cdot v_i = v_i$, rule 6 uses the associativity of multiplication, and rule 8 uses the distributive law $(c + d)v_i = c v_i + d v_i$.
:::

Lean checks the eight rules in one statement, joined by the sign $\land$ for "and":

::: lean prop:vector-arithmetic
:::

Rule 1 is the parallelogram of @fig:vector-sum-parallelogram: the two routes around it end at the same point. Rule 7 says that if you stretch a parallelogram by $c$, its diagonal stretches by $c$ too.

::: pitfall
There is no rule for the product of two vectors here. The column $(u_1 v_1, \dots, u_n v_n)$ exists, but it has no meaning for arrows and it is not used in this chapter. The product of vectors that matters is the dot product of @sec:dot-length-angle, and its value is a number, not a vector.
:::

::: pitfall
The sum of two arrows is the arrow of the head-to-tail route. Draw $\mathbf{v}$ from the tip of $\mathbf{u}$, then join the origin to the new tip. If you draw both arrows from the origin, the arrow from the tip of $\mathbf{u}$ to the tip of $\mathbf{v}$ is $\mathbf{v} - \mathbf{u}$, not $\mathbf{u} + \mathbf{v}$.
:::

::: check chk:sums-and-multiples
1. Compute $3(1, -1, 2) - 2(0, 1, 1)$.
2. Find the vector $\mathbf{x}$ with $2\mathbf{x} + (1, 4) = (5, 0)$.
3. Which multiple of $(2, 1)$ has its tip at $(-3, -\tfrac32)$?
:::
