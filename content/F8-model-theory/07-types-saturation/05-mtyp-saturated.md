---
title: Saturated models
---

The rational line omits the cut at $\sqrt{2}$, and the real line realizes it. A saturated model is one that realizes every type over every set that is small compared with the model. This section defines these models, reduces their study to types in one variable, and builds models that realize all types over sets of a given size.

## The definition

::: definition def:mtyp-saturated (Saturated model)
Let $\kappa$ be an infinite cardinal and $\mathfrak{M}$ an $\mathcal{L}$-structure.

1. $\mathfrak{M}$ is *$\kappa$-saturated* if for each $A \subseteq M$ with $\lvert A \rvert < \kappa$, each $p \in S_1(A)$ is realized in $\mathfrak{M}$.
2. $\mathfrak{M}$ is a **saturated model** if for each $A \subseteq M$ with $\lvert A \rvert < \lvert M \rvert$, each $p \in S_1(A)$ is realized in $\mathfrak{M}$.
:::

For an infinite $\mathfrak{M}$ the second condition says that $\mathfrak{M}$ is $\lvert M \rvert$-saturated. A finite structure realizes each type over each of its subsets (Exercise 4). So a finite structure is saturated and $\kappa$-saturated for each $\kappa$, and the definition puts no condition on it. A $\kappa$-saturated structure is $\lambda$-saturated for each infinite $\lambda \leq \kappa$. A countably infinite structure is saturated exactly when it is $\aleph_0$-saturated. Chapter 8 asks when such models exist.

::: example ex:mtyp-saturated-first (First saturated models)
*Infinite sets.* Let $\mathfrak{M}$ be an infinite set and $A \subseteq M$ with $\lvert A \rvert < \lvert M \rvert$. By @ex:mtyp-sets-spaces the types over $A$ are the types of the elements of $A$ and the type $p_A$ of an element outside $A$. Since $M \setminus A \neq \emptyset$, each of them is realized. So each infinite set is saturated.

*The rational line.* $(\mathbb{Q}, <)$ is saturated: a set of size below $\aleph_0$ is finite, and each type over a finite set is realized in $\mathbb{Q}$ by Exercise 5. It is not $\aleph_1$-saturated, since it omits the type $+\infty$ over $\mathbb{Q}$.

*Ultraproducts.* Let $\mathcal{L}$ be countable and $U$ a countably incomplete ultrafilter. By @thm:ulpr-countable-saturation each ultraproduct modulo $U$ realizes each partial type over each countable set of parameters. So it is $\aleph_1$-saturated. This is the name that Chapter 3 promised.
:::

## One variable is enough

The definition speaks of types in one variable. They are enough for tuples, and for partial types.

::: lemma lem:mtyp-one-variable (From one variable to many)
Let $\mathfrak{M}$ be $\kappa$-saturated and $A \subseteq M$ with $\lvert A \rvert < \kappa$. Then for each $n \geq 1$:

1. each $p \in S_n(A)$ is realized in $\mathfrak{M}$;
2. each partial type over $A$ in $n$ variables is realized in $\mathfrak{M}$.
:::

::: proof
1. Induction on $n$; the case $n = 1$ is the definition. Let $p(x, y) \in S_{n+1}(A)$ with $x = (x_1, \dots, x_n)$ and one more variable $y$. Let $p'(x)$ be the set of the formulas of $p$ in which $y$ is not free. It is a partial type and complete, so $p' \in S_n(A)$. By induction some $b \in M^n$ realizes $p'$. Let
$$ q(y) = \{\psi(b, y) : \psi(x, y) \in p\} , $$
a set of formulas over $A \cup \{b_1, \dots, b_n\}$. A finite part of $q$ comes from $\psi_1, \dots, \psi_k \in p$, and their conjunction $\psi$ lies in $p$. Then $\exists y \, \psi$ is in $p$, since $\psi \wedge \neg \exists y \, \psi$ has no solution. So $\exists y \, \psi \in p'$, and $\mathfrak{M} \models \exists y \, \psi(b, y)$. Hence $q$ is a partial type. It is complete, since each formula over $A \cup \{b_1, \dots, b_n\}$ in $y$ has the form $\chi(b, y)$ with $\chi(x, y)$ over $A$, and $\chi$ or $\neg \chi$ lies in $p$. The set $A \cup \{b_1, \dots, b_n\}$ has size below $\kappa$, since $\kappa$ is infinite. So some $c \in M$ realizes $q$, and $(b, c)$ realizes $p$.

