---
title: Coherence with braidings
---

A formula with associators, unit maps and braidings has a picture, and the picture is a braid. Suppose that two formulas have the same braid. Are they equal in each braided monoidal category? We show that they are.

As in Chapter 2 we first find the free strict category, here made of braids, and then reduce the general case to the strict one.

## The category of braids

In a formula $A \otimes B \otimes A$ the first and the third strand may be exchanged, but the first and the second strand may not. So each strand gets a colour, and strands may end only at places of the same colour.

::: definition def:brcr-braid-category (Braid category)
Let $S$ be a set, whose elements we call *colours*. The category $\mathcal{B}(S)$ of coloured braids has the finite words $v = v_1 v_2 \cdots v_n$ with $v_i \in S$ as objects. If $v$ and $w$ both have the length $n$, a morphism $v \to w$ is a braid $b \in B_n$ with
$$ w_{\pi(b)(i)} = v_i \qquad (1 \le i \le n) . $$ {#eq:brcr-colour}
Between words of different lengths there is no morphism. The composite is the product of braids. If $S$ has one element, we write $\mathcal{B}$ and call it the **braid category**. Its objects are the numbers $0, 1, 2, \dots$, and the morphisms $n \to n$ are the elements of $B_n$.
:::

The composite of two such braids satisfies @eq:brcr-colour, since $\pi(ab) = \pi(a) \circ \pi(b)$.

The tensor product joins two words, and it puts two braids side by side. For $b \in B_m$ and $b' \in B_n$ let $b \otimes b' \in B_{m + n}$ be $b$ times the braid $b'$ with each $s_j$ replaced by $s_{m + j}$. The letters of the first factor commute with those of the second. So this is a homomorphism $B_m \times B_n \to B_{m + n}$, and it gives a functor. It is strictly associative, and the empty word is a strict unit.

For the braiding, $m$ strands on the left cross over $n$ strands on the right. We define braids $\beta_{m, n} \in B_{m + n}$ by $\beta_{0, n} = 1$ and
$$ \beta_{1, n} = s_n \cdots s_2 s_1 , \qquad \beta_{m + 1, n} = (\beta_{1, n} \otimes 1_m) (1_1 \otimes \beta_{m, n}) . $$ {#eq:brcr-block}
So the last of the strands on the left moves first. For words $v$ and $w$ of the lengths $m$ and $n$ let $\sigma_{v, w} = \beta_{m, n}$. This is a morphism $v \, w \to w \, v$, since $\pi(\beta_{m, n})$ sends $i$ to $n + i$ for $i \le m$ and $m + j$ to $j$ for $j \le n$.

::: lemma lem:brcr-braid-category (Braids form a braided category)
With these maps $\sigma_{v, w}$ the category $\mathcal{B}(S)$ is a strict braided monoidal category.
:::

::: proof
The colours take part in no equation, so we compute with braids.

*Second hexagon.* The claim is $\beta_{l + m, n} = (\beta_{l, n} \otimes 1_m)(1_l \otimes \beta_{m, n})$. For $l = 0$ both sides are $\beta_{m, n}$, and the step from $l$ to $l + 1$ is the recursion @eq:brcr-block.

*First hexagon.* The claim is $\beta_{m, n + k} = (1_n \otimes \beta_{m, k})(\beta_{m, n} \otimes 1_k)$. For $m = 1$ it says $s_{n + k} \cdots s_1 = (s_{n + k} \cdots s_{n + 1})(s_n \cdots s_1)$. If it holds for $m$, then by @eq:brcr-block
$$ \beta_{m + 1, n + k} = (1_n \otimes \beta_{1, k} \otimes 1_m) (\beta_{1, n} \otimes 1_{k + m}) (1_{1 + n} \otimes \beta_{m, k}) (1_1 \otimes \beta_{m, n} \otimes 1_k) . $$
The two factors in the middle act on different strands, so we may exchange them. Then the first two factors give $1_n \otimes \beta_{m + 1, k}$ and the last two give $\beta_{m + 1, n} \otimes 1_k$.

*Naturality on the right.* We need $\beta_{m, n} (1_m \otimes b') = (b' \otimes 1_m) \beta_{m, n}$ for $b' \in B_n$. It is enough to take $b' = s_j$. For $m = 1$ this is $s_n \cdots s_1 \, s_{j + 1} = s_j \, s_n \cdots s_1$. Here $s_{j + 1}$ moves to the left until it meets $s_{j + 1} s_j$. Then $s_{j + 1} s_j s_{j + 1} = s_j s_{j + 1} s_j$, and the new first letter $s_j$ moves to the front. For larger $m$ use @eq:brcr-block and induction.

*Naturality on the left.* We need $\beta_{m, n} (b \otimes 1_n) = (1_n \otimes b) \beta_{m, n}$ for $b = s_j$ in $B_m$. By @eq:brcr-block $\beta_{m, 1} = s_1 s_2 \cdots s_m$. So for $n = 1$ this is $s_1 \cdots s_m \, s_j = s_{j + 1} \, s_1 \cdots s_m$ for $j \le m - 1$, the first rule in the proof of @prop:brcr-full-twist. For larger $n$ use the first hexagon with $k = 1$ and induction.
:::

::: theorem thm:brcr-free-braided (The free braided category)
Let $\mathcal{D}$ be a braided monoidal category that is strict as a monoidal category, and let $X_s$ be objects of $\mathcal{D}$ for $s \in S$. There is exactly one strict monoidal functor $\Phi \colon \mathcal{B}(S) \to \mathcal{D}$ with $\Phi(s) = X_s$ for each $s \in S$ and $\Phi(\sigma_{v, w}) = \sigma_{\Phi(v), \Phi(w)}$ for all words $v$ and $w$.
:::

::: proof
On objects we must take $\Phi(v) = X_v = X_{v_1} \otimes \dots \otimes X_{v_n}$.

*Uniqueness.* Let $v = u \, a \, b \, u'$ with $a$ at place $i$ and $b$ at place $i + 1$. The generator $s_i$, as a morphism from $v$ to $u \, b \, a \, u'$, is $1_u \otimes \sigma_{a, b} \otimes 1_{u'}$. So
$$ \Phi(s_i) = 1 \otimes \sigma_{X_a, X_b} \otimes 1 . $$ {#eq:brcr-phi}
Each morphism of $\mathcal{B}(S)$ is a composite of such morphisms and their inverses. So $\Phi$ is determined.

*Existence.* A braid can be written as a word in many ways, and the values must agree. Fix $n$. Let $Q$ be the set of all pairs $(p, \theta)$ of a permutation $p$ of the set $S^n$ of words of length $n$ and a family $\theta$ of isomorphisms $\theta_v \colon X_v \to X_{p(v)}$, one for each $v \in S^n$. It is a group with the product
$$ (p, \theta) \, (q, \eta) = \bigl( p \circ q , \ (\theta_{q(v)} \circ \eta_v)_v \bigr) . $$
Let $t_i \in Q$ consist of the permutation of $S^n$ that exchanges the letters at the places $i$ and $i + 1$, and of the isomorphisms @eq:brcr-phi. For $\lvert i - j \rvert \ge 2$ we have $t_i t_j = t_j t_i$ by the interchange law. The relation $t_i t_{i + 1} t_i = t_{i + 1} t_i t_{i + 1}$ is the Yang-Baxter equation (@thm:brcr-yang-baxter) for three objects $X_a$, $X_b$, $X_c$, tensored with identities. By @thm:pres-dyck there is a homomorphism $B_n \to Q$ with $s_i \mapsto t_i$. It sends $b$ to a pair $(p, \theta)$, and $p$ sends $v$ to the word $w$ with @eq:brcr-colour, because this holds for each $s_i$. For the morphism $b \colon v \to w$ we put $\Phi(b) = \theta_v$. The product of $Q$ says that $\Phi$ is a functor.

*Products.* We need $\Phi(b \otimes b') = \Phi(b) \otimes \Phi(b')$. For $b = s_i$ and $b' = 1$, or $b = 1$ and $b' = s_j$, this is @eq:brcr-phi. The other cases follow by composition.

*The braiding.* If $v$ or $w$ is empty, then $\sigma_{v, w} = 1$ and $\sigma_{X_v, X_w} = 1$ by @prop:brcr-unit. If both are one letter, use @eq:brcr-phi. If $v$ is one letter, we use induction on the length of $w$: the first hexagon holds in $\mathcal{B}(S)$ and in $\mathcal{D}$, and it writes $\sigma_{v, w c}$ with $\sigma_{v, w}$ and $\sigma_{v, c}$. Then we use induction on the length of $v$ and the second hexagon.
:::

So $\mathcal{B}$ is the free braided strict monoidal category on one object. In particular, for each object $X$ of $\mathcal{D}$ the group $B_n$ acts on $X^{\otimes n}$.

## The coherence theorem

We now say what a formula is. The words are the bracketed words of @def:mlch-word, for example $(a \otimes b) \otimes I$, and $\bar v$ is the word $v$ without brackets and units.

::: definition def:brcr-formal (Formal composite)
Let $S$ be a set. A *formal composite* $f \colon v \to w$ between words over $S$ is an expression of the following kinds, for all words $u$, $u'$, $u''$ over $S$:

- $1_u$, $\alpha_{u, u', u''}$, $\lambda_u$, $\rho_u$, $\sigma_{u, u'}$ and $\alpha_{u, u', u''}^{-1}$, $\lambda_u^{-1}$, $\rho_u^{-1}$, $\sigma_{u, u'}^{-1}$, with their usual sources and targets;
- $g \circ f \colon u \to w$ for formal composites $f \colon u \to v$ and $g \colon v \to w$;
- $f \otimes f' \colon v \otimes v' \to w \otimes w'$ for formal composites $f \colon v \to w$ and $f' \colon v' \to w'$.

In a braided monoidal category with objects $X_s$ for $s \in S$ we put $X_s$ for each letter $s$, and $f$ gets a value $f(X) \colon v(X) \to w(X)$. The *braid* $\lvert f \rvert \colon \bar v \to \bar w$ of $f$ is its value in $\mathcal{B}(S)$ for the objects $X_s = s$.
:::

So the maps $\alpha$, $\lambda$, $\rho$ and $1$ have the trivial braid, $\lvert \sigma_{u, u'} \rvert = \beta_{m, n}$ for the lengths $m$ and $n$ of $\bar u$ and $\bar u'$, and $\lvert g \circ f \rvert = \lvert g \rvert \, \lvert f \rvert$.

The letters are names, and the theorem compares expressions and not morphisms of $\mathcal{C}$. This matters if objects are repeated. The expressions $1_{a \otimes a}$ and $\sigma_{a, a}$ have the same source and target, and their braids $1$ and $s_1$ are different. If we give the names $a$ and $b$ to the two places, then $\sigma_{a, b}$ and $1_{a \otimes b}$ do not have the same target, even if later $X_a = X_b$.

::: theorem thm:brcr-coherence (Coherence for braided monoidal categories)
Let $S$ be a set and let $f, g \colon v \to w$ be two formal composites with the same source and target.

1. If $\lvert f \rvert = \lvert g \rvert$, then $f(X) = g(X)$ in each braided monoidal category $\mathcal{C}$ and for all objects $X_s$ of $\mathcal{C}$.
2. If $f(X) = g(X)$ for each braided monoidal category $\mathcal{C}$ and all objects $X_s$, then $\lvert f \rvert = \lvert g \rvert$.
:::

For part 1 we use the strict category $\mathcal{C}'$ of finite sequences of @prop:mlch-strict-functor. We move the braiding of $\mathcal{C}$ to it, and @thm:brcr-free-braided gives a functor $\Phi \colon \mathcal{B}(S) \to \mathcal{C}'$. Then we show for each kind of expression that $f(X)$ is $\Phi(\lvert f \rvert)$, up to associators and unit maps.

::: proof
Part 2 is the case $\mathcal{C} = \mathcal{B}(S)$ with $X_s = s$. We prove part 1. In this proof a *formal isomorphism* is a value of a formal morphism of Chapter 2, so it is built from $\alpha$, $\lambda$ and $\rho$ without $\sigma$. By @thm:mlch-coherence there is at most one between two given words.

*The braiding of $\mathcal{C}'$.* An object of $\mathcal{C}'$ is a finite sequence $\mathbf{X} = (X_1, \dots, X_n)$ of objects of $\mathcal{C}$. We write $[\mathbf{X}]$ for the product with all brackets on the right. A morphism $\mathbf{X} \to \mathbf{Y}$ is a morphism $[\mathbf{X}] \to [\mathbf{Y}]$ of $\mathcal{C}$, and the tensor product of objects joins sequences. There is a formal isomorphism $c_{\mathbf{X}, \mathbf{Y}} \colon [\mathbf{X}] \otimes [\mathbf{Y}] \to [\mathbf{X} \otimes \mathbf{Y}]$, with one letter for each place, and $f \otimes' g = c \circ (f \otimes g) \circ c^{-1}$ by @eq:mlch-word-product. Let
$$ \sigma'_{\mathbf{X}, \mathbf{Y}} = c_{\mathbf{Y}, \mathbf{X}} \circ \sigma_{[\mathbf{X}], [\mathbf{Y}]} \circ c_{\mathbf{X}, \mathbf{Y}}^{-1} . $$ {#eq:brcr-sigma-prime}
This is an isomorphism $\mathbf{X} \otimes \mathbf{Y} \to \mathbf{Y} \otimes \mathbf{X}$ of $\mathcal{C}'$. It is natural, since $\sigma$ is natural and the maps $c$ in $f \otimes' g$ cancel those of $\sigma'$.

We check the first hexagon for $\mathbf{X}$, $\mathbf{Y}$, $\mathbf{Z}$. Put $A = [\mathbf{X}]$, $B = [\mathbf{Y}]$ and $C = [\mathbf{Z}]$. The naturality of $\sigma$ for $c_{\mathbf{Y}, \mathbf{Z}} \colon B \otimes C \to [\mathbf{Y} \otimes \mathbf{Z}]$ gives
$$ \sigma'_{\mathbf{X}, \mathbf{Y} \otimes \mathbf{Z}} = d' \circ \sigma_{A, B \otimes C} \circ d $$
with formal isomorphisms $d$ and $d'$. By @eq:mlch-word-product and @eq:brcr-sigma-prime
$$ (1 \otimes' \sigma'_{\mathbf{X}, \mathbf{Z}}) \circ (\sigma'_{\mathbf{X}, \mathbf{Y}} \otimes' 1) = e'' \circ (1_B \otimes \sigma_{A, C}) \circ e' \circ (\sigma_{A, B} \otimes 1_C) \circ e , $$
again with formal isomorphisms. Here $e'$ goes from $(B \otimes A) \otimes C$ to $B \otimes (A \otimes C)$, so it is $\alpha_{B, A, C}$. For the same reason $d = \alpha_{A, B, C} \circ e$ and $d' \circ \alpha_{B, C, A}^{-1} = e''$. So the two sides are equal by the first hexagon of $\mathcal{C}$ for $A$, $B$, $C$. The second hexagon is proved in the same way.

*The functor.* Let $\Phi \colon \mathcal{B}(S) \to \mathcal{C}'$ be the functor of @thm:brcr-free-braided with $\Phi(s) = (X_s)$. It sends the word $s_1 \cdots s_n$ to the sequence $(X_{s_1}, \dots, X_{s_n})$. For a bracketed word $v$ let $\mathbf{X}_v = \Phi(\bar v)$, and let $n_v \colon v(X) \to [\mathbf{X}_v]$ be the formal isomorphism between the two bracketings. Since there is only one,
$$ n_{v \otimes w} = c_{\mathbf{X}_v, \mathbf{X}_w} \circ (n_v \otimes n_w) . $$ {#eq:brcr-normal-product}

*The claim.* For each formal composite $f \colon v \to w$
$$ n_w \circ f(X) = \Phi(\lvert f \rvert) \circ n_v . $$ {#eq:brcr-claim}

- Let $f$ be $1$, $\alpha$, $\lambda$, $\rho$ or an inverse of these. Then $\lvert f \rvert = 1$, and $n_w \circ f(X)$ and $n_v$ are formal isomorphisms between the same words. So they are equal.
- Let $f = \sigma_{u, u'}$. Write $c$ and $c'$ for the maps $c$ of the two orders. By @eq:brcr-normal-product, @eq:brcr-sigma-prime and the naturality of $\sigma$,
$$ \Phi(\lvert f \rvert) \circ n_{u \otimes u'} = \sigma' \circ c \circ (n_u \otimes n_{u'}) = c' \circ \sigma \circ (n_u \otimes n_{u'}) = c' \circ (n_{u'} \otimes n_u) \circ \sigma_{u(X), u'(X)} = n_{u' \otimes u} \circ f(X) . $$
- If the claim holds for an isomorphism $f$, it holds for $f^{-1}$. If it holds for $f \colon u \to v$ and $g \colon v \to w$, then $n_w \circ g(X) \circ f(X) = \Phi(\lvert g \rvert) \circ n_v \circ f(X) = \Phi(\lvert g \rvert \, \lvert f \rvert) \circ n_u$.
- Let it hold for $f \colon v \to w$ and $f' \colon v' \to w'$. The functor $\Phi$ is strict, so $\Phi(\lvert f \otimes f' \rvert) = \Phi(\lvert f \rvert) \otimes' \Phi(\lvert f' \rvert)$. Hence
$$ \begin{aligned} \Phi(\lvert f \otimes f' \rvert) \circ n_{v \otimes v'} &= c \circ \bigl( \Phi(\lvert f \rvert) \, n_v \otimes \Phi(\lvert f' \rvert) \, n_{v'} \bigr) \\ &= c \circ (n_w \otimes n_{w'}) \circ (f(X) \otimes f'(X)) = n_{w \otimes w'} \circ (f \otimes f')(X) . \end{aligned} $$

By the claim $f(X) = n_w^{-1} \circ \Phi(\lvert f \rvert) \circ n_v$. If $\lvert f \rvert = \lvert g \rvert$, the right-hand side is the same for $f$ and $g$.
:::

The functor $E \colon \mathcal{C} \to \mathcal{C}'$, $X \mapsto (X)$, is a monoidal equivalence, and $\sigma'_{(X), (Y)} = \sigma_{X, Y}$. So each braided monoidal category is braided equivalent to a strict one.

## Symmetric categories

In a symmetric category a crossing done twice disappears, and only the permutation of $\lvert f \rvert$ is left.

::: corollary cor:brcr-symmetric-coherence (Coherence for symmetric monoidal categories)
Let $f, g \colon v \to w$ be formal composites with the same source and target.

1. If $\pi(\lvert f \rvert) = \pi(\lvert g \rvert)$, then $f(X) = g(X)$ in each symmetric monoidal category and for all objects $X_s$.
2. If $f(X) = g(X)$ for all symmetric monoidal categories and all $X_s$, then $\pi(\lvert f \rvert) = \pi(\lvert g \rvert)$.
3. If the letters of $\bar v$ are all different, then $f(X) = g(X)$ in each symmetric monoidal category.
:::

::: proof
1. Let $\mathcal{C}$ be symmetric. By @eq:brcr-sigma-prime $\sigma'_{\mathbf{Y}, \mathbf{X}} \circ \sigma'_{\mathbf{X}, \mathbf{Y}} = 1$, so $\Phi(s_i^2) = 1$ for each $s_i^2 \colon v' \to v'$ by @eq:brcr-phi. The braid $\lvert g \rvert^{-1} \lvert f \rvert \colon \bar v \to \bar v$ lies in the kernel of $\pi$. By @cor:brcr-pure it is a product of braids $h s_i^{\pm 2} h^{-1}$. Each of them is a morphism $\bar v \to \bar v$, and it goes through the word to which $h^{-1}$ sends $\bar v$. So $\Phi$ sends it to $\Phi(h) \circ 1 \circ \Phi(h)^{-1} = 1$. Hence $\Phi(\lvert f \rvert) = \Phi(\lvert g \rvert)$, and @eq:brcr-claim gives $f(X) = g(X)$.

2. Replace $B_n$ by $S_n$ in @def:brcr-braid-category, and take the image of each structure map under $\pi$. This gives a strict monoidal category $\mathcal{S}(S)$. All equations of @lem:brcr-braid-category pass to it, since $\pi$ is surjective. The square of its braiding is 1, because $\pi(\beta_{n, m}) \circ \pi(\beta_{m, n}) = 1$. So $\mathcal{S}(S)$ is symmetric. The value of $f$ there for $X_s = s$ is $\pi(\lvert f \rvert)$.

3. By @eq:brcr-colour the permutation of $\lvert f \rvert$ sends the place of a letter in $\bar v$ to its place in $\bar w$. So $f$ and $g$ have the same permutation.
:::

::: example ex:brcr-use (Two uses)
1. The two composites of the second pair in @ex:brcr-reverse are formal composites $a \otimes b \otimes c \to c \otimes b \otimes a$. In each symmetric monoidal category they are equal, by part 3. In the braided category $\mathcal{B}(\{a, b, c\})$ they are different.
2. Let $A$ and $B$ be objects of a symmetric monoidal category. We look at maps from $A \otimes B \otimes A \otimes B$ to $A \otimes A \otimes B \otimes B$. If we use four letters $a, b, a', b'$ and the target $a \otimes a' \otimes b \otimes b'$, then all of them are equal to $1 \otimes \sigma_{B, A} \otimes 1$. With only two letters some of them exchange the two factors $A$, and they are in general different.
:::

::: check chk:brcr-coherence
1. Find $\beta_{2, 2}$ as a word, and find its permutation.
2. Which braids are the endomorphisms of the word $a \, b$ in $\mathcal{B}(\{a, b\})$, and which are those of $a \, a$?
3. The composites $\sigma_{A, B}$ and $\sigma_{B, A}^{-1}$ are both morphisms $A \otimes B \to B \otimes A$. When are they equal?
:::
