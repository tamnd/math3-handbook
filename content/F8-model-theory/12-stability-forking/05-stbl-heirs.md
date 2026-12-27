---
title: Heirs and coheirs
---

Let $p$ be a type over a model $\mathfrak{M}$ and let $B$ be a larger set. The type $p$ has at least one extension to a complete type over $B$, and often many. Is there an extension that adds nothing new? This section gives two answers, and it shows that they are the same in a stable theory.

From now on we work in the big model $\mathbb{U}$ of $T$ (@def:mtyp-big-model). All tuples and all small sets lie in $\mathbb{U}$, and a model $\mathfrak{M}$ is a small elementary substructure of $\mathbb{U}$. Two tuples have the same type over a small set $A$ if and only if an automorphism of $\mathbb{U}$ that fixes $A$ moves one to the other (@thm:mtyp-automorphisms). We write $\models \varphi(a)$ for $\mathbb{U} \models \varphi(a)$, and $Mb$ for the set $M$ together with the entries of $b$.

::: definition def:stbl-heir (Heirs and coheirs)
Let $\mathfrak{M}$ be a model, $M \subseteq B$, $p \in S_n(M)$ and $q \in S_n(B)$ with $p \subseteq q$.

1. The type $q$ is an **heir** of $p$ if for each $\mathcal{L}(M)$-formula $\varphi(x, y)$ and each tuple $b$ in $B$ with $\varphi(x, b) \in q$ there is a tuple $b'$ in $M$ with $\varphi(x, b') \in p$.
2. The type $q$ is a **coheir** of $p$ if each formula in $q$ has a solution in $M$.
:::

An heir has no new kind of formula. If it says something about $x$ and a new tuple $b$, then $p$ already says the same thing about $x$ and some old tuple. A coheir is close to $M$. Whatever it says is true of some tuple of $M$. These two ideas are mirror images.

::: lemma lem:stbl-duality (Heirs and coheirs are dual)
Let $a$ and $b$ be tuples and $\mathfrak{M}$ a model. Then $\operatorname{tp}(a / Mb)$ is an heir of $\operatorname{tp}(a / M)$ if and only if $\operatorname{tp}(b / Ma)$ is a coheir of $\operatorname{tp}(b / M)$.
:::

::: proof
The first statement says: for each $\mathcal{L}(M)$-formula $\varphi(x, y)$ with $\models \varphi(a, b)$ there is a tuple $b'$ in $M$ with $\models \varphi(a, b')$. The second statement says that each formula $\varphi(a, y)$ that is true of $b$ has a solution in $M$. This is the same.
:::

::: example ex:stbl-heir-order (In a dense order the two differ)
Let $\mathfrak{M} = (\mathbb{Q}, <)$ and let $p$ be the type of an element greater than all rational numbers. Let $b$ be such an element, and $B = \mathbb{Q} \cup \{b\}$. By @prop:mtyp-cuts the type $p$ has three extensions to $B$: $x = b$, or $x > b$, or $x < b$ and $x$ greater than all rational numbers.

The extension with $x > b$ is an heir. Its formulas $\varphi(x, b)$ are the ones that hold for all large enough $x$. This is a condition on $b$ that belongs to the type $p$, so some $b' \in \mathbb{Q}$ satisfies it too. It is not a coheir, since $x > b$ has no solution in $\mathbb{Q}$.

The extension with $x < b$ is a coheir. A formula in it is true for all $x$ with $c < x < b$, for some rational number $c$, by @prop:mtyp-cuts and compactness. So it has a rational solution. It is not an heir: it contains $x < b$, but $p$ contains $x < b'$ for no rational number $b'$. The third extension $x = b$ is neither. @fig:stbl-heir shows the line.
:::

::: figure fig:stbl-heir {fig=f8-stbl-heir width=0.85}
The type of an element above $\mathbb{Q}$, and a new element $b$ that realizes it. The heir puts $x$ on the right of $b$, the coheir puts it on the left of $b$ and still above $\mathbb{Q}$. The distances in the picture have no meaning.
:::

Coheirs exist in each theory. For heirs of definable types there is a formula.

