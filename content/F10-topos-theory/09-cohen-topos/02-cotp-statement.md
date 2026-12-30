---
title: The continuum hypothesis inside a topos
---

The continuum hypothesis says $2^{\aleph_0} = \aleph_1$ (@def:cof-ch). A topos has no ordinals and no cardinals, so we restate the hypothesis with maps only. In $\mathsf{Set}$ it says that each set of reals is countable or as large as the set of all reals. We write both cases with maps in the internal language of Chapter 6.

## The statement

Let $\mathcal{E}$ be a topos with a natural numbers object $N$ (@def:etop-nno). For a variable $R$ of type $P(Y \times Z)$, write $\mathrm{Sv}(R)$ for the formula
$$ \forall y \colon Y \; \forall z, z' \colon Z \; \bigl( \langle y, z \rangle \in R \wedge \langle y, z' \rangle \in R \Rightarrow z = z' \bigr) . $$
It says that $R$ is *single-valued*, the graph of a partial map from $Y$ to $Z$.

::: definition def:cotp-ch (Continuum hypothesis in a topos) {lean="none: this chapter has no Lean ties"}
Let $\mathcal{E}$ be a topos with a natural numbers object $N$. For a variable $X$ of type $PPN$, let $\mathrm{C}(X)$ and $\mathrm{D}(X)$ be the formulas
$$ \begin{aligned} \mathrm{C}(X) &: \ \exists R \colon P(N \times PN) \; \bigl( \mathrm{Sv}(R) \wedge \forall u \, ( u \in X \Leftrightarrow \exists n \; \langle n, u \rangle \in R ) \bigr) , \\ \mathrm{D}(X) &: \ \exists S \colon P((PN \times N) \times PN) \; \bigl( \mathrm{Sv}(S) \wedge \forall u \, \forall n \, ( u \in X \Rightarrow \exists v \; \langle \langle u, n \rangle, v \rangle \in S ) \\ &\qquad \wedge \forall v \, \exists u \, \exists n \, ( u \in X \wedge \langle \langle u, n \rangle, v \rangle \in S ) \bigr) . \end{aligned} $$
Here $u, v$ have type $PN$ and $n$ has type $N$. The **continuum hypothesis in a topos** is the sentence
$$ \mathsf{ICH} : \quad \forall X \colon PPN \; \bigl( \mathrm{C}(X) \vee \mathrm{D}(X) \bigr) . $$
It *holds* in $\mathcal{E}$ if it is valid (@def:intl-interpretation).
:::

The formula $\mathrm{C}(X)$ says that $X$ is the image of a partial map from $N$, so $X$ is countable. The formula $\mathrm{D}(X)$ says that $S$ restricts to a map from $X \times N$ onto $PN$. In $\mathsf{Set}$ the factor $\mathbb{N}$ does not change the size of an infinite $X$. In a topos the factor makes $\mathrm{D}(X)$ weaker. So the failure in Section 9.6 is a stronger result, and Section 9.7 uses the factor to reach each $\beta$ with countably many $n$. The sentence uses only power objects, products and $N$, so each topos with a natural numbers object can ask it.

## The statement in sets

In $\mathsf{Set}$, $\Omega = \{0, 1\}$, and the meaning $[\![ \vec{x} . \phi ]\!]$ of a formula is the set of the tuples that satisfy $\phi$ in the usual sense. This follows by induction on $\phi$: meets, joins, implications, images and the right adjoints $\forall_f$ of subsets of a set are the usual ones. So $\mathsf{ICH}$ holds in $\mathsf{Set}$ exactly when each $X \subseteq \mathcal{P}(\mathbb{N})$ satisfies one of two conditions:

1. there is a partial function from $\mathbb{N}$ onto $X$;
2. there is a function from $X \times \mathbb{N}$ onto $\mathcal{P}(\mathbb{N})$.

The first condition says that $X$ is countable, that is, finite or countably infinite. For $X = \varnothing$ take the empty partial function.

::: proposition prop:cotp-ch-sets (The statement in sets) {lean="none: this chapter has no Lean ties"}
With the axiom of choice, $\mathsf{ICH}$ holds in $\mathsf{Set}$ if and only if $2^{\aleph_0} = \aleph_1$.
:::

::: proof
Assume $2^{\aleph_0} = \aleph_1$, and let $X \subseteq \mathcal{P}(\mathbb{N})$ be uncountable. By choice, $X$ has a cardinal, and $\aleph_1$ is the least cardinal above $\aleph_0$. So
$$ \aleph_1 \le \lvert X \rvert \le \lvert \mathcal{P}(\mathbb{N}) \rvert = 2^{\aleph_0} = \aleph_1 . $$
By @thm:crd-hessenberg, $\aleph_1 \le \lvert X \times \mathbb{N} \rvert \le \aleph_1 \cdot \aleph_1 = \aleph_1$. So there is a bijection from $X \times \mathbb{N}$ onto $\mathcal{P}(\mathbb{N})$, and the second condition holds.

Conversely, assume $\mathsf{ICH}$ in $\mathsf{Set}$. By Cantor's theorem $\lvert \mathcal{P}(\mathbb{N}) \rvert > \aleph_0$, so $\lvert \mathcal{P}(\mathbb{N}) \rvert \ge \aleph_1$, and there is an $X \subseteq \mathcal{P}(\mathbb{N})$ with $\lvert X \rvert = \aleph_1$. This $X$ is uncountable, so the second condition gives a function $f$ from $X \times \mathbb{N}$ onto $\mathcal{P}(\mathbb{N})$. Choice gives a function $t$ with $f t = 1$, and $t$ is injective. So $2^{\aleph_0} \le \lvert X \times \mathbb{N} \rvert = \aleph_1$ by @thm:crd-hessenberg, and $2^{\aleph_0} = \aleph_1$.
:::

## What changes in a topos

In a topos other than $\mathsf{Set}$, three things change. First, $PN$ is the power object of the topos, and it can be much larger than a copy of $\mathcal{P}(\mathbb{N})$. Section 9.4 finds new members of $PN$ in the Cohen topos. Second, "valid" means that the truth value of $\mathsf{ICH}$ is the top of $\operatorname{Sub}(1)$. When the topos is not Boolean, neither $\mathsf{ICH}$ nor its negation needs to be valid. Third, the proof above used choice and cardinals in $\mathsf{Set}$. Inside a topos we compute with the clauses of forcing instead.

The definition fixes one form of the hypothesis. In $\mathsf{Set}$ with choice, many forms are equivalent, for instance "each $X \subseteq \mathcal{P}(\mathbb{N})$ is countable or has a bijection with $\mathcal{P}(\mathbb{N})$". In a topos these forms can differ, and our results are about the form of @def:cotp-ch. This form fits the tools of Section 9.5, which bound the images of partial maps.

::: check chk:cotp-statement
Show that in $\mathsf{Set}$ the formula $\mathrm{C}(X)$ holds for each finite $X \subseteq \mathcal{P}(\mathbb{N})$, and that $\mathrm{D}(X)$ holds for $X = \mathcal{P}(\mathbb{N})$ without the continuum hypothesis.
:::
