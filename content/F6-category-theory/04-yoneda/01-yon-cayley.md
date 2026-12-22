---
title: Cayley's theorem again
---

Two old results put a structure inside a structure made of sets. Cayley's theorem puts a group inside a group of permutations. A poset goes inside the subsets of itself, ordered by inclusion. This section reads both results in the language of categories, and asks whether the same thing works for every category.

## Groups

Let $G$ be a group. For $g \in G$, the left multiplication $\lambda_g \colon G \to G$ is $h \mapsto g h$. Cayley's theorem (A3, @thm:act-cayley) says that $g \mapsto \lambda_g$ is an injective homomorphism from $G$ to the group $S_G$ of the bijections of $G$. It is a homomorphism since $\lambda_g \lambda_k (h) = g k h = \lambda_{gk}(h)$, and it is injective since $\lambda_g(1) = g$. @fig:yon-cayley draws $\lambda_s$ and $\lambda_t$ for two elements $s$ and $t$ of $S_3$.

The image of $g \mapsto \lambda_g$ has an exact description. For $k \in G$, let $\rho_k \colon G \to G$ be the right multiplication $h \mapsto h k$.

::: theorem thm:yon-cayley (Cayley's theorem, exact form)
Let $G$ be a group. A bijection $\sigma \colon G \to G$ commutes with every right multiplication, $\sigma \circ \rho_k = \rho_k \circ \sigma$ for all $k \in G$, exactly when $\sigma = \lambda_g$ for some $g \in G$. Then $g = \sigma(1)$. So $G$ is isomorphic to the group of the bijections of $G$ that commute with all right multiplications.
:::

::: proof
First, $\lambda_g(h k) = g h k = \lambda_g(h) k$, so $\lambda_g \circ \rho_k = \rho_k \circ \lambda_g$. Conversely, let $\sigma$ commute with all $\rho_k$, and let $g = \sigma(1)$. For each $k \in G$,
$$ \sigma(k) = \sigma(\rho_k(1)) = \rho_k(\sigma(1)) = g k = \lambda_g(k) . $$
So $\sigma = \lambda_g$, and $g$ is determined by $\sigma$ as $\sigma(1)$. Together with Cayley's theorem, $g \mapsto \lambda_g$ is an isomorphism from $G$ onto this group of bijections.
:::

::: lean thm:yon-cayley
:::

The proof finds $\sigma$ from one value, $\sigma(1)$, since the right multiplications carry $1$ to every element. This step is the heart of the Yoneda lemma.

## Posets

Let $(P, \le)$ be a poset. A subset $D \subseteq P$ is a *down-set* when $y \le x$ and $x \in D$ imply $y \in D$. For $x \in P$, the set $\mathord{\downarrow} x = \{ y \in P : y \le x \}$ is a down-set, the down-set of $x$.

::: proposition prop:yon-down-sets (The down-set embedding)
Let $P$ be a poset. For all $x, x' \in P$, $x \le x'$ exactly when $\mathord{\downarrow} x \subseteq \mathord{\downarrow} x'$. So $x \mapsto \mathord{\downarrow} x$ is an isomorphism of posets from $P$ onto its image in the down-sets of $P$, ordered by inclusion.
:::

::: proof
Let $x \le x'$. If $y \le x$, then $y \le x'$ by transitivity, so $\mathord{\downarrow} x \subseteq \mathord{\downarrow} x'$. Conversely, $x \in \mathord{\downarrow} x$ since $x \le x$, so $\mathord{\downarrow} x \subseteq \mathord{\downarrow} x'$ gives $x \le x'$. The map is injective, since $\mathord{\downarrow} x = \mathord{\downarrow} x'$ gives $x \le x'$ and $x' \le x$, and so $x = x'$.
:::

::: lean prop:yon-down-sets
:::

@fig:yon-down-sets shows the divisors of $12$, ordered by divisibility (@ex:cat-divisors). This poset has $10$ down-sets. Six of them are of the form $\mathord{\downarrow} x$, and the other four, such as $\{1, 2, 3\}$, are not.

::: figure fig:yon-down-sets {fig=f6-yon-down-sets width=0.85}
Left: the divisors of $12$, ordered by divisibility. Right: the $10$ down-sets of this poset, ordered by inclusion, with an edge for each inclusion that adds one element. The six down-sets $\mathord{\downarrow} x$, in the accent colour, form a copy of the left poset. The program lists the down-sets, checks that there are $10$, and checks that $x$ divides $x'$ exactly when $\mathord{\downarrow} x \subseteq \mathord{\downarrow} x'$.
:::

## The question

Both results look at an object through the morphisms into it. In the category $\mathsf{B}G$ with one object $\ast$, the morphisms are the elements of $G$, and $\lambda_g$ is the composite with $g$ on the left. In the category of the poset $P$, there is a morphism $y \to x$ exactly when $y \le x$, so $\mathord{\downarrow} x$ is the set of the objects with a morphism to $x$.

In a general category $\mathcal{C}$, the morphisms into an object $X$ are the sets $\operatorname{Hom}(Y, X)$, one for each object $Y$. By Chapter 2 they form the hom-functor $\operatorname{Hom}(-, X) \colon \mathcal{C}^{\mathrm{op}} \to \mathsf{Set}$ (@def:fnt-hom-functors). This chapter asks two questions.

1. Does $X$ go into a category of functors $\mathcal{C}^{\mathrm{op}} \to \mathsf{Set}$, by $X \mapsto \operatorname{Hom}(-, X)$, without loss, as $G$ goes into $S_G$ and $P$ goes into its down-sets?
2. In the proof of @thm:yon-cayley, a map that commutes with the right multiplications is determined by its value at $1$. What is the general form of this step?

The Yoneda lemma of @sec:yon-lemma answers the second question, and the Yoneda embedding of @sec:yon-embedding answers the first one: yes.

::: check chk:yon-cayley
1. In $\mathbb{Z}/4$, written with addition, write the permutation $\lambda_1$ of the four elements as a cycle.
2. Find a bijection of $S_3$ that commutes with every left multiplication but is not a left multiplication.
3. In the divisors of $12$, list $\mathord{\downarrow} 6$, and find a down-set that is not of the form $\mathord{\downarrow} x$.
:::