::: lemma lem:stbl-definable-heir (Coheirs exist, and a definable type has one heir)
Let $\mathfrak{M}$ be a model, $p \in S_n(M)$ and $M \subseteq B$.

1. The type $p$ has a coheir over $B$.
2. If $p$ is definable, then it has exactly one heir over $B$. It consists of the formulas $\varphi(x, b)$, with $\varphi$ an $\mathcal{L}$-formula and $b$ in $B$, such that $\models d_p \varphi(b)$.
:::

::: proof
1. Let $\Sigma$ consist of $p$ and of all $\neg \psi$, where $\psi$ is an $\mathcal{L}(B)$-formula without a solution in $M$. A finite part of $\Sigma$ consists of formulas of $p$, whose conjunction has a solution $m$ in the model $\mathfrak{M}$, and of some $\neg \psi_i$. The tuple $m$ satisfies them too. So $\Sigma$ lies in some $q \in S_n(B)$. If a formula $\psi$ in $q$ had no solution in $M$, then $\neg \psi$ would be in $q$. So $q$ is a coheir.

2. Let $q$ be the set of these formulas.

*The set $q$ is a type.* Let $\varphi_1(x, b), \dots, \varphi_k(x, b)$ be in $q$. We may use one tuple $b$ for all of them. For all $m$ in $M$ with $\models d_p \varphi_1(m) \wedge \dots \wedge d_p \varphi_k(m)$ the formulas $\varphi_i(x, m)$ are in $p$, so they have a common solution. So the sentence
$$ \forall y \, \Big( \bigwedge_{i \leq k} d_p \varphi_i(y) \to \exists x \bigwedge_{i \leq k} \varphi_i(x, y) \Big) $$
is true in $\mathfrak{M}$ and in $\mathbb{U}$. So the $\varphi_i(x, b)$ have a common solution. In the same way $\mathfrak{M}$ satisfies $\forall y \, (d_p \varphi(y) \vee d_p (\neg \varphi)(y))$. So $q$ contains $\varphi(x, b)$ or $\neg \varphi(x, b)$ for each $\varphi$ and $b$. It is a complete type over $B$ and contains $p$.

*It is an heir.* Let $\varphi(x, y)$ be an $\mathcal{L}(M)$-formula. We write it as $\varphi_0(x, y, m)$ with an $\mathcal{L}$-formula $\varphi_0$ and $m$ in $M$. If $\varphi_0(x, b, m) \in q$, then $\models d_p \varphi_0(b, m)$. So $\exists y \, d_p \varphi_0(y, m)$ is true in $\mathbb{U}$ and in $\mathfrak{M}$. This gives $b'$ in $M$ with $\varphi_0(x, b', m) \in p$.

*It is the only heir.* Let $q'$ be an heir of $p$ and $\varphi(x, b) \in q'$. If $d_p \varphi(b)$ were false, then the formula $\varphi(x, b) \wedge \neg d_p \varphi(b)$ would be in $q'$. So for some $b'$ in $M$ the formula $\varphi(x, b') \wedge \neg d_p \varphi(b')$ would be in $p$. This contradicts the definition of $d_p \varphi$. So $q' \subseteq q$, and two complete types with this property are equal.
:::

## Symmetry of definitions

Let $p(x)$ and $q(y)$ be two types over the same model. The definition $d_p \varphi(y)$ is a question about $y$, and $q$ answers it. The definition $d_q \varphi^*(x)$ is a question about $x$, and $p$ answers it. The next lemma says that the two answers agree. Its proof builds a staircase by hand, inside the model.

