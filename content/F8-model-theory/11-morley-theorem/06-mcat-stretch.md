---
title: To all uncountable sizes
---

We have a model of size $\aleph_1$ with a countable infinite definable set. Now we want a model of any larger size with the same countable set. For this we use that $T$ is ω-stable. The model must grow, but only by elements that bring nothing new for countable sets of formulas.

::: lemma lem:mcat-careful-extension (Careful extensions)
Let $T$ be an ω-stable theory in a countable language, and let $\mathfrak{M}$ be an uncountable model of $T$. Then there is an elementary extension $\mathfrak{N}$ of $\mathfrak{M}$ with $N \neq M$ and $\lvert N \rvert = \lvert M \rvert$ and with the following property. If a countable set $\Gamma(w)$ of $\mathcal{L}(M)$-formulas in $w = (w_1, \dots, w_n)$ is realized in $\mathfrak{N}$, then it is realized in $\mathfrak{M}$.
:::

::: proof
**A formula that does not split.** In this proof, call a formula in one variable *large* if it has uncountably many solutions in $\mathfrak{M}$. We claim that there is a large $\mathcal{L}(M)$-formula $\varphi(x)$ such that for no $\mathcal{L}(M)$-formula $\psi(x)$ both $\varphi \wedge \psi$ and $\varphi \wedge \neg \psi$ are large.

Suppose not. Then each large formula splits into two large formulas. We start with $x = x$, which is large since $M$ is uncountable, and get a large formula $\varphi_s$ for each finite sequence $s$ of zeros and ones, with
$$ \varphi_{s0} = \varphi_s \wedge \psi_s \quad\text{and}\quad \varphi_{s1} = \varphi_s \wedge \neg \psi_s . $$
There are countably many sequences $s$, so the parameters of all $\varphi_s$ lie in a countable set $A \subseteq M$. By @lem:omty-binary-tree for the theory $\operatorname{Th}(\mathfrak{M}_A)$ we have $\lvert S_1(A) \rvert = 2^{\aleph_0}$. This contradicts that $T$ is ω-stable.

**The type of the new element.** Fix such a formula $\varphi$. Let $p$ be the set of all $\mathcal{L}(M)$-formulas $\psi(x)$ such that $\varphi \wedge \neg \psi$ is not large. In words, $\psi$ is true for all solutions of $\varphi$ in $\mathfrak{M}$ with at most countably many exceptions.

*(+) For each countable set $\Delta \subseteq p$ there is a $c' \in M$ that satisfies $\varphi$ and all formulas of $\Delta$.* Each $\psi \in \Delta$ excludes countably many solutions of $\varphi$, so all of them together exclude countably many. But $\varphi$ has uncountably many solutions.

By (+) each finite part of $p$ has a solution. For each $\psi$, one of $\varphi \wedge \psi$ and $\varphi \wedge \neg \psi$ is not large, so $\psi$ or $\neg \psi$ lies in $p$. Hence $p \in S_1(M)$. For each $m \in M$ the formula $x \neq m$ lies in $p$.

**The extension.** By @prop:mtyp-realize some $\mathfrak{M}^* \succcurlyeq \mathfrak{M}$ has an element $c$ that realizes $p$. Then $c \notin M$. By @thm:mcat-prime-over there is an elementary substructure $\mathfrak{N}$ of $\mathfrak{M}^*$ that contains $M \cup \{c\}$ and is constructed over this set. Since $\mathfrak{M}$ and $\mathfrak{N}$ are elementary substructures of $\mathfrak{M}^*$ and $M \subseteq N$, we have $\mathfrak{M} \preccurlyeq \mathfrak{N}$. By part 4 of the theorem $\lvert N \rvert \leq \lvert M \rvert + \aleph_0 = \lvert M \rvert$.

**Nothing new for countable sets.** Let $b \in N^n$ satisfy all formulas of a countable set $\Gamma(w)$ of $\mathcal{L}(M)$-formulas. By part 3 of @thm:mcat-prime-over the type of $b$ over $M \cup \{c\}$ is isolated. So there is an $\mathcal{L}(M)$-formula $\theta(w, x)$ such that $\theta(w, c)$ isolates it. Then the following $\mathcal{L}(M)$-formulas are true of $c$, so they lie in $p$:
$$ \exists w \, \theta(w, x) \quad\text{and}\quad \forall w \, (\theta(w, x) \to \gamma(w)) \text{ for each } \gamma \in \Gamma . $$
These are countably many. By (+) some $c' \in M$ satisfies all of them. By the first formula there is a tuple $b'$ in $M$ with $\mathfrak{M} \models \theta(b', c')$. By the others $b'$ satisfies each $\gamma \in \Gamma$ in $\mathfrak{M}$.
:::

The number $\aleph_0$ enters twice. The set $\Gamma$ is countable, and the exceptions of each formula in $p$ are countable. For the two classes of @ex:mcat-pair-classes with $\lvert C_0 \rvert = \aleph_0$ and $\lvert C_1 \rvert = \aleph_1$, a formula is large if and only if it holds for all but finitely many elements of $C_1$. The new element $c$ goes into the class $C_1$, as it must.

