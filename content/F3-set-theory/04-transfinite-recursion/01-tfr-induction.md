---
title: Transfinite induction
---

Strong induction on $\mathbb{N}$ (@thm:strong-induction) says: if a property holds for $n$ each time it holds for all the numbers below $n$, then it holds for all $n$. The proof uses only that each nonempty set of natural numbers has a least element. Each well-order has this property, so the same proof works on each well-order, and on the class of all ordinals.

## Induction on a well-order

For a well-order $(W, <)$ and $a \in W$, the segment $W_a = \{x \in W : x < a\}$ is the set of the points below $a$, as in @def:wo-initial-segment.

::: theorem thm:tfr-induction (Transfinite induction)
1. Let $(W, <)$ be a well-order and let $A \subseteq W$. Suppose that for each $a \in W$, if $W_a \subseteq A$ then $a \in A$. Then $A = W$.
2. Let $\varphi(x)$ be a formula. Suppose that for each ordinal $\alpha$, if $\varphi(\beta)$ holds for all $\beta < \alpha$, then $\varphi(\alpha)$ holds. Then $\varphi(\alpha)$ holds for each ordinal $\alpha$.
:::

::: proof
1. Suppose $A \ne W$. Then $W \setminus A$ is a nonempty subset of $W$, and it has a least element $a$. Each $x < a$ is in $A$, as $a$ is least, so $W_a \subseteq A$. The hypothesis gives $a \in A$, a contradiction.
2. Suppose $\varphi(\gamma)$ fails for some ordinal $\gamma$. By separation, $S = \{\beta \in \gamma + 1 : \neg \varphi(\beta)\}$ is a set. It is a nonempty set of ordinals, as $\gamma \in S$, so it has a least element $\alpha$ by @prop:wo-sup. Each $\beta < \alpha$ is in $\gamma + 1$ and not in $S$, so $\varphi(\beta)$ holds. The hypothesis gives $\varphi(\alpha)$, a contradiction.
:::

::: lean thm:tfr-induction
:::

The principle of the theorem is **transfinite induction**. The hypothesis is the induction step, and there is no separate base case. For the least point $a$ of $W$, the segment $W_a$ is empty, so the step for $a$ asks you to prove $a \in A$ with no help.

Part 2 is a statement about the class of all ordinals, which is not a set (@thm:wo-burali-forti). So it is a schema: one theorem for each formula $\varphi$. The proof moves to the set $\gamma + 1$ to find a least counterexample, since the class of all counterexamples need not be a set.

## Three cases

In practice the step for $\alpha$ splits into three cases, as each ordinal is $0$, a successor or a limit (@prop:wo-three-kinds).

::: proposition prop:tfr-induction-three (Induction with three cases)
Let $\varphi(x)$ be a formula. Suppose that

1. $\varphi(0)$ holds;
2. for each ordinal $\alpha$, $\varphi(\alpha)$ implies $\varphi(\alpha + 1)$;
3. for each limit ordinal $\lambda$, if $\varphi(\beta)$ holds for all $\beta < \lambda$, then $\varphi(\lambda)$ holds.

Then $\varphi(\alpha)$ holds for each ordinal $\alpha$.
:::

::: proof
We check the hypothesis of @thm:tfr-induction. Let $\alpha$ be an ordinal with $\varphi(\beta)$ for all $\beta < \alpha$. If $\alpha = 0$, then $\varphi(\alpha)$ holds by 1. If $\alpha = \beta + 1$, then $\beta < \alpha$, so $\varphi(\beta)$ holds, and 2 gives $\varphi(\alpha)$. If $\alpha$ is a limit, 3 gives $\varphi(\alpha)$.
:::

::: lean prop:tfr-induction-three
:::

::: example ex:tfr-increasing (Increasing maps go up)
Let $f$ be a class function from the ordinals to the ordinals that is strictly increasing: $\alpha < \beta$ implies $f(\alpha) < f(\beta)$. Then $\alpha \le f(\alpha)$ for each ordinal $\alpha$. We prove it by @thm:tfr-induction. Suppose $\beta \le f(\beta)$ for each $\beta < \alpha$. For $\beta < \alpha$ we get $\beta \le f(\beta) < f(\alpha)$. So each element of $\alpha$ is below $f(\alpha)$, that is, $\alpha \subseteq f(\alpha)$, and $\alpha \le f(\alpha)$. This is @lem:wo-increasing for the class of all ordinals, and Section 4.5 uses it.
:::

::: pitfall
Do not forget the limit case. Let $\varphi(\alpha)$ say that $\alpha$ is finite. Then $\varphi(0)$ holds, and $\varphi(\alpha)$ implies $\varphi(\alpha + 1)$. But $\varphi(\omega)$ fails. Cases 1 and 2 reach each natural number, and only case 3 carries a statement past $\omega$.
:::

## Induction needs a well-order

The proof of part 1 uses one fact: each nonempty subset of $W$ has a least element. Without it the principle fails. On $\mathbb{Z}$ with its order, let $A = \emptyset$. For each $a \in \mathbb{Z}$, the set of the integers below $a$ is not a subset of $A$, so the hypothesis holds for each $a$. But $A \ne \mathbb{Z}$. The next section shows that a linear order is not needed: a minimal element in each nonempty subset is enough.

::: check chk:tfr-induction
1. Let $W = \omega + 1$. Which elements $a$ of $W$ have $W_a = \emptyset$? Which have $W_a = \omega$?
2. Let $F$ be a class function on the ordinals with $F(\alpha) = \bigcup \{F(\beta) + 1 : \beta < \alpha\}$. Prove by induction that $F(\alpha) = \alpha$.
3. Where does the proof of part 2 of @thm:tfr-induction use separation? Why does it not take the class of all counterexamples?
:::
