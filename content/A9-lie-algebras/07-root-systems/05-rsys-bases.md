---
title: Bases
---

A root system of rank $\ell$ has many more than $\ell$ roots. We look for $\ell$ of them that produce the others with integer coefficients.

## Definitions

::: definition def:rsys-base (Base and simple roots)
Let $\Phi$ be a root system in $E$. A subset $\Delta \subseteq \Phi$ is a **base of a root system** $\Phi$ if it has the following two properties.

- (B1) $\Delta$ is a basis of the vector space $E$.
- (B2) Every root is a combination $\beta = \sum_{\alpha \in \Delta} k_\alpha\alpha$ with integers $k_\alpha$ that are all $\geq 0$ or all $\leq 0$.

The elements of $\Delta$ are the **simple roots** of the base.
:::

::: lean def:rsys-base
:::

By (B1) the coefficients $k_\alpha$ are unique, and $\Delta$ has $\ell$ elements, where $\ell$ is the rank. A base is not the same as a basis: (B2) asks for more. In $A_2$ the roots $\alpha$ and $\alpha + \beta$ of @fig:rsys-a2 are a basis of the plane. But $\beta = (\alpha + \beta) - \alpha$ has coefficients of both signs.

::: definition def:rsys-positive (Positive and negative roots)
Let $\Delta$ be a base of $\Phi$. A root is a **positive root** with respect to $\Delta$ if its coefficients $k_\alpha$ are all $\geq 0$. It is a negative root if they are all $\leq 0$. We write $\Phi^+$ and $\Phi^-$ for the two sets.
:::

::: lean def:rsys-positive
:::

Since $0 \notin \Phi$, no root is in both sets. So $\Phi$ is the disjoint union of $\Phi^+$ and $\Phi^- = -\Phi^+$, and both have half of the roots.

## A vector off the mirrors

