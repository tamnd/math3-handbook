---
title: The degree of an isogeny
---

Chapter 6 measured an endomorphism by the degree of its first coordinate. The same measure works for every isogeny, and it has a second meaning as the degree of a field extension.

::: definition def:isog-degree (Degree of an isogeny)
Let $\phi : E \to E'$ be an isogeny with @eq:isog-form, and write $r = u/v$ with $u, v \in \overline{K}[x]$ coprime. The **degree of an isogeny** $\phi$ is $\deg \phi = \max(\deg u, \deg v)$. The isogeny is *separable* when $r' \neq 0$, and *inseparable* otherwise. We put $\deg 0 = 0$.
:::

For endomorphisms of a curve over $\mathbb{F}_q$ this is @def:ecff-degree. Three examples:

1. The Frobenius endomorphism has $r = x^q$, so $\deg \varphi = q$, and $r' = qx^{q - 1} = 0$. It is inseparable.
2. The 2-isogeny of $y^2 = x^3 - x$ has $r = (x^2 - 1)/x$, of degree 2, and $r' = 1 + 1/x^2 \neq 0$. It is separable.
3. For $[2]$ on @eq:isog-curve the tangent at $P$ has slope $f'(x)/(2y)$, and the sum of the three roots of the cubic it cuts out is $\lambda^2 - a_2$. So
$$ x(2P) = \frac{f'(x)^2 - 4(2x + a_2)f(x)}{4f(x)} . $$ {#eq:isog-duplication}
The numerator has leading term $9x^4 - 8x^4 = x^4$. At a root $e$ of $f$ it equals $f'(e)^2 \neq 0$, since the roots are distinct, so numerator and denominator are coprime. Hence $\deg[2] = 4$. For the short form the numerator is $x^4 - 2ax^2 - 8bx + a^2$, as in Chapter 6.

## Degree as a field degree

An isogeny $\phi$ with @eq:isog-form gives a map $\phi^* : \overline{K}(E') \to \overline{K}(E)$ that substitutes $r$ for $x$ and $ys$ for $y$. It respects $y^2 = g(x)$, since $(ys)^2 = g(r)$, so it is a homomorphism of fields, and it is injective. Its image is $\overline{K}(r, ys)$.

::: lemma lem:isog-field-degree (The degree is a field degree)
Let $\phi : E \to E'$ and $\psi : E' \to E''$ be isogenies. Then
$$ [\overline{K}(E) : \phi^*\overline{K}(E')] = \deg \phi . $$
The composite $\psi\phi$ is an isogeny, and $\deg(\psi\phi) = \deg \psi \cdot \deg \phi$.
:::

::: proof
By @lem:aclo-rational-degree, $[\overline{K}(x) : \overline{K}(r)] = \deg \phi$, so $[\overline{K}(E) : \overline{K}(r)] = 2\deg \phi$. Next, $ys$ is not in $\overline{K}(x)$, since $s \neq 0$, so it is not in $\overline{K}(r)$. Its square $g(r)$ is in $\overline{K}(r)$. So $[\overline{K}(r, ys) : \overline{K}(r)] = 2$, and the tower law gives $[\overline{K}(E) : \overline{K}(r, ys)] = \deg \phi$.

The composite is a rational map that sends $O$ to $O''$, with first coordinate $r_\psi(r_\phi)$. A rational function $r_\phi$ that is not constant is transcendental over $\overline{K}$. So $u_\psi(r_\phi) - c\,v_\psi(r_\phi) \neq 0$ for every $c \in \overline{K}$, and $r_\psi(r_\phi)$ is not constant. Hence $\psi\phi$ is an isogeny, with $(\psi\phi)^* = \phi^*\psi^*$. In the tower $\overline{K}(E) \supseteq \phi^*\overline{K}(E') \supseteq \phi^*\psi^*\overline{K}(E'')$, the upper step has degree $\deg \phi$. The lower step is the image under $\phi^*$ of $\overline{K}(E') \supseteq \psi^*\overline{K}(E'')$, so it has degree $\deg \psi$.
:::

## Separability

::: lemma lem:isog-inseparable (Inseparable isogenies)
Let $\phi$ be an isogeny with $r = u/v$ as in @def:isog-degree. If $r' = 0$, then $p > 0$, $u' = v' = 0$, and $p$ divides $\deg \phi$.
:::

::: proof
From $r' = (u'v - uv')/v^2 = 0$ we get $u'v = uv'$. So $u$ divides $u'v$, and since $\gcd(u, v) = 1$ it divides $u'$. As $\deg u' < \deg u$, this forces $u' = 0$. In the same way $v' = 0$. If $p = 0$, then $u$ and $v$ are constants and $r$ is constant, which is impossible. So $p > 0$, and @prop:sepn-inseparable-form gives $u = u_1(x^p)$ and $v = v_1(x^p)$, with $\deg \phi = p\max(\deg u_1, \deg v_1)$.
:::

In characteristic 0 every isogeny is separable. So is $[2]$ in every characteristic $p \neq 2$, since $p \nmid 4$. The theorem below is the reason for the word *degree*: a separable isogeny of degree $d$ is $d$ to 1.

::: theorem thm:isog-kernel-degree (Kernel and degree)
Let $\phi : E \to E'$ be an isogeny.

1. $\phi$ maps $E(\overline{K})$ onto $E'(\overline{K})$, and every fibre $\phi^{-1}(Q)$ is a coset of $\ker \phi$.
2. $\#\ker \phi \leq \deg \phi$, with equality exactly when $\phi$ is separable.
:::

::: proof
We use one more fact on credit. Since $x \circ \phi = r(x)$ as functions, $x(\phi(P)) = r(x(P))$ when $P \neq O$ and $v(x(P)) \neq 0$, and $\phi(P) = O'$ when $v(x(P)) = 0$ [@silverman2009, Section II.2].

Let $d = \deg \phi$. Let $A$ be the set of $a \in \overline{K}$ with $g(a) = 0$, or $\deg(u - av) < d$, or $a = r(x_0)$ for a root $x_0$ of $f$, a pole $x_0$ of $s$ or, when $u'v - uv' \neq 0$, a root $x_0$ of $u'v - uv'$. It is finite: the condition on $\deg(u - av)$ excludes at most the ratio of the leading coefficients of $u$ and $v$. Take $Q = (a, b) \in E'(\overline{K})$ with $a \notin A$, so $b \neq 0$.

Let $x_1, \dots, x_k$ be the distinct roots of $u - av$. There is at least one, since $\deg(u - av) = d \geq 1$, and $v(x_i) \neq 0$, since $u$ and $v$ are coprime. A point $P$ with $\phi(P) = Q$ is not $O$ and has $v(x(P)) \neq 0$, so $r(x(P)) = a$ and $x(P) = x_i$ for some $i$. Conversely let $y_i^2 = f(x_i)$, so $y_i \neq 0$. Then $\phi(x_i, \pm y_i) = (a, \pm y_is(x_i))$, and $(y_is(x_i))^2 = g(a) = b^2 \neq 0$ by @eq:isog-form. So exactly one of the two points maps to $Q$, and $\#\phi^{-1}(Q) = k$.

The image of $\phi$ is a subgroup of $E'(\overline{K})$ that contains every point with $a \notin A$. If some $Q$ were missing, the coset $Q + \phi(E(\overline{K}))$ would be infinite and disjoint from the image, against the finiteness of $A$. So $\phi$ is onto. If $\phi(P_0) = Q$, then $\phi(P) = Q$ exactly when $P - P_0 \in \ker \phi$, so the fibre is $P_0 + \ker \phi$. In particular $\#\ker \phi = k$.

If $\phi$ is separable, a repeated root $x_0$ of $u - av$ would satisfy $u(x_0) = av(x_0)$ and $u'(x_0) = av'(x_0)$. Then $(u'v - uv')(x_0) = 0$, so $a = r(x_0) \in A$, which we excluded. So $k = d$. If $\phi$ is inseparable, then $u' = v' = 0$ by @lem:isog-inseparable, so $(u - av)' = 0$ and every root of $u - av$ is multiple. Then $k \leq d/2 < d$.
:::

So the kernel of an isogeny is finite. The Frobenius endomorphism has degree $q$ and trivial kernel, so it is a bijection on $E(\overline{\mathbb{F}}_q)$ although it is $q$ to 1 on the function field. The isogeny $[2]$ is separable of degree 4, so $\#E[2] = 4$: the point $O$ and the three points $(e, 0)$.

## The constant of an isogeny

Separability can be read off from a single number. For an isogeny with @eq:isog-form put $c_\phi = r'/s \in \overline{K}(x)$. For the 2-isogeny of $y^2 = x^3 - x$ we find $c_\phi = 1$, for $[-1]$ we find $-1$, and for $[i]$ we find $-1/i = i$.

::: lemma lem:isog-differential (The constant of an isogeny)
Let $\phi, \psi : E \to E'$ and $\chi : E' \to E''$ be isogenies.

1. $c_\phi$ is a constant in $\overline{K}$, and $\phi$ is separable exactly when $c_\phi \neq 0$.
2. $c_{\chi\phi} = c_\chi c_\phi$.
3. If $\phi + \psi \neq 0$, then $c_{\phi + \psi} = c_\phi + c_\psi$.
:::

::: proof
The second claim in 1 holds because $s \neq 0$. For 2, the composite has first coordinate $r_\chi(r_\phi)$ and second coordinate $ys_\phi\,s_\chi(r_\phi)$, so the chain rule gives
$$ c_{\chi\phi} = \frac{r_\chi'(r_\phi)\,r_\phi'}{s_\phi\,s_\chi(r_\phi)} = c_\chi(r_\phi)\,c_\phi . $$
Once $c_\chi$ is known to be constant, this is $c_\chi c_\phi$. The constancy in 1 and the sum rule 3 we take on credit. In the language of [@silverman2009, Section III.5], $c_\phi$ is the factor by which $\phi$ multiplies the invariant differential $dx/(2y)$. Proposition III.5.1 there shows that this factor is a constant, and Theorem III.5.2 proves the sum rule from the addition law.
:::

Since $c_{[1]} = 1$ and $[n] \neq 0$ for $n \neq 0$, the sum rule gives $c_{[n]} = n$ by induction, and $c_{[-n]} = c_{[-1]}c_{[n]} = -n$. So $[n]$ is separable exactly when $p \nmid n$. Over $\mathbb{F}_q$, the Frobenius endomorphism has $c_\varphi = 0$, so $c_{r + s\varphi} = r$ for integers $r$ and $s$. Hence $r + s\varphi$ is separable, and in particular not zero, when $p \nmid r$. This is the second sentence of part (b) of @prop:ecff-degree, and @thm:isog-kernel-degree is its first sentence.

::: check chk:isog-degree
1. Find the degree of $[-1]$ and of $[i]$, and say whether each is separable.
2. Over $\mathbb{F}_3$, is $[3]$ separable? What does @thm:isog-kernel-degree say about $\#E[3]$, given that $\deg[3] = 9$?
3. Let $\phi$ have degree 3 and $\psi$ degree 5. What is $\#\ker(\psi\phi)$ if both are separable?
:::
