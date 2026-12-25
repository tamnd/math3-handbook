---
title: The coherence theorem
---

In a strict monoidal category all formal morphisms are identities. Each monoidal category is equivalent to a strict one. So it seems that all formal diagrams commute. There is a gap: the equivalence $\Lambda$ is a strong functor and not a strict one. It sends $\alpha$ to a morphism that is an identity only up to the maps $\varphi$. We have to follow these maps.

## The statement

Recall from @def:mlch-word that $\bar v$ is the plain word of $v$, the sequence of its letters without brackets and units.

::: theorem thm:mlch-coherence (Mac Lane's coherence theorem)
Let $S$ be a set, and let $v$ and $w$ be words over $S$. If $\bar v = \bar w$, then there is exactly one morphism $v \to w$ in the free monoidal category $\mathcal{F}(S)$, and it is an isomorphism. If $\bar v \neq \bar w$, then there is none.
:::

::: corollary cor:mlch-diagrams (Formal diagrams commute)
Let $\mathcal{C}$ be a monoidal category, and let $X_s$ be objects of $\mathcal{C}$ for $s \in S$.

1. If $f, g \colon v \to w$ are formal morphisms, then $f(X) = g(X)$. So each formal diagram in $\mathcal{C}$ commutes.
2. The isomorphisms $f(X) \colon v(X) \to w(X)$ are natural in the objects $X_s$.
:::

The plan of the proof of @thm:mlch-coherence:

1. Existence: we bring each word to its normal form, by moving brackets to the right and removing units.
2. For uniqueness we apply the functor $\Lambda$ of @thm:mlch-strictification to $\mathcal{C} = \mathcal{F}(S)$. For each word $v$ we build one isomorphism $\varphi_v \colon N(v) \to \Lambda(v)$, where $N(v)$ depends on $\bar v$ only.
3. Each generator $f \colon v \to w$ satisfies $\Lambda(f) \circ \varphi_v = \varphi_w$. This passes to all formal morphisms.
4. So $\Lambda(f) = \varphi_w \circ \varphi_v^{-1}$ depends on $v$ and $w$ only. Since $\Lambda$ is faithful, so does $f$.

## The proof

::: proof
*No morphism if the plain words differ.* The source and the target of each $\alpha$, $\lambda$ and $\rho$ have the same plain word, and so do those of the identities and of the inverses. This property passes to composites. It passes to $f \otimes f'$, since $\overline{v \otimes v'} = \bar v \, \bar v'$. So each formal morphism goes between words with the same plain word.

