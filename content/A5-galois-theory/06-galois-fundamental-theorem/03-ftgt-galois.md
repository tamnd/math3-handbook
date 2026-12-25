---
title: Galois extensions
---

Chapter 4 found that a finite extension has exactly $[L : K]$ automorphisms when it is normal and separable (@prop:sepn-aut-equality). With Artin's theorem we can add two more conditions to the list, and all four turn out to say the same thing.

::: definition def:ftgt-galois-extension (Galois extension)
A finite extension $L/K$ is a **Galois extension**, or $L$ is Galois over $K$, when it is normal and separable.
:::

::: lean def:ftgt-galois-extension
:::

## Four equivalent conditions

::: theorem thm:ftgt-galois-equiv (Characterizations of Galois extensions)
Let $L/K$ be a finite extension and $G = \operatorname{Aut}(L/K)$. The following are equivalent.

- (a) $L$ is the splitting field over $K$ of a separable polynomial.
- (b) $L/K$ is normal and separable, that is, Galois.
- (c) $\lvert G\rvert = [L : K]$.
- (d) $L^G = K$.
:::

::: proof
We prove (a) ⇒ (c) ⇒ (d) ⇒ (b) ⇒ (a), the cycle of @fig:ftgt-galois-diamond.

(a) ⇒ (c). The roots of the polynomial are distinct, so @thm:splf-aut-bound gives $\lvert G\rvert = [L : K]$.

(c) ⇒ (d). Let $F = L^G$. Then $K \subseteq F$, and by @thm:ftgt-artin, $[L : F] = \lvert G\rvert = [L : K]$. By the tower law $[F : K] = 1$, so $F = K$.

(d) ⇒ (b). Let $\alpha \in L$, and let $\alpha_1 = \alpha, \alpha_2, \dots, \alpha_r$ be the distinct elements of its orbit $\{\sigma(\alpha) : \sigma \in G\}$. Put
$$ g = (x - \alpha_1)(x - \alpha_2)\cdots(x - \alpha_r) . $$
Each $\sigma \in G$ permutes the $\alpha_i$, so it permutes the factors of $g$ and fixes its coefficients. So $g \in L^G[x] = K[x]$. Since $g(\alpha) = 0$, the minimal polynomial $m_\alpha$ divides $g$. Each $\alpha_i = \sigma(\alpha)$ is a root of $m_\alpha$ by @prop:splf-roots-permuted, so $g$ divides $m_\alpha$. Both are monic, so $m_\alpha = g$. It has distinct roots, so $\alpha$ is separable, and it splits over $L$. This holds for every $\alpha \in L$, so $L/K$ is separable and normal.

(b) ⇒ (a). Write $L = K(\alpha_1, \dots, \alpha_n)$, and let $f$ be the product of the distinct polynomials among $m_{\alpha_1}, \dots, m_{\alpha_n}$. Each factor is separable, and two distinct monic irreducible polynomials have no common root, so $f$ is separable. Each factor splits over $L$ since $L/K$ is normal. The roots of $f$ include $\alpha_1, \dots, \alpha_n$, so they generate $L$ over $K$. So $L$ is a splitting field of $f$.
:::

::: lean thm:ftgt-galois-equiv
:::

::: figure fig:ftgt-galois-diamond {fig=a5-ftgt-galois-diamond width=0.95}
The four conditions of @thm:ftgt-galois-equiv and the cycle of implications in its proof. Each arrow uses one earlier result. The bound on automorphisms gives (a) ⇒ (c), and Artin's theorem gives (c) ⇒ (d). A product over an orbit gives (d) ⇒ (b), and the product of minimal polynomials gives (b) ⇒ (a).
:::

Each condition has its use. Condition (a) is how Galois extensions are built: take a polynomial with distinct roots and adjoin them. Condition (c) is a count, and the easiest to check in examples. Condition (d) says that an element fixed by every automorphism lies in $K$, which is how one proves that a number is rational. In characteristic 0 every extension is separable, so there "Galois" means "normal".

The proof of (d) ⇒ (b) gives more than the theorem states, and we use it often.

::: proposition prop:ftgt-orbit-minpoly (Minimal polynomials from orbits)
Let $L/K$ be Galois with group $G$, and $\alpha \in L$. Then
$$ m_\alpha = \prod_{\beta}\,(x - \beta) , $$
where $\beta$ runs over the distinct elements $\sigma(\alpha)$, $\sigma \in G$. So the degree of $\alpha$ over $K$ is the size of its orbit, which is $[G : G_\alpha]$ for the stabilizer $G_\alpha = \{\sigma \in G : \sigma(\alpha) = \alpha\}$.
:::

