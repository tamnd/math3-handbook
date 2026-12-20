---
title: The product of a cardinal with itself
---

The pairing of the last section shows that $\aleph_0 \cdot \aleph_0 = \aleph_0$. The main theorem of this section is the same fact for each infinite cardinal: $\kappa \cdot \kappa = \kappa$. The proof puts a well-order on the pairs of ordinals, and shows by induction that the pairs from $\omega_\alpha$ have type $\omega_\alpha$.

## The canonical order

Cantor's listing orders the pairs by their diagonal $x + y$. For larger ordinals the sum of Chapter 5 is not symmetric, and we use the maximum instead. The pairs are listed square by square, as in @fig:crd-opening.

::: definition def:crd-canonical-order (Canonical order)
For pairs of ordinals, $(\alpha, \beta) \lhd (\gamma, \delta)$ when

1. $\max(\alpha, \beta) < \max(\gamma, \delta)$, or
2. $\max(\alpha, \beta) = \max(\gamma, \delta)$ and $\alpha < \gamma$, or
3. $\max(\alpha, \beta) = \max(\gamma, \delta)$, $\alpha = \gamma$ and $\beta < \delta$.

This relation is the canonical order of the pairs of ordinals.
:::

::: lean def:crd-canonical-order
:::

The order compares the shells first, and inside one shell it is the lexicographic order. So it orders the pairs by the triple $(\max(\alpha, \beta), \alpha, \beta)$, compared from left to right.

::: proposition prop:crd-canonical-order (The canonical order is a well-order)
1. For each ordinal $\theta$, the canonical order is a well-order on $\theta \times \theta$.
2. If $\delta = \max(\beta, \gamma)$, then each predecessor of $(\beta, \gamma)$ lies in $(\delta + 1) \times (\delta + 1)$.
3. The set $\theta \times \theta$ is an initial segment of the canonical order on all pairs of ordinals.
:::

