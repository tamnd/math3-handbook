---
title: Isomorphic ultrapowers
---

If $\mathfrak{M}$ and $\mathfrak{N}$ have isomorphic ultrapowers, then $\mathfrak{M} \equiv \mathfrak{N}$, because a structure is elementarily equivalent to each of its ultrapowers. This section studies the converse. It turns a question on sentences into a question on isomorphisms.

## Under the continuum hypothesis

The [[continuum-hypothesis|continuum hypothesis]] says $2^{\aleph_0} = \aleph_1$ (@def:cof-ch). ZFC neither proves nor refutes it, so we write it as an assumption.

::: theorem thm:ulpr-isomorphic-ch (Isomorphic ultrapowers under the continuum hypothesis)
Assume $2^{\aleph_0} = \aleph_1$. Let $\mathcal{L}$ be a countable language, let $\mathfrak{M} \equiv \mathfrak{N}$ be $\mathcal{L}$-structures with at most $2^{\aleph_0}$ elements, and let $U$ be a nonprincipal ultrafilter on $\mathbb{N}$. Then $\mathfrak{M}^{\mathbb{N}} / U \cong \mathfrak{N}^{\mathbb{N}} / U$.
:::

Both ultrapowers have $\aleph_1$ elements. So we can list the elements of both in sequences of length $\omega_1$, and treat them one after the other. At each step only countably many elements are treated, and then @thm:ulpr-countable-saturation finds a partner for the next one.

::: figure fig:ulpr-back-forth {fig=f8-ulpr-back-forth width=0.9}
One step of the construction. The map $f_\alpha$ joins a countable set in the left ultrapower to a countable set in the right one. First the element $m_\alpha$ gets a partner on the right, then the element $n_\alpha$ gets a partner on the left. The picture shows one of $\omega_1$ steps, and four pairs of a map that has countably many.
:::

::: proof
If one of the two structures is finite, then $\mathfrak{M} \cong \mathfrak{N}$ by @cor:mstr-common-extension, and an isomorphism at each index gives an isomorphism of the ultrapowers. So let both be infinite.

Let $\mathfrak{M}^* = \mathfrak{M}^{\mathbb{N}} / U$ and $\mathfrak{N}^* = \mathfrak{N}^{\mathbb{N}} / U$. The ultrafilter $U$ is regular, so $\lvert M^* \rvert = \lvert M \rvert^{\aleph_0}$ by @thm:ulpr-size-regular. From $\aleph_0 \leq \lvert M \rvert \leq 2^{\aleph_0}$ we get
$$ 2^{\aleph_0} = \aleph_0^{\aleph_0} \leq \lvert M \rvert^{\aleph_0} \leq (2^{\aleph_0})^{\aleph_0} = 2^{\aleph_0} = \aleph_1 . $$
The same holds for $N^*$. Let $M^* = \{m_\alpha : \alpha < \omega_1\}$ and $N^* = \{n_\alpha : \alpha < \omega_1\}$.

We define partial elementary maps $f_\alpha$ from $\mathfrak{M}^*$ to $\mathfrak{N}^*$ with countable domains, for $\alpha < \omega_1$, such that $f_\beta$ extends $f_\alpha$ for $\alpha < \beta$.

*Start.* Let $f_0$ be the empty map. It is partial elementary, because $\mathfrak{M}^* \equiv \mathfrak{M} \equiv \mathfrak{N} \equiv \mathfrak{N}^*$.

*Limit.* If $\alpha$ is a limit ordinal, let $f_\alpha$ be the union of the $f_\beta$ with $\beta < \alpha$. It is partial elementary, because a formula concerns finitely many elements, and these lie in the domain of one $f_\beta$. Its domain is a countable union of countable sets, so it is countable.

