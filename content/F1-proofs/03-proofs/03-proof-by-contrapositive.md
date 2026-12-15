---
title: Proof by contrapositive
---

Try to prove directly: if $n^2$ is even, then $n$ is even. The hypothesis gives $n^2 = 2k$ for an integer $k$. The conclusion needs $n = 2j$. From $n^2 = 2k$ we get $n = \pm\sqrt{2k}$, and now we are stuck. A square root tells us nothing about the factor 2.

Turn the statement around. Chapter 1 showed in @prop:contrapositive that "if $P$, then $Q$" and "if not $Q$, then not $P$" are logically equivalent. So a proof of one is a proof of the other. Here the contrapositive is "if $n$ is not even, then $n^2$ is not even". By @prop:even-or-odd this says: if $n$ is odd, then $n^2$ is odd. And that is @prop:pf-odd-product with $m = n$.

A **proof by contrapositive** of "if $P$, then $Q$" is a direct proof of "if not $Q$, then not $P$". It helps when "not $Q$" gives you more to work with than $P$ does. Here "$n$ is odd" gives the formula $n = 2k + 1$, which is easy to square, and "$n^2$ is even" gives a formula that is hard to undo.

::: proposition prop:square-even-iff (Even squares)
Let $n$ be an integer. Then $n^2$ is even if and only if $n$ is even.
:::

::: proof
An "if and only if" is two implications (@prop:stmt-iff-two-implications), so we prove each of them.

If $n$ is even, then $n = 2k$ for an integer $k$, and $n^2 = 4k^2 = 2(2k^2)$ is even. This direction is a direct proof.

For the other direction we prove the contrapositive: if $n$ is not even, then $n^2$ is not even. Let $n$ be not even. By @prop:even-or-odd it is odd. By @prop:pf-odd-product with $m = n$ the square $n^2$ is odd, so by @prop:even-or-odd it is not even.
:::

::: lean prop:square-even-iff
:::

@fig:pf-contrapositive shows the two readings of the second direction on the integers 0 to 9. Both pictures frame the same integers, seen from the two sides.

::: figure fig:pf-contrapositive {fig=f1-contrapositive-arrows width=0.95}
The integers 0 to 9 and their squares. (a) The integers with an even square are framed, and each of them is even. (b) The odd integers are framed, and each of their squares is odd. The two statements are contrapositives of each other.
:::

::: example ex:pf-contra-sum (A sum of two reals)
Claim: let $x$ and $y$ be real numbers. If $x + y \ge 2$, then $x \ge 1$ or $y \ge 1$.

A direct proof is awkward, because we do not know which of the two holds. The contrapositive is: if not ($x \ge 1$ or $y \ge 1$), then $x + y < 2$. By De Morgan's law (@prop:de-morgan-logic) the hypothesis is "$x < 1$ and $y < 1$". Now add the two inequalities: $x + y < 1 + 1 = 2$. That proves the contrapositive, and so the claim.
:::

The example shows a second sign that the contrapositive may help. When the conclusion is an "or", its negation is an "and", and an "and" gives you two facts to work with.

::: pitfall pit:pf-converse (The converse is another statement)
The converse of "if $P$, then $Q$" is "if $Q$, then $P$". It is not equivalent to the statement, as Chapter 1 showed. If you prove "if $n$ is even, then $n^2$ is even", you have not proved "if $n^2$ is even, then $n$ is even". In a proof by contrapositive, both parts change: the hypothesis becomes "not $Q$" and the conclusion becomes "not $P$".
:::

::: check chk:pf-contrapositive
1. Write the contrapositive of "if $n^2$ is odd, then $n$ is odd". Prove it.
2. Let $m$ and $n$ be integers. Write the contrapositive of "if $mn$ is odd, then $m$ is odd and $n$ is odd", and prove it.
3. A student proves "if $n$ is even, then $n + 1$ is odd" and says that this proves "if $n + 1$ is odd, then $n$ is even". What is wrong with the argument? Is the second statement true?
:::