::: lemma lem:stbl-harrington (Harrington's lemma)
Let $\varphi(x, y)$ be a stable formula, let $\mathfrak{M}$ be a model, and let $p(x)$ and $q(y)$ be complete types over $M$. Let $\delta(y)$ and $\varepsilon(x)$ be $\mathcal{L}(M)$-formulas such that for all tuples $a$ and $b$ in $M$
$$ \varphi(x, b) \in p \iff \models \delta(b), \qquad \varphi(a, y) \in q \iff \models \varepsilon(a) . $$
Then $\delta(y) \in q$ if and only if $\varepsilon(x) \in p$.
:::

::: proof
Suppose that $\delta \in q$ and $\varepsilon \notin p$. We choose tuples $b_0, a_0, b_1, a_1, \dots$ in $M$, in this order.

Let $a_i, b_i$ for $i < n$ be given, with $\models \neg \varepsilon(a_i)$ and $\models \delta(b_i)$. Then $\neg \varphi(a_i, y) \in q$ for each $i < n$, and also $\delta(y) \in q$. These finitely many formulas have a common solution $b_n$ in $M$. So
$$ \models \delta(b_n) \quad \text{and} \quad \models \neg \varphi(a_i, b_n) \text{ for } i < n . $$
Now $\varphi(x, b_j) \in p$ for each $j \leq n$, and also $\neg \varepsilon(x) \in p$. Let $a_n$ in $M$ be a common solution. So
$$ \models \neg \varepsilon(a_n) \quad \text{and} \quad \models \varphi(a_n, b_j) \text{ for } j \leq n . $$
In the end $\varphi(a_i, b_j)$ is false if $i < j$ and true if $j \leq i$. So the $a_i, b_i$ form an infinite staircase for $\neg \varphi$. By part 2 of @prop:stbl-boolean, $\varphi$ is not stable, a contradiction.

If $\delta \notin q$ and $\varepsilon \in p$, use the same argument for the stable formula $\neg \varphi$ with the definitions $\neg \delta$ and $\neg \varepsilon$.
:::

::: theorem thm:stbl-unique-heir (The heir is the coheir)
Let $T$ be stable, let $\mathfrak{M}$ be a model, $p \in S_n(M)$ and $M \subseteq B$. Then $p$ has exactly one heir over $B$ and exactly one coheir over $B$, and the two are the same type. It consists of the formulas $\varphi(x, b)$ with $b$ in $B$ and $\models d_p \varphi(b)$.
:::

::: proof
The type $p$ is definable by @thm:stbl-stable-theories, so it has exactly one heir $q$, and $q$ has the given form. The type $p$ has a coheir by part 1 of @lem:stbl-definable-heir. Let $q'$ be any coheir of $p$ over $B$, and let $a$ realize $q'$. Let $\varphi(x, b) \in q'$, with an $\mathcal{L}$-formula $\varphi$. We show that $\models d_p \varphi(b)$.

Let $r = \operatorname{tp}(b / M)$. Since $\operatorname{tp}(a / Mb)$ is a coheir of $p$, the type $\operatorname{tp}(b / Ma)$ is an heir of $r$ (@lem:stbl-duality). It contains $\varphi(a, y)$. So by part 2 of @lem:stbl-definable-heir, for the type $r$ and the opposite formula $\varphi^*$, we have $\models d_r \varphi^*(a)$. This means $d_r \varphi^* \in p$. Now apply @lem:stbl-harrington to $p$ and $r$. It gives $d_p \varphi \in r$, so $\models d_p \varphi(b)$.

So $q' \subseteq q$, and $q' = q$ since both are complete.
:::

So in a stable theory a type over a model has one extension to each larger set that adds nothing. This property also marks the stable theories: a theory in which heirs and coheirs are the same is stable [@casanovas2007, Corollary 7.15]. We do not use this converse.

::: pitfall pit:stbl-heir-model
The theorem speaks about types over a model. Over other sets it can fail. Let $E$ be an equivalence relation with two classes, both infinite. All elements have the same type over $\emptyset$. Over a model there are two types of new elements, one for each class. An automorphism exchanges them, so neither is better than the other. Section 12.7 says what is true over other sets.
:::

::: check chk:stbl-heirs

1. Let $\mathfrak{M}$ be an infinite set in the empty language, $p$ the type of a new element, and $b \notin M$. Find the heir of $p$ over $Mb$, and check that it is a coheir.
2. Which step in the proof of @thm:stbl-unique-heir uses that $\varphi$ is stable, and not only that $p$ is definable?
3. Let $\mathfrak{M} \preccurlyeq \mathfrak{N}$ be models, $N \subseteq B$, let $q \in S_n(N)$ be an heir of $p \in S_n(M)$, and let $q' \in S_n(B)$ be an heir of $q$. Show that $q'$ is an heir of $p$.
:::
