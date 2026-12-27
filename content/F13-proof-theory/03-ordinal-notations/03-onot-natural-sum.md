---
title: The sum that forgets the order
---

Two games of @sec:onot-opening stand on two tables, with the states $\alpha$ and $\beta$. We want one ordinal for both, and it should fall whenever one of the two games makes a move. Is the sum $\alpha + \beta$ of F3 good for this? Let the first table have one box of level 0 and the second table one box of level 1. Then $\alpha + \beta = 1 + \omega = \omega$. The player takes the only box of the first table. Now the sum is $0 + \omega = \omega$. There was a move, and the ordinal did not change.

The ordinary sum places one order after another, and a long order swallows a short one in front of it. The two tables have no order. If we push them together, we get one table with all the boxes.

## Definition

::: definition def:onot-natural-sum (Natural sum)
Let $\alpha = \omega^{\alpha_1} + \dots + \omega^{\alpha_k}$ and $\beta = \omega^{\beta_1} + \dots + \omega^{\beta_l}$ be codes. Their **natural sum** $\alpha \oplus \beta$ is the code whose exponents are $\alpha_1, \dots, \alpha_k, \beta_1, \dots, \beta_l$, sorted such that they do not go up.
:::

Equal exponents are kept as often as they occur, so the natural sum has $k + l$ terms. The same rule with the normal forms of F3 defines $\alpha \oplus \beta$ for all ordinals. We need this only in @sec:onot-multisets, and the proofs of this section hold for all ordinals too. F3 used the sign $\oplus$ for something else, the sum of two orders (@def:oar-ordered-sum). In this book it always means the natural sum.

