---
title: One test
---

An algorithm for each new theory is hard work, because we must keep track of formulas. The test of this section works with elements and models. It asks if two models that share some elements agree about them.

## Two models with a common part

A *common substructure* of two $\mathcal{L}$-structures $\mathfrak{M}$ and $\mathfrak{N}$ is a structure $\mathfrak{A}$ that is a substructure of both. So each function symbol has the same values on $A$ in $\mathfrak{M}$ and in $\mathfrak{N}$, each predicate has the same truth on $A$, and each constant has the same value. A universe is not empty. But if $\mathcal{L}$ has no constant symbols, we make one exception: then we also count the *empty* set as a common substructure of any two structures. The only tuple in it is the empty tuple.

::: theorem thm:qelm-separation (When one formula is equivalent to a quantifier-free one)
Let $T$ be an $\mathcal{L}$-theory and $\varphi(x)$ an $\mathcal{L}$-formula, where $x$ is a tuple of $n \geq 0$ variables. The following are equivalent.

1. There is a quantifier-free formula $\theta(x)$ with $T \models \forall x \, (\varphi(x) \leftrightarrow \theta(x))$.
2. Let $\mathfrak{M}$ and $\mathfrak{N}$ be models of $T$ with a common substructure $\mathfrak{A}$, and let $a$ be a tuple of length $n$ in $A$. If $\mathfrak{M} \models \varphi(a)$, then $\mathfrak{N} \models \varphi(a)$.
:::

::: proof
*From 1 to 2.* The truth of $\theta(a)$ is the same in $\mathfrak{M}$, in $\mathfrak{A}$ and in $\mathfrak{N}$ (@prop:fol-substructure-qf). If $A$ is empty, then $n = 0$, and $\theta$ is built from $\bot$. So its truth is the same in all structures.

*From 2 to 1.* Take a tuple $c$ of $n$ new constants. Let $\Gamma$ be the set of all sentences $\theta(c)$ with a quantifier-free $\mathcal{L}$-formula $\theta(x)$ such that $T \models \forall x \, (\varphi(x) \to \theta(x))$. We claim that
$$ T \cup \Gamma \models \varphi(c) . $$
If this is true, then by compactness (@cor:lsk-compactness-consequence) finitely many members $\theta_1(c), \dots, \theta_r(c)$ of $\Gamma$ are enough. Let $\theta$ be their conjunction, or $\neg \bot$ for $r = 0$. Then $T \models \theta(c) \to \varphi(c)$, and $T \models \varphi(c) \to \theta(c)$ by the choice of $\Gamma$. By @lem:mstr-new-constants we can replace $c$ by variables, and this is 1.

Suppose that the claim is false. Then there are a model $\mathfrak{N}$ of $T$ and a tuple $a$ in $N$ such that $\mathfrak{N} \models \neg \varphi(a)$ and $\mathfrak{N} \models \theta(a)$ for each $\theta(c) \in \Gamma$. We look for a model $\mathfrak{M}$ of $T$ in which some tuple $b$ satisfies $\varphi$ and the same quantifier-free formulas as $a$ in $\mathfrak{N}$.

*Step 1, the new symbols.* We use the constants $c$ again.

*Step 2, the sentences.* Let $\Sigma$ consist of $T$, of $\varphi(c)$, and of all $\theta(c)$ with a quantifier-free formula $\theta(x)$ such that $\mathfrak{N} \models \theta(a)$.

*Step 3, a finite part.* The sentences of the last kind in a finite part have a conjunction $\theta(c)$ with $\mathfrak{N} \models \theta(a)$, and $\theta$ is quantifier-free.

*Step 4, a model of the finite part.* If $T \cup \{\varphi(c), \theta(c)\}$ had no model, then $T \models \forall x \, (\varphi(x) \to \neg \theta(x))$ by @lem:mstr-new-constants. So $\neg \theta(c) \in \Gamma$ and $\mathfrak{N} \models \neg \theta(a)$, a contradiction.

By compactness there are a model $\mathfrak{M}$ of $T$ and a tuple $b$ in $M$ with $\mathfrak{M} \models \varphi(b)$, such that $\mathfrak{M} \models \theta(b)$ whenever $\theta$ is quantifier-free and $\mathfrak{N} \models \theta(a)$. With $\neg \theta$ for $\theta$ we get "if and only if". Consider the map that sends the value $t(a)$ of a term in $\mathfrak{N}$ to the value $t(b)$ in $\mathfrak{M}$. It is well defined and injective, because $t(a) = t'(a)$ if and only if $t(b) = t'(b)$. It respects the functions and constants, and it respects the predicates by the same equivalence. So it is an isomorphism from the substructure $\mathfrak{A}$ of $\mathfrak{N}$ that $a$ generates to a substructure of $\mathfrak{M}$, and it sends $a$ to $b$. If there are no terms at all, because $n = 0$ and there are no constants, then $\mathfrak{A}$ is empty. Rename the elements of $\mathfrak{M}$ such that the isomorphism becomes the identity. Then $\mathfrak{A}$ is a common substructure and $\mathfrak{M} \models \varphi(a)$. By 2, $\mathfrak{N} \models \varphi(a)$, a contradiction.
:::

