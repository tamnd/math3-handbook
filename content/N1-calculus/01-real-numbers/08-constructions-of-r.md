---
title: Two constructions of the real numbers
---

@def:reals-real-numbers takes the existence of a complete ordered field on trust. This section shows that the trust is not needed: a complete ordered field can be built from $\mathbb{Q}$, and it is unique. We give the two classical constructions in outline. Each takes a few pages to check in full, and the exercises lead you through one of them. Nothing later in the volume depends on this section.

## Dedekind cuts

Richard Dedekind found his construction in 1858, while he taught calculus in Zurich and could not justify the completeness of the line to his students. He published it in 1872 [@dedekind1872]. The idea: a real number is known when you know which rationals lie below it. So define a real number to be that set of rationals.

::: definition def:reals-dedekind-cut (Dedekind cut)
A **Dedekind cut** is a subset $\alpha$ of $\mathbb{Q}$ such that:

1. $\alpha$ is not empty and $\alpha \neq \mathbb{Q}$;
2. if $p \in \alpha$ and $q < p$ is rational, then $q \in \alpha$;
3. $\alpha$ has no largest element.
:::

::: lean def:reals-dedekind-cut
:::

A cut is a ray of rationals going down to $-\infty$, open at the top. Each rational $r$ gives the cut $r^* = \{ q \in \mathbb{Q} : q < r \}$. The set
$$ \sqrt{2}^{\,*} = \{ q \in \mathbb{Q} : q \le 0 \text{ or } q^2 < 2 \} $$
is a cut too, by @prop:reals-rationals-gap, and it is of no form $r^*$: the rationals above it have no smallest element. @fig:reals-dedekind-cut draws both kinds.

::: figure fig:reals-dedekind-cut {fig=n1-dedekind-cut width=1}
Two Dedekind cuts. (a) The cut $r^*$ of the rational $r = 3/2$: the rationals below $3/2$, and above them the rest, with $3/2$ as the smallest element of the rest. (b) The cut of $\sqrt{2}$: the rationals $q \le 0$ or with $q^2 < 2$. Here neither part has an end point in $\mathbb{Q}$; the cut itself fills the gap.
:::

Let $\mathbb{R}$ be the set of all cuts. The order is inclusion: $\alpha < \beta$ when $\alpha$ is a proper subset of $\beta$. Completeness is now almost free. Let $A$ be a nonempty set of cuts that is bounded above by a cut $\beta$. Then the union $\gamma$ of all cuts in $A$ is a cut, it contains each $\alpha \in A$, and it lies inside each upper bound. So $\gamma = \sup A$. The sum is $\alpha + \beta = \{ p + q : p \in \alpha, q \in \beta \}$. The product needs care with signs. For positive cuts it is the set of products $pq$ with $p \in \alpha$, $q \in \beta$ and $p, q > 0$, together with all rationals $\le 0$. The work is in checking the eleven axioms of @def:reals-ordered-field, above all the existence of negatives and inverses. Rudin gives every step [@rudin1976, Chapter 1, appendix], and @exr:reals-dedekind follows him.

## Cauchy sequences

Georg Cantor and Charles Méray, in 1872 and 1869, took the other natural view: a real number is what a sequence of rationals closes in on. A sequence like $1, 1.4, 1.41, 1.414, \dots$ has terms that come close to each other, even though no rational limit exists. Chapter 3 calls such sequences Cauchy sequences. A real number is then defined as a class of Cauchy sequences of rationals, where two sequences are in the same class when their difference tends to 0. The operations are done term by term, and completeness becomes the theorem that each Cauchy sequence of these new numbers has a limit.

This construction is longer to set up than Dedekind's, but it extends to other settings, such as the $p$-adic numbers of number theory and the completion of a metric space in later volumes. The Lean library Mathlib, which the formal side of this book uses, builds its real numbers in this way.

## One field, up to renaming

The two constructions give different objects: a cut is a set of rationals, a class of sequences is a set of sequences. But they give the same ordered field in every respect that matters.

::: proposition prop:reals-unique-field (Uniqueness of the complete ordered field)
Let $F$ and $G$ be complete ordered fields. There is exactly one bijection $\phi : F \to G$ such that $\phi(x + y) = \phi(x) + \phi(y)$, $\phi(xy) = \phi(x)\phi(y)$, and $x < y$ implies $\phi(x) < \phi(y)$.
:::

::: proof
We give the outline; @exr:reals-unique-outline fills in parts of it. Each ordered field contains a copy of $\mathbb{Q}$ (@ex:reals-no-order). A map $\phi$ as in the statement must send $1$ to $1$, so it sends $1 + 1$ to $1 + 1$. In the end it sends each rational $p/q$ of $F$ to the rational $p/q$ of $G$. Both fields are Archimedean, by the proof of @thm:reals-archimedean, so for each $x \in F$ the set $\{ q \in \mathbb{Q} : q < x \}$ has $x$ as its supremum in $F$, by @thm:reals-rationals-dense. An order-preserving $\phi$ must send $x$ to the supremum in $G$ of the same rationals. So $\phi$ is unique. For existence, define $\phi(x)$ in this way, and check that it is a bijection that respects sums, products and order.
:::

::: lean prop:reals-unique-field
:::

So it does not matter which construction we pick, or whether we pick one at all. Any two complete ordered fields are copies of each other, and all their theorems agree. That is why the rest of this volume works from the axioms.

::: check chk:constructions-of-r
1. Is $\{ q \in \mathbb{Q} : q \le 1 \}$ a Dedekind cut? Which rule fails, if any?
2. Which cut is the sum $r^* + s^*$ of two rational cuts?
3. In the proof of @prop:reals-unique-field, where does the density of the rationals enter?
:::
