---
title: The transfinite recursion theorem
---

The recursion theorem of Chapter 2 defines a function on $\omega$ from a start value and a rule for the next value. On the ordinals we want more: the value at $\alpha$ may depend on all the values below $\alpha$. The values may also be arbitrary sets, so the function is a class, and we first make this precise.

## Class functions

::: definition def:tfr-class-function (Class function)
A *class function* $F$ is given by a formula $\psi(x, y)$, possibly with parameters, such that for each $x$ there is at most one $y$ with $\psi(x, y)$. The *domain* of $F$ is the class of the $x$ for which such a $y$ exists, and $F(x)$ is this $y$. We say $F$ is a class function on a class $D$ when its domain is $D$.
:::

::: lean def:tfr-class-function
:::

Chapter 1 used class functions in the axiom of replacement (@def:zfc-replacement): for a set $A$ in the domain of $F$, the image $F[A] = \{F(x) : x \in A\}$ is a set. The same axiom gives the restriction $F \restriction A = \{(x, F(x)) : x \in A\}$, which is a set and a function in the sense of @def:zrel-function. A class function such as $x \mapsto \{x\}$ on all sets is not a set, as its domain is not a set.

For a class function $F$ on the ordinals and an ordinal $\alpha$, the set $F \restriction \alpha$ is the function that lists the values of $F$ below $\alpha$. The recursion theorem says that we may give $F(\alpha)$ as a rule applied to this list.

## The theorem

