---
title: ∈-induction and ∈-recursion
---

Induction on $\omega$ proves a statement for each natural number from the case of the smaller numbers. Foundation gives the same principle for all sets, with $\in$ in place of $<$.

::: theorem thm:cum-epsilon-induction (∈-induction)
Let $\varphi(x)$ be a formula, possibly with parameters. Suppose that for each set $x$, if $\varphi(y)$ holds for each $y \in x$, then $\varphi(x)$ holds. Then $\varphi(x)$ holds for each set $x$.
:::

::: proof
Suppose that $\varphi(x)$ fails for some $x$. Among the sets for which $\varphi$ fails, choose one of least rank, by @thm:cum-foundation-hierarchy and the well-order of the ordinals; call it $x$. Each $y \in x$ has a smaller rank by @prop:cum-rank-properties, so $\varphi(y)$ holds. By the hypothesis, $\varphi(x)$ holds, which is a contradiction.
:::

::: lean thm:cum-epsilon-induction
:::

The principle is **∈-induction**. You can also prove it with the transitive closure in place of the rank: apply foundation to the set of the members of $\operatorname{TC}(\{x\})$ for which $\varphi$ fails. Here is a first use.

::: example ex:cum-no-cycles (No membership cycles)
No set $x$ has $x \in x$. Let $\varphi(x)$ say $x \notin x$. Suppose that $\varphi(y)$ holds for each $y \in x$. If $x \in x$, then $y = x$ is a member of $x$ with $y \in y$, which contradicts $\varphi(y)$. So $\varphi(x)$ holds, and $\varphi$ holds for all sets by @thm:cum-epsilon-induction. The same argument with $\varphi(x)$ saying "there is no $y$ with $x \in y \in x$" rules out cycles of length 2. @thm:zfc-no-self-member proved the first fact directly from foundation.
:::

Recursion follows induction, as in Chapter 4. The relation $\in$ on the class $V$ is well-founded (@prop:tfr-epsilon-well-founded), and the members of a set form a set. So @thm:tfr-recursion-wf applies to it.

*∈-recursion.* Let $G$ be a class function on $V$. Then there is exactly one class function $F$ on $V$ with
$$
F(x) = G(F \restriction x) \quad \text{for each set } x ,
$$ {#eq:cum-epsilon-recursion}
where $F \restriction x = \{(y, F(y)) : y \in x\}$. Existence and uniqueness both follow from @thm:tfr-recursion-wf for the relation $\in$, and uniqueness also follows from $\in$-induction.

The rank is such a recursion. By @prop:cum-rank-properties, part 3, the rank satisfies @eq:cum-epsilon-recursion with $G(f) = \sup\{f(y) + 1 : y \in \operatorname{dom} f\}$. Other books take this as the definition of the rank, and then @prop:cum-rank-properties, part 1 becomes a theorem. The transitive closure is a recursion too:
$$
\operatorname{TC}(x) = x \cup \bigcup \{\operatorname{TC}(y) : y \in x\} .
$$ {#eq:cum-tc-recursion}
Both sides are transitive sets that include $x$, and each is included in each transitive set that includes $x$. So they are equal, and the tests of Section 10.2 check @eq:cum-tc-recursion on the codes below $16384$. The Mostowski collapse of @thm:tfr-mostowski, $\pi(x) = \{\pi(y) : y \mathrel{R} x\}$, is a recursion of the same kind on a well-founded relation $R$.

::: check chk:cum-epsilon-induction
1. Let $\varphi(x)$ say that $x$ is in some stage $V_\alpha$. Show that $\varphi$ satisfies the hypothesis of @thm:cum-epsilon-induction without the use of foundation. Which axiom does the step use?
2. Define, by $\in$-recursion, a function $F$ with $F(x) = 0$ for $x = \emptyset$ and $F(x) = \sup\{F(y) : y \in x\} + 1$ otherwise. Is $F$ the rank?
:::
