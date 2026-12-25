---
title: Algebraic and transcendental elements
---

The number $\sqrt[3]{2}$ is a root of $x^3 - 2$, and the field $\mathbb{Q}(\sqrt[3]{2})$ has the basis $1, \sqrt[3]{2}, \sqrt[3]{4}$ of three elements. The number $\pi$ is a root of no nonzero rational polynomial, and $\mathbb{Q}(\pi)$ has infinite degree. This section shows that these are the only two cases, and that in the first case one polynomial controls the whole field.

## The evaluation map

Let $L/K$ be an extension and $\alpha \in L$. The evaluation map
$$ \operatorname{ev}_\alpha \colon K[x] \to L, \qquad f \mapsto f(\alpha), $$
is a ring homomorphism, and its image is the ring $K[\alpha]$ of @sec:fext-adjoin. Its kernel is the ideal of the polynomials that vanish at $\alpha$. The ring $K[x]$ is a principal ideal domain (A4, @cor:ufd-polynomial-field), so the kernel is $(0)$ or $(m)$ for a polynomial $m$ of degree at least 1, which we may take monic. @fig:fext-evaluation shows the map.

::: figure fig:fext-evaluation {fig=a5-fext-evaluation width=0.9}
The evaluation map $f \mapsto f(\alpha)$ from $K[x]$ to $L$ for an algebraic $\alpha$. The polynomials that vanish at $\alpha$ form the ideal $(m)$, shaded on the left. Each class $f + (m)$ goes to one element of the image $K(\alpha)$ on the right, so $K[x]/(m) \cong K(\alpha)$.
:::

::: definition def:fext-algebraic (Algebraic and transcendental elements)
Let $L/K$ be an extension and $\alpha \in L$. Then $\alpha$ is **algebraic** over $K$ when $f(\alpha) = 0$ for some nonzero $f \in K[x]$, and **transcendental** over $K$ otherwise.
:::

::: lean def:fext-algebraic
:::

::: definition def:fext-minimal-polynomial (Minimal polynomial of an element)
Let $\alpha$ be algebraic over $K$. The **minimal polynomial of an element** $\alpha$ over $K$ is the monic polynomial $m_\alpha$ that generates the kernel of $\operatorname{ev}_\alpha$. When the field matters we write $m_{\alpha, K}$. The **degree of an algebraic element** $\alpha$ over $K$ is $\deg m_\alpha$.
:::

::: lean def:fext-minimal-polynomial
:::

So $m_\alpha(\alpha) = 0$, and every $f \in K[x]$ with $f(\alpha) = 0$ is a multiple of $m_\alpha$. The words "algebraic" and "transcendental" always refer to a field. The complex numbers that are algebraic over $\mathbb{Q}$ are the [[algebraic-number|algebraic numbers]] of the school volumes. Every $\alpha \in K$ is algebraic over $K$, with $m_\alpha = x - \alpha$, and $\pi$ is algebraic over $\mathbb{R}$, though it is transcendental over $\mathbb{Q}$.

::: proposition prop:fext-minpoly-unique (Recognizing the minimal polynomial)
Let $\alpha$ be algebraic over $K$.

1. $m_\alpha$ is irreducible over $K$.
2. If $f \in K[x]$ is monic and irreducible and $f(\alpha) = 0$, then $f = m_\alpha$.
3. $m_\alpha$ is the monic polynomial of least degree with $\alpha$ as a root.
:::

::: proof
1. Suppose that $m_\alpha = gh$ with $g$ and $h$ of smaller degree. Then $g(\alpha)h(\alpha) = 0$ in the field $L$, so $g(\alpha) = 0$ or $h(\alpha) = 0$. Then $m_\alpha$ divides $g$ or $h$, which have smaller degree and are not zero. This is impossible.
2. $f$ lies in the kernel, so $m_\alpha$ divides $f$. Since $f$ is irreducible and $m_\alpha$ is not a constant, $f = c\,m_\alpha$ with $c \in K$, and $c = 1$ since both are monic.
3. Every nonzero polynomial with the root $\alpha$ is a multiple of $m_\alpha$, so it has degree at least $\deg m_\alpha$.
:::

