---
title: Unramified extensions
---

::: definition def:lunr-unramified (Unramified extension)
A finite extension $L/K$ is an **unramified extension** if $e(L/K) = 1$ and the residue extension $\ell/k$ is separable. An algebraic extension of $K$ is unramified if each finite extension of $K$ in it is unramified.
:::

::: lean def:lunr-unramified
:::

If $k$ is perfect, for example finite, then the second condition holds always. By @thm:lext-ef a finite extension of degree $n$ with a separable residue extension is unramified exactly if $f = n$.

Such an extension is easy to construct. Take a separable irreducible polynomial over $k$ and lift its coefficients to $\mathcal{O}_K$ in any way. The surprise is that the choice of the lift has no influence on the field.

::: theorem thm:lunr-unramified (Unramified extensions and residue fields) {lean="none: Mathlib has unramified algebras, but not the lift of a residue extension to an unramified extension"}
Let $K$ be complete with a discrete valuation and the residue field $k$.

1. For each finite separable extension $\ell/k$ there is an unramified extension $L/K$ whose residue field is isomorphic to $\ell$ over $k$.
2. Let $L/K$ be a finite unramified extension with the residue field $\ell = k(\alpha)$, and let $a \in \mathcal{O}_L$ be any element of the class $\alpha$. Then $L = K(a)$ and $\mathcal{O}_L = \mathcal{O}_K[a]$.
3. Let $L/K$ be finite and unramified, and let $M \subseteq \bar K$ be any algebraic extension of $K$ with the residue field $m$. Each homomorphism $L \to M$ over $K$ gives a homomorphism $\ell \to m$ over $k$. This map
$$ \operatorname{Hom}_K(L, M) \to \operatorname{Hom}_k(\ell, m) $$ {#eq:lunr-reduction}
is a bijection.
:::

::: proof
*Part 1.* By the primitive element theorem (@thm:sepn-primitive-element) $\ell = k(\alpha)$. Let $h \in k[x]$ be the minimal polynomial of $\alpha$, of degree $n$. Let $g \in \mathcal{O}_K[x]$ be monic of degree $n$ with $\bar g = h$. Take a root $a$ of $g(x)$ in $\bar K$ and $L = K(a)$. Then $a$ is integral over $\mathcal{O}_K$, so $a \in \mathcal{O}_L$, and its class is a root of $h(x)$. So the residue field of $L$ contains a copy of $\ell$, and $f(L/K) \geq n$. But $f(L/K) \leq [L : K] \leq n$. Hence $[L : K] = f(L/K) = n$, the residue field is this copy, and $e(L/K) = 1$.

*Part 2.* Let $n = [L : K] = [\ell : k]$. The classes of $1, a, \dots, a^{n - 1}$ are a basis of $\ell$ over $k$, and $\pi$ is a uniformizer of $L$. By @thm:lext-ef these elements are a basis of $\mathcal{O}_L$ over $\mathcal{O}_K$, and of $L$ over $K$.

*Part 3.* Let $a$ be as in part 2, with the minimal polynomial $g(x)$ over $K$. It has degree $n$ and coefficients in $\mathcal{O}_K$. Since $\bar g(\alpha) = 0$ and $\alpha$ has degree $n$ over $k$, the reduction $\bar g(x)$ is the minimal polynomial of $\alpha$. It is separable.

A homomorphism $\sigma \colon L \to M$ over $K$ is given by a root $b = \sigma(a)$ of $g(x)$ in $M$. It keeps the absolute value, so it maps $\mathcal{O}_L$ to $\mathcal{O}_M$ and $\mathfrak{m}_L$ to $\mathfrak{m}_M$. The homomorphism $\bar\sigma$ of residue fields is given by the root $\bar\sigma(\alpha) = \bar b$ of $\bar g(x)$ in $m$. So we have to show that each root $\beta \in m$ of $\bar g(x)$ is the class of exactly one root of $g(x)$ in $M$. Let $b_0 \in \mathcal{O}_M$ be in the class $\beta$. The field $K(b_0)$ is finite over $K$, so it is complete. Since $\beta$ is a simple root, $\lvert g(b_0) \rvert < 1 = \lvert g'(b_0) \rvert$. By @prop:lhen-newton there is a root of $g(x)$ in $K(b_0)$ in the class $\beta$. Two different roots in the same class would give a double root of $\bar g(x)$, since $\bar g(x)$ is the product of the $x - \bar b$ over all roots $b \in \bar K$. This is impossible.
:::

The theorem says that the unramified extensions of $K$ and the separable extensions of $k$ are the same, with all their homomorphisms. Here are the consequences that we use most.

::: corollary cor:lunr-galois (Uniqueness and automorphisms) {lean="none: the proof needs the correspondence between unramified extensions and residue extensions, which Mathlib does not have"}
Let $L$ and $L'$ be finite unramified extensions of $K$ with the residue fields $\ell$ and $\ell'$.

1. $L$ and $L'$ are isomorphic over $K$ if and only if $\ell$ and $\ell'$ are isomorphic over $k$.
2. $L/K$ is separable.
3. $L/K$ is Galois if and only if $\ell/k$ is Galois. In this case the reduction is an isomorphism $\operatorname{Gal}(L/K) \to \operatorname{Gal}(\ell/k)$.
:::

::: proof
1. The bijections @eq:lunr-reduction respect composition, and they map the identity to the identity. So they map inverse isomorphisms to inverse isomorphisms, in both directions.
2. In part 3 of the theorem $\bar g(x)$ is separable, so $g(x)$ is separable, and $L = K(a)$.
3. The number of automorphisms of $L$ over $K$ is the number of automorphisms of $\ell$ over $k$, by part 3 of the theorem with $M = L$. Both extensions have the same degree $n$ and are separable, and each is Galois if and only if this number is $n$. The reduction respects composition, so it is an isomorphism of groups.
:::

::: example ex:lunr-two-roots (Two names of one field)
The numbers $3$ and $5$ are not squares modulo $7$. So $\mathbb{Q}_7(\sqrt3)$ and $\mathbb{Q}_7(\sqrt5)$ are unramified of degree $2$, and both have the residue field $\mathbb{F}_{49}$. By the corollary they are isomorphic, and as subfields of $\bar{\mathbb{Q}}_7$ they are equal, because they are Galois. We can see this directly. The quotient $\frac53 \equiv 4 \pmod 7$ is a square modulo $7$, so $\frac53 = c^2$ with $c \in \mathbb{Z}_7$, and $\sqrt5 = \pm c\sqrt3$.
:::

::: example ex:lunr-laurent (Power series)
Let $K = k((t))$ for any field $k$, and let $\ell/k$ be a finite separable extension. The field $\ell((t))$ has the residue field $\ell$ and the uniformizer $t$, and its degree over $K$ is $[\ell : k]$: a basis of $\ell$ over $k$ is a basis of $\ell((t))$ over $k((t))$. So this is the unramified extension with the residue field $\ell$. For $k = \mathbb{Q}$ each number field $\ell$ gives one. For $k = \mathbb{C}$ there is no unramified extension except $K$.
:::

::: pitfall pit:lunr-inseparable (An index $e = 1$ is not enough)
Let $k = \mathbb{F}_2(s)$ and $K = k((t))$. The fields $K(\sqrt s)$ and $K(\sqrt{s + t})$ have the degree $2$ over $K$, $e = 1$, and the same residue field $\ell = k(\sqrt s)$. They are not isomorphic: $K(\sqrt s) = \ell((t))$, and all exponents of $t$ in a square in $\ell((t))$ are even, so $s + t$ is not a square there. The residue extension is not separable, and there the lift matters. This is why the definition asks for a separable extension $\ell/k$.
:::

::: check chk:lunr-unramified
1. Let $g(x) = x^3 + x + 1 + 2h(x)$ with $h \in \mathbb{Z}_2[x]$ of degree at most $2$. Show that all these polynomials give the same extension of $\mathbb{Q}_2$. What are its degree and its ring of integers?
2. Which step of the proof of part 3 uses that $\ell/k$ is separable?
3. Is $\mathbb{Q}_7(\sqrt[3]2)/\mathbb{Q}_7$ unramified? Is it Galois?
:::