The ordinary sum can be read from the codes too. A term $\omega^{\alpha_i}$ with $\alpha_i < \beta_1$ is swallowed by $\omega^{\beta_1}$ (@lem:oar-absorb). So for $\beta \ne 0$
$$ \alpha + \beta = \omega^{\alpha_1} + \dots + \omega^{\alpha_i} + \omega^{\beta_1} + \dots + \omega^{\beta_l}, $$ {#eq:onot-ordinary-sum}
where $i$ is the last place with $\alpha_i \ge \beta_1$, and $i = 0$ if there is none. This is the algorithm @alg:oar-add, for codes without coefficients.

::: example ex:onot-sums (The two sums)
Let $\alpha = \omega^2 + \omega \cdot 3 + 1$ and $\beta = \omega^\omega + \omega \cdot 2$. The exponents are $2, 1, 1, 1, 0$ and $\omega, 1, 1$. Sorted together they are $\omega, 2, 1, 1, 1, 1, 1, 0$, as in @fig:onot-natural-sum. So
$$ \begin{aligned} \alpha \oplus \beta &= \omega^\omega + \omega^2 + \omega \cdot 5 + 1, \\ \alpha + \beta &= \omega^\omega + \omega \cdot 2, \\ \beta + \alpha &= \omega^\omega + \omega^2 + \omega \cdot 3 + 1 . \end{aligned} $$
In $\alpha + \beta$ all of $\alpha$ is lost, since each exponent of $\alpha$ is below $\omega$. In $\beta + \alpha$ the two terms $\omega$ of $\beta$ are lost, since they stand before $\omega^2$.
:::

::: figure fig:onot-natural-sum {fig=f13-onot-natural-sum width=0.9}
The natural sum of $\omega^2 + \omega \cdot 3 + 1$ and $\omega^\omega + \omega \cdot 2$. The two columns on the left and on the right are sorted, and the column in the middle takes the larger of the two next terms each time. No term is lost.
:::

## Counting terms

A code is a sorted list, so it is given by the number of times that each exponent occurs. Let $m_\alpha(\xi)$ be the number of terms $\omega^\xi$ in $\alpha$. The definition says
$$ m_{\alpha \oplus \beta}(\xi) = m_\alpha(\xi) + m_\beta(\xi) \quad \text{for all } \xi . $$ {#eq:onot-count-sum}
The order can be read from these numbers too.

::: lemma lem:onot-count (Comparison by counting) {lean="none: planned in math3-lean with an own type of codes"}
Let $\alpha \ne \beta$, and let $\xi$ be the largest exponent with $m_\alpha(\xi) \ne m_\beta(\xi)$. Then $\alpha < \beta$ if and only if $m_\alpha(\xi) < m_\beta(\xi)$.
:::

::: proof
There is such a $\xi$, since finitely many exponents occur and $\alpha \ne \beta$. Let $m_\alpha(\xi) < m_\beta(\xi)$. The exponents above $\xi$ occur equally often in $\alpha$ and $\beta$. So the two sorted lists agree at the places of these exponents, and at the next $m_\alpha(\xi)$ places, which have the exponent $\xi$. At the place after them $\beta$ has $\xi$ once more. There $\alpha$ has a smaller exponent, or it has ended. In both cases $\alpha < \beta$ by @def:onot-code. If $m_\alpha(\xi) > m_\beta(\xi)$, the same argument gives $\beta < \alpha$.
:::

::: proposition prop:onot-natural-sum (Laws of the natural sum) {lean="none: planned in math3-lean with an own type of codes"}
For all codes $\alpha$, $\beta$ and $\gamma$:

1. $\alpha \oplus \beta = \beta \oplus \alpha$, $(\alpha \oplus \beta) \oplus \gamma = \alpha \oplus (\beta \oplus \gamma)$ and $\alpha \oplus 0 = \alpha$;
2. if $\beta < \gamma$, then $\alpha \oplus \beta < \alpha \oplus \gamma$ and $\beta \oplus \alpha < \gamma \oplus \alpha$;
3. if $\alpha \oplus \beta = \alpha \oplus \gamma$, then $\beta = \gamma$;
4. if $\alpha < \omega^\gamma$ and $\beta < \omega^\gamma$, then $\alpha \oplus \beta < \omega^\gamma$.
:::

::: proof

1. Both sides have the same counts by @eq:onot-count-sum, because the addition of natural numbers has these laws. Two codes with the same counts are the same sorted list.
2. Let $\xi$ be the largest exponent at which the counts of $\beta$ and $\gamma$ differ. By @lem:onot-count, $m_\beta(\xi) < m_\gamma(\xi)$. Add $m_\alpha$ on both sides. The counts of $\alpha \oplus \beta$ and $\alpha \oplus \gamma$ agree above $\xi$, and at $\xi$ the first is smaller. So $\alpha \oplus \beta < \alpha \oplus \gamma$ by @lem:onot-count. The second claim follows by part 1.
3. If $\beta \ne \gamma$, one of them is smaller, and part 2 gives different sums.
4. A code $\delta \ne 0$ with the first exponent $\delta_1$ is below $\omega^\gamma$ if and only if $\delta_1 < \gamma$. For $\delta_1 < \gamma$ the first place decides. If $\delta_1 \ge \gamma$, then $\delta \ge \omega^\gamma$, because $\omega^\gamma$ has only one term. So $\alpha$ and $\beta$ have only exponents below $\gamma$, and the exponents of $\alpha \oplus \beta$ are the same ones.
:::

So the game on two tables gets the ordinal $\alpha \oplus \beta$, and by part 2 each move on each table makes it smaller. Chapter 4 uses this for a derivation that ends with a cut. Such a derivation has two parts with the heights $\alpha$ and $\beta$, and a step that shortens one of the parts must also lower the height of the whole.

The ordinary sum has only a part of these laws. It is associative, and it grows strictly on the right: if $\beta < \gamma$, then $\alpha + \beta < \alpha + \gamma$ (@prop:oar-add-laws). It is not commutative, since $1 + \omega = \omega < \omega + 1$. It does not grow strictly on the left, since $0 < 1$ but $0 + \omega = 1 + \omega$. Part 4 holds for it too, as we saw in the proof of @thm:onot-order-type. The two sums are compared in @exr:onot-sum-below and @exr:onot-sums-equal: $\alpha + \beta \le \alpha \oplus \beta$, and the two are equal if and only if nothing is swallowed.

::: pitfall pit:onot-not-continuous (Limits)
The natural sum does not respect limits. The numbers $n$ go up to $\omega$, and the sums $1 \oplus n = n + 1$ go up to $\omega$ too, but $1 \oplus \omega = \omega + 1$. For the ordinary sum $1 + \omega$ is the supremum of all $1 + n$, by part 7 of @prop:oar-add-laws. A function on ordinals that is defined by suprema is the ordinary sum, and a function that counts pieces is the natural sum.
:::

::: check chk:onot-natural-sum

1. Compute $(\omega^3 + \omega) \oplus (\omega^3 + 2)$ and both ordinary sums.
2. Is $\alpha \oplus \beta < \alpha \oplus \gamma$ for $\beta < \gamma$ if $\alpha$ is much larger than $\gamma$? Which part of the proof tells you?
3. Find $\alpha$ and $\beta$ with $\alpha + \beta = \beta + \alpha$ and $\alpha + \beta < \alpha \oplus \beta$, or say why there are none.
:::