::: lean prop:fext-minpoly-unique
:::

Part 2 is the usual way to find a minimal polynomial: guess a monic polynomial with the root $\alpha$, and prove that it is irreducible.

::: example ex:fext-cbrt2-degree (The cube root of 2)
The polynomial $x^3 - 2$ is irreducible over $\mathbb{Q}$ by the Eisenstein criterion at $p = 2$ (A4, @thm:irrt-eisenstein). It is monic with the root $\sqrt[3]{2}$, so it is the minimal polynomial of $\sqrt[3]{2}$ over $\mathbb{Q}$, and $\sqrt[3]{2}$ has degree 3. In the same way $x^n - 2$ is irreducible for every $n \geq 1$, so $\sqrt[n]{2}$ has degree $n$ over $\mathbb{Q}$.
:::

::: example ex:fext-minpoly-examples (More minimal polynomials)
1. The minimal polynomial of $i$ over $\mathbb{Q}$ is $x^2 + 1$, and over $\mathbb{C}$ it is $x - i$. The same element has different minimal polynomials over different fields.
2. The minimal polynomial of $\omega = e^{2\pi i/3}$ over $\mathbb{Q}$ is $x^2 + x + 1$: it has the root $\omega$, and it has no rational root, so it is irreducible, since it has degree 2.
3. The minimal polynomial of $\sqrt 2 + \sqrt 3$ over $\mathbb{Q}$ is $x^4 - 10x^2 + 1$. Squaring $\theta - \sqrt 2 = \sqrt 3$ gives $\theta^2 - 2\sqrt 2\theta - 1 = 0$, and squaring $\theta^2 - 1 = 2\sqrt 2\theta$ gives $\theta^4 - 10\theta^2 + 1 = 0$. @exr:fext-sqrt23-minpoly proves that this polynomial is irreducible.
4. The class $\alpha$ of $x$ in $\mathbb{F}_4$ has minimal polynomial $x^2 + x + 1$ over $\mathbb{F}_2$.
:::

## The structure of K(α)

::: theorem thm:fext-simple-structure (The structure of a simple algebraic extension)
Let $L/K$ be an extension, and let $\alpha \in L$ be algebraic over $K$ with minimal polynomial $m$ of degree $n$. Then:

1. $K[\alpha] = K(\alpha)$;
2. the map $K[x]/(m) \to K(\alpha)$, $f + (m) \mapsto f(\alpha)$, is an isomorphism of fields;
3. the elements $1, \alpha, \dots, \alpha^{n-1}$ form a basis of $K(\alpha)$ over $K$.
:::

::: proof
The map $\operatorname{ev}_\alpha$ has the kernel $(m)$ and the image $K[\alpha]$. By the first isomorphism theorem for rings (A4, @thm:rquo-first-isomorphism), it gives an isomorphism $K[x]/(m) \to K[\alpha]$. The polynomial $m$ is irreducible by @prop:fext-minpoly-unique, so $K[x]/(m)$ is a field (A4, @prop:rquo-irreducible-maximal). So $K[\alpha]$ is a field. It contains $K$ and $\alpha$, and it lies in every subfield that contains $K$ and $\alpha$, so $K[\alpha] = K(\alpha)$. This proves parts 1 and 2. Part 3 follows from the basis $1, x, \dots, x^{n-1}$ of $K[x]/(m)$ (A4, @thm:rquo-adjoin-root), which the isomorphism sends to $1, \alpha, \dots, \alpha^{n-1}$.
:::

::: lean thm:fext-simple-structure
:::

::: theorem thm:fext-degree-minpoly (The degree of K(α))
Let $L/K$ be an extension and $\alpha \in L$.

