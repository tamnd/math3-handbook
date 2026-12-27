---
title: Types
---

A type collects what a structure can say about a possible element, with parameters from a given set. This section defines types, proves that each type has a realization in an elementary extension, and lists all types in three running examples.

## Partial and complete types

::: definition def:mtyp-type (Types)
Let $\mathfrak{M}$ be an $\mathcal{L}$-structure, let $A \subseteq M$, let $n \geq 1$, and let $x = (x_1, \dots, x_n)$.

1. A **partial type** over $A$ in $x$ is a set $p(x)$ of $\mathcal{L}(A)$-formulas with free variables among $x_1, \dots, x_n$, such that each finite subset of $p$ has a solution in $\mathfrak{M}$.
2. A partial type $p$ is a **complete type** if $\varphi \in p$ or $\neg \varphi \in p$ for each $\mathcal{L}(A)$-formula $\varphi(x)$. The set of the complete types over $A$ in $x$ is $S_n^{\mathfrak{M}}(A)$, or $S_n(A)$ when $\mathfrak{M}$ is fixed.
3. A tuple $b \in M^n$ *realizes* $p$ if $\mathfrak{M} \models \varphi(b)$ for each $\varphi \in p$. If some tuple in $M$ realizes $p$, then $p$ is a **realized type** of $\mathfrak{M}$. Otherwise $\mathfrak{M}$ *omits* $p$.
4. The *type* of a tuple $b \in M^n$ over $A$ is $\operatorname{tp}(b/A) = \{\varphi(x) : \varphi \text{ an } \mathcal{L}(A)\text{-formula with } \mathfrak{M} \models \varphi(b)\}$. We write $\operatorname{tp}^{\mathfrak{M}}(b/A)$ if we must name the structure, and $\operatorname{tp}(b)$ for $\operatorname{tp}(b/\emptyset)$.
:::

The type $\operatorname{tp}(b/A)$ is a complete type, and $b$ realizes it. Conversely, a complete type $p$ that $b$ realizes is equal to $\operatorname{tp}(b/A)$: it contains each formula that $b$ satisfies, since it contains that formula or its negation. A complete type $p$ is closed under conjunction, since $\neg(\varphi \wedge \psi)$ and $\varphi, \psi$ have no common solution. If $\varphi \in p$ and $\mathfrak{M} \models \forall x \, (\varphi \to \psi)$, then $\psi \in p$.

The sets $\Sigma$ and $\Sigma_0$ of Section 7.1 are partial types over $\mathbb{Q}$ in $(\mathbb{Q}, <)$, and $\mathbb{Q}$ omits both. The set $\Pi$ is a partial type over $\emptyset$ in the ordered field $\mathbb{R}$, and $\mathbb{R}$ omits it.

## Types are realized in elementary extensions

The definition asks for solutions in $\mathfrak{M}$ itself. The next result shows that this is the same as consistency with the theory of $\mathfrak{M}_A$, and that the whole type has a solution in an elementary extension.

::: proposition prop:mtyp-realize (Realizing types)
Let $\mathfrak{M}$ be an $\mathcal{L}$-structure, $A \subseteq M$, and $p(x)$ a set of $\mathcal{L}(A)$-formulas in $x = (x_1, \dots, x_n)$. Let $d = (d_1, \dots, d_n)$ be new constant symbols.

1. These are equivalent: (a) $p$ is a partial type over $A$ in $\mathfrak{M}$; (b) $\operatorname{Th}(\mathfrak{M}_A) \cup p(d)$ has a model; (c) some elementary extension of $\mathfrak{M}$ realizes $p$.
2. Let $(p_i)_{i \in I}$ be partial types in $\mathfrak{M}$, where $p_i$ is over a set $A_i \subseteq M$. Then there is an elementary extension $\mathfrak{N}$ of $\mathfrak{M}$ that realizes each $p_i$, with $\lvert N \rvert \leq \lvert M \rvert + \lvert \mathcal{L} \rvert + \lvert I \rvert$.
:::

::: proof
We prove 2 first. Let $p_i$ be in the variables $x^i$, a tuple of length $n_i$.

