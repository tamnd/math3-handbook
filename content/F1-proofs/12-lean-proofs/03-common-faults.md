---
title: The common faults
---

Most wrong proofs fail in one of a few ways. This section lists five of them, each with a short example. Learn to see them in the proofs of others, and then in your own drafts. @fig:fault-gallery shows the five faults side by side, each with the step that breaks.

::: figure fig:fault-gallery {fig=f1-fault-gallery width=1.0}
Five wrong proofs, one in each panel, with the faulty step marked. (a) The proof starts from the claim. (b) A case is missing. (c) Two quantifiers are swapped. (d) Both sides are divided by a number that is 0. (e) The proof uses the claim that it proves.
:::

## Proving the converse

To prove "if $P$ then $Q$", you start from $P$ and reach $Q$. A common fault starts from $Q$ and reaches $P$, or starts from the claim and reaches something true.

::: pitfall pit:lp-converse (Starting from the claim)
Claim: for all real numbers $a, b \geq 0$, $\frac{a + b}{2} \geq \sqrt{ab}$. A wrong proof: "$\frac{a + b}{2} \geq \sqrt{ab}$, so $(a + b)^2 \geq 4ab$, so $a^2 - 2ab + b^2 \geq 0$, so $(a - b)^2 \geq 0$, which is true." This proves "if the claim holds, then $(a - b)^2 \geq 0$". A true conclusion says nothing about the hypothesis: from the false claim $-1 = 1$, squaring gives the true $1 = 1$. Here each step can be reversed, so a correct proof exists. It starts from $(a - b)^2 \geq 0$ and goes up the chain, and at the last step it uses $a + b \geq 0$ to take square roots. Write it in that order.
:::

## A missing case

A proof by cases must cover all cases. The fault is often a case that the writer did not think of: zero, a negative number, the prime 2, an empty set.

::: pitfall pit:lp-missing-case (A forgotten case)
Claim: if $x < y$, then $x^2 < y^2$. A wrong proof: "Multiply $x < y$ by $x$ and by $y$, so $x^2 < xy < y^2$." Multiplying by a negative number reverses an inequality, so the step needs $x > 0$ and $y > 0$. In fact the claim is false: $-3 < 1$, but $9 > 1$. The missing case found a counterexample. Each time you multiply or divide an inequality, ask about the sign.
:::

## Quantifiers in the wrong order

Chapter 2 showed that $\forall x \, \exists y$ and $\exists y \, \forall x$ say different things. A proof that finds a $y$ for each $x$ has proved the first. It has not proved the second, since its $y$ depends on $x$.

::: pitfall pit:lp-quantifier-order (A choice that depends on the variable)
Claim: there is a natural number $m$ with $m > n$ for all $n$. A wrong proof: "Let $n \in \mathbb{N}$, and let $m = n + 1$. Then $m > n$." This proves $\forall n \, \exists m \; m > n$. The claim is $\exists m \, \forall n \; m > n$, which is false: $n = m$ is a counterexample. Watch for the words "for each" before the choice of an object that the claim says exists once for all.
:::

## Division by zero

Dividing by a number is allowed only when it is not zero. Cancelling a factor is a division in disguise.

::: pitfall pit:lp-divide-zero (Cancelling a factor that is 0)
Let $a = b$. Then $a^2 = ab$, so $a^2 - b^2 = ab - b^2$, that is, $(a + b)(a - b) = b(a - b)$. Cancel $a - b$ to get $a + b = b$, so $2b = b$, and with $b = 1$, $2 = 1$. The cancellation divides by $a - b = 0$. The same fault hides in "$x^2 = 4x$, so $x = 4$", which loses the solution $x = 0$. Before you cancel, prove that the factor is not 0, or split into the cases "the factor is 0" and "the factor is not 0".
:::

## Circular reasoning

A proof may not use the claim that it proves, or a fact that is proved from the claim. The fault is easy to see when it is short, and hard to see when the circle is long.

::: pitfall pit:lp-circular (Using the claim)
In the proof of @prop:nat-add-comm, the step $n = 0$ needs $m + 0 = 0 + m$. A wrong proof says "$0 + m = m + 0$, since addition is commutative". This is the claim itself. The correct proof uses @lem:nq-add-left, which is proved first, by its own induction, without commutativity. In an induction, the same fault appears when the step from $k$ to $k + 1$ uses the claim for $k + 1$, and not only for $k$.
:::

## Proof by example

One more fault is common enough to name, though it is not on the list. Checking a claim for some values does not prove it for all. The number $n^2 + n + 41$ is prime for $n = 0, 1, \dots, 39$, and not for $n = 40$ (@ex:pf-euler-fails). Examples test a claim, and they are the best way to find a counterexample. They prove only claims about finitely many objects, when all of them are checked. Lean's tactic `decide` does such checks, as @sec:paper-to-lean shows.

::: check chk:lp-faults
1. Which fault is in this proof? "Claim: if $n^2$ is even, then $n$ is even. Proof: if $n$ is even, then $n = 2k$ and $n^2 = 4k^2$ is even."
2. Find the missing case: "Each prime $p$ is odd, since an even number $2k$ has the divisor 2."
3. Is "$\forall \varepsilon > 0 \; \exists \delta > 0 \; \delta < \varepsilon$" true? And "$\exists \delta > 0 \; \forall \varepsilon > 0 \; \delta < \varepsilon$"?
:::
