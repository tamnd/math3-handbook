---
title: Malcev's condition
---

Every commutative domain lies in a field. Does every domain lie in a division ring? Malcev traces the question to the book Moderne Algebra of van der Waerden (1930), and he answered it in 1937 [@malcev1937]: no. His obstruction is a rule about products that holds in every group.

## A rule that holds in groups

Let $a, b, c, d, x, y, u, v$ be elements of a group with
$$ a x = b y , \qquad c x = d y , \qquad a u = b v . $$ {#eq:oreq-malcev-relations}
The first and third relations give $b^{-1} a = y x^{-1}$ and $b^{-1} a = v u^{-1}$, so $y x^{-1} = v u^{-1}$. The second relation gives $d^{-1} c = y x^{-1}$. Hence $d^{-1} c = v u^{-1}$, that is,
$$ c u = d v . $$ {#eq:oreq-malcev-consequence}

The nonzero elements of a division ring form a group. So if a domain $R$ is a subring of a division ring, then any eight nonzero elements of $R$ that satisfy @eq:oreq-malcev-relations also satisfy @eq:oreq-malcev-consequence. We call this Malcev's condition. A domain also has cancellation: $a b = a c$ with $a \neq 0$ gives $b = c$. The theorem below shows that Malcev's condition does not follow from cancellation.

## Malcev's example

::: theorem thm:oreq-malcev (Malcev's theorem) {lean="none: stated without proof; Mathlib has no semigroup of Malcev"}
Let $\Sigma$ be the semigroup with the generators $a, b, c, d, x, y, u, v$ and the relations @eq:oreq-malcev-relations. Then $c u \neq d v$ in $\Sigma$, and the semigroup ring $\mathbb{Q}[\Sigma]$, the rational combinations of elements of $\Sigma$, is a domain. So $\mathbb{Q}[\Sigma]$ is a domain that is not a subring of any division ring.
:::

We do not prove the theorem here; see [@malcev1937]. Two parts of the proof are easy to describe. Each relation replaces a word of length $2$ by another word of length $2$, and no relation applies to the word $c u$, so $c u$ is equal only to itself, and $c u \neq d v$. The hard part is that $\mathbb{Q}[\Sigma]$ has no zero divisors. Given that, suppose that $\mathbb{Q}[\Sigma]$ is a subring of a division ring. The eight generators are nonzero and satisfy @eq:oreq-malcev-relations, so they satisfy $c u = d v$, which is false.

By @thm:oreq-ore, the ring $\mathbb{Q}[\Sigma]$ is not left Ore, and by @thm:oreq-jategaonkar it contains a free algebra on two letters. So the free algebra is not the reason for the failure: $k\langle x, y \rangle$ does lie in a division ring (@thm:oreq-free-embeds).

::: check chk:oreq-malcev

1. Check Malcev's condition in the domain $\mathbb{Z}$: take $a = 2$, $b = 4$, $x = 6$, $y = 3$, $c = 4$, $u = 2$. Find $d$ and $v$ from @eq:oreq-malcev-relations and check @eq:oreq-malcev-consequence.
2. Show that Malcev's condition holds in every left Ore domain.
:::
