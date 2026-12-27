---
title: Homogeneous and universal models
---

Saturated models have two more properties. Partial elementary maps into them extend to larger domains, and so they contain a copy of each smaller model of their theory. This section proves that two saturated models of the same size are isomorphic, and that saturation is the sum of these two properties.

## Extending partial elementary maps

Chapter 1 extended a partial elementary map, but the target had to grow (@thm:mstr-extend-map). If the target is saturated enough, it need not grow.

::: lemma lem:mtyp-extend-one (One more element)
Let $\mathfrak{N}$ be $\kappa$-saturated, and $f \colon A \to N$ a partial elementary map from $\mathfrak{M}$ to $\mathfrak{N}$ with $\lvert A \rvert < \kappa$. Then for each $b \in M$ there is a $c \in N$ such that $f \cup \{(b, c)\}$ is partial elementary.
:::

::: proof
If $b \in A$, take $c = f(b)$. Otherwise let $p = \operatorname{tp}^{\mathfrak{M}}(b/A)$, and let $f(p)$ be the set of the formulas $\varphi(x, f(a))$ with $\varphi(x, a) \in p$, where $\varphi(x, y)$ is an $\mathcal{L}$-formula and $a$ a tuple in $A$. A finite part of $f(p)$ comes from finitely many members of $p$, with a conjunction $\varphi(x, a) \in p$. Then $\mathfrak{M} \models \exists x \, \varphi(x, a)$, so $\mathfrak{N} \models \exists x \, \varphi(x, f(a))$, since $f$ is partial elementary. So $f(p)$ is a partial type over $f(A)$. It is complete, because $p$ contains $\varphi(x, a)$ or $\neg \varphi(x, a)$ for each $\varphi$. Since $\lvert f(A) \rvert < \kappa$, some $c \in N$ realizes $f(p)$. Now let $\psi(x, a)$ be a formula about $b$ and a tuple $a$ in $A$. Then $\mathfrak{M} \models \psi(b, a)$ if and only if $\psi(x, a) \in p$, if and only if $\psi(x, f(a)) \in f(p)$, if and only if $\mathfrak{N} \models \psi(c, f(a))$. So $f \cup \{(b, c)\}$ is partial elementary.
:::

::: lemma lem:mtyp-extend-many (A whole set)
Let $\mathfrak{N}$ be $\kappa$-saturated, $f \colon A \to N$ a partial elementary map from $\mathfrak{M}$ to $\mathfrak{N}$ with $\lvert A \rvert < \kappa$, and $A \subseteq B \subseteq M$ with $\lvert B \rvert \leq \kappa$. Then $f$ extends to a partial elementary map $g \colon B \to N$. If $\lvert M \rvert \leq \kappa$, then $f$ extends to an elementary embedding of $\mathfrak{M}$ into $\mathfrak{N}$.
:::

::: proof
List $B \setminus A$ as $(b_\alpha)_{\alpha < \mu}$ with $\mu \leq \kappa$. By recursion on $\alpha \leq \mu$ we define partial elementary maps $f_\alpha$ with domain $A \cup \{b_\beta : \beta < \alpha\}$, each extending the earlier ones. Let $f_0 = f$. For $\alpha < \mu$ the domain of $f_\alpha$ has size at most $\lvert A \rvert + \lvert \alpha \rvert < \kappa$, so @lem:mtyp-extend-one gives $f_{\alpha + 1}$. At a limit $\alpha$ let $f_\alpha$ be the union of the earlier maps. It is partial elementary, since each finite tuple of its domain lies in the domain of one earlier map. Then $g = f_\mu$. A partial elementary map with domain $M$ is an elementary embedding.
:::

So a $\kappa$-saturated $\mathfrak{N}$ with $\lvert M \rvert \leq \kappa$ and $\mathfrak{M} \equiv \mathfrak{N}$ contains an elementary copy of $\mathfrak{M}$: the empty map is partial elementary, since the two structures satisfy the same sentences. This is the promise of Chapter 1 that the target need not grow.