2. Each partial type over $A$ lies in a complete type over $A$, as shown after @prop:mtyp-realize. Apply part 1 to it.
:::

## Saturated extensions exist

::: theorem thm:mtyp-saturated-exists (Saturated elementary extensions)
Let $\kappa \geq \lvert \mathcal{L} \rvert$ be a cardinal, and $\mathfrak{M}$ an $\mathcal{L}$-structure with $\lvert M \rvert \leq 2^\kappa$. Then $\mathfrak{M}$ has a $\kappa^+$-saturated elementary extension $\mathfrak{N}$ with $\lvert N \rvert \leq 2^\kappa$.
:::

::: proof
*One step.* Let $\mathfrak{M}'$ be a structure with $\lvert M' \rvert \leq 2^\kappa$. Let $I$ be the set of the pairs $(A, p)$ with $A \subseteq M'$, $\lvert A \rvert \leq \kappa$ and $p \in S_1^{\mathfrak{M}'}(A)$. A subset of size at most $\kappa$ is the image of a map from $\kappa$, or empty. So there are at most $(2^\kappa)^\kappa + 1 = 2^{\kappa \cdot \kappa} = 2^\kappa$ such sets $A$ (@prop:crd-power-laws). For each of them $\mathcal{L}(A)$ has at most $\kappa$ formulas, so there are at most $2^\kappa$ sets of formulas over $A$. Hence $\lvert I \rvert \leq 2^\kappa \cdot 2^\kappa = 2^\kappa$. By part 2 of @prop:mtyp-realize there is an elementary extension $\mathfrak{M}''$ of $\mathfrak{M}'$ that realizes each $p$ with $(A, p) \in I$, and
$$ \lvert M'' \rvert \leq \lvert M' \rvert + \lvert \mathcal{L} \rvert + \lvert I \rvert \leq 2^\kappa . $$

*The chain.* By transfinite recursion (@thm:tfr-recursion) we define $\mathfrak{M}_\alpha$ for $\alpha < \kappa^+$. Let $\mathfrak{M}_0 = \mathfrak{M}$ and $\mathfrak{M}_{\alpha + 1} = (\mathfrak{M}_\alpha)''$, chosen by the step. For a limit $\lambda$ let $\mathfrak{M}_\lambda$ be the union of the $\mathfrak{M}_\alpha$ with $\alpha < \lambda$. By @thm:mstr-elementary-chain and induction, $\mathfrak{M}_\alpha \preccurlyeq \mathfrak{M}_\beta$ for $\alpha < \beta$. Each $\mathfrak{M}_\alpha$ has size at most $2^\kappa$: at a limit $\lambda < \kappa^+$ the union has at most $\lvert \lambda \rvert \leq \kappa$ members, so its size is at most $\kappa \cdot 2^\kappa = 2^\kappa$ (@thm:crd-union-bound). Let $\mathfrak{N}$ be the union of all $\mathfrak{M}_\alpha$ with $\alpha < \kappa^+$. Then $\mathfrak{M} \preccurlyeq \mathfrak{N}$, and $\lvert N \rvert \leq \kappa^+ \cdot 2^\kappa = 2^\kappa$, since $\kappa < 2^\kappa$ by @thm:cantor-power-set and so $\kappa^+ \leq 2^\kappa$.

