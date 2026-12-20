---
title: Multiplication
---

For natural numbers, $m \cdot n$ is $m$ added to itself $n$ times. For ordinals, $\alpha \cdot \beta$ is $\alpha$ added to itself $\beta$ times, with a supremum at each limit. The order type of $\alpha \cdot \beta$ is a row of $\beta$ copies of $\alpha$.

## The definition

::: definition def:oar-multiplication (Ordinal multiplication)
For ordinals $\alpha$ and $\beta$, the product $\alpha \cdot \beta$ is defined by recursion on $\beta$:

1. $\alpha \cdot 0 = 0$;
2. $\alpha \cdot (\beta + 1) = \alpha \cdot \beta + \alpha$;
3. $\alpha \cdot \lambda = \sup \{\alpha \cdot \beta : \beta < \lambda\}$ for a limit ordinal $\lambda$.

This operation is **ordinal multiplication**.
:::

::: lean def:oar-multiplication
:::

As for addition, @thm:tfr-recursion gives the function $\beta \mapsto \alpha \cdot \beta$, and for natural numbers the definition is the usual product. Case 2 gives $\alpha \cdot 1 = \alpha$ and $\alpha \cdot 2 = \alpha + \alpha$, so the name $\omega \cdot 2$ of Chapter 3 is now the sum $\omega + \omega$. Case 3 gives

$$
2 \cdot \omega = \sup \{2 \cdot n : n < \omega\} = \sup \{0, 2, 4, \dots\} = \omega .
$$

So $2 \cdot \omega = \omega$, while $\omega \cdot 2 = \omega + \omega > \omega$, and multiplication is not commutative.

## Products as order types

::: definition def:oar-ordered-product (Ordered product)
Let $A$ and $B$ be linear orders. Their *ordered product* $A \otimes B$ is the set $A \times B$ with the order

$$
(a, b) < (a', b') \iff b < b', \text{ or } b = b' \text{ and } a < a' .
$$
:::

::: lean def:oar-ordered-product
:::

The order compares the second coordinates first. So $A \otimes B$ is a row of copies of $A$, one copy $A \times \{b\}$ for each $b \in B$, in the order of $B$. This is the lexicographic order of Chapter 3 with the two coordinates read in the reverse order. If $A$ and $B$ are well-orders, then so is $A \otimes B$, by @prop:wo-lex-product applied to $B \times A$.

::: proposition prop:oar-mul-type (Product as an order type)
For well-orders $A$ and $B$,