*Step 1, the new symbols.* For each $i \in I$ take a tuple $d^i$ of $n_i$ new constant symbols, with different symbols for different $i$.

*Step 2, the sentences.* Let $\Sigma = \operatorname{Diag}_{\mathrm{el}}(\mathfrak{M}) \cup \bigcup_{i \in I} p_i(d^i)$, a set of sentences of $\mathcal{L}(M)$ with the new constants.

*Step 3, a finite part.* A finite $\Sigma_0 \subseteq \Sigma$ contains formulas of $p_i(d^i)$ for finitely many $i$ only, and finitely many for each such $i$.

*Step 4, a model of the finite part.* For each such $i$ the finitely many formulas of $p_i$ have a common solution $b^i \in M^{n_i}$, since $p_i$ is a partial type. Give $d^i$ the value $b^i$ in $\mathfrak{M}_M$, and give the other new constants any values. This structure is a model of $\Sigma_0$.

By compactness $\Sigma$ has a model $\mathfrak{N}'$. Let $\kappa = \lvert M \rvert + \lvert \mathcal{L} \rvert + \lvert I \rvert$. The language of $\Sigma$ has $\kappa$ formulas. If $\lvert N' \rvert > \kappa$, then @thm:mstr-downward gives an elementary substructure of $\mathfrak{N}'$ of size $\kappa$, and it is again a model of $\Sigma$. So we may assume $\lvert N' \rvert \leq \kappa$. The reduct of $\mathfrak{N}'$ to $\mathcal{L}(M)$ is a model of the elementary diagram. By @prop:mstr-diagram we may replace it by an isomorphic copy $\mathfrak{N}$ with $\mathfrak{M} \preccurlyeq \mathfrak{N}$. The value of $d^i$ realizes $p_i$ in $\mathfrak{N}$.

Now 1. Part 2 with one type gives (a) $\Rightarrow$ (c). For (c) $\Rightarrow$ (b), let $\mathfrak{M} \preccurlyeq \mathfrak{N}$ and let $b$ realize $p$ in $\mathfrak{N}$. Then $\operatorname{Th}(\mathfrak{N}_A) = \operatorname{Th}(\mathfrak{M}_A)$, so $\mathfrak{N}_A$ with the value $b$ for $d$ is a model of $\operatorname{Th}(\mathfrak{M}_A) \cup p(d)$. For (b) $\Rightarrow$ (a), let $\varphi_1, \dots, \varphi_k \in p$ and let $\sigma$ be the $\mathcal{L}(A)$-sentence $\exists x \, (\varphi_1 \wedge \dots \wedge \varphi_k)$. A model of $\operatorname{Th}(\mathfrak{M}_A) \cup p(d)$ satisfies $\sigma$, with the witness $d$. So $\neg \sigma \notin \operatorname{Th}(\mathfrak{M}_A)$, and hence $\sigma \in \operatorname{Th}(\mathfrak{M}_A)$. So the formulas have a common solution in $\mathfrak{M}$.
:::

Each partial type lies in a complete type: realize it by $b$ in some $\mathfrak{N} \succcurlyeq \mathfrak{M}$ and take $\operatorname{tp}^{\mathfrak{N}}(b/A)$. The next remark shows that this is a complete type in the sense of $\mathfrak{M}$.

::: remark rem:mtyp-extension-types (Types do not change in an elementary extension)
Let $\mathfrak{M} \preccurlyeq \mathfrak{N}$ and $A \subseteq M$. Then $\operatorname{Th}(\mathfrak{M}_A) = \operatorname{Th}(\mathfrak{N}_A)$. By part 1(b) of @prop:mtyp-realize the two structures have the same partial types over $A$, so $S_n^{\mathfrak{M}}(A) = S_n^{\mathfrak{N}}(A)$. For $b \in M^n$ also $\operatorname{tp}^{\mathfrak{M}}(b/A) = \operatorname{tp}^{\mathfrak{N}}(b/A)$. A type over $A$ depends on $\mathfrak{M}$ only through $\operatorname{Th}(\mathfrak{M}_A)$.
:::