## Homogeneous and universal models

::: definition def:mtyp-homogeneous (Homogeneous and universal models)
Let $\mathfrak{M}$ be an $\mathcal{L}$-structure and $\kappa$ an infinite cardinal.

1. $\mathfrak{M}$ is *$\kappa$-homogeneous* if for each partial elementary map $f \colon A \to M$ from $\mathfrak{M}$ to $\mathfrak{M}$ with $\lvert A \rvert < \kappa$ and each $b \in M$ there is a $c \in M$ such that $f \cup \{(b, c)\}$ is partial elementary. It is a **homogeneous model** if it is $\lvert M \rvert$-homogeneous.
2. $\mathfrak{M}$ is a **universal model** if each $\mathcal{L}$-structure $\mathfrak{N} \equiv \mathfrak{M}$ with $\lvert N \rvert \leq \lvert M \rvert$ has an elementary embedding into $\mathfrak{M}$.
:::

::: pitfall pit:mtyp-two-homogeneous (Two meanings of homogeneous)
Chapter 9 calls a structure homogeneous if each isomorphism between finite substructures extends to an automorphism. That notion speaks of maps that keep the quantifier-free formulas, and ours speaks of maps that keep all formulas. In a relational language with quantifier elimination the two maps are the same for finite domains. For other theories the two notions differ, so read the definition that each chapter uses.
:::

A partial elementary map into a homogeneous model extends to an automorphism, by a back and forth of length $\lvert M \rvert$.

::: proposition prop:mtyp-homogeneous-automorphism (Automorphisms of a homogeneous model)
Let $\mathfrak{M}$ be an infinite homogeneous model and $f \colon A \to M$ a partial elementary map from $\mathfrak{M}$ to $\mathfrak{M}$ with $\lvert A \rvert < \lvert M \rvert$. Then $f$ extends to an automorphism of $\mathfrak{M}$.
:::

::: proof
Let $\lambda = \lvert M \rvert$ and list $M$ as $(m_\alpha)_{\alpha < \lambda}$. By recursion we define partial elementary maps $f_\alpha$ for $\alpha \leq \lambda$, each extending the earlier ones, such that $\operatorname{dom} f_\alpha$ consists of $A$ and at most two more elements for each $\beta < \alpha$. Let $f_0 = f$, and at limits take unions. Given $f_\alpha$ with $\alpha < \lambda$, its domain has size below $\lambda$. Homogeneity extends $f_\alpha$ to a map $h$ with $m_\alpha$ in its domain. The inverse $h^{-1}$ is partial elementary from $\mathfrak{M}$ to $\mathfrak{M}$ with a domain of size below $\lambda$. Homogeneity extends it to a map $k$ with $m_\alpha$ in its domain. Let $f_{\alpha + 1} = k^{-1}$. It extends $f_\alpha$, and $m_\alpha$ lies in its domain and in its range. The map $f_\lambda$ is partial elementary from $M$ onto $M$, so an automorphism.
:::

The domain of $f_\alpha$ has size below $\lambda$ for $\alpha < \lambda$. If $\lambda = \aleph_0$, then $A$ and $\alpha$ are finite, and so is $\operatorname{dom} f_\alpha$. If $\lambda > \aleph_0$, then $\lvert \operatorname{dom} f_\alpha \rvert \leq \lvert A \rvert + \lvert \alpha \rvert + \aleph_0 < \lambda$. We count the elements directly; a union of fewer than $\lambda$ sets of size below $\lambda$ can have size $\lambda$ when $\lambda$ is singular.

::: theorem thm:mtyp-homogeneous-universal (Saturated means homogeneous and universal)
Let $\mathfrak{M}$ be an $\mathcal{L}$-structure with $\lvert M \rvert \geq \lvert \mathcal{L} \rvert$. Then $\mathfrak{M}$ is saturated if and only if it is homogeneous and universal.
:::

::: proof
Let $\lambda = \lvert M \rvert$. It is infinite, since $\lvert \mathcal{L} \rvert$ is.

