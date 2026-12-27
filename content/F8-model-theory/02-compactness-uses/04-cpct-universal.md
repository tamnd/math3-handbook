---
title: Substructures and universal sentences
---

The integers lie inside the field of rational numbers. They are not a field, because $2$ has no inverse. But a product of two integers different from $0$ is not $0$, as in every field. Which properties of a structure pass to its substructures?

## What a substructure keeps

A universal sentence has the form $\forall x \, \theta(x)$, where $x$ is a tuple of variables and $\theta$ has no quantifiers. If it is true in $\mathfrak{N}$ and $\mathfrak{M} \subseteq \mathfrak{N}$, then it is true in $\mathfrak{M}$ (@exr:fol-universal-substructure). A *universal formula* $\forall y \, \theta(x, y)$ behaves in the same way: if $\mathfrak{M} \subseteq \mathfrak{N}$, the tuple $a$ is in $M$ and $\mathfrak{N} \models \varphi(a)$, then $\mathfrak{M} \models \varphi(a)$. An element that refutes it in $\mathfrak{M}$ is also in $\mathfrak{N}$. A sentence that asks for an element can fail in the substructure, as @fig:cpct-universal shows.

::: figure fig:cpct-universal {fig=f8-cpct-universal width=0.9}
The integers as a substructure of $(\mathbb{Q}, +, -, 0)$. Three integers and their relation $1 + 2 = 3$ are the same in both structures. The solution $\frac{1}{2}$ of $y + y = 1$ lies outside $\mathbb{Z}$. The picture shows a few of the infinitely many points.
:::

::: definition def:cpct-universal-theory (Universal theory)
A **universal theory** is a theory that has the same models as some set of universal sentences. For a theory $T$ let $T_\forall$ be the set of all universal sentences $\sigma$ with $T \models \sigma$.
:::

For example, the theory of linear orders is universal, and $\operatorname{DLO}$ is not, since $\mathbb{Z}$ with its order is a substructure of $\mathbb{Q}$. Two universal sentences together are equivalent to one: rename the variables and write all quantifiers in front.

::: theorem thm:cpct-universal-part (Models of the universal part)
Let $T$ be an $\mathcal{L}$-theory. An $\mathcal{L}$-structure $\mathfrak{M}$ is a model of $T_\forall$ if and only if $\mathfrak{M}$ is a substructure of a model of $T$.
:::

::: proof
A substructure of a model of $T$ satisfies all universal sentences that follow from $T$. Conversely, let $\mathfrak{M}$ be a model of $T_\forall$.

*Step 1, the new symbols.* Take a constant $c_m$ for each $m \in M$.

*Step 2, the sentences.* Let $\Sigma = T \cup \operatorname{Diag}(\mathfrak{M})$, with the atomic diagram of @def:mstr-diagrams.

*Step 3, a finite part.* The conjunction of the finitely many sentences from the diagram has the form $\theta(c_m)$, where $m$ is a tuple of different elements of $M$ and $\theta(x)$ has no quantifiers. We have $\mathfrak{M} \models \theta(m)$.

*Step 4, a model of the finite part.* We claim that $T \cup \{\theta(c_m)\}$ has a model. If not, then $T \models \neg \theta(c_m)$, so $T \models \forall x \, \neg \theta(x)$ by @lem:mstr-new-constants. This sentence is in $T_\forall$. So it is true in $\mathfrak{M}$, against $\mathfrak{M} \models \theta(m)$.

By compactness $\Sigma$ has a model. By @prop:mstr-diagram its reduct to $\mathcal{L}$ is, after renaming the elements, an extension of $\mathfrak{M}$, and it is a model of $T$.
:::

If $T$ has no model, then $\forall x \, (x \neq x)$ is in $T_\forall$, and the theorem says that no structure is a model of either.

::: example ex:cpct-domains (Integral domains and fields)
Take the language $\{+, -, \cdot, 0, 1\}$ and the theory $T$ of fields. The axiom $\forall x \, \exists y \, (x = 0 \vee x \cdot y = 1)$ is not universal. A substructure of a field contains $0$ and $1$ and is closed under $+$, $-$ and $\cdot$, so it is a subring, and it is an integral domain. Each integral domain is a subring of its field of fractions (@thm:idom-fraction-field). So the models of $T_\forall$ are the integral domains. The axioms of commutative rings, $0 \neq 1$ and $\forall x \, \forall y \, (x \cdot y = 0 \to x = 0 \vee y = 0)$ are universal, and they have the same models. Hence a universal sentence that is true in all fields can be proved without division. It follows from these axioms.
:::

