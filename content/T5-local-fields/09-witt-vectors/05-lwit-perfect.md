---
title: Perfect rings
---

A ring $A$ of characteristic $p$ is *perfect* if the Frobenius map $a \mapsto a^p$ is bijective on $A$. Then each $a \in A$ has exactly one $p^n$-th root in $A$, written $a^{1/p^n}$. Perfect fields of characteristic $p$ are perfect in this sense. So is the ring of all polynomials over $\mathbb{F}_p$ in $t$, $t^{1/p}$, $t^{1/p^2}, \ldots$ For such rings $W(A)$ is a ring that we know well.

::: theorem thm:lwit-perfect (Witt vectors of a perfect ring) {lean="none: Mathlib has the Witt vectors of a perfect field as a discrete valuation ring, but not the case of a perfect ring"}
Let $A$ be a perfect ring of characteristic $p$.

1. $p$ is not a zero divisor in $W(A)$.
2. $p^nW(A) = V^nW(A)$ for all $n \geq 0$. So $W(A)/p^nW(A) \cong W_n(A)$ for $n \geq 1$, and $W(A)/pW(A) \cong A$ by $x \mapsto x_0$.
3. The map $W(A) \to \varprojlim W(A)/p^nW(A)$ is bijective.
4. For each $x \in W(A)$ and each $n \geq 1$
$$ x \equiv \sum_{i = 0}^{n - 1} [x_i^{1/p^i}]\,p^i \pmod{p^nW(A)} . $$ {#eq:lwit-teichmuller-series}
:::

::: proof
By @eq:lwit-times-p $px = 0$ means $x_i^p = 0$ for all $i$, and then $x_i = 0$, since the Frobenius map is injective. This is part 1. By part 5 of @prop:lwit-frobenius $p^nx = V^nF^n(x)$. The map $F^n$ is bijective on $W(A)$, because it raises each component to the power $p^n$. So $p^nW(A) = V^nW(A)$, and @eq:lwit-ideals gives part 2. By part 2 the limit in part 3 is the limit of the rings $W_n(A)$, and this is $W(A)$.

For part 4 let $b = x_i^{1/p^i}$. Then $V^i[x_i] = V^iF^i([b]) = p^i[b]$, and @eq:lwit-expansion gives the claim.
:::

In the limit $x = \sum_{i \geq 0} [x_i^{1/p^i}]p^i$. These are the coordinates of @eq:lwit-coordinates. The three properties of $W(A)$ get a name.

::: definition def:lwit-strict (Strict p-ring) {lean="none: this library has no strict p-rings yet"}
A ring $B$ is a **strict p-ring** if $p$ is not a zero divisor in $B$, the map $B \to \varprojlim B/p^nB$ is bijective, and $B/pB$ is a perfect ring of characteristic $p$.
:::

So $W(A)$ is a strict $p$-ring for each perfect ring $A$ of characteristic $p$. We will show that there are no others, and that maps lift. For later use we allow a target ring with a more general filtration.

::: theorem thm:lwit-universal (Maps lift to Witt vectors) {lean="none: Mathlib has no universal property of the Witt vectors of a perfect ring"}
Let $A$ be a perfect ring of characteristic $p$. Let $B$ be a ring with an ideal $J$ such that $p \in J$ and the map $B \to \varprojlim B/J^n$ is bijective. Let $h: A \to B/J$ be a ring homomorphism.

1. There is exactly one ring homomorphism $H: W(A) \to B$ such that $H(x)$ lies in the class $h(x_0)$ modulo $J$ for all $x \in W(A)$.
2. There is exactly one multiplicative map $\tau: A \to B$ such that $\tau(a)$ lies in the class $h(a)$ for all $a \in A$. We have $\tau(a) = H([a])$, and
$$ H(x) \equiv \sum_{i = 0}^{n} \tau(x_i^{1/p^i})\,p^i \pmod{J^{n + 1}} \qquad \text{for all } n \geq 0 . $$ {#eq:lwit-lift}
3. If $J = pB$, $B$ is a strict $p$-ring and $h$ is an isomorphism, then $H$ is an isomorphism.
:::

::: proof
The plan is this. First we construct $\tau$ as in Chapter 4. Then we show that @eq:lwit-lift defines a homomorphism modulo $J^{n + 1}$, because it is a value of the $n$-th ghost component. The limit is $H$.

*The map $\tau$.* Let $a \in A$. For each $n$ choose $b_n \in B$ in the class $h(a^{1/p^n})$. Then $b_{n + 1}^p \equiv b_n$ modulo $J$, and by @lem:lwit-congruence $b_{n + 1}^{p^{n + 1}} \equiv b_n^{p^n}$ modulo $J^{n + 1}$. As $B$ is the limit of the $B/J^n$, there is exactly one $\tau(a) \in B$ with
$$ \tau(a) \equiv b_n^{p^n} \pmod{J^{n + 1}} \qquad \text{for all } n \geq 0 . $$ {#eq:lwit-tau}
By @lem:lwit-congruence it does not depend on the choice of the $b_n$. For $n = 0$ we see that $\tau(a)$ lies in the class $h(a)$. The product of choices for $a$ and $a'$ is a choice for $aa'$, so $\tau$ is multiplicative. If $\tau'$ is another multiplicative map with this property, then $\tau'(a) = \tau'(a^{1/p^n})^{p^n}$, and $\tau'(a^{1/p^n})$ is a possible $b_n$. So $\tau' = \tau$.

*The homomorphism modulo $J^{n + 1}$.* The map $w_n: W(B) \to B$ is a ring homomorphism. If we change the components $y_i$ of $y \in W(B)$ by elements of $J$, then $y_i^{p^{n - i}}$ changes by an element of $J^{n - i + 1}$, and $p^iy_i^{p^{n - i}}$ by an element of $J^{n + 1}$. So the class of $w_n(y)$ in $B/J^{n + 1}$ depends only on the image of $y$ in $W(B/J)$. The map $W(B) \to W(B/J)$ is a surjective homomorphism. Hence $w_n$ gives a ring homomorphism $\omega_n: W(B/J) \to B/J^{n + 1}$. Let
$$ H_n = \omega_n \circ W(h) \circ F^{-n} : \; W(A) \to W(A) \to W(B/J) \to B/J^{n + 1} . $$
It is a ring homomorphism. The vector $F^{-n}(x)$ has the components $x_i^{1/p^n}$, and $\tau(x_i^{1/p^n})$ is a lift of $h(x_i^{1/p^n})$ to $B$. So $H_n(x)$ is the class of
$$ \sum_{i = 0}^{n} p^i\,\tau(x_i^{1/p^n})^{p^{n - i}} = \sum_{i = 0}^{n} p^i\,\tau(x_i^{1/p^i}) . $$

*The limit.* The term with $i = n$ lies in $J^n$. So $H_n(x)$ and $H_{n - 1}(x)$ have the same image in $B/J^n$. Therefore the $H_n$ define a ring homomorphism $H: W(A) \to \varprojlim B/J^n = B$ with @eq:lwit-lift. For $n = 0$ we get that $H(x)$ is in the class $h(x_0)$, and for $x = [a]$ we get $H([a]) = \tau(a)$.

*Uniqueness.* Let $H'$ be a homomorphism as in part 1. The map $a \mapsto H'([a])$ is multiplicative and lifts $h$, so it is $\tau$. By @eq:lwit-teichmuller-series $H'(x) \equiv \sum_{i \leq n} \tau(x_i^{1/p^i})p^i$ modulo $p^{n + 1}B \subseteq J^{n + 1}$ for all $n$. So $H' = H$.

*Part 3.* Let $x \neq 0$. By part 2 of @thm:lwit-perfect $x = p^my$ with $y_0 \neq 0$. Then $H(y) \notin pB$, since $h(y_0) \neq 0$. In particular $H(y) \neq 0$, and $H(x) = p^mH(y) \neq 0$ since $p$ is not a zero divisor in $B$. So $H$ is injective. Let $b \in B$. Since $h$ is surjective, there is $x^{(0)} \in W(A)$ with $b - H(x^{(0)}) = pb_1$, then $x^{(1)}$ with $b_1 - H(x^{(1)}) = pb_2$, and so on. By part 3 of @thm:lwit-perfect there is $x \in W(A)$ with $x \equiv \sum_{i \leq n} p^ix^{(i)}$ modulo $p^{n + 1}$ for all $n$. Then $H(x) \equiv b$ modulo $p^{n + 1}B$ for all $n$, and $H(x) = b$.
:::

The theorem has two uses. For $B = W(A')$ with a perfect ring $A'$ it says that each homomorphism $A \to A'$ has exactly one lift $W(A) \to W(A')$, and this is $W(h)$. @fig:lwit-perfect shows the square. For a strict $p$-ring $B$ it says that $B \cong W(B/pB)$. In particular $W(A)$ is the only strict $p$-ring with the residue ring $A$, up to exactly one isomorphism that induces the identity on $A$.

::: figure fig:lwit-perfect {fig=t5-lwit-perfect width=0.8}
A homomorphism $h$ of perfect rings of characteristic $p$ and its lift $H = W(h)$. The vertical maps are the reductions modulo $p$, $x \mapsto x_0$. The dashed arrow is the only ring homomorphism that makes the square commute.
:::

::: corollary cor:lwit-unramified (Finite fields) {lean="none: this library has only the prime field, not the other finite fields"}
1. $W(\mathbb{F}_p) \cong \mathbb{Z}_p$ and $W_n(\mathbb{F}_p) \cong \mathbb{Z}/p^n$.
2. Let $q = p^f$, and let $K_f$ be the unramified extension of $\mathbb{Q}_p$ of degree $f$. Then $W(\mathbb{F}_q) \cong \mathcal{O}_{K_f}$. The isomorphism maps $[a]$ to the Teichmüller representative of $a$, and $F$ to the generator $\varphi$ of $\operatorname{Gal}(K_f/\mathbb{Q}_p)$ in @cor:lunr-each-degree.
:::

::: proof
The ring $\mathcal{O}_{K_f}$ is complete, $p$ is a uniformizer and not zero, and the residue field $\mathbb{F}_q$ is perfect. So it is a strict $p$-ring, and part 3 of the theorem gives $W(\mathbb{F}_q) \cong \mathcal{O}_{K_f}$. The map $\tau$ is $a \mapsto [a]$ by the uniqueness in @thm:lcdv-teichmuller. Both $F$ and $\varphi$ lift the map $a \mapsto a^p$ of $\mathbb{F}_q$, so they agree by part 1. For $f = 1$ this is the first statement, and we reduce modulo $p^n$.
:::

::: example ex:lwit-components-of-two (Components and digits)
By @ex:lcdv-digits-of-two the number $2 \in \mathbb{Z}_5$ has the Teichmüller digits $2, 4, 3, 0, \ldots$ In $\mathbb{F}_5$ we have $a^{1/5^i} = a$. So $2 = (2, 4, 3, 0, \ldots)$ in $W(\mathbb{F}_5)$.

Over $\mathbb{F}_4$ digits and components are different. By @ex:lwit-first-carries the element $1 + \omega \in \mathbb{Z}_2[\omega]$ has the digits $a_0 = \omega^2$ and $a_1 = \omega^2$. Its components are $x_0 = \omega^2$ and $x_1 = a_1^2 = \omega$. The polynomial $S_1$ gives the same: for $(1, 0) + (\omega, 0)$ it is $-1 \cdot \omega = \omega$.
:::

::: corollary cor:lwit-dvr (Perfect fields) {lean="none: this library has not stated the completeness, the residue field and the uniqueness yet"}
Let $k$ be a perfect field of characteristic $p$. Then $W(k)$ is a complete [[discrete-valuation-ring|discrete valuation ring]] of characteristic $0$ with the uniformizer $p$ and the residue field $k$. Each other such ring $B$ is isomorphic to $W(k)$ by exactly one isomorphism that induces the identity on $k$.
:::

::: proof
Let $x \in W(k)$ with $x_0 \neq 0$. There is $y$ with $y_0 = x_0^{-1}$, and then $xy = 1 - pz$ for some $z$. The series $\sum p^iz^i$ converges by part 3 of @thm:lwit-perfect, and it is the inverse of $1 - pz$. So $x$ is a unit. Each nonzero element is $p^mx$ with such an $x$. Therefore $W(k)$ is a domain in which each nonzero element is a unit times a power of $p$, and $p$ is not a unit. This is a discrete valuation ring, and it is complete. As $p$ is not a zero divisor, the characteristic is $0$. Such a ring $B$ is a strict $p$-ring with $B/pB = k$, and @thm:lwit-universal applies.
:::

::: pitfall pit:lwit-nonperfect (Do not forget "perfect")
Let $k = \mathbb{F}_p(s)$. The element $V([s])$ is not in $pW(k)$, because by @eq:lwit-times-p the component $x_1$ of an element of $pW(k)$ is a $p$-th power. So $W(k)/pW(k)$ is not $k$, and $p$ does not generate the kernel $VW(k)$ of $W(k) \to k$. The ring $W(k)$ is not a discrete valuation ring. It is not even Noetherian (@exr:lwit-not-noetherian). A complete discrete valuation ring with the uniformizer $p$ and the residue field $k$ does exist [@cohen1946], but it is not $W(k)$.
:::

::: check chk:lwit-perfect
1. Which of these rings are perfect: $\mathbb{F}_9$, $\mathbb{F}_p[t]$, $\mathbb{F}_p \times \mathbb{F}_p$, $\mathbb{F}_p[t]/(t^2)$?
2. Describe $W(\mathbb{F}_p \times \mathbb{F}_p)$.
3. How many ring homomorphisms $W(\mathbb{F}_4) \to W(\mathbb{F}_{16})$ are there?
:::