1. If $\alpha$ is algebraic over $K$, then $[K(\alpha) : K] = \deg m_\alpha$.
2. $\alpha$ is algebraic over $K$ exactly when $[K(\alpha) : K]$ is finite.
:::

::: proof
1. This is part 3 of @thm:fext-simple-structure.
2. If $\alpha$ is algebraic, then the degree is finite by part 1. If $[K(\alpha) : K] = n$ is finite, then the $n + 1$ elements $1, \alpha, \dots, \alpha^n$ are linearly dependent over $K$. A dependence $c_0 + c_1\alpha + \dots + c_n\alpha^n = 0$ with some $c_i \neq 0$ is a nonzero polynomial with the root $\alpha$.
:::

::: lean thm:fext-degree-minpoly
:::

So the degree of the element $\alpha$ and the degree of the extension $K(\alpha)/K$ are the same number. The theorem also says that two roots of the same irreducible polynomial generate isomorphic fields. For example $\mathbb{Q}(\sqrt[3]{2})$ and $\mathbb{Q}(\omega\sqrt[3]{2})$ are both isomorphic to $\mathbb{Q}[x]/(x^3 - 2)$, though the first lies in $\mathbb{R}$ and the second does not. Chapter 2 studies these isomorphisms.

## Transcendental elements

::: proposition prop:fext-transcendental (Adjoining a transcendental element)
Let $t \in L$ be transcendental over $K$. Then $K[t] \cong K[x]$, and $K(t)$ is isomorphic to the field $K(x)$ of rational functions, by the map $f(x)/g(x) \mapsto f(t)/g(t)$. In particular $[K(t) : K] = \infty$.
:::

::: proof
The kernel of $\operatorname{ev}_t$ is $(0)$, so $\operatorname{ev}_t$ is an isomorphism from $K[x]$ onto $K[t]$. For $g \neq 0$ we have $g(t) \neq 0$, so $f/g \mapsto f(t)/g(t)$ is defined on $K(x)$. It is well defined: if $f/g = f'/g'$, then $fg' = f'g$, so $f(t)g'(t) = f'(t)g(t)$. It is a homomorphism of fields, so it is one to one by @prop:fext-hom-injective. Its image is $K(t)$ by @prop:fext-adjoin-quotients.
:::

::: lean prop:fext-transcendental
:::

Hermite proved in 1873 that $e$ is transcendental over $\mathbb{Q}$ [@hermite1873], and Lindemann proved the same for $\pi$ in 1882 [@lindemann1882]. Their proofs use analysis and are beyond this chapter. Chapter 11 proves that the number $\sum_{k \geq 1} 10^{-k!}$ is transcendental, and that almost all real numbers are, in the sense that the algebraic numbers form a countable set.

::: pitfall pit:fext-root-not-minpoly (A polynomial with the root is not always the minimal polynomial)
The number $\alpha = 1 + i$ is a root of the monic polynomial $x^4 + 4$, but $\alpha$ has degree 2 over $\mathbb{Q}$, not 4. The polynomial factors as $x^4 + 4 = (x^2 - 2x + 2)(x^2 + 2x + 2)$, and $m_\alpha = x^2 - 2x + 2$. Before you call a polynomial the minimal polynomial, prove that it is irreducible.
:::

::: check chk:fext-algebraic
1. Find the minimal polynomial of $\sqrt 5$ over $\mathbb{Q}$ and over $\mathbb{Q}(\sqrt 5)$.
2. What is the degree of $\sqrt[5]{3}$ over $\mathbb{Q}$?
3. Is $\sqrt 2$ algebraic over $\mathbb{Q}(\pi)$? Is $\pi$ algebraic over $\mathbb{Q}(\pi^2)$?
4. Give a basis of $\mathbb{Q}(\sqrt[4]{2})$ over $\mathbb{Q}$.
:::
