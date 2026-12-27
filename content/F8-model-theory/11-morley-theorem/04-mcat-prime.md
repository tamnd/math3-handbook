---
title: Prime models over a set
---

A prime model of $T$ embeds elementarily into each model of $T$ (@def:omty-prime). For the proof of Morley's theorem we need more. We shall have a map from a large set $A$, the strongly minimal set of a model, into another model, and we want to extend it to the whole model.

::: definition def:mcat-prime-over (Prime model over a set)
Let $T$ be a complete theory. A **prime model over a set** $A$ is a model $\mathfrak{M}$ of $T$ with $A \subseteq M$ and the following property. For each model $\mathfrak{N}$ of $T$, each partial elementary map $f \colon A \to N$ from $\mathfrak{M}$ to $\mathfrak{N}$ extends to an elementary embedding of $\mathfrak{M}$ into $\mathfrak{N}$.
:::

For $A = \emptyset$ this is the prime model of $T$: since $T$ is complete, the empty map is partial elementary.

In this section "isolated over $A$" means isolated by a formula with parameters from $A$. So a type $p \in S_n(A)$ is isolated if there is a formula $\theta \in p$ with $\mathfrak{M} \models \forall x \, (\theta(x) \to \sigma(x))$ for each $\sigma \in p$. This is @def:omty-isolated for the theory $\operatorname{Th}(\mathfrak{M}_A)$.

## Isolated types are everywhere

::: lemma lem:mcat-isolated-dense (Isolated types are dense)
Let $T$ be an ω-stable theory in a countable language, $\mathfrak{M} \models T$ and $A \subseteq M$. Each $\mathcal{L}(A)$-formula $\psi(x)$ in $n$ variables that has a solution in $\mathfrak{M}$ lies in an isolated type $p \in S_n(A)$.
:::

::: proof
Consider all $\mathcal{L}(A)$-formulas $\theta(x)$ that have a solution in $\mathfrak{M}$ and satisfy $\mathfrak{M} \models \forall x \, (\theta \to \psi)$. Each has an ordinal rank and a degree (@thm:morr-totally-transcendental, @thm:morr-degree). Among them choose $\theta$ with the least rank $\alpha$, and among those of rank $\alpha$ one with the least degree $d$.

Let $\sigma(x)$ be any $\mathcal{L}(A)$-formula. We claim that $\theta \wedge \sigma$ or $\theta \wedge \neg \sigma$ has no solution. Suppose that both have solutions. Both are candidates and have rank at most $\alpha$, so by the choice of $\theta$ both have rank $\alpha$ and degree at least $d$. But they define disjoint subsets of the set of $\theta$, so the sum of their degrees is at most $d$. This is impossible, since $d \geq 1$.

So for each $\sigma$ exactly one of $\sigma$ and $\neg \sigma$ follows from $\theta$ in $\mathfrak{M}$. The set $p$ of all $\sigma$ with $\mathfrak{M} \models \forall x \, (\theta \to \sigma)$ is a type in $S_n(A)$. It is isolated by $\theta$ and contains $\psi$.
:::

The lemma holds for every set $A$, of any size. For a countable $A$ one can also use the tree of @lem:omty-binary-tree: a formula in no isolated type splits again and again. The argument with rank and degree is shorter, and we use its pattern again in Section 11.7.

## The construction in steps

Now we add elements to $A$ one at a time, each with an isolated type over what is already there.

::: definition def:mcat-constructed (Constructed model)
Let $\mathfrak{M} \models T$ and $A \subseteq M$. We say that $\mathfrak{M}$ is *constructed over* $A$ if there are an ordinal $\delta$ and elements $a_\alpha \in M$ for $\alpha < \delta$ with the following properties. Put $A_\alpha = A \cup \{a_\beta : \beta < \alpha\}$ for $\alpha \leq \delta$. Then $M = A_\delta$, and $\operatorname{tp}(a_\alpha / A_\alpha)$ is isolated for each $\alpha < \delta$.
:::

::: theorem thm:mcat-prime-over (Prime models over sets)
Let $T$ be an ω-stable theory in a countable language, $\mathfrak{M} \models T$ and $A \subseteq M$.

1. There is an elementary substructure $\mathfrak{M}_1$ of $\mathfrak{M}$ that contains $A$ and is constructed over $A$.
2. Each model that is constructed over $A$ is a prime model over $A$.
3. Let $\mathfrak{M}_1$ be constructed over $A$. Then $\operatorname{tp}(b / A)$ is isolated for each finite tuple $b$ in $M_1$.
4. Each prime model over $A$ has at most $\lvert A \rvert + \aleph_0$ elements.
:::

