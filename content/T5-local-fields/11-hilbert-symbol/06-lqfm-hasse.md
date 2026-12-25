---
title: The Hasse invariant
---

Over $\mathbb{Q}_2$ the rank and the discriminant do not decide the class of a form. The forms $\langle 1, 1, 1 \rangle$ and $\langle 1, -1, -1 \rangle$ both have rank $3$ and discriminant $1$. The second one is isotropic, and the first one is not. We need one more invariant, and the Hilbert symbol gives it.

From now on $K$ is a local field of characteristic not $2$.

::: theorem thm:lqfm-hasse-invariant (The product of the symbols) {lean="none: the proof needs the chain lemma, which this library has not stated yet"}
Let $\langle a_1, \dots, a_n \rangle$ and $\langle b_1, \dots, b_n \rangle$ be equivalent forms over a local field $K$ of characteristic not $2$. Then
$$ \prod_{i < j}(a_i, a_j) = \prod_{i < j}(b_i, b_j) . $$ {#eq:lqfm-hasse}
:::

::: definition def:lqfm-hasse (Hasse invariant)
Let $Q \cong \langle a_1, \dots, a_n \rangle$ be a nondegenerate quadratic form over a local field $K$ of characteristic not $2$. The **Hasse invariant** of $Q$ is the sign
$$ \varepsilon(Q) = \prod_{i < j}(a_i, a_j) . $$ {#eq:lqfm-epsilon}
For $n = 1$ the product is empty, and $\varepsilon(Q) = 1$.
:::

::: proof of=thm:lqfm-hasse-invariant
By @lem:lqfm-chain it is enough to compare two forms that differ by one step of a chain. The product in @eq:lqfm-hasse does not change if we exchange two entries, because the symbol is symmetric. So we can put the entries that change into the first places.

If one entry changes by a square, then no symbol changes. Now let $\langle a_1, a_2 \rangle \cong \langle b_1, b_2 \rangle$, and let the other entries be $c_3, \dots, c_n$ in both forms. We put $c = c_3 \cdots c_n$. By @thm:lqfm-symbol
$$ \prod_{i < j}(a_i, a_j) = (a_1, a_2) \cdot (a_1a_2, c) \cdot \prod_{3 \leq i < j}(c_i, c_j) , $$
and the same holds for the other form. The last factor is the same in both products. The factor in the middle is the same too, because $a_1a_2$ and $b_1b_2$ are both the discriminant of the form of rank $2$. The first factor is $1$ if and only if $\langle a_1, a_2 \rangle$ represents $1$. This depends only on the class of the form. So $(a_1, a_2) = (b_1, b_2)$.
:::

::: lean def:lqfm-hasse
:::

The factor in the middle needs the bimultiplicative rule. With the sign of @pit:lqfm-any-field over $\mathbb{Q}$ the proof fails there.

::: example ex:lqfm-hasse-values (Some Hasse invariants)
1. $\varepsilon(H) = (1, -1) = 1$, over each $K$.
2. For $\langle 1, 1, 1 \rangle$ all symbols are $1$. For $\langle 1, -1, -1 \rangle$ the only symbol that can be $-1$ is $(-1, -1)$. Over $\mathbb{Q}_2$ this is $-1$. So the two forms from the beginning of this section have different invariants.
3. Over $\mathbb{Q}_p$ with $p$ odd each unit form has $\varepsilon = 1$, since the symbol of two units is $1$.
4. Look at the chain of @fig:lqfm-chain over $\mathbb{Q}_2$. The first form has $\varepsilon = 1$. For $\langle 2, 3, 6 \rangle$ the symbols are $(2, 3) = -1$, $(2, 6) = -1$ and $(3, 6) = 1$, with the product $1$. For $\langle 5, 30, 6 \rangle$ they are $(5, 30) = -1$, $(5, 6) = -1$ and $(30, 6) = 1$. The single symbols change, and the product does not.
:::

## Rules for computing

The invariant of an orthogonal sum is not the product of the invariants. There is a correction from the discriminants.

::: proposition prop:lqfm-hasse-rules (Sums and multiples) {lean="none: the proof needs the invariance of the Hasse invariant, which this library has not stated yet"}
Let $Q$ and $Q'$ be nondegenerate forms over $K$, let $Q$ have rank $n$, and let $c \in K^\times$. Then
$$ \varepsilon(Q \perp Q') = \varepsilon(Q)\,\varepsilon(Q')\,\bigl( d(Q), d(Q') \bigr) , $$ {#eq:lqfm-hasse-sum}
$$ d(cQ) = c^n d(Q) , \qquad \varepsilon(cQ) = \varepsilon(Q) \cdot (c, -1)^{\frac{n(n - 1)}2} \cdot \bigl( c, d(Q) \bigr)^{n - 1} . $$ {#eq:lqfm-hasse-scale}
:::

::: proof
Let $Q = \langle a_1, \dots, a_n \rangle$ and $Q' = \langle b_1, \dots, b_m \rangle$. The pairs of entries of $Q \perp Q'$ are the pairs in $Q$, the pairs in $Q'$ and the mixed pairs. The product of the mixed symbols $(a_i, b_j)$ is $(a_1 \cdots a_n, b_1 \cdots b_m)$. This is the first rule.

For $cQ = \langle ca_1, \dots, ca_n \rangle$ we have $(ca_i, ca_j) = (c, c)(c, a_ia_j)(a_i, a_j)$ with $(c, c) = (c, -1)$. There are $\frac{n(n - 1)}2$ pairs. In the product of all $a_ia_j$ each $a_i$ occurs $n - 1$ times.
:::

::: example ex:lqfm-remove-one (Splitting off one variable)
Let $Q \cong \langle a \rangle \perp Q'$. Then $d(Q') = a\,d(Q)$, and by the first rule
$$ \varepsilon(Q') = \varepsilon(Q) \cdot \bigl( a, a\,d(Q) \bigr) . $$ {#eq:lqfm-remove-one}
So the invariants of $Q'$ depend only on $a$ and on the invariants of $Q$. In the same way we can remove a copy of $H$. From $Q \cong H \perp Q'$ we get $d(Q') = -d(Q)$ and $\varepsilon(Q') = \varepsilon(Q) \cdot \bigl( -1, -d(Q) \bigr)$.
:::

::: example ex:lqfm-multiple (A form and its multiple)
The form $Q = \langle 1, 1, 3 \rangle$ over $\mathbb{Q}_2$ has $d = 3$ and $\varepsilon = 1$. For $3Q \cong \langle 3, 3, 1 \rangle$ the rule gives $d(3Q) = 3^3 \cdot 3 = 1$ and $\varepsilon(3Q) = 1 \cdot (3, -1)^3 \cdot (3, 3)^2 = -1$. This agrees with the direct value $(3, 3) = (3, -1) = -1$. So $3Q$ is not equivalent to $Q$. It is not equivalent to $\langle 1, 1, 1 \rangle$ either, because this form has $d = 1$ and $\varepsilon = 1$.
:::

::: pitfall pit:lqfm-conventions (Two conventions)
Some books take the product over all $i \leq j$, with the symbols $(a_i, a_i)$. Let us write $\tilde\varepsilon(Q)$ for it. The two invariants differ by the factor $(-1, d(Q))$. We follow Serre and take $i < j$ [@serre1973, Chapter IV]. Before you use a formula from a book, look at $\langle -1 \rangle$ over $\mathbb{Q}_2$. With $i < j$ its invariant is $1$, and with $i \leq j$ it is $-1$. @exr:lqfm-other-convention writes the results of this chapter in the other convention.
:::

::: check chk:lqfm-hasse
1. Compute $d$ and $\varepsilon$ of $\langle 1, 3, 5, 7 \rangle$ over $\mathbb{Q}_2$, $\mathbb{Q}_3$ and $\mathbb{Q}_5$.
2. Find $\varepsilon(H^m)$ over $\mathbb{Q}_2$ for $m = 1, 2, 3, 4$.
3. Let $n$ be odd. Show that there is exactly one class $c$ in $K^\times/K^{\times 2}$ with $d(cQ) = 1$.
:::