*Successor.* Let $f_\alpha$ be given, with domain $A$. Consider in $\mathfrak{N}^*$ the set of conditions
$$ \Sigma(x) = \{ \varphi(x, f_\alpha(a)) : \varphi(x, y) \text{ an } \mathcal{L}\text{-formula},\ a \text{ a tuple in } A,\ \mathfrak{M}^* \models \varphi(m_\alpha, a) \} . $$
It has countably many parameters. Let $\varphi_1, \dots, \varphi_r$ be finitely many of its formulas, with tuples $a_1, \dots, a_r$. Then $\exists x \, (\varphi_1(x, a_1) \wedge \dots \wedge \varphi_r(x, a_r))$ is true in $\mathfrak{M}^*$. Since $f_\alpha$ is partial elementary, the same formula with the tuples $f_\alpha(a_j)$ is true in $\mathfrak{N}^*$. So each finite part of $\Sigma$ has a solution, and by @thm:ulpr-countable-saturation there is $n \in N^*$ that satisfies $\Sigma$. Let $g = f_\alpha \cup \{(m_\alpha, n)\}$. If $m_\alpha = a \in A$, then the formula $x = f_\alpha(a)$ is in $\Sigma$, so $n = f_\alpha(a)$ and $g$ is a map. For each $\varphi$ either $\varphi(x, f_\alpha(a))$ or $\neg \varphi(x, f_\alpha(a))$ is in $\Sigma$, so $g$ is partial elementary.

A partial elementary map is injective, and its inverse is partial elementary too. So the same argument for $g^{-1}$ gives a partner $m \in M^*$ for $n_\alpha$, and we let $f_{\alpha + 1} = g \cup \{(m, n_\alpha)\}$. @fig:ulpr-back-forth shows both halves of the step.

*End.* The union $f$ of all $f_\alpha$ is partial elementary. Each $m_\alpha$ is in its domain and each $n_\alpha$ in its image, so $f$ is a bijection from $M^*$ to $N^*$ that respects all formulas. This is an isomorphism.
:::

A list of the elements in a sequence of length $\omega_1$ is where the continuum hypothesis enters. If $2^{\aleph_0} > \aleph_1$, there are steps $\alpha$ with uncountably many elements before them, and @thm:ulpr-countable-saturation says nothing about uncountably many conditions.

::: example ex:ulpr-q-and-r (The rational and the real order)
The orders $(\mathbb{Q}, <)$ and $(\mathbb{R}, <)$ are elementarily equivalent, and they are not isomorphic. Under the continuum hypothesis their ultrapowers over $\mathbb{N}$ are isomorphic. In the same way the field $\overline{\mathbb{Q}}$ of the algebraic numbers and the field $\mathbb{C}$ have isomorphic ultrapowers. Here we do not need the hypothesis: both ultrapowers are algebraically closed fields of characteristic 0 and size $2^{\aleph_0}$, so @prop:mstr-spectra applies.
:::

## Without the hypothesis

::: theorem thm:ulpr-keisler-shelah (Keisler and Shelah) {lean="none: the theorem is stated without proof, and Mathlib does not have it"}
Let $\mathfrak{M}$ and $\mathfrak{N}$ be $\mathcal{L}$-structures. Then $\mathfrak{M} \equiv \mathfrak{N}$ if and only if there are a set $I$ and an ultrafilter $U$ on $I$ such that $\mathfrak{M}^I / U \cong \mathfrak{N}^I / U$.
:::

We proved one direction at the start of this section. We state the other direction without proof, and no proof of this volume uses it. H. Jerome Keisler proved it under the generalized continuum hypothesis [@keisler1961], and Saharon Shelah proved it without a hypothesis [@shelah1971]. If both structures have at most $\kappa$ elements, for an infinite $\kappa$, Shelah's set $I$ has $2^\kappa$ elements [@keisler2010, Theorem 10.7]. The survey adds that the index set $\mathbb{N}$ is not always enough: ZFC does not prove that two countable equivalent structures have isomorphic ultrapowers over a countable set.

The theorem describes elementary equivalence without formulas, by an algebraic construction and isomorphism. Together with @thm:ulpr-elementary-class it gives an algebraic description of the axiomatizable classes. They are the classes that are closed under ultraproducts and isomorphisms and whose complement is closed under ultrapowers.

::: check chk:ulpr-isomorphic
1. Let $\mathfrak{M} \equiv \mathfrak{N}$ be countable. Does the continuum hypothesis imply $\mathfrak{M} \cong \mathfrak{N}$?
2. Why are the domains of the maps $f_\alpha$ countable for each $\alpha < \omega_1$?
3. Why does the proof treat $n_\alpha$ in each step too, and not only $m_\alpha$?
:::