For an $\mathcal{L}$-theory $T$, let $S_n(T)$ be the set of the types $\operatorname{tp}^{\mathfrak{M}}(b)$ with $\mathfrak{M} \models T$ and $b \in M^n$. If $T$ is complete, then $S_n(T) = S_n^{\mathfrak{M}}(\emptyset)$ for each model $\mathfrak{M}$ of $T$. Indeed, each $p \in S_n^{\mathfrak{M}}(\emptyset)$ is realized in an elementary extension of $\mathfrak{M}$, which is a model of $T$. Conversely, if $\mathfrak{N} \models T$ and $b \in N^n$, then $\operatorname{tp}^{\mathfrak{N}}(b)$ is consistent with $\operatorname{Th}(\mathfrak{N}) = \operatorname{Th}(\mathfrak{M})$, so it lies in $S_n^{\mathfrak{M}}(\emptyset)$ by part 1(b).

## Equal types and automorphisms

Two tuples with the same type over $A$ cannot be told apart by formulas over $A$. The next result shows that an automorphism of an elementary extension can exchange them. Its proof builds the extension by a chain, a method that Sections 7.6 and 7.7 use again.

::: proposition prop:mtyp-same-type (Equal types)
Let $\mathfrak{M}$ be an $\mathcal{L}$-structure, $A \subseteq M$, and $a, b \in M^n$. These are equivalent.

1. $\operatorname{tp}(a/A) = \operatorname{tp}(b/A)$.
2. There is a partial elementary map $f$ from $\mathfrak{M}$ to $\mathfrak{M}$ with domain $A \cup \{a_1, \dots, a_n\}$, with $f(c) = c$ for $c \in A$ and $f(a_i) = b_i$ for each $i$.
3. There are an elementary extension $\mathfrak{N}$ of $\mathfrak{M}$ and an automorphism $\sigma$ of $\mathfrak{N}$ with $\sigma(c) = c$ for $c \in A$ and $\sigma(a) = b$.
:::

::: proof
*1 implies 2.* If $a_i = a_j$, then $x_i = x_j$ is in $\operatorname{tp}(a/A)$, so $b_i = b_j$. If $a_i = c \in A$, then $x_i = c$ is in the type, so $b_i = c$. So $f$ is well defined. Let $\varphi$ be an $\mathcal{L}$-formula and $e$ a tuple in $A \cup \{a_1, \dots, a_n\}$. Write $\varphi(e)$ as $\psi(a, c)$ with $c$ in $A$. Then $\mathfrak{M} \models \psi(a, c)$ if and only if $\psi(x, c) \in \operatorname{tp}(a/A) = \operatorname{tp}(b/A)$, if and only if $\mathfrak{M} \models \psi(b, c)$, which is $\varphi(f(e))$.

*2 implies 3.* We build an elementary chain $\mathfrak{M} = \mathfrak{N}_0 \preccurlyeq \mathfrak{N}_1 \preccurlyeq \cdots$ and partial elementary maps $f = f_0 \subseteq f_1 \subseteq \cdots$. Let $\mathfrak{N}$ be the union of the chain. By @thm:mstr-elementary-chain each $\mathfrak{N}_m \preccurlyeq \mathfrak{N}$. So a map between subsets of $N_m$ is partial elementary from $\mathfrak{N}_m$ to $\mathfrak{N}_m$ exactly when it is partial elementary from $\mathfrak{N}$ to $\mathfrak{N}$. We keep the domain and the range of $f_m$ inside $N_m$.

Let $m$ be even. By @thm:mstr-extend-map, applied to $f_m$ from $\mathfrak{N}_m$ to $\mathfrak{N}_m$, there are $\mathfrak{N}_{m+1} \succcurlyeq \mathfrak{N}_m$ and an elementary embedding $g \colon \mathfrak{N}_m \to \mathfrak{N}_{m+1}$ that extends $f_m$. Put $f_{m+1} = g$. Its domain is all of $N_m$.

