---
title: Complete rings of mixed characteristic
---

In equal characteristic $K \cong k((t))$ by @thm:lcdv-equal-characteristic: the ring $\mathcal{O}_K$ contains a copy of $k$. In mixed characteristic it cannot contain $k$, because $p \neq 0$ in $\mathcal{O}_K$. But it contains a copy of $W(k)$, and this is the best replacement. As before, $e_K = v_K(p)$ is the absolute ramification index.

::: theorem thm:lwit-mixed (Mixed characteristic with a perfect residue field) {lean="none: the proof needs the universal property of the Witt vectors, which Mathlib does not have"}
Let $K$ be a field of characteristic $0$, complete for a discrete valuation, with a perfect residue field $k$ of characteristic $p$. Let $e = e_K$.

1. There is exactly one ring homomorphism $\iota: W(k) \to \mathcal{O}_K$ such that $\iota(x)$ lies in the class $x_0$ for all $x \in W(k)$. It is injective, and $\iota(x) = \sum_{i \geq 0} [x_i^{1/p^i}]\,p^i$ with the Teichmüller representatives in $\mathcal{O}_K$.
2. Regard $W(k)$ as a subring of $\mathcal{O}_K$ by $\iota$, and let $K_0 \subseteq K$ be its field of fractions. Then $K/K_0$ is totally ramified of degree $e$. For each uniformizer $\Pi$ of $K$ we have $\mathcal{O}_K = W(k)[\Pi]$, and the minimal polynomial of $\Pi$ over $K_0$ is an Eisenstein polynomial of degree $e$ over $K_0$.
3. Conversely let $g(x)$ be an Eisenstein polynomial of degree $e \geq 1$ over the field of fractions of $W(k)$. Then $W(k)[x]/(g(x))$ is the ring of integers of a field $K$ as above, with the residue field $k$ and $e_K = e$.
:::

::: proof
*Part 1.* Let $B = \mathcal{O}_K$ and $J = \mathfrak{m}_K$. Then $p \in J$, and $B$ is the limit of the rings $B/J^n$ by @prop:lcmp-limit. We apply @thm:lwit-universal to the identity $k \to B/J$. It gives exactly one $\iota$. By @thm:lcdv-teichmuller the map $\tau$ is $a \mapsto [a]$, and @eq:lwit-lift is the formula for $\iota(x)$. Let $x \neq 0$. By @cor:lwit-dvr $x = p^mu$ with a unit $u$. Then $\iota(x) = p^m\iota(u) \neq 0$, since $\iota(u)$ is a unit and $p \neq 0$ in $K$.

*Part 2.* The field $K_0$ is complete for a discrete valuation with $\mathcal{O}_{K_0} = W(k)$ and the uniformizer $p$. We use @prop:lcdv-larger-ring for $W(k)$ and $B = \mathcal{O}_K$. There $p$ is not a zero divisor, and $\bigcap p^nB = 0$. We have $\Pi^eB = pB$. The residue field $B/\Pi B = k$ has the basis $1$ over $k$. So $1, \Pi, \dots, \Pi^{e - 1}$ are a basis of $\mathcal{O}_K$ over $W(k)$. We divide by powers of $p$: the same elements are a basis of $K$ over $K_0$. The residue fields of $K$ and $K_0$ agree, so $K/K_0$ is totally ramified of degree $e$. Part 2 of @thm:lunr-eisenstein says that the minimal polynomial is an Eisenstein polynomial.

*Part 3.* Let $\Pi$ be a root of $g(x)$ in an algebraic closure of $K_0$, the field of fractions of $W(k)$. By part 1 of @thm:lunr-eisenstein the field $K = K_0(\Pi)$ is totally ramified of degree $e$ over $K_0$, and its ring of integers is $W(k)[\Pi] \cong W(k)[x]/(g(x))$. It is complete by @thm:lext-extension, and its residue field is $k$. As $p$ is a uniformizer of $K_0$, we have $v_K(p) = e$.
:::

