---
title: Definitions that are hidden
---

In the field of real numbers the order is hidden. The symbol $<$ is not in the language, but the field operations determine it: the positive numbers are the squares of the numbers different from $0$. Must there always be such a formula when the other symbols determine a predicate? The theorem of Beth says yes, and it follows from a theorem on two languages.

## A sentence between two sentences

Let $\sigma$ be a sentence of $\mathcal{L}_1$ and $\tau$ a sentence of $\mathcal{L}_2$, with $\sigma \models \tau$. An *interpolant* is a sentence $\theta$ of the common language $\mathcal{L}_0 = \mathcal{L}_1 \cap \mathcal{L}_2$ with $\sigma \models \theta$ and $\theta \models \tau$. Equality is a logical symbol, so $\mathcal{L}_0$ always has formulas.

::: theorem thm:cpct-craig (Craig's interpolation theorem)
Let $\sigma$ be an $\mathcal{L}_1$-sentence and $\tau$ an $\mathcal{L}_2$-sentence with $\sigma \models \tau$. Then there is an interpolant $\theta$ in $\mathcal{L}_1 \cap \mathcal{L}_2$.
:::

::: proof
Let $\Theta$ be the set of all $\mathcal{L}_0$-sentences $\theta$ with $\sigma \models \theta$. We claim that $\Theta \models \tau$. Then finitely many $\theta_1, \dots, \theta_r$ in $\Theta$ imply $\tau$ (@cor:lsk-compactness-consequence), and their conjunction is an interpolant. For $r = 0$ take $\forall x \, (x = x)$.

Suppose that the claim is false. Then $\Theta \cup \{\neg \tau\}$ has a model $\mathfrak{N}$. Let $T_0$ be the set of all $\mathcal{L}_0$-sentences that are true in $\mathfrak{N}$. It is a complete theory. The theory $T_2 = T_0 \cup \{\neg \tau\}$ has the model $\mathfrak{N}$. We show that $T_1 = T_0 \cup \{\sigma\}$ has a model too. If not, then by compactness $\sigma \models \neg \rho$ for a conjunction $\rho$ of finitely many sentences in $T_0$. So $\neg \rho \in \Theta$, and $\mathfrak{N} \models \neg \rho$, against $\rho \in T_0$. By @thm:cpct-robinson the theory $T_1 \cup T_2$ has a model. In this model $\sigma$ is true and $\tau$ is false, against $\sigma \models \tau$.
:::

If $\sigma$ has no model, $\exists x \, (x \neq x)$ is an interpolant. If $\tau$ is always true, $\forall x \, (x = x)$ is one. The common language can be empty in both cases. The languages can have any size, but only the finitely many symbols of $\sigma$ and $\tau$ matter.

::: example ex:cpct-interpolant (An order and a coloring)
Let $\mathcal{L}_1 = \{<, P\}$ and let $\sigma$ say: $<$ is a linear order, and $\forall x \, \exists y \, (x < y \wedge P(y))$. Let $\mathcal{L}_2 = \{P, Q\}$ and read $Q$ as a coloring with two colors, "in $Q$" and "not in $Q$". Let $\tau$ say that two different elements of $P$ have the same color:
$$ \exists x \, \exists y \, \bigl( x \neq y \wedge P(x) \wedge P(y) \wedge (Q(x) \leftrightarrow Q(y)) \bigr) . $$
If $\sigma$ is true, we find elements $p_1 < p_2 < p_3$ in $P$, and two of them have the same color. So $\sigma \models \tau$. The common language is $\{P\}$. The sentence "$P$ has at least three elements" is an interpolant. It says nothing about the order or the coloring, but it holds the whole reason for $\sigma \models \tau$. "At least two" is too weak to imply $\tau$. "At least four" is an interpolant too, so there can be many. @fig:cpct-interpolant shows the languages.
:::

::: figure fig:cpct-interpolant {fig=f8-cpct-interpolant width=0.85}
The two languages of the example and their common part $\{P\}$. The sentence $\sigma$ uses the left language, $\tau$ the right one, and the interpolant $\theta$ only the common part. The picture leaves out equality, which belongs to all three languages.
:::

## Two kinds of definitions

Let $\mathcal{L}$ be a language, $R$ a predicate with $n \geq 1$ places that is not in $\mathcal{L}$, and $T$ a theory in $\mathcal{L} \cup \{R\}$.

::: definition def:cpct-definitions (Explicit and implicit definitions)
An **explicit definition** of $R$ in $T$ is an $\mathcal{L}$-formula $\varphi(x)$ with $T \models \forall x \, (R(x) \leftrightarrow \varphi(x))$. The theory $T$ is an **implicit definition** of $R$ if each $\mathcal{L}$-structure has at most one expansion to a model of $T$. We also say that $T$ *defines $R$ implicitly*.
:::

The formula $\varphi$ is an $\mathcal{L}$-formula without parameters. It has to work in all models of $T$ at the same time. An implicit definition says only that two models of $T$ with the same universe and the same meaning of the symbols of $\mathcal{L}$ have the same $R$.

::: theorem thm:cpct-beth (Beth's definability theorem)
$T$ defines $R$ implicitly if and only if $R$ has an explicit definition in $T$.
:::

This is the **Beth definability theorem**.

::: proof
If there is an explicit definition $\varphi$, then the reduct to $\mathcal{L}$ determines the set $\varphi(\mathfrak{M})$, and this is $R$. Conversely, let $T$ define $R$ implicitly. Let $R'$ be a new predicate with $n$ places, and let $T'$ be the theory $T$ with $R'$ in place of $R$. Let $c$ be a tuple of $n$ new constants. A model of $T \cup T'$ gives two expansions of one $\mathcal{L}$-structure to models of $T$. They are equal, so
$$ T \cup T' \models R(c) \to R'(c) . $$
By compactness finitely many sentences of $T \cup T'$ are enough. Let $\chi(R)$ be the conjunction of all sentences of $T$ that occur among them, with $R$ or with $R'$. Then
$$ \chi(R) \wedge R(c) \; \models \; \chi(R') \to R'(c) . $$
The left side is a sentence of $\mathcal{L} \cup \{R, c\}$ and the right side one of $\mathcal{L} \cup \{R', c\}$. By @thm:cpct-craig there is an interpolant $\varphi(c)$, where $\varphi(x)$ is an $\mathcal{L}$-formula. The first half gives $T \models R(c) \to \varphi(c)$. The second half gives $T' \models \varphi(c) \to R'(c)$, and if we write $R$ for $R'$ again, $T \models \varphi(c) \to R(c)$. So $T \models R(c) \leftrightarrow \varphi(c)$, and @lem:mstr-new-constants gives the claim for all $x$.
:::

For a function symbol $f$ apply the theorem to its graph $R(x, y)$, which is the relation $f(x) = y$.

::: example ex:cpct-real-order (Orders of fields)
Let $\mathcal{L}$ be the language of fields. Let $T$ say that $<$ is an order of a field, kept by addition and by multiplication with positive elements, and that each positive element is a square. A square different from $0$ is positive in each ordered field. So in a model of $T$ the positive elements are the squares different from $0$, and $T$ defines $<$ implicitly. The explicit definition is $\exists z \, (z \neq 0 \wedge x + z \cdot z = y)$, as in @ex:dfn-reals.

Leave out the axiom on squares. The field $\mathbb{Q}(\sqrt{2})$ has two orders, one with $\sqrt{2} > 0$ and one with $\sqrt{2} < 0$, because $a + b\sqrt{2} \mapsto a - b\sqrt{2}$ is an automorphism. So the theory of ordered fields does not define the order implicitly, and no formula in the field operations defines the order in all ordered fields.
:::

## A definition that fails

In $(\mathbb{N}, <, S)$ with $S(x) = x + 1$, addition seems to be determined. There is only one function with $x + 0 = x$ and $x + S(y) = S(x + y)$ for all $x, y \in \mathbb{N}$. Is there a formula in $<$ and $S$ that defines the relation $x + y = z$?

::: example ex:cpct-sum (The sum is not definable from successor and order)
Let $T$ be the theory of $(\mathbb{N}, <, S, +)$. We show that $T$ does not define $+$ implicitly. By compactness there is an elementary extension $\mathfrak{M}$ with an element $e$ that is larger than each number in $\mathbb{N}$. Let $E$ be the set of all elements that are reached from $e$ by finitely many steps of $S$, forward or backward. Backward steps are always possible, since each element except $0$ has a predecessor. So $E$ is a copy of $\mathbb{Z}$, and no element outside $E$ lies between two elements of $E$. Let $\alpha(x) = S(x)$ for $x \in E$ and $\alpha(x) = x$ for $x \notin E$. This is a bijection $M \to M$ that keeps $<$ and $S$.

Let $d = e + e$. If $d$ were in $E$, then $e + e = e + n$ or $e + e + n = e$ for some $n \in \mathbb{N}$. The first gives $e = n$, and the second gives $e = 0$, because these rules are true in $\mathbb{N}$. So $d \notin E$ and $\alpha(d) = d$. Move the sum by $\alpha$: let $\alpha(x) \oplus \alpha(y) = \alpha(x + y)$. Then $\alpha$ is an isomorphism, so $(M, <, S, \oplus)$ is a model of $T$. But $S(e) \oplus S(e) = \alpha(d) = d$, and $S(e) + S(e) = S(S(d))$. So the same structure $(M, <, S)$ has two expansions to models of $T$.
:::

By the easy half of @thm:cpct-beth the sum has no explicit definition in $T$. A formula in $<$ and $S$ that defines the sum in $\mathbb{N}$ would be one, since $T$ contains all sentences that are true in $\mathbb{N}$. So there is no such formula. Parameters do not help, because each number in $\mathbb{N}$ is definable from $<$ and $S$.

The recursion does determine the sum on $\mathbb{N}$. But an implicit definition speaks about all models of $T$, and in $\mathfrak{M}$ the recursion does not reach $e + e$ in finitely many steps.

::: check chk:cpct-beth

1. Give an interpolant if $\sigma$ is "$P$ is empty" and $\tau$ is "if $Q$ is a subset of $P$, then $Q$ is empty".
2. Which languages does Craig's theorem use in the proof of Beth's theorem? What is the common part?
3. Is $0$ explicitly defined in the theory of $(\mathbb{N}, <)$? And in the theory of $(\mathbb{Z}, <, 0)$ over the language $\{<\}$?
:::
