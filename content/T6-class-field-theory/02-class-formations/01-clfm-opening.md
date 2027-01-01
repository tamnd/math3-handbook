---
title: The finite fields as a model
---

Let $k$ be a finite field with $q$ elements, and let $k_n$ be its extension of degree $n$ inside an algebraic closure $\bar k$. The group $\operatorname{Gal}(k_n/k)$ is cyclic of order $n$, and the Frobenius automorphism $x \mapsto x^q$ generates it. The maps $\operatorname{Gal}(k_{mn}/k) \to \operatorname{Gal}(k_n/k)$ send Frobenius to Frobenius. So the absolute Galois group is the limit
$$ G_k = \operatorname{Gal}(\bar k/k) = \varprojlim_n \mathbb{Z}/n = \widehat{\mathbb{Z}} , $$
and Frobenius corresponds to $1 \in \widehat{\mathbb{Z}}$. This chapter uses this group as its model. Every sign in the chapter is tested on it.

## The groups of the model

Let $G$ act on $\mathbb{Z}$ with the trivial action. The first two cohomology groups are easy to find. A crossed homomorphism into a module with the trivial action is a homomorphism, so $H^1(G, \mathbb{Z}) = \operatorname{Hom}_c(G, \mathbb{Z})$. This group is $0$ for a profinite group $G$, since a continuous homomorphism has a finite image, and $\mathbb{Z}$ has no nonzero finite subgroup. For $H^2$ the sequence $0 \to \mathbb{Z} \to \mathbb{Q} \to \mathbb{Q}/\mathbb{Z} \to 0$ gives the isomorphism @eq:grco-characters:
$$ \delta \colon \operatorname{Hom}_c(G, \mathbb{Q}/\mathbb{Z}) = H^1(G, \mathbb{Q}/\mathbb{Z}) \to H^2(G, \mathbb{Z}) . $$ {#eq:clfm-delta-characters}
For $G = \widehat{\mathbb{Z}}$ a continuous character $\chi$ is given by its value $\chi(1)$, and each value in $\mathbb{Q}/\mathbb{Z}$ occurs. So $H^2(\widehat{\mathbb{Z}}, \mathbb{Z}) \cong \mathbb{Q}/\mathbb{Z}$, with $\delta\chi \mapsto \chi(1)$.

The same holds for each finite layer. Let $G = \operatorname{Gal}(k_n/k)$ with the generator $F$, the Frobenius. A character of $G$ is given by $\chi(F)$, which lies in $\frac1n\mathbb{Z}/\mathbb{Z}$. So
$$ H^1(G, \mathbb{Z}) = 0 , \qquad H^2(G, \mathbb{Z}) \cong \tfrac1n\mathbb{Z}/\mathbb{Z} , \quad \delta\chi \mapsto \chi(F) . $$ {#eq:clfm-model-groups}
The group $H^2(G, \mathbb{Z})$ is cyclic of order $n = |G|$. The class $\delta\chi_0$ with $\chi_0(F) = \frac1n$ generates it. Each subgroup $H$ of $G$ is again the Galois group of a layer, namely of $k_n$ over $k_m$ for some $m \mid n$, and its generator is the Frobenius $F^m$ of $k_m$. So the same two facts hold for every subgroup: $H^1(H, \mathbb{Z}) = 0$, and $H^2(H, \mathbb{Z})$ is cyclic of order $|H|$.

::: example ex:clfm-model-four (The layer of degree $4$)
Let $n = 4$, so $G = \{1, F, F^2, F^3\}$. The characters are $\chi_b$ with $\chi_b(F) = \frac b4$ for $b = 0, 1, 2, 3$. So $H^2(G, \mathbb{Z})$ has the four elements $\delta\chi_b$. The subgroup $H = \{1, F^2\}$ is the Galois group of $k_4$ over $k_2$, with the generator $F^2$. The restriction of $\chi_1$ to $H$ takes the value $\chi_1(F^2) = \frac12$ at the generator. So the restriction of $\delta\chi_1$ generates $H^2(H, \mathbb{Z})$, which has order $2 = |H|$.
:::

## Two groups of order n

The group $\mathbb{Z}^G = \mathbb{Z}$ of invariants has the norm $N_G = \sum_{\sigma \in G} \sigma$, which acts on the trivial module as multiplication by $n$. So
$$ \widehat{H}^0(G, \mathbb{Z}) = \mathbb{Z}^G/N_G\mathbb{Z} = \mathbb{Z}/n\mathbb{Z} , $$
the group of @def:tcoh-tate-low. It is cyclic of order $n$, like $G$ itself. There is an isomorphism $G \to \mathbb{Z}/n\mathbb{Z}$ that sends $F$ to $1$. It depends on the choice of $F$. But $F$ is not an arbitrary generator: it is the Frobenius, and the field chooses it.

We can write this isomorphism with the generator $u = \delta\chi_0$ of $H^2(G, \mathbb{Z})$. The Frobenius $F$ is the only element with $\chi_0(F) = \frac1n$. So $F \mapsto 1$ is the map $g \mapsto n\chi_0(g)$. In the language of this chapter it becomes a cup product: Section 2.2 shows that $g \mapsto \bar g \cup u$ sends $F$ to $1$ (@prop:clfm-character-cup).

## The question

Chapter 3 computes the same groups for an extension $L/K$ of local fields with the group $G$, with the multiplicative group $L^\times$ in the place of $\mathbb{Z}$. Hilbert's Theorem 90 gives $H^1(H, L^\times) = 0$ for each subgroup $H$ (@thm:grco-hilbert-90). The group $H^2(G, L^\times)$ turns out to be cyclic of order $|G|$, with a generator that the field chooses. The finite fields suggest a question.

> Let $G$ be a finite group and $C$ a $G$-module. Suppose that $H^2(G, C)$ is cyclic of order $|G|$ with a generator $u$. Does the cup product with $u$ give an isomorphism between $G^{\mathrm{ab}}$ and $C^G/N_GC$?

For a local field the answer would give an isomorphism between $\operatorname{Gal}(L/K)^{\mathrm{ab}}$ and $K^\times/N_{L/K}L^\times$. That is local class field theory.

Before we can even ask the question properly, we need a cup product in negative degrees. By @prop:tcoh-agree and @prop:grco-h1-homology the group $G^{\mathrm{ab}}$ is $H_1(G, \mathbb{Z}) = \widehat{H}^{-2}(G, \mathbb{Z})$, and $C^G/N_GC$ is $\widehat{H}^0(G, C)$. So we need a product
$$ \widehat{H}^{-2}(G, \mathbb{Z}) \times \widehat{H}^{2}(G, C) \to \widehat{H}^{0}(G, C) . $$
The cup product of A10 (@def:grco-cup) lives only in the degrees $0$ and up. Section 2.2 extends it to all degrees. Section 2.3 answers the question with Tate's theorem. The answer is yes if the condition also holds for all subgroups, with $H^1 = 0$. Sections 2.4 to 2.7 turn the answer into a theory of class formations, in which the finite fields are the first example.

::: check chk:clfm-opening
1. For $G = \operatorname{Gal}(k_6/k)$, which characters $\chi$ make $\delta\chi$ a generator of $H^2(G, \mathbb{Z})$?
2. Let $H = \{1, F^3\}$ in $G = \operatorname{Gal}(k_6/k)$. Which subextension of $k_6/k$ belongs to $H$, and what is the restriction of $\delta\chi_0$ to $H$?
3. Let $G$ be a finite group of order $n$ that acts on $\mathbb{Q}/\mathbb{Z}$ with the trivial action. Show that $\widehat{H}^{-1}(G, \mathbb{Q}/\mathbb{Z}) = \frac1n\mathbb{Z}/\mathbb{Z}$.
:::