::: proof
1. We choose the elements by recursion on $\alpha$. If $A_\alpha$ is given, take for $a_\alpha$ any element of $M \setminus A_\alpha$ with an isolated type over $A_\alpha$. If there is none, stop and put $\delta = \alpha$. The $a_\alpha$ are different elements of $M$, so the recursion stops. We show that $A_\delta$ passes the test of Tarski and Vaught in $\mathfrak{M}$. Let $\psi(y)$ be an $\mathcal{L}(A_\delta)$-formula with a solution in $\mathfrak{M}$. By @lem:mcat-isolated-dense it lies in an isolated type $p \in S_1(A_\delta)$. The formula that isolates $p$ has a solution $c$ in $\mathfrak{M}$, and $c$ realizes $p$. So $\operatorname{tp}(c / A_\delta)$ is isolated. Since the recursion has stopped at $\delta$, we have $c \in A_\delta$. So $\psi$ has a solution in $A_\delta$. In particular $A_\delta$ is not empty, contains the constants, and is closed under the functions of $\mathfrak{M}$: take $y = y$, $y = c_0$ and $y = g(a)$ for $\psi$. Thus $A_\delta$ is the universe of an elementary substructure $\mathfrak{M}_1 \preccurlyeq \mathfrak{M}$. The types over $A_\alpha$ are the same in both models, so $\mathfrak{M}_1$ is constructed over $A$.
2. Let $\mathfrak{M}$ be constructed over $A$ by $(a_\alpha)_{\alpha < \delta}$, and let $f \colon A \to N$ be partial elementary. We build partial elementary maps $f_\alpha \colon A_\alpha \to N$ for $\alpha \leq \delta$, each extending the earlier ones, with $f_0 = f$. At a limit ordinal take the union. It is partial elementary, since a formula uses only finitely many elements. For the step from $\alpha$ to $\alpha + 1$, let $\theta(x, d)$ with $d$ in $A_\alpha$ isolate $\operatorname{tp}(a_\alpha / A_\alpha)$. The sentence $\exists x \, \theta(x, d)$ is true in $\mathfrak{M}$, so $\exists x \, \theta(x, f_\alpha(d))$ is true in $\mathfrak{N}$. Let $f_{\alpha + 1}(a_\alpha)$ be a solution $c$. Now let $\mathfrak{M} \models \sigma(a_\alpha, e)$ with $e$ in $A_\alpha$. Then
   $$ \mathfrak{M} \models \forall x \, (\theta(x, d) \to \sigma(x, e)), \quad\text{so}\quad \mathfrak{N} \models \forall x \, (\theta(x, f_\alpha(d)) \to \sigma(x, f_\alpha(e))) , $$
   and $\mathfrak{N} \models \sigma(c, f_\alpha(e))$. The same holds for $\neg \sigma$. So $f_{\alpha + 1}$ is partial elementary. The map $f_\delta$ is defined on all of $M$ and is an elementary embedding.