::: example ex:qelm-empty (Why the empty set is needed)
Let the language have one unary predicate $P$. Let $T$ say that there are infinitely many elements, and that all of them are in $P$ or none is. Two models with a common element $a$ agree: if $P(a)$ is true, then all elements of both are in $P$. The predicate gives nothing else, and infinite sets eliminate quantifiers. So the two models agree on all formulas about common elements. But the sentence $\forall x \, P(x)$ is true in some models of $T$ and false in others, so no quantifier-free sentence is equivalent to it. The test finds this with the empty common substructure. If $\mathcal{L}$ has a constant, a common substructure contains its value, and no exception is needed.
:::

## The test

By @lem:dfn-qe-one we have to treat only formulas with one quantifier. This gives the form of the test that we use from now on.

::: theorem thm:qelm-test (Test for quantifier elimination)
For an $\mathcal{L}$-theory $T$ the following are equivalent.

1. $T$ eliminates quantifiers.
2. Let $\mathfrak{M}$ and $\mathfrak{N}$ be models of $T$ with a common substructure $\mathfrak{A}$. Let $\varphi(x, a)$ be a conjunction of literals in one variable $x$ with a tuple $a$ of parameters in $A$. If $\varphi(x, a)$ has a solution in $\mathfrak{M}$, then it has a solution in $\mathfrak{N}$.
3. The same as 2, but the solution is only required in some elementary extension of $\mathfrak{N}$.
:::

::: proof
*From 1 to 2.* This is part 1 of @prop:qelm-elementary for the formula $\exists x \, \varphi(x, y)$. If $A$ is empty, then $a$ is empty, and the sentence $\exists x \, \varphi(x)$ is equivalent to $\bot$ or to $\neg \bot$ modulo $T$.

*From 2 to 3.* The structure $\mathfrak{N}$ is an elementary extension of itself.

*From 3 to 1.* Let $\varphi(x, y)$ be a conjunction of literals. If $\exists x \, \varphi(x, a)$ is true in $\mathfrak{M}$, then by 3 it is true in an elementary extension of $\mathfrak{N}$, so it is true in $\mathfrak{N}$. This is condition 2 of @thm:qelm-separation for the formula $\exists x \, \varphi(x, y)$. So this formula is equivalent to a quantifier-free one with the same free variables. By @lem:dfn-qe-one, $T$ eliminates quantifiers.
:::

@fig:qelm-test shows what we have to do. A solution $d$ in $\mathfrak{M}$ is given, and we look for a solution $e$ on the other side.

::: figure fig:qelm-test {fig=f8-qelm-test width=0.95}
The test. The models $\mathfrak{M}$ and $\mathfrak{N}$ share the substructure $\mathfrak{A}$ that contains the parameters $a$. The element $d$ solves $\varphi(x, a)$ in $\mathfrak{M}$. We need an element $e$ with $\varphi(e, a)$ in $\mathfrak{N}$ or in an elementary extension $\mathfrak{N}^*$. The picture leaves out that the sets can be infinite and that $\mathfrak{M}$ and $\mathfrak{N}$ can have more common elements.
:::

::: example ex:qelm-test-dlo (Dense orders by the test)
Let $\mathfrak{M}$ and $\mathfrak{N}$ be dense orders without endpoints, and let $A$ be a common subset with the same order in both, possibly empty. Let $d \in M$ solve $\varphi(x, a)$. If $d$ is an entry of $a$, then $d \in N$ is a solution there too. If not, let $u$ be the largest entry of $a$ below $d$ and $v$ the smallest one above $d$, if they exist. The order $\mathfrak{N}$ has a point $e$ between $u$ and $v$, or above $u$, or below $v$, or any point, according to the case. Then $e$ stands to the entries of $a$ as $d$ does, so all literals of $\varphi$ have the same truth for $e$ and for $d$. So $\operatorname{DLO}$ eliminates quantifiers. The proof has no formulas to rewrite.
:::

Two remarks help in the examples. First, the test treats one variable and one existential quantifier. We never look at formulas with more quantifiers. Second, we may enlarge $\mathfrak{A}$. If $\mathfrak{B}$ is an extension of $\mathfrak{A}$ and both $\mathfrak{M}$ and $\mathfrak{N}$ contain copies of $\mathfrak{B}$ over $\mathfrak{A}$, then after renaming $\mathfrak{B}$ is a common substructure. For fields one takes the field of fractions of $\mathfrak{A}$ first, and then an algebraic closure. Chapter 5 does this.

::: check chk:qelm-test

1. Let $\mathfrak{M} = (\mathbb{Z}, <)$. Make a copy $\mathfrak{N}$ of $\mathfrak{M}$ in which the point $0$ keeps its name and the point $1$ gets the name $2$. Then $\{0, 2\}$ is a common substructure. Which formula $\varphi(x, a)$ shows that the theory of $(\mathbb{Z}, <)$ fails the test?
2. Where does the proof of @thm:qelm-separation use that $\mathfrak{M}$ is a model of $T$?
3. In the test, why do we need no disjunctions in $\varphi$?
:::