*Saturated implies homogeneous and universal.* Homogeneity is @lem:mtyp-extend-one with $\mathfrak{N} = \mathfrak{M}$ and $\kappa = \lambda$. Let $\mathfrak{N} \equiv \mathfrak{M}$ with $\lvert N \rvert \leq \lambda$. The empty map is partial elementary from $\mathfrak{N}$ to $\mathfrak{M}$, and @lem:mtyp-extend-many with $A = \emptyset$, $B = N$ and $\kappa = \lambda$ gives an elementary embedding of $\mathfrak{N}$ into $\mathfrak{M}$.

*Homogeneous and universal implies saturated.* Let $A \subseteq M$ with $\lvert A \rvert < \lambda$ and $p \in S_1(A)$. By @prop:mtyp-realize some $c$ in an elementary extension $\mathfrak{N}'$ of $\mathfrak{M}$ realizes $p$. Since $\lvert A \cup \{c\} \rvert + \lvert \mathcal{L} \rvert \leq \lambda \leq \lvert N' \rvert$, @thm:mstr-downward gives $\mathfrak{N} \preccurlyeq \mathfrak{N}'$ with $A \cup \{c\} \subseteq N$ and $\lvert N \rvert = \lambda$. Then $\mathfrak{N} \equiv \mathfrak{N}' \equiv \mathfrak{M}$, so universality gives an elementary embedding $g \colon \mathfrak{N} \to \mathfrak{M}$. For a tuple $a$ in $A$,
$$ \mathfrak{M} \models \varphi(a) \iff \mathfrak{N}' \models \varphi(a) \iff \mathfrak{N} \models \varphi(a) \iff \mathfrak{M} \models \varphi(g(a)) . $$
So $h \colon g(a) \mapsto a$ on $g(A)$ is partial elementary from $\mathfrak{M}$ to $\mathfrak{M}$, and $\lvert g(A) \rvert < \lambda$. Homogeneity gives a $d \in M$ such that $h \cup \{(g(c), d)\}$ is partial elementary. Let $\varphi(x, a) \in p$. Then $\mathfrak{N} \models \varphi(c, a)$, so $\mathfrak{M} \models \varphi(g(c), g(a))$, and so $\mathfrak{M} \models \varphi(d, a)$. So $d$ realizes $p$.
:::

## Saturated models are unique

::: theorem thm:mtyp-saturated-unique (Uniqueness of saturated models)
Let $\mathfrak{M}$ and $\mathfrak{N}$ be infinite saturated models with $\mathfrak{M} \equiv \mathfrak{N}$ and $\lvert M \rvert = \lvert N \rvert$. Then $\mathfrak{M} \cong \mathfrak{N}$. Moreover each partial elementary map $f \colon A \to N$ from $\mathfrak{M}$ to $\mathfrak{N}$ with $\lvert A \rvert < \lvert M \rvert$ extends to an isomorphism.
:::

::: proof
The proof of @prop:mtyp-homogeneous-automorphism works with two structures. List $M$ as $(m_\alpha)_{\alpha < \lambda}$ and $N$ as $(n_\alpha)_{\alpha < \lambda}$. At step $\alpha$, extend $f_\alpha$ to $m_\alpha$ by @lem:mtyp-extend-one with the target $\mathfrak{N}$. Then extend the inverse, a partial elementary map from $\mathfrak{N}$ to $\mathfrak{M}$, to $n_\alpha$ by the same lemma with the target $\mathfrak{M}$, and invert again. The union is a partial elementary map from $M$ onto $N$, so an isomorphism. For the first part start with the empty map, which is partial elementary since $\mathfrak{M} \equiv \mathfrak{N}$.
:::

The theorem explains @thm:ulpr-isomorphic-ch. Under CH the two ultrapowers there have $\aleph_1$ elements, they are $\aleph_1$-saturated by @thm:ulpr-countable-saturation, and they satisfy the same sentences. So both are saturated of size $\aleph_1$, and they are isomorphic. @fig:mtyp-back-forth shows the first steps of the back and forth.