Let $m$ be odd. The inverse $f_m^{-1}$ is a partial elementary map. Apply @thm:mstr-extend-map to it, and get $\mathfrak{N}_{m+1} \succcurlyeq \mathfrak{N}_m$ and an elementary embedding $h \colon \mathfrak{N}_m \to \mathfrak{N}_{m+1}$ that extends $f_m^{-1}$. Put $f_{m+1} = h^{-1}$. It extends $f_m$, and its range is all of $N_m$.

Let $\sigma = \bigcup_m f_m$. It is a map, since the $f_m$ form a chain. Its domain contains each $N_m$ for even $m$, and its range contains each $N_m$ for odd $m$. So $\sigma$ maps $N$ onto $N$. Each finite tuple of $N$ lies in the domain of one $f_m$, so $\sigma$ is partial elementary. A partial elementary map from $N$ onto $N$ is an automorphism. It extends $f$.

*3 implies 1.* An automorphism keeps the truth of formulas. So $\mathfrak{N} \models \psi(a, c)$ if and only if $\mathfrak{N} \models \psi(b, c)$, for $c$ in $A$. Hence $\operatorname{tp}^{\mathfrak{N}}(a/A) = \operatorname{tp}^{\mathfrak{N}}(b/A)$, and by @rem:mtyp-extension-types the same holds in $\mathfrak{M}$.
:::

In the field $\mathbb{C}$ the numbers $\sqrt{2}$ and $-\sqrt{2}$ have the same type over $\emptyset$, by @prop:mtyp-prime-ideals below. So some automorphism of an elementary extension of $\mathbb{C}$ maps $\sqrt{2}$ to $-\sqrt{2}$.

## Infinite sets and vector spaces

::: example ex:mtyp-sets-spaces (Types in two running examples)
*An infinite set.* Let $\mathfrak{M} \models T_\infty$ and $A \subseteq M$. By @thm:qelm-examples each formula over $A$ in $x$ is equivalent in $\mathfrak{M}$ to a Boolean combination of formulas $x = a$ with $a \in A$, of $x = x$, and of sentences over $A$. A complete type contains $x = a$ for at most one $a$. If it contains $x = a$, it is $\operatorname{tp}(a/A)$. Otherwise it contains $x \neq a$ for all $a \in A$, and this decides each Boolean combination. So $S_1(A)$ consists of the types of the elements of $A$ and one more type $p_A$, the type of a new element. Each finite part of $p_A$ has a solution, because $M$ is infinite.

*A vector space.* Let $\mathfrak{M} \models T_K$ and $A \subseteq M$. An atomic formula over $A$ in $x$ says $\lambda x + v = 0$, where $\lambda \in K$ and $v$ is a linear combination of elements of $A$. For $\lambda \neq 0$ it says $x = -\lambda^{-1} v$. By @thm:qelm-examples the same argument gives: $S_1(A)$ consists of the types of the elements of the span $\langle A \rangle$, and one more type $q_A$, which says $x \neq v$ for each $v \in \langle A \rangle$. A realization of $q_A$ is a vector outside $\langle A \rangle$.
:::

## Cuts in a dense order

Let $A$ be a linearly ordered set. A *cut* of $A$ is a pair $(L, U)$ of sets with $L \cup U = A$ and $L \cap U = \emptyset$, such that each element of $L$ is below each element of $U$.

::: proposition prop:mtyp-cuts (Types in a dense order are cuts)
Let $\mathfrak{M}$ be a dense linear order without endpoints and $A \subseteq M$. For a cut $(L, U)$ of $A$ let
$$ \Sigma_{L, U}(x) = \{a < x : a \in L\} \cup \{x < a : a \in U\} . $$
Then $\Sigma_{L, U}$ lies in exactly one complete type $p_{L, U} \in S_1(A)$. The set $S_1(A)$ consists of the types $\operatorname{tp}(a/A)$ for $a \in A$ and the types $p_{L, U}$ for the cuts of $A$, and all these types are different.
:::

