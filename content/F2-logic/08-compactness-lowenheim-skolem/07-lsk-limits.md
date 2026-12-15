---
title: What first-order logic cannot say
---

Compactness and the Löwenheim-Skolem theorems are facts about first-order logic, and they set limits on it. A property of structures is *first-order axiomatizable* when there is a set of sentences whose models are exactly the structures with the property. This section collects properties that are not first-order axiomatizable, and then looks at a logic that can state them and pays for it.

## Four properties

Finiteness is not first-order axiomatizable (@prop:lsk-finite-not-axiomatizable). The proof added the sentences $\lambda_n$ and used compactness. The same pattern works for order. A linear order $<$ on a set is a *well-order* when each nonempty subset has a least element. The order of $\mathbb{N}$ is a well-order. The order of $\mathbb{Z}$ is not, since $\mathbb{Z}$ has no least element.

::: proposition prop:lsk-well-order-not-axiomatizable (Well-ordering is not first-order)
Let $\mathcal{L} = \{ < \}$. There is no set $T$ of sentences of $\mathcal{L}$ whose models are exactly the well-ordered sets.
:::

::: proof
Suppose that the models of $T$ are the well-orders. Add new constant symbols $c_0, c_1, c_2, \dots$ and let $T' = T \cup \{ c_{n + 1} < c_n : n \in \mathbb{N} \}$. A finite subset of $T'$ mentions $c_0, \dots, c_m$ for some $m$. Interpret $c_k$ as $m - k$ in $(\mathbb{N}, <)$, a model of $T$, for $k \leq m$, and the other constants as $0$. Then $c_{k + 1} < c_k$ holds for $k < m$, so this structure is a model of the finite subset. By @thm:lsk-compactness, $T'$ has a model $\mathfrak{A}$. Without the constants, $\mathfrak{A}$ is a model of $T$, so it is a well-order. But the set $\{ c_n^{\mathfrak{A}} : n \in \mathbb{N} \}$ is not empty and has no least element, since $c_{n + 1}^{\mathfrak{A}} < c_n^{\mathfrak{A}}$ for each $n$. This is a contradiction.
:::

The standard natural numbers cannot be fixed either. By @prop:lsk-nonstandard-n, each set of first-order sentences that holds in $\mathfrak{N}$ also holds in a countable structure that is not isomorphic to $\mathfrak{N}$. So no first-order theory describes $\mathfrak{N}$ up to isomorphism, even the theory of all true sentences. The fourth property is connectedness: in the language with one binary relation symbol for the edges, no set of sentences has the connected graphs as its models. @exr:lsk-connected proves this, with the sentences that say "there is no path of length $n$ from $c$ to $d$". @fig:lsk-limits collects the four arguments.

::: figure fig:lsk-limits {fig=f2-lsk-limits width=0.95}
Four properties that are not first-order axiomatizable, each with the new sentences that the compactness argument adds. Each finite part of the new set has a model with the property, and a model of the whole set does not have it.
:::

In each case the property speaks about all subsets of the universe or about all finite lengths at once. A well-order asks for a least element in each nonempty subset. The standard numbers are the least set that contains $0$ and is closed under $S$. A first-order formula quantifies over elements only, and compactness lets the new sentences push the model past each finite bound.

## Second-order logic

In *second-order logic* there are also variables $X, Y, \dots$ for relations on the universe, and quantifiers over them. A structure interprets them by all relations of the right arity. Second-order logic can say each of the four properties. For example, the induction axiom of Peano,
$$ \forall X \, \bigl( (X(0) \wedge \forall x \, (X(x) \to X(S(x)))) \to \forall x \, X(x) \bigr) , $$
says that each set that contains $0$ and is closed under $S$ is the whole universe. With the axioms that $S$ is injective and that $0$ is not a value of $S$, each model of this sentence is isomorphic to $(\mathbb{N}, 0, S)$. Finiteness is the sentence that each injective function from the universe to itself is surjective, with a variable $F$ for a binary relation that is the graph of a function.

The price is compactness. Let $\mathrm{Fin}$ be the second-order sentence for finiteness. Each finite subset of $\{ \mathrm{Fin} \} \cup \{ \lambda_n : n \geq 1 \}$ has a model, and the whole set has none. So compactness fails for second-order logic. Then completeness fails too. Suppose there were a proof system with finite derivations such that $T \models \sigma$ implies $T \vdash \sigma$ for second-order sentences. The proof of @thm:lsk-compactness would go through, since it used only completeness and the finiteness of derivations. So there is no such proof system. The downward Löwenheim-Skolem theorem also fails, since the least upper bound property of $\mathfrak{R}$ is a second-order sentence, and @ex:lsk-countable-reals shows that its models are not countable.

## Lindström's theorem

First-order logic is a balance: it says less than second-order logic, and in return it has compactness and the Löwenheim-Skolem theorems. Lindström showed that the balance is exact [@lindstrom1969]. He defined, in general terms, a logic as a class of sentences with a relation of satisfaction that respects isomorphism. Let a logic say all that first-order logic can say. Let it also have the compactness theorem and the downward Löwenheim-Skolem theorem, in the form that each sentence with an infinite model has a countable model. His theorem says that such a logic can say no more than first-order logic. The exact statement and a proof are in [@ebbinghaus2021].

::: check chk:lsk-limits
1. In the proof of @prop:lsk-well-order-not-axiomatizable, write down the interpretation of $c_0$, $c_1$, $c_2$ and $c_3$ for the finite subset that mentions $c_0, \dots, c_3$.
2. Is the class of linear orders with a least element first-order axiomatizable? Give a sentence, or explain why not.
3. Which step of the proof of @thm:lsk-compactness fails for second-order logic?
:::
