---
title: Central extensions
---

A central extension puts a central space under a Lie algebra. A linear section turns its bracket into a 2-cocycle, and the classes of 2-cocycles count the extensions.

In this section $L$ is a complex Lie algebra and $Z$ is a complex vector space. Neither needs finite dimension.

::: definition def:afla-central-extension (Central extension, 2-cocycle) {lean="none: planned for Math3/A20/Ch05Loop.lean, which is not written yet"}
1. A **central extension of a Lie algebra** $L$ by $Z$ is a Lie algebra $E$ with a surjective homomorphism $\pi\colon E \to L$ and an injective linear map $\iota\colon Z \to E$ with $\iota(Z) = \ker \pi$ and $[\iota(Z), E] = 0$.
2. Two central extensions $(E, \pi, \iota)$ and $(E', \pi', \iota')$ of $L$ by $Z$ are *equivalent* when there is a homomorphism $\varphi\colon E \to E'$ with $\pi' \varphi = \pi$ and $\varphi \iota = \iota'$.
3. A **2-cocycle** of $L$ with values in $Z$ is a bilinear map $\omega\colon L \times L \to Z$ with $\omega(x, x) = 0$ for all $x$ and
$$ \omega([x, y], z) + \omega([y, z], x) + \omega([z, x], y) = 0 \qquad (x, y, z \in L) . $$ {#eq:afla-cocycle}
4. A *coboundary* is a 2-cocycle of the form $\omega(x, y) = \mu([x, y])$ with $\mu\colon L \to Z$ linear. The quotient of the space of 2-cocycles by the coboundaries is $H^2(L, Z)$.
5. For a 2-cocycle $\omega$, the space $L \oplus_\omega Z$ is $L \oplus Z$ with $[(x, a), (y, b)] = ([x, y], \omega(x, y))$.
:::

A coboundary satisfies @eq:afla-cocycle because of the Jacobi identity in $L$. A 2-cocycle is alternating, so $\omega(y, x) = -\omega(x, y)$. The name "2-cocycle" and the symbol $H^2$ come from the cohomology of Lie algebras, which this chapter does not need.

::: proposition prop:afla-extensions (Extensions and cocycles) {lean="none: planned for Math3/A20/Ch05Loop.lean, which is not written yet; Mathlib has LieAlgebra.Extension.ofTwoCocycle"}
1. For each 2-cocycle $\omega$, the space $L \oplus_\omega Z$ is a Lie algebra, and with $\pi(x, a) = x$ and $\iota(a) = (0, a)$ it is a central extension of $L$ by $Z$.
2. Each central extension of $L$ by $Z$ is equivalent to $L \oplus_\omega Z$ for some 2-cocycle $\omega$.
3. Each equivalence $L \oplus_\omega Z \to L \oplus_{\omega'} Z$ has the form $(x, a) \mapsto (x, a - \mu(x))$ with $\mu$ linear, and it exists exactly when $\omega' = \omega - \mu \circ [\cdot, \cdot]$.

So each equivalence is bijective, and $\omega \mapsto L \oplus_\omega Z$ gives a bijection from $H^2(L, Z)$ onto the classes of central extensions of $L$ by $Z$.
:::

::: proof
*Part 1.* The bracket is bilinear, and $[(x, a), (x, a)] = (0, \omega(x, x)) = 0$. The bracket of $[(x, a), (y, b)]$ with $(z, c)$ is $([[x, y], z], \omega([x, y], z))$. The sum over the cyclic orders of $x, y, z$ has the first entry $0$ by the Jacobi identity in $L$, and the second entry $0$ by @eq:afla-cocycle. The map $\pi$ is a surjective homomorphism with the kernel $\iota(Z)$, and $[(0, a), (y, b)] = (0, \omega(0, y)) = 0$.

*Part 2.* Let $(E, \pi, \iota)$ be a central extension. Since $\pi$ is onto, there is a linear map $s\colon L \to E$ with $\pi s = \mathrm{id}$: choose a complement of $\ker \pi$. Then $E = s(L) \oplus \iota(Z)$. The element $[sx, sy] - s[x, y]$ lies in $\ker \pi$, so it is $\iota(\omega(x, y))$ for exactly one $\omega(x, y) \in Z$, and $\omega$ is bilinear. Let $\Phi(x, a) = sx + \iota(a)$, a linear bijection from $L \oplus Z$ onto $E$. Since $\iota(Z)$ is central,
$$ [\Phi(x, a), \Phi(y, b)] = [sx, sy] = s[x, y] + \iota(\omega(x, y)) = \Phi([x, y], \omega(x, y)) . $$
So $\Phi$ carries the bracket of part 5 of the definition to the bracket of $E$. Hence that bracket satisfies the Jacobi identity and is alternating. As in part 1, this means $\omega(x, x) = 0$ and @eq:afla-cocycle, so $\omega$ is a 2-cocycle. Also $\pi \Phi(x, a) = x$ and $\Phi(0, a) = \iota(a)$, so $\Phi$ is an equivalence.

*Part 3.* Let $\varphi$ be an equivalence. Then $\varphi(0, a) = (0, a)$, and $\varphi(x, 0) = (x, -\mu(x))$ for a linear map $\mu$, since $\pi'\varphi(x, 0) = x$. So $\varphi(x, a) = (x, a - \mu(x))$, which is bijective. It is a homomorphism exactly when
$$ ([x, y], \omega(x, y) - \mu([x, y])) = [(x, -\mu(x)), (y, -\mu(y))] = ([x, y], \omega'(x, y)) $$
for all $x, y$, that is, when $\omega' = \omega - \mu \circ [\cdot, \cdot]$.

For the last claim, an equivalence from $E$ to $E'$ becomes, after the maps $\Phi$ of part 2, an equivalence $L \oplus_\omega Z \to L \oplus_{\omega'} Z$, so it is bijective. By part 3 the class of $L \oplus_\omega Z$ depends only on the class of $\omega$ in $H^2(L, Z)$, and different classes give different classes of extensions. By part 2 each extension is reached.
:::

The cocycle $\omega$ of part 2 depends on the section $s$. Another section is $s' = s + \iota\mu$ with $\mu\colon L \to Z$ linear, and it changes $\omega$ by the coboundary $\mu \circ [\cdot, \cdot]$. @fig:afla-extension draws two sections for $L = Z = \mathbb{C}$.

::: figure fig:afla-extension {fig=a20-afla-extension width=0.6}
The central extension $L \oplus Z$ of $L = \mathbb{C}$ by $Z = \mathbb{C}$, drawn as a plane; $\pi$ is the projection to the horizontal axis. Each vertical line is a fibre $\pi^{-1}(x)$, a copy of $Z$. The section $s$ is the horizontal axis, and the section $s'$ differs from it by $\mu(x) = x/2$.
:::

::: example ex:afla-heisenberg (The Heisenberg algebra)
Let $L = \mathbb{C}x \oplus \mathbb{C}y$ be abelian and $Z = \mathbb{C}$. All brackets in $L$ are $0$, so every alternating bilinear map is a 2-cocycle, and the only coboundary is $0$. The alternating maps on $\mathbb{C}^2$ are the multiples of $\omega(x, y) = 1$, so $H^2(L, \mathbb{C}) \cong \mathbb{C}$. For $\omega$ the algebra $L \oplus_\omega \mathbb{C}$ has the basis $x, y, z = (0, 1)$ and the bracket $[x, y] = z$: it is the [[heisenberg-lie-algebra|Heisenberg algebra]] of @def:lalg-heisenberg. The class $0$ gives the abelian algebra $\mathbb{C}^3$. The cocycles $\omega$ and $2\omega$ give extensions that are not equivalent, but $x \mapsto 2x$ is an isomorphism of the two Lie algebras. So equivalence is finer than isomorphism.
:::

## Universal central extensions

A Lie algebra $E$ is *perfect* when $[E, E] = E$. For example, a [[simple-lie-algebra|simple Lie algebra]] is perfect, since $[E, E]$ is an ideal, and it is not $0$ because $E$ is not abelian.

::: definition def:afla-universal (Universal central extension) {lean="none: planned for Math3/A20/Ch05Loop.lean, which is not written yet"}
A central extension $(E, \pi, \iota)$ of $L$ is *universal* when for each central extension $(E', \pi', \iota')$ of $L$, by any complex vector space, there is exactly one homomorphism $\varphi\colon E \to E'$ with $\pi' \varphi = \pi$.
:::

::: lemma lem:afla-perfect (Maps out of a perfect algebra) {lean="none: planned for Math3/A20/Ch05Loop.lean, which is not written yet"}
Let $E$ be a perfect Lie algebra, let $(E', \pi', \iota')$ be a central extension of $L$, and let $\varphi_1, \varphi_2\colon E \to E'$ be homomorphisms with $\pi' \varphi_1 = \pi' \varphi_2$. Then $\varphi_1 = \varphi_2$.
:::

::: proof
The map $\tau = \varphi_1 - \varphi_2$ takes values in $\ker \pi'$, which is central in $E'$. For $x, y \in E$,
$$ \varphi_1([x, y]) = [\varphi_2 x + \tau x, \varphi_2 y + \tau y] = [\varphi_2 x, \varphi_2 y] = \varphi_2([x, y]) . $$
The brackets span $E$, so $\varphi_1 = \varphi_2$.
:::

So for a perfect $E$, only the existence of $\varphi$ is in question. Two universal central extensions $E_1, E_2$ of $L$ are isomorphic. Indeed, the maps $\varphi_{12}\colon E_1 \to E_2$ and $\varphi_{21}\colon E_2 \to E_1$ exist, and $\varphi_{21} \varphi_{12}$ and $\mathrm{id}$ are two maps $E_1 \to E_1$ over $L$, so they are equal by uniqueness. In the same way $\varphi_{12} \varphi_{21} = \mathrm{id}$.

::: check chk:afla-extensions

1. Show that a coboundary $\mu \circ [\cdot, \cdot]$ satisfies @eq:afla-cocycle.
2. Let $L$ be abelian of dimension $3$. Find the dimension of $H^2(L, \mathbb{C})$.
:::