*Existence.* First we show that for all finite sequences $p$ and $q$ of letters there is a formal morphism $j_{p, q} \colon r(p) \otimes r(q) \to r(p \, q)$ between normal forms. If $p = ()$, take $\lambda$. If $q = ()$, take $\rho$. Now let both be nonempty. We use induction on the length of $p$. If $p = s$ is one letter, then $s \otimes r(q) = r(s \, q)$, and we take the identity. If $p = s \, p'$ with $p' \neq ()$, take
$$ (s \otimes r(p')) \otimes r(q) \xrightarrow{\alpha} s \otimes (r(p') \otimes r(q)) \xrightarrow{1 \otimes j_{p', q}} s \otimes r(p' \, q) = r(p \, q) . $$
Next we show that each word $v$ has a formal morphism $n_v \colon v \to r(\bar v)$. For a letter and for $I$ take the identity. For $v = u \otimes w$ take $n_v = j_{\bar u, \bar w} \circ (n_u \otimes n_w)$. All formal morphisms are isomorphisms. So if $\bar v = \bar w$, then $n_w^{-1} \circ n_v \colon v \to w$ is a formal morphism.

*The maps $\varphi_v$.* Let $\Lambda \colon \mathcal{F}(S) \to \mathcal{D}$ be the functor of @thm:mlch-strictification for $\mathcal{C} = \mathcal{F}(S)$, so $\mathcal{D} = \mathcal{E}(\mathcal{F}(S))$ is strict. For a word $v$ with $\bar v = s_1, \dots, s_n$ let
$$ N(v) = \Lambda(s_1) \otimes \Lambda(s_2) \otimes \dots \otimes \Lambda(s_n) , $$
and $N(v) = I$ for $n = 0$. We need no brackets, since $\mathcal{D}$ is strict, and $N(v \otimes w) = N(v) \otimes N(w)$. We define isomorphisms $\varphi_v \colon N(v) \to \Lambda(v)$ by recursion. For a letter, $\varphi_s$ is the identity. For the word $I$ it is the map $\varphi_0 \colon I \to \Lambda(I)$. For a product it is
$$ \varphi_{v \otimes w} = \varphi_{v, w} \circ (\varphi_v \otimes \varphi_w) \colon N(v) \otimes N(w) \to \Lambda(v) \otimes \Lambda(w) \to \Lambda(v \otimes w) . $$ {#eq:mlch-phi-recursion}

*The claim.* For each formal morphism $f \colon v \to w$ we have
$$ \Lambda(f) \circ \varphi_v = \varphi_w . $$ {#eq:mlch-claim}
Both sides start at $N(v) = N(w)$. We check the claim for the generators and then for the ways to combine them.

*The associator.* The two brackets give
$$ \begin{aligned} \varphi_{(u \otimes v) \otimes w} &= \varphi_{u \otimes v, w} \circ (\varphi_{u, v} \otimes 1) \circ (\varphi_u \otimes \varphi_v \otimes \varphi_w) , \\ \varphi_{u \otimes (v \otimes w)} &= \varphi_{u, v \otimes w} \circ (1 \otimes \varphi_{v, w}) \circ (\varphi_u \otimes \varphi_v \otimes \varphi_w) . \end{aligned} $$
The associator of $\mathcal{D}$ is an identity. So the first equation of @def:mcc-monoidal-functor for $\Lambda$ is $\Lambda(\alpha_{u, v, w}) \circ \varphi_{u \otimes v, w} \circ (\varphi_{u, v} \otimes 1) = \varphi_{u, v \otimes w} \circ (1 \otimes \varphi_{v, w})$. We compose with $\varphi_u \otimes \varphi_v \otimes \varphi_w$ and get the claim for $\alpha_{u, v, w}$. @fig:mlch-ladder shows this step for three letters.

*The unit maps.* We have $\varphi_{I \otimes v} = \varphi_{I, v} \circ (\varphi_0 \otimes \varphi_v) = \varphi_{I, v} \circ (\varphi_0 \otimes 1) \circ \varphi_v$. The second equation of @def:mcc-monoidal-functor with $\lambda = 1$ in $\mathcal{D}$ says $\Lambda(\lambda_v) \circ \varphi_{I, v} \circ (\varphi_0 \otimes 1) = 1$. So $\Lambda(\lambda_v) \circ \varphi_{I \otimes v} = \varphi_v$. The third equation gives the claim for $\rho_v$.

*Combinations.* The claim holds for identities. If it holds for $f \colon u \to v$ and $g \colon v \to w$, then $\Lambda(g \circ f) \circ \varphi_u = \Lambda(g) \circ \varphi_v = \varphi_w$. If it holds for $f \colon v \to w$, then $\Lambda(f^{-1}) \circ \varphi_w = \Lambda(f)^{-1} \circ \Lambda(f) \circ \varphi_v = \varphi_v$. If it holds for $f \colon v \to w$ and $f' \colon v' \to w'$, then the naturality of $\varphi$ gives
$$ \Lambda(f \otimes f') \circ \varphi_{v \otimes v'} = \varphi_{w, w'} \circ (\Lambda(f) \otimes \Lambda(f')) \circ (\varphi_v \otimes \varphi_{v'}) = \varphi_{w, w'} \circ (\varphi_w \otimes \varphi_{w'}) = \varphi_{w \otimes w'} . $$
Each formal morphism is built in these ways, so @eq:mlch-claim holds for all.

*Uniqueness.* Let $f, g \colon v \to w$ be formal morphisms. By @eq:mlch-claim, $\Lambda(f) = \varphi_w \circ \varphi_v^{-1} = \Lambda(g)$. The functor $\Lambda$ is faithful, so $f = g$.
:::

::: figure fig:mlch-ladder {fig=f14-mlch-ladder width=0.95}
The claim for the associator. The two columns are the recipes for $\varphi_v$ and for $\varphi_w$, where $v = (a \otimes b) \otimes c$ and $w = a \otimes (b \otimes c)$. They start at the same object $N$ and first join two of the factors, $a, b$ on the left and $b, c$ on the right. The last row is $\Lambda(\alpha)$. The outer square is the rule of a monoidal functor for three factors, with an identity in the place of the associator of the strict category.
:::

::: proof
*Proof of @cor:mlch-diagrams.* By @thm:mlch-coherence, $f = g$ in $\mathcal{F}(S)$, so $f(X) = \operatorname{ev}_X(f) = \operatorname{ev}_X(g) = g(X)$. A formal diagram is the image of a diagram in $\mathcal{F}(S)$, and there any two composites with the same source and target are equal.

For part 2 let $h_s \colon X_s \to Y_s$ be morphisms of $\mathcal{C}$. For a word $v$ let $v(h) \colon v(X) \to v(Y)$ be the morphism that we get if we put $h_s$ for each letter and $1_I$ for each $I$. We must show $w(h) \circ f(X) = f(Y) \circ v(h)$. For $f = \alpha$, $\lambda$ or $\rho$ this is the naturality of these maps in $\mathcal{C}$. It passes to inverses, to composites and, by the interchange law, to tensor products.
:::

Together with @thm:mlch-strictification this proves the coherence theorem as F6 states it (@thm:mcc-coherence). We used the pentagon, the triangle and Kelly's theorem, and nothing else.

@fig:mlch-ladder explains the word "coherence". The maps $\varphi_v$ go from one fixed object to all bracketings, and all formal morphisms are compatible with them. So the words with the same letters are like one object with many names, and between two names there is one translation.

## How to use it

::: example ex:mlch-one-line (An equation in one line)
In a monoidal category we compare two maps from $((A \otimes I) \otimes B) \otimes C$ to $A \otimes (B \otimes C)$. The first removes the unit at once and then moves the brackets:
$$ \alpha_{A, B, C} \circ ((\rho_A \otimes 1_B) \otimes 1_C) . $$
The second moves the brackets first and removes the unit at the end:
$$ (1_A \otimes \lambda_{B \otimes C}) \circ (1_A \otimes \alpha_{I, B, C}) \circ \alpha_{A, I \otimes B, C} \circ (\alpha_{A, I, B} \otimes 1_C) . $$
Both are formal morphisms from the word $((a \otimes I) \otimes b) \otimes c$ to the word $a \otimes (b \otimes c)$, so they are equal by @cor:mlch-diagrams. A proof by hand uses the first equation of @thm:mnct-kelly, the naturality of $\alpha$ and the triangle, in this order.
:::

The recipe is always the same. Write a word under each object, with one letter for each factor that the maps do not open. Check that each map is formal for these words. Then two maps with the same start and the same end are equal.

*A convention for this volume.* From here on we write $A \otimes B \otimes C$ without brackets, and we write $A$ for $I \otimes A$ and $A \otimes I$. We leave out $\alpha$, $\lambda$ and $\rho$ in formulas, wherever the coherence theorem permits it. This means: a formula without brackets stands for any formula that we get if we put brackets and formal morphisms where they are needed. By @cor:mlch-diagrams each way to do this gives the same morphism, after we fix the brackets of the source and of the target. For example, let $f \colon A \otimes B \to C$ and $g \colon D \to B \otimes E$. The formula
$$ (f \otimes 1_E) \circ (1_A \otimes g) \colon A \otimes D \to C \otimes E $$
has a gap, since $1_A \otimes g$ ends at $A \otimes (B \otimes E)$ and $f \otimes 1_E$ starts at $(A \otimes B) \otimes E$. The only formal morphism that fits is $\alpha_{A, B, E}^{-1}$. We write the maps again when they are the subject, as in the rest of this chapter.

::: check chk:mlch-coherence
1. In the proof, where do we need that $\Lambda$ is faithful, and where that $\mathcal{D}$ is strict?
2. Is $\lambda_I = \rho_I$ a case of @cor:mlch-diagrams? Could we use this as a proof of the third equation of @thm:mnct-kelly?
3. Write the map $n_v$ of the proof for $v = (a \otimes b) \otimes (c \otimes d)$.
4. Let $f \colon A \to B$ be any morphism. Is $\alpha_{B, C, D} \circ ((f \otimes 1_C) \otimes 1_D) = (f \otimes (1_C \otimes 1_D)) \circ \alpha_{A, C, D}$ a case of @cor:mlch-diagrams?
:::