3. We show by induction on $\alpha$ that each finite tuple in $A_\alpha$ has an isolated type over $A$. For $\alpha = 0$ the formula $y = b$ isolates $\operatorname{tp}(b / A)$ (a true sentence, if $b$ is empty). At a limit ordinal each finite tuple lies in an earlier $A_\beta$. For the step, let $b$ be a tuple in $A_\alpha$ that contains the parameters from $A_\alpha \setminus A$ of a formula that isolates $\operatorname{tp}(a_\alpha / A_\alpha)$. We may enlarge $b$ by any given elements of $A_\alpha$. So this formula is $\theta(x, b)$ for some $\mathcal{L}(A)$-formula $\theta(x, y)$. By induction an $\mathcal{L}(A)$-formula $\chi(y)$ isolates $\operatorname{tp}(b / A)$.

   *The formula $\theta(x, y) \wedge \chi(y)$ isolates $\operatorname{tp}(a_\alpha, b / A)$.* Let $\sigma(x, y)$ be an $\mathcal{L}(A)$-formula with $\mathfrak{M}_1 \models \sigma(a_\alpha, b)$. Since $\theta(x, b)$ isolates the type of $a_\alpha$, the formula $\forall x \, (\theta(x, y) \to \sigma(x, y))$ is true of $b$. So it follows from $\chi(y)$. Hence $\sigma$ follows from $\theta \wedge \chi$.

   *Part of a tuple.* If $\rho(u, v)$ isolates the type of $(b', b'')$ over $A$, then $\exists v \, \rho(u, v)$ isolates the type of $b'$. Each finite tuple in $A_{\alpha + 1}$ is part of a tuple $(a_\alpha, b)$ as above, up to the order and repetitions of its entries.
4. Let $\mathfrak{M}$ be prime over $A$. By @thm:mstr-downward there is $\mathfrak{N} \preccurlyeq \mathfrak{M}$ with $A \subseteq N$ and $\lvert N \rvert \leq \lvert A \rvert + \aleph_0$. The inclusion $A \to N$ is partial elementary, so $\mathfrak{M}$ embeds into $\mathfrak{N}$.
:::

@fig:mcat-prime shows the construction and the extension of a map.

::: figure fig:mcat-prime {fig=f8-mcat-prime width=0.95}
The construction of a model over $A$ in steps, and the extension of a map $f$ along the steps. Each new element $a_\alpha$ has an isolated type over the part to its left, so its image can be found in $\mathfrak{N}$. The picture shows three steps. The construction can go on through limit ordinals.
:::

The lower row of the figure can miss a part of $\mathfrak{N}$: the map is an embedding, and it need not be onto. Note also that part 1 finds the constructed model *inside* a given model. If no proper elementary substructure of $\mathfrak{M}$ contains $A$, then $\mathfrak{M}$ itself is constructed over $A$. Section 11.8 uses this.

::: example ex:mcat-acf-prime (Independent numbers in a field)
Let $K$ be an algebraically closed field of characteristic $0$, and let $A = \{t_1, \dots, t_n\} \subseteq K$ be algebraically independent. Let $k = \mathbb{Q}(t_1, \dots, t_n)$, and let $k^{\mathrm{alg}}$ be its algebraic closure in $K$.

*Each step.* Let $b \in k^{\mathrm{alg}}$ have the minimal polynomial $m(X)$ over $k$. After we multiply it by a common denominator, $m(b) = 0$ becomes a formula $\theta(x)$ with parameters $t_1, \dots, t_n$. The set $\{h \in k[X] : h(b) = 0\}$ is the ideal generated by $m$. By @prop:mtyp-prime-ideals a type over $k$ is determined by such an ideal, so $\theta$ isolates $\operatorname{tp}(b / A)$. For example $x^2 = t_1$ isolates the type of a square root of $t_1$, and the two roots have the same type.

*The model.* The field $k^{\mathrm{alg}}$ is algebraically closed, so it is an elementary substructure of $K$. It is countable. List its elements outside $A$ as $a_0, a_1, a_2, \dots$. Each $a_i$ is algebraic over $k$, so also over the larger field that $A \cup \{a_0, \dots, a_{i-1}\}$ generates. The argument above shows that its type is isolated over this set. So $k^{\mathrm{alg}}$ is constructed over $A$, and it is the prime model over $A$.

*What does not enter.* If $s \in K$ is transcendental over $k$, then $s$ lies in no finite set that is defined over $A$ (@thm:acfm-closure). So each formula over $A$ that is true of $s$ defines a cofinite set (@cor:acfm-line). It is also true of some elements of $k^{\mathrm{alg}}$, so no formula isolates the type of $s$.
:::

## Saturated models

The number of types also bounds the size of saturated models. For regular uncountable sizes there is always one.

::: theorem thm:mcat-saturated (Saturated models)
Let $T$ be an ω-stable theory in a countable language, and let $\kappa$ be a regular uncountable cardinal. Then $T$ has a saturated model of size $\kappa$.
:::

::: proof
By @thm:morr-totally-transcendental $T$ is $\kappa$-stable. We build an elementary chain $(\mathfrak{M}_\alpha)_{\alpha < \kappa}$ of models of size $\kappa$. Let $\mathfrak{M}_0$ be any model of size $\kappa$. If $\mathfrak{M}_\alpha$ is given, then $\lvert S_1(M_\alpha) \rvert \leq \kappa$. So by part 2 of @prop:mtyp-realize there is an elementary extension $\mathfrak{M}_{\alpha + 1}$ of size $\kappa$ that realizes all types in $S_1(M_\alpha)$. At a limit ordinal take the union. It has size at most $\kappa \cdot \kappa = \kappa$.

Let $\mathfrak{M}$ be the union of the chain. It is a model of $T$ of size $\kappa$ (@thm:mstr-elementary-chain). Let $B \subseteq M$ with $\lvert B \rvert < \kappa$, and let $p \in S_1(B)$. Each $b \in B$ lies in some $M_{\alpha(b)}$. Since $\kappa$ is regular, the ordinals $\alpha(b)$ have a bound $\alpha < \kappa$ (@lem:cof-bounded). So $B \subseteq M_\alpha$. The type $p$ extends to a type in $S_1(M_\alpha)$, which is realized in $\mathfrak{M}_{\alpha + 1}$. So $\mathfrak{M}$ is saturated.
:::

If $T$ is $\kappa$-categorical for a regular uncountable $\kappa$, then its only model of size $\kappa$ is saturated. The proof of Morley's theorem below does not need this theorem. It has to treat all uncountable $\kappa$, also those that are not regular.

::: check chk:mcat-prime

1. Let $T$ be the theory of infinite sets and let $A$ be an infinite subset of a model. What is the prime model over $A$?
2. Why does the type of $a_\alpha$ have to be isolated over $A_\alpha$, and not only over $A$, for the extension of maps?
3. Where does the proof of @thm:mcat-saturated use that $\kappa$ is regular?
:::