::: proof
1. The map $(\alpha, \beta) \mapsto (\max(\alpha, \beta), \alpha, \beta)$ is injective, and it carries the canonical order to the lexicographic order on $\theta \times \theta \times \theta$. This order is a well-order, by @prop:wo-lex-product used twice. A subset of a well-order is well-ordered.
2. A predecessor $(\alpha, \alpha')$ has $\max(\alpha, \alpha') \le \delta$, so $\alpha \le \delta$ and $\alpha' \le \delta$.
3. If $(\alpha, \alpha') \lhd (\beta, \gamma)$ and $\beta, \gamma < \theta$, then $\max(\alpha, \alpha') \le \max(\beta, \gamma) < \theta$, so $(\alpha, \alpha') \in \theta \times \theta$.
:::

::: lean prop:crd-canonical-order
:::

On $\omega \times \omega$, the square $n \times n$ holds the first $n^2$ pairs. The shell of $m$ holds the $m$ pairs $(0, m), \dots, (m - 1, m)$, and then the $m + 1$ pairs $(m, 0), \dots, (m, m)$. This gives the place of each pair.

::: algorithm alg:crd-canonical-order (Place in the canonical order of $\omega \times \omega$)
1. input: a pair $(x, y)$ of natural numbers
2. set $m = \max(x, y)$, the shell of the pair
3. if $x < m$: return $m^2 + x$
4. else: return $m^2 + m + y$
:::

In Go, the place and its inverse are

```go file=examples/F3/pairing/pairing.go region=canonical
m := max(x, y) // the shell of the pair
if x < m {
    return m*m + x // (0, m), (1, m), ..., (m-1, m)
}
return m*m + m + y // then (m, 0), (m, 1), ..., (m, m)
```

```go file=examples/F3/pairing/pairing.go region=canonical-inverse
m := isqrt(z) // the shell: m*m <= z < (m+1)*(m+1)
r := z - m*m
if r < m {
    return r, m
}
return m, r - m
```

The tests check that the place agrees with the order, so that $(a, b) \lhd (c, d)$ exactly when the place of $(a, b)$ is smaller. They also check that each square $n \times n$ takes the places below $n^2$, for $n \le 300$. So the canonical order on $\omega \times \omega$ has type $\omega$.

## Hessenberg's theorem

::: theorem thm:crd-hessenberg (Hessenberg's theorem)
For each ordinal $\alpha$, the canonical order on $\omega_\alpha \times \omega_\alpha$ has order type $\omega_\alpha$. Thus $\aleph_\alpha \cdot \aleph_\alpha = \aleph_\alpha$, and $\kappa \cdot \kappa = \kappa$ for each infinite cardinal $\kappa$.
:::

::: proof
We use induction on $\alpha$, by @thm:tfr-induction. Assume that the result holds for each $\xi < \alpha$, and let $\theta$ be the type of the canonical order on $\omega_\alpha \times \omega_\alpha$.

First, $\omega_\alpha \le \theta$. The map $\beta \mapsto (\beta, \beta)$ sends $\omega_\alpha$ into $\omega_\alpha \times \omega_\alpha$, and it keeps the order. An order-preserving map from a well-order into a well-order cannot lower the type. Its image has type $\omega_\alpha$, and a subset of a well-order has type at most that of the whole.

Now suppose that $\omega_\alpha < \theta$. Then the isomorphism from $\theta$ to $\omega_\alpha \times \omega_\alpha$ sends the ordinal $\omega_\alpha$ to some pair $(\beta, \gamma)$. Its predecessors form a set of type $\omega_\alpha$, so they number $\aleph_\alpha$. Let $\delta = \max(\beta, \gamma)$. By @prop:crd-canonical-order, all these predecessors lie in $(\delta + 1) \times (\delta + 1)$.

As $\delta < \omega_\alpha$ and $\omega_\alpha$ is an infinite limit ordinal, also $\delta + 1 < \omega_\alpha$. Let $\mu = |\delta + 1|$, so that $\mu < \aleph_\alpha$, as $\omega_\alpha$ is initial. If $\mu$ is finite, then $\mu \cdot \mu$ is finite. If $\mu$ is infinite, then $\mu = \aleph_\xi$ for some $\xi < \alpha$, by @prop:crd-alephs, and $\mu \cdot \mu = \mu$ by the induction hypothesis. Either way $|(\delta + 1) \times (\delta + 1)| < \aleph_\alpha$. Yet this set holds $\aleph_\alpha$ predecessors, which is false. So $\theta = \omega_\alpha$.

An order type $\omega_\alpha$ gives a bijection from $\omega_\alpha \times \omega_\alpha$ onto $\omega_\alpha$, so $\aleph_\alpha \cdot \aleph_\alpha = \aleph_\alpha$. Each infinite cardinal is some $\aleph_\alpha$.
:::

::: lean thm:crd-hessenberg
:::

@fig:crd-canonical-square shows the step of the proof. The pair at place $\omega_\alpha$ would have $\aleph_\alpha$ predecessors, but they fit in a square that is too small.

::: figure fig:crd-canonical-square {fig=f3-crd-canonical-square width=0.45}
The predecessors of a pair in the canonical order of $\omega_\alpha \times \omega_\alpha$. When $\max(\beta, \gamma) = \delta$, each pair before $(\beta, \gamma)$ lies in the shaded square $(\delta + 1) \times (\delta + 1)$.
:::

The theorem settles the sum and the product of any two cardinals, if one is infinite.

::: proposition prop:crd-max (Sums and products are maxima)
Let $\kappa$ and $\lambda$ be cardinals, with at least one of them infinite. Then

$$
\kappa + \lambda = \max(\kappa, \lambda),
$$

and if both are nonzero, then $\kappa \cdot \lambda = \max(\kappa, \lambda)$.
:::

::: proof
Let $\mu = \max(\kappa, \lambda)$, an infinite cardinal. By part 5 of @prop:crd-laws, and with $2 \le \mu$,

$$
\mu \le \kappa + \lambda \le \mu + \mu = 2 \cdot \mu \le \mu \cdot \mu = \mu,
$$

using @thm:crd-hessenberg at the end. If $\kappa$ and $\lambda$ are nonzero, then $\mu = \mu \cdot 1 \le \kappa \cdot \lambda \le \mu \cdot \mu = \mu$.
:::

::: lean prop:crd-max
:::

So $\aleph_3 + \aleph_5 = \aleph_3 \cdot \aleph_5 = \aleph_5$, and $\aleph_0 \cdot \aleph_1 = \aleph_1$. A set of size $\aleph_\alpha$ is the disjoint union of two sets of size $\aleph_\alpha$, and of $\aleph_\alpha$ sets of size $\aleph_\alpha$. By induction, $\kappa^n = \kappa$ for each infinite $\kappa$ and each natural $n \ge 1$, where $\kappa^n$ is the product of $n$ factors $\kappa$.

::: pitfall
Each step of this section uses a well-order. For a set $A$ with no well-order, ZF does not prove that $A \times A \approx A$. Tarski proved that the statement "$A \times A \approx A$ for each infinite set $A$" implies the axiom of choice.
:::

::: check chk:crd-hessenberg
1. List the first ten pairs of $\omega \times \omega$ in the canonical order.
2. Which pair has place $30$ in the canonical order, by @alg:crd-canonical-order?
3. Compute $\aleph_2 + \aleph_0 \cdot \aleph_1$ and $\aleph_\omega \cdot 5$.
:::
