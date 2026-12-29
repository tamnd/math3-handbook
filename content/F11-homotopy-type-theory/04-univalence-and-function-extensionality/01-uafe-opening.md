---
title: Two names, two equalities
---

Chapter 1 started with a question. The type $\mathbf{2}$ has two matchings with itself: the identity and the exchange $\mathrm{exch}$, which sends $0_{\mathbf{2}}$ to $1_{\mathbf{2}}$ and $1_{\mathbf{2}}$ to $0_{\mathbf{2}}$. How many elements does the type $\mathbf{2} = \mathbf{2}$ of the universe $\mathcal{U}_0$ have? The rules of Chapter 1 give one element, $\mathrm{refl}_{\mathbf{2}}$, and they give no second one. This chapter adds the univalence axiom. It makes the exchange a second path from $\mathbf{2}$ to $\mathbf{2}$, and @sec:uafe-univalence proves that this path is different from $\mathrm{refl}_{\mathbf{2}}$.

A path between types carries everything along. Look at the operation "and" on $\mathbf{2}$, with $1_{\mathbf{2}}$ for "true". Its table has one entry $1_{\mathbf{2}}$, at the pair $(1_{\mathbf{2}}, 1_{\mathbf{2}})$. Now rename each element by the exchange, in the two arguments and in the value. The new table has one entry $0_{\mathbf{2}}$, at the pair $(0_{\mathbf{2}}, 0_{\mathbf{2}})$, and it is the table of "or". The unit $1_{\mathbf{2}}$ of "and" becomes the unit $0_{\mathbf{2}}$ of "or". @fig:uafe-and-or shows the two tables.

::: figure fig:uafe-and-or {fig=f11-uafe-and-or width=0.8}
The table of "and" on the left and the table of "or" on the right. Each arrow renames one entry by the exchange: the arguments $(b, b')$ become $(\mathrm{exch}(b), \mathrm{exch}(b'))$, and the value $v$ becomes $\mathrm{exch}(v)$. So the monoid $(\mathbf{2}, \mathrm{and}, 1_{\mathbf{2}})$ goes to the monoid $(\mathbf{2}, \mathrm{or}, 0_{\mathbf{2}})$.
:::

In set theory we say that the two monoids are isomorphic, and we prove for each property that isomorphic monoids share it. In this chapter the exchange gives a path $\mathrm{ua}(\mathrm{exch})$ from $\mathbf{2}$ to itself. Transport along this path, in the family of these structures, sends "and" to "or", and @sec:uafe-structure computes this. Each statement about the first monoid then holds for the second one, with no separate proof.

The axiom has a second effect, on functions. Two functions $f, g : A \to B$ with $f(x) = g(x)$ for each $x$ need not be equal by the rules of Chapter 1. @sec:uafe-funext derives from univalence that they are equal. This is function extensionality, and F7 stated it without proof (@thm:idty-ua-funext). With it, @sec:uafe-property proves that "$f$ is an equivalence" carries no data beyond $f$. Then @sec:uafe-universal and @sec:uafe-families prove the universal properties of the type formers and of the universe.

Here is the order. @sec:uafe-univalence states the axiom and its first consequences. @sec:uafe-induction derives an induction principle for equivalences. @sec:uafe-funext proves function extensionality, and @sec:uafe-property to @sec:uafe-structure use it. @sec:uafe-known says what is known about the axiom and its models.

::: check chk:uafe-opening

1. Write the table of "and" as four values at $(0_{\mathbf{2}}, 0_{\mathbf{2}})$, $(0_{\mathbf{2}}, 1_{\mathbf{2}})$, $(1_{\mathbf{2}}, 0_{\mathbf{2}})$ and $(1_{\mathbf{2}}, 1_{\mathbf{2}})$. Rename by the exchange and check that you get "or".
2. Rename the table of "or" by the identity matching. Which table do you get?
3. The function $x \mapsto 0_{\mathbf{2}}$ is a constant. Rename it by the exchange, in the argument and in the value. Which function do you get?
:::