For $e_K = 1$ part 2 says $\mathcal{O}_K = W(k)$. So for each $k$ there is exactly one such field, up to isomorphism, and it depends on $k$ as a functor. @fig:lwit-mixed shows the general case. All ramification of $K$ over $K_0$ is in the upper step, and one polynomial describes it.

::: figure fig:lwit-mixed {fig=t5-lwit-mixed width=0.85}
A field $K$ as in @thm:lwit-mixed, the field of fractions $K_0$ of $W(k)$, and $\mathbb{Q}_p$. The middle column has the rings of integers and the right column has the residue fields. The upper step is totally ramified of degree $e_K$. In the lower step $p$ stays a uniformizer and only the residue field grows. Its degree is infinite if $k/\mathbb{F}_p$ is infinite.
:::

::: example ex:lwit-mixed-fields (Four kinds of fields)
*Local fields.* Let $K$ be a local field of characteristic $0$ with $k = \mathbb{F}_q$. Then $K_0$ is the unramified extension of $\mathbb{Q}_p$ with the residue field $\mathbb{F}_q$, by @cor:lwit-unramified.

*The completion of $\mathbb{Q}_p^{ur}$.* The value group of $\mathbb{Q}_p^{ur}$ is $\mathbb{Z}$, and the residue field is $\bar{\mathbb{F}}_p$ (@thm:lunr-maximal). The completion has the same invariants by @prop:lcmp-invariants. So its ring of integers is $W(\bar{\mathbb{F}}_p)$. An element is a series $\sum [a_i]p^i$ with any $a_i \in \bar{\mathbb{F}}_p$. It lies in a finite extension $K_f$ only if all $a_i$ lie in $\mathbb{F}_{p^f}$, since the digits are unique. So $\mathbb{Q}_p^{ur}$ is not complete.

*One residue field, two fields.* The polynomials $x^2 - 3$ and $x^2 + 3$ over $\mathbb{Z}_3$ give the fields $\mathbb{Q}_3(\sqrt3)$ and $\mathbb{Q}_3(\sqrt{-3})$. Both have $k = \mathbb{F}_3$ and $e = 2$. They are not isomorphic. Otherwise the second field would contain a square root of $3$ and also one of $-1$. Then it would contain the unramified extension $\mathbb{Q}_3(\sqrt{-1})$ of degree $2$ and be equal to it, but $e = 2$. So $k$ and $e_K$ do not determine $K$ for $e_K > 1$.

*Roots of unity.* Let $p$ be odd and $K = \mathbb{Q}_p(\zeta_p)$, with the uniformizer $\Pi = \zeta_p - 1$. Here $k = \mathbb{F}_p$ and $e = p - 1$, and the Eisenstein polynomial is $\frac{(x + 1)^p - 1}x = x^{p - 1} + px^{p - 2} + \dots + p$.
:::

::: remark rem:lwit-mixed-nonperfect (A residue field that is not perfect)
Let $k = \mathbb{F}_p(s)$, and let $B$ be the completion of the localization of $\mathbb{Z}[s]$ at the prime ideal $(p)$. Then $B$ is a complete discrete valuation ring with the uniformizer $p$ and the residue field $k$. The substitution $s \mapsto s + p$ gives an automorphism of $B$. It is the identity on $k$, but it is not the identity on $B$. So the uniqueness in part 1 of the theorem is lost with $B$ in place of $W(k)$. For each residue field such a ring $B$ exists, and any two are isomorphic, but the isomorphism is in general not unique [@cohen1946].
:::

::: check chk:lwit-mixed
1. Let $K = \mathbb{Q}_2(\sqrt2, \sqrt5)$. Find $k$, $e_K$, $K_0$ and an Eisenstein polynomial as in part 2 of @thm:lwit-mixed.
2. Why is there no ring homomorphism $\mathbb{F}_p \to \mathcal{O}_K$ for $K$ of characteristic $0$?
3. Let $e_K = 1$, and let $h$ be an automorphism of $k$. How many ring automorphisms of $\mathcal{O}_K$ induce $h$ on $k$?
:::
