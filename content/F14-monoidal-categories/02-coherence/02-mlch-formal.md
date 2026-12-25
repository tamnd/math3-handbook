---
title: Formal morphisms
---

The statement that we want to prove says "every diagram of associators and unit maps commutes". Is it true as it stands? Let $\mathcal{C}$ be a category in which $(A \otimes A) \otimes A$ and $A \otimes (A \otimes A)$ happen to be the same object. Then $\alpha_{A, A, A}$ and the identity are two maps from this object to itself, and nothing forces them to be equal. In @sec:mlch-limits we will see a category where they differ. So a precise statement must speak about the expressions $(a \otimes a) \otimes a$ and $a \otimes (a \otimes a)$, which are always different, and not about the objects.

## Words

::: definition def:mlch-word (Word, plain word, normal form)
Let $S$ be a set. The *words* over $S$ are the expressions that we get by these rules. Each $s \in S$ is a word, and the symbol $I$ is a word. If $v$ and $w$ are words, then $(v \otimes w)$ is a word. The *plain word* $\bar v$ of a word $v$ is the finite sequence of its letters from $S$, read from left to right. So
$$ \bar s = s , \qquad \bar I = () , \qquad \overline{v \otimes w} = \bar v \, \bar w , $$
where $()$ is the empty sequence and $\bar v \, \bar w$ is the sequence $\bar v$ followed by $\bar w$. For a finite sequence $p$ of letters, the *normal form* $r(p)$ is the word with
$$ r(()) = I , \qquad r(s) = s , \qquad r(s \, p) = s \otimes r(p) \quad \text{for } p \neq () . $$
:::

We leave out the outer brackets. The normal form of the sequence $a, b, c, d$ is $a \otimes (b \otimes (c \otimes d))$. All its brackets are on the right, and it has no $I$. A letter can occur several times in a word. @fig:mlch-words shows a word as a tree. The plain word forgets the tree and the symbols $I$, and it keeps the order of the letters.

::: figure fig:mlch-words {fig=f14-mlch-words width=0.95}
A word and its plain word. Left: the word $((I \otimes a) \otimes (b \otimes I)) \otimes c$ as a tree, with one node for each $\otimes$. We read the letters at the ends of the branches from left to right and leave out the two units. Right: the normal form of the same plain word, $a \otimes (b \otimes c)$.
:::

## The free monoidal category

Now we define the morphisms between words. We take all expressions that the maps $\alpha$, $\lambda$ and $\rho$ can form, and we identify two of them only if the axioms force us to.

::: definition def:mlch-free (Free monoidal category)
Let $S$ be a set. The *formal expressions* over $S$ are built as follows, each with a source and a target among the words over $S$. For all words $u$, $v$ and $w$ there are the expressions
$$ 1_v \colon v \to v , \quad \alpha_{u, v, w} \colon (u \otimes v) \otimes w \to u \otimes (v \otimes w) , \quad \lambda_v \colon I \otimes v \to v , \quad \rho_v \colon v \otimes I \to v , $$
and $\alpha_{u, v, w}^{-1}$, $\lambda_v^{-1}$ and $\rho_v^{-1}$ in the other direction. If $f \colon u \to v$ and $g \colon v \to w$ are expressions, then $g \circ f \colon u \to w$ is one. If $f \colon v \to w$ and $f' \colon v' \to w'$ are expressions, then $f \otimes f' \colon v \otimes v' \to w \otimes w'$ is one.

Let $\sim$ be the smallest equivalence relation on expressions with the same source and target such that

1. it is compatible with $\circ$ and $\otimes$: from $f \sim g$ and $f' \sim g'$ follow $f' \circ f \sim g' \circ g$ and $f \otimes f' \sim g \otimes g'$, whenever these are defined;
2. it contains the laws of a category, the two rules that make $\otimes$ a functor, and the equations that make $\alpha^{-1}$, $\lambda^{-1}$ and $\rho^{-1}$ inverses;
3. it contains the naturality of $\alpha$, $\lambda$ and $\rho$, the pentagon @eq:mcc-pentagon and the triangle @eq:mcc-triangle.

The **free monoidal category** $\mathcal{F}(S)$ has the words over $S$ as objects and the classes of expressions as morphisms. We call its morphisms *formal morphisms*.
:::

By rule 1 the operations $\circ$ and $\otimes$ are defined on classes, and by rules 2 and 3 all axioms of a monoidal category hold. So $\mathcal{F}(S)$ is a monoidal category. Each formal morphism is an isomorphism, since each expression has only invertible parts.

The definition is like that of a group by generators and relations. As there, we can describe all maps out of $\mathcal{F}(S)$, but we do not see which expressions are equal. The maps are in the next proposition. Recall that a [[monoidal-functor|monoidal functor]] is strict if $\varphi$ and $\varphi_0$ are identities (@def:mcc-monoidal-functor).

::: proposition prop:mlch-free (Universal property of the free monoidal category)
Let $\mathcal{C}$ be a monoidal category, and choose an object $X_s$ of $\mathcal{C}$ for each $s \in S$. Then there is exactly one strict monoidal functor $\operatorname{ev}_X \colon \mathcal{F}(S) \to \mathcal{C}$ with $\operatorname{ev}_X(s) = X_s$ for all $s \in S$.
:::