::: proof
*$\Sigma_{L, U}$ is a partial type.* A finite part names finitely many $a \in L$ and $a' \in U$. If both kinds occur, take the largest such $a$ and the smallest such $a'$. Then $a < a'$, and an element between them exists, since $\mathfrak{M}$ is dense. If one kind is missing, use that $\mathfrak{M}$ has no endpoints, and if both are missing, use that $M \neq \emptyset$.

*At most one complete type contains it.* By @thm:dfn-dlo-qe each formula $\varphi(x)$ over $A$ is equivalent in $\mathfrak{M}$ to a quantifier-free formula $\theta(x)$ over $A$. The atomic parts of $\theta$ are sentences over $A$, the formulas $x = x$ and $x < x$, and the formulas $x = a$, $x < a$ and $a < x$ with $a \in A$. The truth value of each of them is fixed by $\Sigma_{L, U}$ and the axioms of orders. For example, $x < a$ holds for $a \in U$ and fails for $a \in L$, and $x = a$ always fails. So any two complete types that contain $\Sigma_{L, U}$ contain the same $\theta$, hence the same $\varphi$.

*At least one.* Each partial type lies in a complete type, as shown after @prop:mtyp-realize.

*There are no other types.* Let $p \in S_1(A)$. If $x = a$ is in $p$ for some $a \in A$, then $p = \operatorname{tp}(a/A)$. Otherwise let $L = \{a \in A : a < x \in p\}$ and $U = \{a \in A : x < a \in p\}$. For each $a$ exactly one of $x = a$, $a < x$ and $x < a$ is in $p$, so $L \cup U = A$ and $L \cap U = \emptyset$. If $a \in L$ and $a' \in U$, then $a < x < a'$ has a solution in $\mathfrak{M}$, so $a < a'$. So $(L, U)$ is a cut and $p \supseteq \Sigma_{L, U}$.

*They are different.* Different cuts differ at some $a$, which is in $L$ for one and in $U$ for the other. The type $\operatorname{tp}(a/A)$ contains $x = a$, and no $p_{L, U}$ does.
:::

::: example ex:mtyp-dlo-types (All types over the rational numbers)
Let $\mathfrak{M} = (\mathbb{Q}, <)$ and $A = \mathbb{Q}$. We sort the cuts $(L, U)$ of $\mathbb{Q}$.

1. $L = \emptyset$ or $L = \mathbb{Q}$. These give the types $-\infty$ and $+\infty$ of an element below all rational numbers or above all of them.
2. $L$ has a largest element $q$. Then $L = \{s : s \leq q\}$, and the type $q^+$ asks for an element above $q$ and below each rational number larger than $q$.
3. $U$ has a smallest element $q$. This gives the type $q^-$ of an element below $q$ and above each rational number smaller than $q$.
4. $L$ and $U$ are nonempty, $L$ has no largest and $U$ no smallest element. Let $r$ be the least upper bound of $L$ in $\mathbb{R}$. If $r$ were rational, it would be the largest element of $L$ or the smallest element of $U$. So $r$ is irrational and $L = \{s \in \mathbb{Q} : s < r\}$. This gives one type for each irrational number $r$.

The cases 2 and 3 do not overlap: if $L$ had a largest element $q$ and $U$ a smallest one $q'$, then a rational number between $q$ and $q'$ would lie in neither. The set $\Sigma$ of Section 7.1 lies in the type of case 4 with $r = \sqrt{2}$. The set $\Sigma_0$ is $\Sigma_{L, U}$ for the cut of case 2 with $q = 0$, so it lies in the type $0^+$. The real line realizes exactly the types of case 4 and the types $\operatorname{tp}(q/\mathbb{Q})$.
:::

@fig:mtyp-cuts shows the four kinds of cuts.

::: figure fig:mtyp-cuts {fig=f8-mtyp-cuts width=0.9}
The kinds of non-realized types over $\mathbb{Q}$ in a dense order, as cuts of the rational line. A full dot is an element that belongs to the lower set $L$, an empty dot one that belongs to the upper set $U$. The picture leaves out the realized types and shows only a few rational points.
:::

## Prime ideals in an algebraically closed field