::: example ex:cpct-substructures-q (The substructures of the rational numbers)
In the language $\{+, -, 0\}$ the substructures of $(\mathbb{Q}, +, -, 0)$ are the subgroups. Without the symbol $-$ also $\mathbb{N}$ would be one. The subgroups $\mathbb{Z}$ and $\{k / 2^n : k \in \mathbb{Z}, n \in \mathbb{N}\}$ do not satisfy the sentence $\forall x \, \exists y \, (y + y + y = x)$, which is true in $\mathbb{Q}$. So the theory $T$ of $(\mathbb{Q}, +, -, 0)$ is not universal. Which groups satisfy $T_\forall$?

*The models of $T_\forall$ are exactly the torsion-free abelian groups.* The axioms of abelian groups and the sentences $\forall x \, (nx = 0 \to x = 0)$ for $n \geq 1$ are universal and true in $\mathbb{Q}$. Conversely let $A$ be a torsion-free abelian group, and let $\forall x \, \theta(x)$ be a universal sentence that is false in $A$, say $A \models \neg \theta(a)$. It is also false in the subgroup $H$ that the entries of $a$ generate. By @cor:fab-torsion-free $H$ is isomorphic to $\mathbb{Z}^n$ for some $n$, and $\mathbb{Z}^n \subseteq \mathbb{Q}^{n + 1}$. So the sentence is false in $\mathbb{Q}^{n + 1}$. The vector spaces over $\mathbb{Q}$ different from $0$ satisfy the same sentences (@prop:mstr-spectra). So it is false in $\mathbb{Q}$, and it is not in $T_\forall$.
:::

## The converse

We know that a universal theory passes to substructures. Now we show that this property determines the form of the axioms.

::: theorem thm:cpct-los-tarski (Łoś and Tarski)
Let $T$ be an $\mathcal{L}$-theory.

1. $T$ is universal if and only if each substructure of a model of $T$ is a model of $T$.
2. Let $\varphi(x)$ be an $\mathcal{L}$-formula. The following are equivalent. (a) If $\mathfrak{M} \subseteq \mathfrak{N}$ are models of $T$ and $a$ is a tuple in $M$ with $\mathfrak{N} \models \varphi(a)$, then $\mathfrak{M} \models \varphi(a)$. (b) There is a universal formula $\psi(x)$ with $T \models \forall x \, (\varphi(x) \leftrightarrow \psi(x))$.
:::

::: proof
1. One direction is known. Let the models of $T$ be closed under substructures. Each model of $T_\forall$ is a substructure of a model of $T$ by @thm:cpct-universal-part, so it is a model of $T$. Each model of $T$ is a model of $T_\forall$. So $T$ has the same models as $T_\forall$.
2. From (b) follows (a), since the equivalence holds in both models. Assume (a). Let $c$ be a tuple of new constants for $x$. Let $\Gamma$ be the set of the sentences $\psi(c)$ where $\psi(x)$ is a universal $\mathcal{L}$-formula with $T \models \forall x \, (\varphi(x) \to \psi(x))$. By @lem:mstr-new-constants, $\Gamma$ is the universal part of the theory $T \cup \{\varphi(c)\}$ in the language with $c$.

   We claim that $T \cup \Gamma \models \varphi(c)$. Let $\mathfrak{M}$ be a model of $T$ and $a$ a tuple in $M$ such that $\Gamma$ is true if $c$ has the value $a$. By @thm:cpct-universal-part there is an extension $\mathfrak{N} \supseteq \mathfrak{M}$ that is a model of $T$ with $\mathfrak{N} \models \varphi(a)$. Then (a) gives $\mathfrak{M} \models \varphi(a)$.

   By compactness (@cor:lsk-compactness-consequence) there are $\psi_1(c), \dots, \psi_r(c)$ in $\Gamma$ such that $T$ and these sentences imply $\varphi(c)$. Let $\psi$ be a universal formula that is equivalent to $\psi_1 \wedge \dots \wedge \psi_r$. For $r = 0$ let $\psi$ be $\forall y \, (y = y)$. Then $T \models \varphi(c) \leftrightarrow \psi(c)$, and @lem:mstr-new-constants removes the constants.
:::

The theorem speaks of one theory $T$ at a time. For $T = \emptyset$ it says: a sentence that passes from each structure to all its substructures is logically equivalent to a universal sentence.

There is a dual form. A formula $\varphi$ is equivalent to an existential formula modulo $T$ if and only if it passes from each model of $T$ to all larger models of $T$. To see this, apply part 2 to $\neg \varphi$.

The method shows that the universal sentence exists. It does not show how to find it. We search among all consequences, and compactness says that finitely many of them are enough.

::: check chk:cpct-universal

1. Is the theory of groups universal in the language $\{\cdot, {}^{-1}, 1\}$? And in the language $\{\cdot\}$?
2. What are the models of $T_\forall$ if $T$ is the theory of infinite sets?
3. Let $T$ be complete, and let $\mathfrak{M}$ be a model of $T$. Can each model of $T_\forall$ be embedded into an elementary extension of $\mathfrak{M}$?
:::