$$
\operatorname{type}(A \otimes B) = \operatorname{type}(A) \cdot \operatorname{type}(B).
$$ {#eq:oar-mul-type}
:::

::: proof
As in @prop:oar-add-type, it is enough to treat ordinals $\alpha$ and $\beta$, by induction on $\beta$.

1. The set $\alpha \otimes 0$ is empty, of type $0$.
2. The order $\alpha \otimes (\beta + 1)$ is $\alpha \otimes \beta$ followed by one more copy $\alpha \times \{\beta\}$ of $\alpha$. So it is isomorphic to $(\alpha \otimes \beta) \oplus \alpha$, of type $\alpha \cdot \beta + \alpha$ by @prop:oar-add-type and the hypothesis.
3. For a limit $\lambda$, the sets $\alpha \otimes \beta$ with $\beta < \lambda$ are initial segments of $\alpha \otimes \lambda$, and their union is $\alpha \otimes \lambda$. Apply @lem:oar-union.
:::

::: lean prop:oar-mul-type
:::

The two products of the introduction look like this. The order $2 \otimes \omega$ is $\omega$ copies of a pair of points: a row with a first point and no last point, in which each point has a next one, a copy of $\omega$. The order $\omega \otimes 2$ is two copies of $\omega$, one after the other. @fig:oar-omega-times-two shows the two rows.

::: figure fig:oar-omega-times-two {fig=f3-oar-omega-times-two width=0.9}
The products $2 \cdot \omega$ and $\omega \cdot 2$. The first row is $\omega$ copies of a pair (the pairs are bracketed), and it is again a copy of $\omega$. The second row is two copies of $\omega$; the first point of the second copy has infinitely many points below it.
:::

## The laws of multiplication

::: proposition prop:oar-mul-laws (Laws of multiplication)
For all ordinals $\alpha$, $\beta$ and $\gamma$:

1. $0 \cdot \alpha = 0$ and $1 \cdot \alpha = \alpha = \alpha \cdot 1$;
2. $(\alpha \cdot \beta) \cdot \gamma = \alpha \cdot (\beta \cdot \gamma)$;
3. $\alpha \cdot (\beta + \gamma) = \alpha \cdot \beta + \alpha \cdot \gamma$ (left distributivity);
4. if $\alpha > 0$ and $\beta < \gamma$, then $\alpha \cdot \beta < \alpha \cdot \gamma$;
5. if $\alpha > 0$ and $\alpha \cdot \beta = \alpha \cdot \gamma$, then $\beta = \gamma$;
6. if $\beta \le \gamma$, then $\beta \cdot \alpha \le \gamma \cdot \alpha$;
7. if $\alpha \cdot \beta = 0$, then $\alpha = 0$ or $\beta = 0$;
8. for a nonempty set $S$ of ordinals, $\alpha \cdot \sup S = \sup \{\alpha \cdot \beta : \beta \in S\}$.
:::

::: proof
We use @prop:oar-mul-type and the method of @prop:oar-add-laws.

1. The set $0 \times \alpha$ is empty, and $1 \otimes \alpha$ and $\alpha \otimes 1$ are copies of $\alpha$.
2. The map $((a, b), c) \mapsto (a, (b, c))$ is an isomorphism of $(\alpha \otimes \beta) \otimes \gamma$ onto $\alpha \otimes (\beta \otimes \gamma)$. Both orders compare $c$ first, then $b$, then $a$.
3. The order $\alpha \otimes (\beta \oplus \gamma)$ is a row of copies of $\alpha$: first one for each element of $\beta$, then one for each element of $\gamma$. That is $(\alpha \otimes \beta) \oplus (\alpha \otimes \gamma)$, up to isomorphism.
4. Let $a_0 = 0$ be the least element of $\alpha$. If $\beta < \gamma$, then $\alpha \otimes \beta$ is the proper segment of $\alpha \otimes \gamma$ below $(0, \beta)$. Finish as in part 3 of @prop:oar-add-laws.
5. This follows from part 4, as left cancellation for addition does.
6. The identity map of $\beta \times \alpha$ is an increasing map of $\beta \otimes \alpha$ into $\gamma \otimes \alpha$. Apply @lem:oar-embed.
7. A product set $\alpha \times \beta$ is empty only when one of the factors is empty.
8. For $\alpha = 0$ both sides are $0$. For $\alpha > 0$, repeat part 7 of @prop:oar-add-laws, with part 4 in place of part 3 of that proof.
:::

::: lean prop:oar-mul-laws
:::

So $\beta \mapsto \alpha \cdot \beta$ is a normal function for $\alpha > 0$. Three laws of the natural numbers fail. Commutativity fails, as $2 \cdot \omega \ne \omega \cdot 2$. Right cancellation fails, as $1 \cdot \omega = 2 \cdot \omega$. And right distributivity fails:

$$
(\omega + 1) \cdot 2 = (\omega + 1) + (\omega + 1) = \omega + (1 + \omega) + 1 = \omega + \omega + 1 = \omega \cdot 2 + 1 ,
$$

while $\omega \cdot 2 + 1 \cdot 2 = \omega \cdot 2 + 2$. The middle step uses associativity and $1 + \omega = \omega$. In the order $(\omega + 1) \otimes 2$, the extra point of the first copy of $\omega + 1$ falls in front of the second copy of $\omega$, and is absorbed there. @fig:oar-not-right-distributive shows this.

::: figure fig:oar-not-right-distributive {fig=f3-oar-not-right-distributive width=0.9}
Right distributivity fails. The first row is $(\omega + 1) \cdot 2$, two copies of $\omega + 1$. The extra point of the first copy (filled) stands at the start of the second copy of $\omega$, and only the last extra point survives at the end. The second row is $\omega \cdot 2 + 2$, with two points after both copies of $\omega$.
:::

::: check chk:oar-multiplication
1. Compute $3 \cdot \omega$, $\omega \cdot 3$ and $(\omega \cdot 3) \cdot \omega$.
2. Use left distributivity to write $\omega \cdot (\omega + 2)$ as a sum.
3. Compute $(\omega + 2) \cdot 3$, using the absorption in the display above.
:::