In an algebraically closed field the types are prime ideals. A formula $f(x) = 0$ with $f \in k[x]$ is an equation between two terms with constants from $k$. Two terms with the same polynomial give the same formula up to the field laws, so we may speak of the formula $f(x) = 0$.

::: proposition prop:mtyp-prime-ideals (Types in an algebraically closed field)
Let $\mathfrak{M}$ be an algebraically closed field, $k$ a subfield of $\mathfrak{M}$, $n \geq 1$ and $x = (x_1, \dots, x_n)$. For $p \in S_n(k)$ let
$$ I_p = \{f \in k[x] : (f(x) = 0) \in p\} . $$
Then $p \mapsto I_p$ is a bijection from $S_n(k)$ onto the set of the prime ideals of $k[x]$.
:::

::: proof
*$I_p$ is a prime ideal.* By @prop:mtyp-realize some $b$ in an elementary extension $\mathfrak{N}$ of $\mathfrak{M}$ realizes $p$. Then $I_p$ is the kernel of the homomorphism $k[x] \to N$, $f \mapsto f(b)$. Its image is a subring of a field, so a domain, and $I_p$ is prime by @thm:rquo-prime-maximal.

*The map is one to one.* By @thm:acfm-elimination each formula $\varphi(x)$ over $k$ is equivalent in $\mathfrak{M}$ to a quantifier-free formula $\theta(x)$ over $k$. An atomic formula $t_1 = t_2$ is the same as $f(x) = 0$ with $f = t_1 - t_2$. So $\theta$ is a Boolean combination of formulas $f(x) = 0$, and $I_p$ decides which of them are in $p$. So $I_p = I_q$ implies $p = q$.

*The map is onto.* Let $P$ be a prime ideal of $k[x]$. The ring $D = k[x]/P$ is a domain (@thm:rquo-prime-maximal). Let $F$ be its field of fractions (@thm:idom-fraction-field) and $\mathfrak{N}$ an algebraic closure of $F$ (@thm:aclo-existence). The map $c \mapsto c + P$ embeds $k$ into $\mathfrak{N}$, since $P$ contains no constant except $0$. We identify $k$ with its image. Let $b = (x_1 + P, \dots, x_n + P)$. Then $f(b) = f + P$ for $f \in k[x]$, so $f(b) = 0$ exactly when $f \in P$. The fields $\mathfrak{M}$ and $\mathfrak{N}$ are algebraically closed, of the characteristic of $k$, and $k$ is a common subring. The theory $\operatorname{ACF}_p$ of that characteristic eliminates quantifiers (@cor:acfm-complete). So by @prop:qelm-elementary the same sentences over $k$ hold in $\mathfrak{M}$ and in $\mathfrak{N}$. Hence $q = \operatorname{tp}^{\mathfrak{N}}(b/k)$ is consistent with $\operatorname{Th}(\mathfrak{M}_k)$, and $q \in S_n^{\mathfrak{M}}(k)$ by @prop:mtyp-realize. Its ideal is $I_q = P$.
:::

If $A \subseteq M$ generates the subfield $k$, then each element of $k$ is definable over $A$. So a type over $A$ has exactly one extension to a type over $k$, and the proposition describes $S_n(A)$ as well.

::: example ex:mtyp-acf-types (The types of one element over a field)
*Over an algebraically closed field.* Let $\mathfrak{M} = K$ and $k = K$. By @cor:ufd-polynomial-field the prime ideals of $K[x]$ are $(0)$ and the ideals $(f)$ with $f$ irreducible. Over an algebraically closed field the irreducible polynomials have degree $1$. So the prime ideals are $(0)$ and the ideals $(x - a)$ with $a \in K$. The ideal $(x - a)$ belongs to $\operatorname{tp}(a/K)$. The ideal $(0)$ belongs to one more type $p_{\mathrm{gen}}$, the *generic type*, which says $f(x) \neq 0$ for each nonzero $f \in K[x]$. It is the type of an element that is transcendental over $K$. So $S_1(K)$ is $K$ with one more point.