::: proof
A strict monoidal functor $E$ satisfies $E(I) = I$ and $E(v \otimes w) = E(v) \otimes E(w)$. By induction on the length of a word, the values $X_s$ determine $E$ on objects. The equations of @def:mcc-monoidal-functor with identities for $\varphi$ and $\varphi_0$ say $E(\alpha_{u, v, w}) = \alpha_{E(u), E(v), E(w)}$, and in the same way for $\lambda$ and $\rho$. So $E$ is determined on the generators, and then on all expressions, since $E(g \circ f) = E(g) \circ E(f)$ and $E(f \otimes g) = E(f) \otimes E(g)$. This proves uniqueness.

For existence, take these equations as the definition of $E$ on words and on expressions. Call two expressions equivalent if $E$ has the same value on them. This relation is compatible with $\circ$ and $\otimes$, and it contains the axioms, since they hold in $\mathcal{C}$. So it contains the smallest relation $\sim$ of this kind, and $E$ is defined on classes. It keeps composites, identities and all structure maps, so it is a strict monoidal functor.
:::

We write $v(X)$ for the object $\operatorname{ev}_X(v)$ and $f(X)$ for the morphism $\operatorname{ev}_X(f)$. For the word $v = (a \otimes b) \otimes I$ this is $v(X) = (X_a \otimes X_b) \otimes I$.

Now we can say which diagrams the theorem is about. A **formal diagram** in $\mathcal{C}$ is the image of a diagram in some $\mathcal{F}(S)$ under a functor $\operatorname{ev}_X$. In words: each object of the diagram comes with a bracketed word. Each arrow is built from $\alpha$, $\lambda$, $\rho$, their inverses and identities with $\circ$ and $\otimes$. An arrow that ends at a word is followed only by an arrow that starts at the same word.

::: example ex:mlch-two-formal-routes (Two formal routes)
Let $v = ((I \otimes a) \otimes (b \otimes I)) \otimes c$, the word of @fig:mlch-words. Its plain word is $a, b, c$, and its normal form is $a \otimes (b \otimes c)$. One route removes the units first:
$$ ((I \otimes a) \otimes (b \otimes I)) \otimes c \xrightarrow{(\lambda_a \otimes \rho_b) \otimes 1} (a \otimes b) \otimes c \xrightarrow{\alpha_{a, b, c}} a \otimes (b \otimes c) . $$
The other route moves the brackets first and meets the second unit in the middle of a triple:
$$ \begin{aligned} v &\xrightarrow{\alpha} (I \otimes a) \otimes ((b \otimes I) \otimes c) \xrightarrow{\lambda_a \otimes 1} a \otimes ((b \otimes I) \otimes c) \\ &\xrightarrow{1 \otimes \alpha_{b, I, c}} a \otimes (b \otimes (I \otimes c)) \xrightarrow{1 \otimes (1 \otimes \lambda_c)} a \otimes (b \otimes c) . \end{aligned} $$
They are the same formal morphism. By the triangle, $(1_b \otimes \lambda_c) \circ \alpha_{b, I, c} = \rho_b \otimes 1_c$. So the second route is $(\lambda_a \otimes (\rho_b \otimes 1_c)) \circ \alpha_{I \otimes a, b \otimes I, c}$. By the naturality of $\alpha$ this is $\alpha_{a, b, c} \circ ((\lambda_a \otimes \rho_b) \otimes 1_c)$, the first route.
:::

## Strict monoidal categories

In some monoidal categories all formal morphisms are identities.

::: definition def:mlch-strict (Strict monoidal category)
A **strict monoidal category** is a monoidal category in which each $\alpha_{A, B, C}$, each $\lambda_A$ and each $\rho_A$ is an identity morphism.
:::

Then $(A \otimes B) \otimes C = A \otimes (B \otimes C)$ and $I \otimes A = A = A \otimes I$ as objects. The naturality of $\alpha$, $\lambda$ and $\rho$ gives the same equations for morphisms. The pentagon and the triangle say nothing. Conversely, let $\otimes \colon \mathcal{D} \times \mathcal{D} \to \mathcal{D}$ be a functor and $I$ an object such that these equations hold for objects and for morphisms. Then $\mathcal{D}$ with identities as structure maps is a strict monoidal category. Matrices with the Kronecker product, a monoid with identity morphisms only, and the functors $\mathcal{C} \to \mathcal{C}$ of a small category with composition are examples (@sec:mnct-examples).

In a strict monoidal category we can write $X_1 \otimes X_2 \otimes \dots \otimes X_n$ without brackets. The object $v(X)$ depends only on the plain word of $v$, and each $f(X)$ is an identity. So each formal diagram commutes there, for a trivial reason. The next two sections use this for a category that is not strict.

::: check chk:mlch-formal
1. Find the plain word and the normal form of $(I \otimes I) \otimes (a \otimes (b \otimes a))$.
2. Let $S = \{a\}$. Which words of $\mathcal{F}(S)$ have the plain word $a$ and at most one symbol $I$?
3. Is there a formal morphism from $a \otimes b$ to $b \otimes a$?
4. In a monoidal category let $X \otimes X = X$. Is the diagram with the two arrows $\alpha_{X, X, X}$ and $1_X$ from $X$ to $X$ formal?
:::