::: proof
The first part is the step (d) ⇒ (b) above, since $L^G = K$. The second is the orbit-stabilizer theorem (A3, @thm:act-orbit-stabilizer).
:::

::: lean prop:ftgt-orbit-minpoly
:::

The conjugates of $\alpha$ over $K$, the roots of $m_\alpha$, are thus its images under the Galois group. For example, in $\mathbb{Q}(\sqrt 2, \sqrt 3)$ the orbit of $\sqrt 2 + \sqrt 3$ under $V_4$ is $\{\pm\sqrt 2 \pm \sqrt 3\}$, four elements, and the product of the four factors is $x^4 - 10x^2 + 1$.

## Examples and nonexamples

::: example ex:ftgt-galois-examples (Which extensions are Galois)
1. The four extensions of @ex:ftgt-four-groups are Galois. Each is the splitting field of a separable polynomial: $(x^2 - 2)(x^2 - 3)$, $x^3 - 2$, $x^{p^n} - x$ and $x^7 - 1$.
2. Every extension of degree 2 in characteristic not 2 is Galois. It is $K(\sqrt d)$, the splitting field of $x^2 - d$, with the roots $\pm\sqrt d$ distinct.
3. $\mathbb{Q}(\sqrt[3]{2})/\mathbb{Q}$ is not Galois, and each condition shows it. It is not normal. Its group is trivial, of order $1 \neq 3$. The fixed field of the trivial group is all of $\mathbb{Q}(\sqrt[3]{2})$, not $\mathbb{Q}$.
4. Let $K = \mathbb{F}_p(t)$ and $L = K(\beta)$ with $\beta^p = t$, as in @ex:sepn-xp-t. Then $L/K$ is normal but not separable. Its group is trivial, and $L^G = L \neq K$.
:::

The last two examples fail in different ways: the first misses roots, and the second has too few distinct roots. The theorem says that these are the only two ways to fail.

Galois extensions behave well under going up from the base, but not under going down.

::: proposition prop:ftgt-galois-over-intermediate (Galois over an intermediate field)
Let $L/K$ be Galois and $E$ an intermediate field. Then $L/E$ is Galois, and $\operatorname{Gal}(L/E)$ is a subgroup of $\operatorname{Gal}(L/K)$ of order $[L : E]$.
:::

::: proof
By (a), $L$ is the splitting field over $K$ of a separable $f \in K[x]$. Then $L$ is also generated over $E$ by the roots of $f$, so it is the splitting field of $f$ over $E$. So $L/E$ is Galois by (a), and $\lvert\operatorname{Gal}(L/E)\rvert = [L : E]$ by (c). An automorphism that fixes $E$ fixes $K$, so $\operatorname{Gal}(L/E) \subseteq \operatorname{Gal}(L/K)$.
:::

::: lean prop:ftgt-galois-over-intermediate
:::

The field $E$ itself need not be Galois over $K$: $\mathbb{Q}(\sqrt[3]{2})$ lies in the Galois extension $\mathbb{Q}(\sqrt[3]{2}, \omega)$ of $\mathbb{Q}$. Which intermediate fields are Galois over $K$ is part 3 of the fundamental theorem.

::: pitfall pit:ftgt-not-transitive (Galois is not transitive)
If $L/E$ and $E/K$ are Galois, $L/K$ need not be. In $\mathbb{Q} \subset \mathbb{Q}(\sqrt 2) \subset \mathbb{Q}(\sqrt[4]{2})$, both steps have degree 2 and so are Galois, but $\mathbb{Q}(\sqrt[4]{2})/\mathbb{Q}$ is not normal (@ex:sepn-not-transitive). It has only two automorphisms, $\sqrt[4]{2} \mapsto \pm\sqrt[4]{2}$, and its degree is 4.
:::

Every finite separable extension $L/K$ lies in a Galois extension. Its normal closure $M$ (@def:sepn-normal-closure) is the splitting field of the product of the distinct minimal polynomials of the generators, which is separable. So $M/K$ is Galois by (a). This is how questions about a field like $\mathbb{Q}(\sqrt[3]{2})$ are answered: we pass to $\mathbb{Q}(\sqrt[3]{2}, \omega)$ and use its group.

::: check chk:ftgt-galois
1. Is $\mathbb{Q}(\sqrt 2, i)/\mathbb{Q}$ Galois? Give a polynomial whose splitting field it is.
2. Use condition (d) and the automorphism $\sigma \colon \sqrt 2 \mapsto -\sqrt 2$, $\sqrt 3 \mapsto \sqrt 3$ to show that $\sqrt 2 + \sqrt 3 + \sqrt 6$ is not rational.
3. Find the minimal polynomial of $\omega\theta$ over $\mathbb{Q}$ from its orbit under $S_3$, where $\theta = \sqrt[3]{2}$.
:::