*Over the rational numbers.* Let $\mathfrak{M} = \mathbb{C}$ and $k = \mathbb{Q}$. The types in $S_1(\mathbb{Q})$ are the generic type and one type for each monic irreducible $f \in \mathbb{Q}[x]$. The type of $f$ is the type of each root of $f$. So $\operatorname{tp}(\sqrt{2}/\mathbb{Q}) = \operatorname{tp}(-\sqrt{2}/\mathbb{Q})$, and $\operatorname{tp}(i/\mathbb{Q}) = \operatorname{tp}(-i/\mathbb{Q})$. The set $S_1(\mathbb{Q})$ is countable.
:::

::: example ex:mtyp-plane (The types of two elements over the algebraic numbers)
Let $K = \overline{\mathbb{Q}}$ and $n = 2$, with variables $x$ and $y$. Let $p \in S_2(K)$ and let $(b_1, b_2)$ realize $p$ in an elementary extension $\mathfrak{N}$. The transcendence degree $d$ of $K(b_1, b_2)$ over $K$ is $0$, $1$ or $2$ (@thm:aclo-degree-invariant).

1. *A point*, $d = 0$. An element of $N$ that is algebraic over $K$ lies in $K$, since its minimal polynomial over $K$ has degree $1$. So $(b_1, b_2) \in K^2$, $p$ is realized, and $I_p = (x - b_1, y - b_2)$.
2. *A generic point of a curve*, $d = 1$. Say $b_1$ is transcendental over $K$; the other case is the same. Then $b_2$ has a minimal polynomial over $K(b_1)$. Write it with $x$ in place of $b_1$, multiply by a common denominator and divide by the content. This gives a primitive $f \in K[x][y]$ with $f(b_1, b_2) = 0$. If $g(b_1, b_2) = 0$, then $f$ divides $g$ in $K(x)[y]$, so also in $K[x][y]$ by @lem:pring-divides-primitive. So $I_p = (f)$, and $f$ is irreducible since $I_p$ is prime.
3. *A generic point of the plane*, $d = 2$. Then $b_1$ and $b_2$ are algebraically independent over $K$, and $I_p = (0)$.

Conversely, for each irreducible $f \in K[x, y]$ the ideal $(f)$ is prime, since $K[x, y]$ is a unique factorization domain (@cor:pring-z-ufd, @prop:ufd-ufd-irreducible-prime). So each curve $f = 0$ with irreducible $f$ has exactly one generic type, and the plane has one. In $\mathbb{C}$, which is an elementary extension of $K$ (@cor:acfm-complete, @prop:qelm-elementary), the pair $(t, t^2)$ realizes the generic type of the curve $y = x^2$ for each $t$ transcendental over $\mathbb{Q}$, for example Liouville's number (@ex:aclo-liouville-constant). Such a $t$ is transcendental over $K$ too, since $K$ is algebraic over $\mathbb{Q}$. Two complex numbers that are algebraically independent over $K$ realize the generic type of the plane. They exist. The field $K(t)$ is countable, so it has countably many polynomials, each with finitely many roots in $\mathbb{C}$. So countably many complex numbers are algebraic over $K(t)$, while $\mathbb{C}$ is not countable.
:::

@fig:mtyp-plane shows the three kinds of types.

::: figure fig:mtyp-plane {fig=f8-mtyp-plane width=0.7}
Three kinds of types in two variables over an algebraically closed field, drawn in the real plane. A point is a realized type. The curve $y = x^2$ carries one generic type, the type of a point on the curve that satisfies no other equation. The plane carries one generic type, which lies on no curve. The picture draws real points only and leaves out the other curves.
:::

::: check chk:mtyp-types

1. Let $\mathfrak{M}$ be an infinite set and $A = \{a, b\}$ with $a \neq b$. List the elements of $S_1(A)$.
2. In $(\mathbb{Q}, <)$ with $A = \{0, 1\}$, list the elements of $S_1(A)$ as cuts.
3. Which prime ideal of $\mathbb{Q}[x]$ belongs to $\operatorname{tp}(\sqrt[3]{2}/\mathbb{Q})$ in $\mathbb{C}$? Name two other complex numbers with the same type.
:::