How can we find a base? The idea is to choose a direction. Call $\gamma \in E$ regular if $(\gamma, \alpha) \neq 0$ for every $\alpha \in \Phi$. For a regular $\gamma$ put
$$ \Phi^+(\gamma) = \{\beta \in \Phi : (\beta, \gamma) > 0\} . $$ {#eq:rsys-half}
Then $\Phi$ is the disjoint union of $\Phi^+(\gamma)$ and $-\Phi^+(\gamma)$ (@fig:rsys-regular-vector). Regular vectors exist. For an orthonormal basis $u_1, \dots, u_\ell$ of $E$ and $t \in \mathbb{R}$ let $\gamma(t) = u_1 + tu_2 + \dots + t^{\ell - 1}u_\ell$. For each root $\alpha$, $(\gamma(t), \alpha)$ is a polynomial in $t$ that is not $0$, since $\alpha$ has a nonzero coordinate. So it has finitely many zeros. All values of $t$ outside a finite set give a regular vector.

::: figure fig:rsys-regular-vector {fig=a9-rsys-regular-vector width=0.55}
A regular vector $\gamma$ in the picture of $A_2$. The dashed lines are the mirrors, and $\gamma$ lies on none of them. The shaded half-plane contains the vectors $v$ with $(v, \gamma) > 0$, and the three roots in it are $\Phi^+(\gamma)$.
:::

Some elements of $\Phi^+(\gamma)$ are sums of others. We call $\beta \in \Phi^+(\gamma)$ decomposable if $\beta = \beta_1 + \beta_2$ with $\beta_1, \beta_2 \in \Phi^+(\gamma)$, and indecomposable otherwise. Let $\Delta(\gamma)$ be the set of the indecomposable elements. In @fig:rsys-regular-vector these are the two outer roots of the half-plane.

## Obtuse angles

::: lemma lem:rsys-obtuse (Simple roots form obtuse or right angles)
Let $\alpha \neq \beta$ be two elements of a base of $\Phi$, or two elements of $\Delta(\gamma)$ for a regular vector $\gamma$. Then $(\alpha, \beta) \leq 0$.
:::

::: proof
In both cases $\alpha \neq -\beta$. Suppose that $(\alpha, \beta) > 0$. By @cor:rsys-difference, $\alpha - \beta$ is a root. In a base this contradicts (B2), since the coefficients $1$ and $-1$ have different signs. Now let $\alpha, \beta \in \Delta(\gamma)$. One of the roots $\alpha - \beta$ and $\beta - \alpha$ is in $\Phi^+(\gamma)$. If it is $\alpha - \beta$, then $\alpha = (\alpha - \beta) + \beta$ is decomposable. If it is $\beta - \alpha$, then $\beta = (\beta - \alpha) + \alpha$ is decomposable. Both are contradictions.
:::

::: lean lem:rsys-obtuse
:::

Vectors in one open half-space that form no acute angle are independent. This is a fact of Euclidean geometry, and it needs no axiom of root systems.

::: lemma lem:rsys-independent (Obtuse vectors in a half-space) {lean="none: a lemma on obtuse vectors in a Euclidean space; Mathlib does not state it"}
Let $\gamma \in E$, and let $S \subseteq E$ be a finite set with $(\alpha, \gamma) > 0$ for all $\alpha \in S$ and $(\alpha, \beta) \leq 0$ for all $\alpha \neq \beta$ in $S$. Then $S$ is linearly independent.
:::

::: proof
Let $\sum_{\alpha \in S} c_\alpha\alpha = 0$ with real $c_\alpha$. Let $P$ be the set of $\alpha$ with $c_\alpha > 0$, and $M$ the set of $\alpha$ with $c_\alpha < 0$. Put
$$ v = \sum_{\alpha \in P} c_\alpha\alpha = \sum_{\beta \in M} (-c_\beta)\beta . $$
Then $(v, v) = \sum_{\alpha \in P}\sum_{\beta \in M} c_\alpha(-c_\beta)(\alpha, \beta) \leq 0$, since $P$ and $M$ have no common element. So $v = 0$. Then $0 = (v, \gamma) = \sum_{\alpha \in P} c_\alpha(\alpha, \gamma)$, and each term of this sum is positive. So $P$ is empty. In the same way $M$ is empty, and all $c_\alpha$ are $0$.
:::

## Bases exist

::: theorem thm:rsys-base-exists (Bases from regular vectors) {lean="none: this library has only the existence of a base, not that the bases are the sets Δ(γ) of the regular vectors γ"}
Let $\Phi$ be a root system in $E$.

1. If $\gamma \in E$ is regular, then $\Delta(\gamma)$ is a base of $\Phi$, and its set of positive roots is $\Phi^+(\gamma)$.
2. Every base of $\Phi$ is $\Delta(\gamma)$ for some regular $\gamma$.

In particular $\Phi$ has a base.
:::

::: proof
1. *Every $\beta \in \Phi^+(\gamma)$ is a sum of elements of $\Delta(\gamma)$, with repetitions allowed.* Suppose that this is false. Among the elements of $\Phi^+(\gamma)$ without this property choose $\beta$ with the smallest $(\beta, \gamma)$. Then $\beta \notin \Delta(\gamma)$, so $\beta = \beta_1 + \beta_2$ with $\beta_1, \beta_2 \in \Phi^+(\gamma)$. The numbers $(\beta_1, \gamma)$ and $(\beta_2, \gamma)$ are positive with the sum $(\beta, \gamma)$, so both are smaller than $(\beta, \gamma)$. By the choice of $\beta$, both $\beta_1$ and $\beta_2$ are sums of elements of $\Delta(\gamma)$, and so is $\beta$. This is a contradiction.

*$\Delta(\gamma)$ is a base.* By @lem:rsys-obtuse and @lem:rsys-independent, $\Delta(\gamma)$ is linearly independent. Every root is in $\Phi^+(\gamma)$ or in $-\Phi^+(\gamma)$. So by the first step it is a combination of $\Delta(\gamma)$ with integer coefficients that are all $\geq 0$ or all $\leq 0$. This is (B2). By (R1) the roots span $E$, so $\Delta(\gamma)$ spans $E$, and (B1) holds. The elements of $\Phi^+(\gamma)$ are positive with respect to $\Delta(\gamma)$, and those of $-\Phi^+(\gamma)$ are negative. So $\Phi^+(\gamma)$ is the set of positive roots.

2. Let $\Delta$ be a base with the positive roots $\Phi^+$. Since $\Delta$ is a basis of $E$, the linear map $E \to \mathbb{R}^\ell$, $v \mapsto ((v, \alpha))_{\alpha \in \Delta}$, is injective: a vector orthogonal to a basis is $0$. The dimensions are equal, so it is bijective. So there is $\gamma \in E$ with $(\gamma, \alpha) = 1$ for all $\alpha \in \Delta$. For a root $\beta = \sum k_\alpha\alpha$ we get $(\beta, \gamma) = \sum k_\alpha$. This is a positive integer if $\beta \in \Phi^+$ and a negative one if $\beta \in \Phi^-$. So $\gamma$ is regular, and $\Phi^+(\gamma) = \Phi^+$.

Let $\alpha \in \Delta$. If $\alpha = \beta_1 + \beta_2$ with $\beta_1, \beta_2 \in \Phi^+(\gamma)$, then $1 = (\alpha, \gamma) = (\beta_1, \gamma) + (\beta_2, \gamma) \geq 2$, a contradiction. So $\alpha \in \Delta(\gamma)$, and $\Delta \subseteq \Delta(\gamma)$. By part 1 both sets are bases of $\Phi$, so both have $\ell$ elements. So $\Delta = \Delta(\gamma)$.
:::

The proof uses (R4) in @lem:rsys-obtuse, where the difference of two roots has to be a root. (R2) enters at the same place, through @prop:rsys-pairs. (R3) enters twice: it gives $-\alpha \in \Phi$, and it is used in the proof of @cor:rsys-difference. The spanning condition in (R1) gives (B1).

Part 2 has a useful consequence. A base $\Delta$ consists of the positive roots that are not sums of two positive roots. So $\Phi^+$ determines $\Delta$, and $\Delta$ determines $\Phi^+$ by definition.

## Computing a base

::: algorithm alg:rsys-positive (The positive roots of a regular vector)
Input: the roots, and a vector $\gamma$. Output: $\Phi^+(\gamma)$, or the message that $\gamma$ is not regular.

1. For each root $\beta$ compute $(\beta, \gamma)$. If the number is $0$, stop with the message.
2. Return the roots with $(\beta, \gamma) > 0$.
:::

::: algorithm alg:rsys-simple (The simple roots)
Input: the set $\Phi^+(\gamma)$. Output: the base $\Delta(\gamma)$.

1. Form all sums $\beta_1 + \beta_2$ of two elements of $\Phi^+(\gamma)$.
2. Return the elements of $\Phi^+(\gamma)$ that are not among the sums.
:::

The second algorithm is the definition of $\Delta(\gamma)$, and @thm:rsys-base-exists says that the result is a base. In the listing, `pos` holds the positive roots.

```go file=examples/A9/rootsys/rootsys.go region=simple
sum := map[string]bool{}
for _, a := range pos {
    for _, b := range pos {
        sum[a.plus(b, one).key()] = true
    }
}
for _, b := range pos {
    if !sum[b.key()] {
        simple = append(simple, b)
    }
}
```

::: example ex:rsys-b2-base (A base of $B_2$)
Take $\gamma = (2, 1)$ and the roots $\pm\varepsilon_1$, $\pm\varepsilon_2$, $\pm\varepsilon_1 \pm \varepsilon_2$. The positive roots are $\varepsilon_1$, $\varepsilon_2$, $\varepsilon_1 + \varepsilon_2$ and $\varepsilon_1 - \varepsilon_2$, with the values $2, 1, 3, 1$. Here $\varepsilon_1 = (\varepsilon_1 - \varepsilon_2) + \varepsilon_2$ and $\varepsilon_1 + \varepsilon_2$ are sums. So the base is $\alpha_1 = \varepsilon_1 - \varepsilon_2$, $\alpha_2 = \varepsilon_2$, with the angle $135^\circ$. The positive roots are $\alpha_1$, $\alpha_2$, $\alpha_1 + \alpha_2$ and $\alpha_1 + 2\alpha_2$.
:::

::: example ex:rsys-g2-base (A base of $G_2$)
Take the twelve roots of @ex:rsys-g2-coordinates and $\gamma = (4, -1, -3)$. No root is orthogonal to $\gamma$, so $\gamma$ is regular. The table lists the positive roots by their values.

| $(\beta, \gamma)$ | $\beta$ | Sum of two positive roots |
| --- | --- | --- |
| $2$ | $a = \varepsilon_2 - \varepsilon_3$ | no |
| $3$ | $b = \varepsilon_1 - 2\varepsilon_2 + \varepsilon_3$ | no |
| $5$ | $\varepsilon_1 - \varepsilon_2$ | $a + b$ |
| $7$ | $\varepsilon_1 - \varepsilon_3$ | $(a + b) + a$ |
| $9$ | $\varepsilon_1 + \varepsilon_2 - 2\varepsilon_3$ | $(2a + b) + a$ |
| $12$ | $2\varepsilon_1 - \varepsilon_2 - \varepsilon_3$ | $(3a + b) + b$ |

The smallest value is $2$, so a sum has at least the value $4$, and $a$ and $b$ are not sums. The other four are, so the base is $\{a, b\}$, with $a$ short and $b$ long.
:::

::: check chk:rsys-bases
1. In $A_2$, with the roots of @fig:rsys-a2, list all bases that contain $\alpha$.
2. Is $\gamma = (1, 1)$ regular for $B_2$? Is it regular for $A_1 \times A_1$ with the roots $\pm\varepsilon_1$, $\pm\varepsilon_2$?
3. Let $\Delta$ be a base of $\Phi$. Show that $-\Delta$ is a base, and find its positive roots.
:::