::: theorem thm:mcat-stretch (Stretching a model)
Let $T$ be an ω-stable theory in a countable language. Let $\mathfrak{M}$ be an uncountable model of $T$ and $\varphi(x)$ an $\mathcal{L}(M)$-formula such that $\varphi(\mathfrak{M})$ is countably infinite. Then for each cardinal $\kappa \geq \lvert M \rvert$ there is an elementary extension $\mathfrak{K}$ of $\mathfrak{M}$ of size $\kappa$ with $\varphi(\mathfrak{K}) = \varphi(\mathfrak{M})$.
:::

::: proof
We build an elementary chain $(\mathfrak{M}_\alpha)_{\alpha < \kappa}$ with $\mathfrak{M}_0 = \mathfrak{M}$. Let $\mathfrak{M}_{\alpha + 1}$ be an extension of $\mathfrak{M}_\alpha$ as in @lem:mcat-careful-extension, and at limit ordinals take the union. By induction $\lvert M_\alpha \rvert \leq \lvert M \rvert + \lvert \alpha \rvert \leq \kappa$.

*Claim: each countable set $\Gamma(w)$ of $\mathcal{L}(M)$-formulas that is realized in $\mathfrak{M}_\alpha$ is realized in $\mathfrak{M}$.* We use induction on $\alpha$. For $\alpha = 0$ there is nothing to show. If $\Gamma$ is realized in $\mathfrak{M}_{\alpha + 1}$, then it is realized in $\mathfrak{M}_\alpha$ by the lemma, so in $\mathfrak{M}$ by induction. If $\alpha$ is a limit ordinal and $b$ realizes $\Gamma$ in $\mathfrak{M}_\alpha$, then $b$ lies in $M_\beta$ for some $\beta < \alpha$, and $b$ realizes $\Gamma$ in $\mathfrak{M}_\beta$.

Now let $\Gamma(x)$ consist of $\varphi(x)$ and the formulas $x \neq b$ for all $b \in \varphi(\mathfrak{M})$. This set is countable, and it is not realized in $\mathfrak{M}$. So it is not realized in any $\mathfrak{M}_\alpha$, and $\varphi(\mathfrak{M}_\alpha) = \varphi(\mathfrak{M})$. Let $\mathfrak{K}$ be the union of the chain. Then $\varphi(\mathfrak{K}) = \varphi(\mathfrak{M})$. There are $\kappa$ steps, and each step adds an element, so $\lvert K \rvert = \kappa$.
:::

## No Vaughtian pairs

It remains to find a model of size $\kappa$ of the opposite kind.

::: lemma lem:mcat-large-sets (A model with large definable sets)
Let $T$ be a complete theory with infinite models in a countable language, and let $\kappa$ be an uncountable cardinal. Then $T$ has a model $\mathfrak{M}$ of size $\kappa$ in which each infinite definable set has size $\kappa$.
:::

::: proof
We build an elementary chain $(\mathfrak{M}_\alpha)_{\alpha < \kappa}$ of models of size $\kappa$, with unions at limit ordinals. If $\mathfrak{M}_\alpha$ is given, consider for each $\mathcal{L}(M_\alpha)$-formula $\varphi(x)$ with $\varphi(\mathfrak{M}_\alpha)$ infinite the set of the formulas $\varphi(x)$ and $x \neq b$ for all tuples $b$ in $M_\alpha$. Finitely many of them have a solution. There are at most $\kappa$ such sets, so by part 2 of @prop:mtyp-realize all of them are realized in an elementary extension $\mathfrak{M}_{\alpha + 1}$ of size $\kappa$.

Let $\mathfrak{M}$ be the union. Its size is $\kappa \cdot \kappa = \kappa$. Let $\varphi(\mathfrak{M})$ be infinite. The parameters of $\varphi$ lie in some $M_\alpha$, and $\varphi(\mathfrak{M}_\beta)$ is infinite for each $\beta \geq \alpha$. So $\varphi$ gets a new solution at each step $\beta$ with $\alpha \leq \beta < \kappa$. These are $\kappa$ solutions.
:::

::: corollary cor:mcat-no-pair (No Vaughtian pair)
Let $T$ be a complete theory with infinite models in a countable language. If $T$ is $\kappa$-categorical for some uncountable $\kappa$, then $T$ has no Vaughtian pair.
:::

::: proof
By @thm:mcat-omega-stable $T$ is ω-stable. Suppose that $T$ has a Vaughtian pair. By @thm:mcat-two-cardinal there is a model of size $\aleph_1$ with a countably infinite definable set. By @thm:mcat-stretch there is such a model $\mathfrak{K}$ of size $\kappa$. Let $\mathfrak{M}$ be the model of @lem:mcat-large-sets. An isomorphism $\mathfrak{K} \to \mathfrak{M}$ maps definable sets to definable sets, but $\mathfrak{M}$ has no countably infinite definable set. So the two models of size $\kappa$ are not isomorphic.
:::

This ends the part of the proof that uses categoricity. From now on we know that $T$ is ω-stable without Vaughtian pairs, and we forget the size $\kappa$.

::: check chk:mcat-stretch

1. In the proof of @lem:mcat-careful-extension, why does $x \neq m$ lie in $p$ for each $m \in M$?
2. Why must $\mathfrak{M}$ be uncountable in the lemma?
3. In the proof of @cor:mcat-no-pair, why do we need a model in which *each* infinite definable set is large, with any parameters?
:::