*Saturation.* Let $A \subseteq N$ with $\lvert A \rvert \leq \kappa$, and $p \in S_1^{\mathfrak{N}}(A)$. Each $a \in A$ lies in some $M_{\alpha_a}$. The set of the $\alpha_a$ has size at most $\kappa$, and $\kappa^+$ is regular (@thm:cof-successor-regular). So the set is bounded by some $\alpha < \kappa^+$, and $A \subseteq M_\alpha$. By @rem:mtyp-extension-types, $p \in S_1^{\mathfrak{M}_\alpha}(A)$. So $\mathfrak{M}_{\alpha + 1}$ realizes $p$, and so does $\mathfrak{N}$.
:::

The step and the chain choose many structures, so the proof uses the axiom of choice, as the whole volume does. If the chain had length $\omega$ only, a countable set $A$ could take one element from each $M_m$, and no $M_m$ would contain $A$. The regularity of $\kappa^+$ prevents this.

::: corollary cor:mtyp-saturated-size (Two consequences)

1. For each structure $\mathfrak{M}$ and each infinite $\kappa$, $\mathfrak{M}$ has a $\kappa$-saturated elementary extension.
2. Let $\kappa \geq \lvert \mathcal{L} \rvert$ with $2^\kappa = \kappa^+$. Each infinite structure $\mathfrak{M}$ with $\lvert M \rvert \leq \kappa^+$ has a saturated elementary extension of size $\kappa^+$.
:::

::: proof
1. Let $\lambda = \lvert M \rvert + \lvert \mathcal{L} \rvert + \kappa$. Then $\lvert M \rvert \leq \lambda < 2^\lambda$, and @thm:mtyp-saturated-exists gives a $\lambda^+$-saturated elementary extension. It is $\kappa$-saturated, since $\kappa < \lambda^+$.

2. The theorem gives a $\kappa^+$-saturated $\mathfrak{N} \succcurlyeq \mathfrak{M}$ with $\lvert N \rvert \leq 2^\kappa = \kappa^+$. Suppose $\lvert N \rvert \leq \kappa$. The set $\{x \neq a : a \in N\}$ is a partial type over $N$, since $N$ is infinite, and $\lvert N \rvert < \kappa^+$. By @lem:mtyp-one-variable it is realized in $\mathfrak{N}$, which is absurd. So $\lvert N \rvert = \kappa^+$, and $\mathfrak{N}$ is $\lvert N \rvert$-saturated.
:::

The continuum hypothesis is the case $\kappa = \aleph_0$ of $2^\kappa = \kappa^+$. So under CH each infinite structure of size at most $\aleph_1$ in a countable language has a saturated elementary extension of size $\aleph_1$. Without such a hypothesis the theorem gives no saturated model of a given size. Chapter 8 shows that a countable saturated model of a complete theory exists exactly when each $S_n(T)$ is countable. Chapter 11 gives saturated models in each regular uncountable size for the theories it studies, and Section 7.8 finds the saturated algebraically closed fields.

@fig:mtyp-chain shows the chain of the proof.

::: figure fig:mtyp-chain {fig=f8-mtyp-chain width=0.9}
The chain $\mathfrak{M}_0 \preccurlyeq \mathfrak{M}_1 \preccurlyeq \cdots$ of length $\kappa^+$ in the proof of @thm:mtyp-saturated-exists. A set $A$ of size $\kappa$ lies in one $\mathfrak{M}_\alpha$, and a type over $A$ is realized in $\mathfrak{M}_{\alpha + 1}$. The picture shows a few of the $\kappa^+$ steps and one limit step.
:::

::: check chk:mtyp-saturated

1. Is the infinite set $\mathbb{N}$, in the empty language, $\aleph_1$-saturated?
2. In the proof of @thm:mtyp-saturated-exists, where is the bound $\kappa \geq \lvert \mathcal{L} \rvert$ used?
3. Let $\mathfrak{M}$ be $\aleph_0$-saturated. Show that each partial type in two variables over a finite set is realized in $\mathfrak{M}$.
:::