::: figure fig:mtyp-back-forth {fig=f8-mtyp-back-forth width=0.9}
Three steps of the back and forth between two saturated models. A step forth takes the next element of $\mathfrak{M}$ and finds a partner in $\mathfrak{N}$ that realizes the image of its type. A step back does the same from $\mathfrak{N}$. The picture shows finite stages; the real construction has $\lvert M \rvert$ steps and takes unions at limits.
:::

## Countable homogeneous models

For countable models the types over the empty set decide homogeneous models.

::: proposition prop:mtyp-homogeneous-unique (Countable homogeneous models)
Let $\mathfrak{M}$ and $\mathfrak{N}$ be countable homogeneous models. Assume that for each $n \geq 1$ the types $\operatorname{tp}(a)$ of the tuples $a \in M^n$ are exactly the types $\operatorname{tp}(b)$ of the tuples $b \in N^n$. Then $\mathfrak{M} \cong \mathfrak{N}$.
:::

::: proof
*The finite case.* Let $M = \{m_1, \dots, m_k\}$ with $m_i$ all different. The type of $m = (m_1, \dots, m_k)$ contains the formula $\forall y \, (y = x_1 \vee \dots \vee y = x_k)$, and it is realized in $\mathfrak{N}$ by some $b$. Then $N = \{b_1, \dots, b_k\}$, and $m_i \mapsto b_i$ is a partial elementary map from $M$ onto $N$, so an isomorphism. If $N$ is finite, then $M$ is finite in the same way.

*The infinite case.* A map $a \mapsto b$ between finite tuples is partial elementary from $\mathfrak{M}$ to $\mathfrak{N}$ if and only if $\operatorname{tp}(a) = \operatorname{tp}(b)$. The empty map is partial elementary: a sentence true in $\mathfrak{M}$ lies in each $\operatorname{tp}(a)$, and these types are realized in $\mathfrak{N}$.

*Forth.* Let $\operatorname{tp}(a) = \operatorname{tp}(b)$ and $c \in M$. Some $(b', d')$ in $N$ realizes $\operatorname{tp}(a, c)$. Then $\operatorname{tp}(b') = \operatorname{tp}(a) = \operatorname{tp}(b)$, so $b' \mapsto b$ is partial elementary from $\mathfrak{N}$ to $\mathfrak{N}$, with a finite domain. Since $\mathfrak{N}$ is homogeneous, it extends to $d' \mapsto d$ for some $d \in N$. Then $\operatorname{tp}(b, d) = \operatorname{tp}(b', d') = \operatorname{tp}(a, c)$.

*Back.* The assumption is symmetric in $\mathfrak{M}$ and $\mathfrak{N}$, so the same argument with the homogeneity of $\mathfrak{M}$ extends the map to a given element of $N$ in the range.

List $M$ and $N$, and use forth and back in turn on the first element that is not yet treated. The union of the finite maps is partial elementary from $M$ onto $N$, so an isomorphism.
:::

The hypothesis asks only for the types over $\emptyset$, and Chapter 8 counts these. If $\mathfrak{M}$ and $\mathfrak{N}$ are countable and saturated with $\mathfrak{M} \equiv \mathfrak{N}$, they realize all types over $\emptyset$, by @lem:mtyp-one-variable, and they are homogeneous by @lem:mtyp-extend-one. So the proposition gives @thm:mtyp-saturated-unique again in this case.

::: check chk:mtyp-homogeneous

1. Show that each infinite set, in the empty language, is a homogeneous model.
2. In the proof of @thm:mtyp-homogeneous-universal, why must $\mathfrak{N}$ have size exactly $\lvert M \rvert$, and not larger?
3. Let $\mathfrak{M} = (\mathbb{Q}, <)$ and $f \colon \{0, 1\} \to \mathbb{Q}$ with $f(0) = 5$ and $f(1) = 7$. Is $f$ partial elementary? Extend it to $\frac{1}{2}$ and to $3$.
:::