::: theorem thm:tfr-recursion (Transfinite recursion)
Let $G$ be a class function on all sets. There is a class function $F$ on the ordinals such that
$$ F(\alpha) = G(F \restriction \alpha) \quad \text{for each ordinal } \alpha . $$ {#eq:tfr-recursion}
:::

The principle that the theorem gives is **transfinite recursion**. For example, let $G(g)$ be the range of $g$ when $g$ is a function, and $\emptyset$ otherwise. Then $F(\alpha) = \{F(\beta) : \beta < \alpha\}$, and by @thm:tfr-induction $F(\alpha) = \alpha$ for each $\alpha$.

::: proof
Call a function $g$ an *$\alpha$-approximation* if its domain is the ordinal $\alpha$ and $g(\beta) = G(g \restriction \beta)$ for each $\beta < \alpha$. It is a piece of $F$ below $\alpha$. We prove three claims.

*Claim 1: two approximations agree where both are defined.* Let $g$ be an $\alpha$-approximation and $h$ a $\gamma$-approximation, with $\alpha \le \gamma$. We show $g(\beta) = h(\beta)$ for $\beta < \alpha$ by @thm:tfr-induction on the well-order $\alpha$. If $g$ and $h$ agree below $\beta$, then $g \restriction \beta = h \restriction \beta$, so $g(\beta) = G(g \restriction \beta) = G(h \restriction \beta) = h(\beta)$. In particular, for each $\alpha$ there is at most one $\alpha$-approximation.

*Claim 2: for each ordinal $\alpha$ there is an $\alpha$-approximation.* We use part 2 of @thm:tfr-induction. Suppose that for each $\beta < \alpha$ there is a $\beta$-approximation $g_\beta$, unique by Claim 1. The rule $\beta \mapsto g_\beta$ is a class function on the set $\alpha$, so by replacement
$$ g = \{(\beta, G(g_\beta)) : \beta < \alpha\} $$
is a set, and a function with domain $\alpha$. Let $\gamma < \beta < \alpha$. Then $g_\beta \restriction \gamma$ is a $\gamma$-approximation, so it is $g_\gamma$, and $g_\beta(\gamma) = G(g_\beta \restriction \gamma) = G(g_\gamma) = g(\gamma)$. So $g \restriction \beta = g_\beta$, and $g(\beta) = G(g_\beta) = G(g \restriction \beta)$. Thus $g$ is an $\alpha$-approximation.

*Claim 3: the definition of $F$.* Let $\psi(\alpha, y)$ say: $\alpha$ is an ordinal, and there is an $\alpha$-approximation $g$ with $y = G(g)$. By Claims 1 and 2 this defines a class function $F$ on the ordinals, with $F(\alpha) = G(g_\alpha)$. For $\beta < \alpha$ the function $g_\alpha \restriction \beta$ is $g_\beta$, so $g_\alpha(\beta) = G(g_\beta) = F(\beta)$. Hence $F \restriction \alpha = g_\alpha$, and $F(\alpha) = G(F \restriction \alpha)$.
:::

::: lean thm:tfr-recursion
:::

@fig:tfr-approximations shows the approximations. Each one is a function on an ordinal, and a longer one continues each shorter one. So their union is a function on all the ordinals, and this union is $F$. But the union of a class of sets is in general a class and not a set, and the proof does not form it as a set. It gives $F$ by the formula $\psi$.

::: figure fig:tfr-approximations {fig=f3-tfr-approximations width=0.9}
The approximations $g_3$, $g_\omega$ and $g_{\omega + 2}$ to a function $F$ defined by transfinite recursion. The approximation $g_\alpha$ has a value at each $\beta < \alpha$. The light vertical lines join the values at the same $\beta$: two approximations agree where both have a value, so each row continues the rows above it. The function $F$, in colour, is their union.
:::

## Where replacement comes in

Claim 2 forms the set $g$ from the approximations $g_\beta$ for $\beta < \alpha$. For a successor $\alpha = \delta + 1$ we could instead add one pair to $g_\delta$. At a limit $\lambda$, though, $g_\lambda$ is the union of infinitely many approximations, and the axioms of Zermelo's system of 1908 do not prove, in general, that some set contains them all. Replacement gives the set $\{g_\beta : \beta < \lambda\}$, and this is the step that the theorem cannot do without. Chapter 1 showed a set that needs replacement (@ex:zfc-replacement-tower), and its proof is a recursion of this kind.

## Uniqueness

::: proposition prop:tfr-recursion-unique (The solution is unique)
Let $F$ and $F'$ be class functions on the ordinals with $F(\alpha) = G(F \restriction \alpha)$ and $F'(\alpha) = G(F' \restriction \alpha)$ for each ordinal $\alpha$. Then $F(\alpha) = F'(\alpha)$ for each $\alpha$.
:::

::: proof
By part 2 of @thm:tfr-induction. If $F(\beta) = F'(\beta)$ for each $\beta < \alpha$, then $F \restriction \alpha = F' \restriction \alpha$, so $F(\alpha) = G(F \restriction \alpha) = G(F' \restriction \alpha) = F'(\alpha)$.
:::

::: lean prop:tfr-recursion-unique
:::

## Recursion on a well-founded relation

The same proof works on a well-founded relation $R$ on a set $A$. A value $F(x)$ may then depend on $x$ and on the values at the predecessors of $x$. The restriction $F \restriction \operatorname{pred}_R(x)$ takes the place of $F \restriction \alpha$, and @prop:tfr-well-founded-induction takes the place of @thm:tfr-induction.

::: theorem thm:tfr-recursion-wf (Recursion on a well-founded relation)
Let $R$ be a well-founded relation on a set $A$, and let $G$ be a class function of two variables on all pairs of sets. There is exactly one function $F$ with domain $A$ such that
$$ F(x) = G(x, F \restriction \operatorname{pred}_R(x)) \quad \text{for each } x \in A . $$
:::

::: lean thm:tfr-recursion-wf
:::

The rank of @sec:tfr-well-founded is an example: $G(x, g)$ is the largest value of $g$ plus one, or $0$ when $g$ is empty. Here $F$ is a set, since its domain is the set $A$. In @exr:tfr-recursion-proof you write the proof, with approximations defined on the subsets of $A$ that are closed downward under $R$.

::: check chk:tfr-recursion
1. Let $G(g) = \bigcup \operatorname{ran} g$ for a function $g$, and $G(x) = \emptyset$ for any other set $x$. What is the function $F$ of @thm:tfr-recursion?
2. Let $G(g) = \{\operatorname{ran} g\}$ for a function $g$. Compute $F(0)$, $F(1)$ and $F(2)$.
3. In Claim 2 of the proof, which axiom gives the set $g$? Why can the proof not form the union of all the approximations?
:::
