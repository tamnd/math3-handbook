---
title: Differentials of fields
---

The residue field of a point is a finitely generated extension of the base field, and later we compare its differentials with those of the scheme. When does $\Omega_{K/k}$ measure the number of independent parameters of $K$? In characteristic $p$ this needs care: the derivative of $x^p - t$ is $0$.

::: proposition prop:smo-fields (Differentials of a field extension) {lean="none: the proof is long and is left to a later pass"}
Let $K/k$ be a finitely generated extension of fields.

1. Let $k \subseteq L \subseteq K$ with $K/L$ finite and separable. Then $K \otimes_L \Omega_{L/k} \to \Omega_{K/k}$ is an isomorphism. In particular $\Omega_{K/L} = 0$.
2. If $k$ is perfect, then $\dim_K \Omega_{K/k} = \operatorname{trdeg}_k K$.
3. If $\Omega_{K/k} = 0$, then $K/k$ is finite and separable.
:::

::: proof
1. By A5, @thm:sepn-primitive-element, $K = L[x]/(g)$ with $g$ irreducible and separable. Let $\theta$ be the class of $x$, so $g'(\theta) \neq 0$. Let $D : L \to M$ be a $k$-derivation into a $K$-vector space, and let $g^D \in M[x]$ have the coefficients $D(g_i)$. An extension of $D$ to $K$ is fixed by $D(\theta)$, and the only condition is $g^D(\theta) + g'(\theta)D(\theta) = 0$. It has exactly one solution. So each derivation extends in one way. By @thm:smo-sequences, $\alpha$ is injective with a direct summand as image. Each linear map on the cokernel $\Omega_{K/L}$ is an extension of the derivation $0$, so it is $0$. Hence $\Omega_{K/L} = 0$.
2. By G7, @lem:vdim-separating, there is a transcendence basis $x_1, \dots, x_d$ of $K/k$ such that $K$ is finite and separable over $L = k(x_1, \dots, x_d)$. The field $L$ is a localization of a polynomial ring. So $dx_1, \dots, dx_d$ is a basis of $\Omega_{L/k}$ by @prop:smo-jacobian and @prop:smo-base-change. By part 1 it is a basis of $\Omega_{K/k}$ too.
3. In characteristic $0$ the field $k$ is perfect. By part 2 the extension is algebraic, so it is finite, and it is separable. Now let the characteristic be $p$.

    *Claim:* $K = k(K^p)$. Otherwise we obtain $K$ from $k(K^p)$ by adjoining finitely many elements one after the other, and we leave out each element that is not needed. Let $\theta$ be the last one, adjoined to the field $L$. Then $\theta \notin L$ and $\theta^p \in L$, so $K = L[x]/(x^p - \theta^p)$. The derivative of $x^p - \theta^p$ is $0$, so $\Omega_{K/L} \cong K$. But $\Omega_{K/L}$ is a quotient of $\Omega_{K/k} = 0$. This proves the claim.

    By repeating the claim we get $K = k(K^{p^m})$ for all $m$. Let $x_1, \dots, x_d$ be a transcendence basis of $K/k$ and $L = k(x_1, \dots, x_d)$. The minimal polynomial of an element $\theta \in K$ over $L$ is $h(x^{p^m})$ with $h$ separable, by A5, @prop:sepn-inseparable-form, applied several times. So $\theta^{p^m}$ is separable over $L$. As $K/L$ is finite, one $m$ serves for a finite set of generators, and then for all elements of $K$. Hence $K = k(K^{p^m})$ is separable over $L$. By part 1, $\Omega_{K/k}$ has the dimension $d$. So $d = 0$, and $K$ is finite and separable over $k$.
:::

::: example ex:smo-inseparable-field (A field extension with a differential)
Let $k = \mathbb{F}_p(t^p) \subset K = \mathbb{F}_p(t)$. Then $K = k[x]/(x^p - t^p)$, and the derivative of $x^p - t^p$ is $0$. So $\Omega_{K/k} = K\,dt$ has the dimension $1$, but the transcendence degree is $0$. The field $k$ is not perfect, so part 2 does not apply. The function $t$ is not constant in the sense of derivations, although $t^p \in k$.

Geometrically this is the Frobenius map of the line, $t \mapsto t^p$, at the generic point. It is bijective on points, but its derivative is $0$ at each point.
:::

::: check chk:smo-fields
1. Find a basis of $\Omega_{K/k}$ for $k = \mathbb{Q}$ and $K = \mathbb{Q}(x, \sqrt{x^3 - x})$. Express $dy$ for $y = \sqrt{x^3 - x}$.
2. Let $K = \mathbb{F}_p(s, t)$. Find the dimension of $\Omega_{K/k}$ for $k = \mathbb{F}_p$, $\mathbb{F}_p(s)$, $\mathbb{F}_p(s^p, t^p)$.
3. Where does the proof of part 1 use that $K/L$ is separable?
:::
