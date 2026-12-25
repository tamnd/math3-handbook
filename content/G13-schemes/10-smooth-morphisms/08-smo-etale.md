---
title: Étale and unramified morphisms
---

## Relative dimension zero

The map $z \mapsto z^2$ of $\mathbb{C}$ is a covering outside $0$: each small disc has two copies above it. In the Zariski topology such copies do not exist, since the open sets are too large. The derivative still sees that nothing is folded.

::: definition def:smo-etale (Étale and unramified)
A morphism $f : X \to S$ is *étale* at $x$ if it is smooth at $x$ of relative dimension $0$. It is *unramified* at $x$ if it is locally of finite type near $x$ and $(\Omega_{X/S})_x = 0$. It is an **étale morphism** or an **unramified morphism of schemes** if it is so at each point.
:::

::: lean def:smo-etale
:::

So étale means that $X$ is locally given by $n$ equations in $n$ unknowns, with an invertible Jacobian determinant. An étale morphism is unramified, by @prop:smo-locally-free. For "unramified" the Stacks project asks for "locally of finite type" as we do [@stacksproject2026], and [@grothendieck1967] asks for "locally of finite presentation". Over a locally Noetherian base this is the same.

::: proposition prop:smo-unramified (Unramified at a point) {lean="none: the proof is long and is left to a later pass"}
Let $f : X \to S$ be locally of finite type, $x \in X$ and $s = f(x)$. Then $f$ is unramified at $x$ exactly when $\mathfrak{m}_x = \mathfrak{m}_s\mathcal{O}_{X,x}$ and $\kappa(x)$ is a finite separable extension of $\kappa(s)$. If $S$ is the spectrum of a field, then unramified at $x$ and étale at $x$ are the same.
:::

::: proof
Let $X_s$ be the fibre. The sheaf $\Omega_{X/S}$ is of finite type. So by @prop:qcoh-nakayama and @prop:smo-sheaf-rules, $f$ is unramified at $x$ exactly when $\operatorname{rk}_x\Omega_{X_s/\kappa(s)} = 0$. Also $\mathcal{O}_{X_s,x} = \mathcal{O}_{X,x}/\mathfrak{m}_s\mathcal{O}_{X,x}$. So we may take $S = \operatorname{Spec} k$ for a field $k$, and $X = X_s$.

If $\operatorname{rk}_x\Omega_{X/k} = 0$, then both sides of @eq:smo-jacobian-criterion are $0$. So $X$ is smooth at $x$ of relative dimension $0$, and $\mathcal{O}_{X,x}$ is regular of dimension $0$, that is, a field. This field is $\kappa(x)$, and $\Omega_{\kappa(x)/k} = 0$. By @prop:smo-fields, $\kappa(x)/k$ is finite and separable. Conversely, if $\mathcal{O}_{X,x} = \kappa(x)$ is finite and separable over $k$, then $(\Omega_{X/k})_x = \Omega_{\kappa(x)/k} = 0$.
:::

Number theory uses the word "unramified" for the condition on $\mathfrak{m}_x$ and $\kappa(x)$, and it is the same notion.

::: example ex:smo-etale (Étale and ramified)
1. *Fields.* Let $K/k$ be finite and separable, $K = k[x]/(g)$. The derivative $g'$ is a unit in $K$. So $\operatorname{Spec} K \to \operatorname{Spec} k$ is étale.
2. *The Gaussian integers.* $\mathbb{Z}[i] = \mathbb{Z}[x]/(x^2 + 1)$, and the derivative is $2i$. So $\operatorname{Spec}\mathbb{Z}[i] \to \operatorname{Spec}\mathbb{Z}$ is étale outside the point over $2$. Over $2$ the maximal ideal is $(1 + i)$, and $2 = -i(1 + i)^2$. So $\mathfrak{m}_x \neq 2\mathcal{O}$, and the morphism is ramified there (@ex:smo-gaussian).
3. *Powers.* Let $n \ge 1$ and $f : \mathbb{G}_{m, A} \to \mathbb{G}_{m, A}$, $x \mapsto x^n$. The source is $A[t, 1/t][x]/(x^n - t)$, with the derivative $nx^{n - 1}$. So $f$ is étale exactly when $n$ is a unit in $A$. On $\mathbb{A}^1_A$ the morphism is ramified along $x = 0$ for $n \ge 2$ and $A \neq 0$ (@fig:smo-etale).
:::

::: figure fig:smo-etale {fig=g13-smo-etale width=0.8}
The double cover $x \mapsto x^2 = t$ of the line, with real points for $t > 0$. In (a) the point $0$ is removed, and the cover is étale. In (b) it is restored. The two sheets meet over $t = 0$, and the tangent there is vertical.
:::

A closed immersion is unramified, because $\Omega = 0$. It is étale only if it is also an open immersion near each point (@exr:smo-open-diagonal). So for schemes over a base that is not a field, unramified is weaker than étale.

## Étale coordinates

A smooth manifold has local coordinates. On a smooth scheme we have functions with this property, but the map that they define is étale and need not be injective.

::: theorem thm:smo-etale-local (Étale coordinates) {lean="none: the proof is long and is left to a later pass"}
Let $f : X \to S$ be a morphism and $x \in X$.

1. Let $f$ be smooth at $x$ of relative dimension $d$, and let $g_1, \dots, g_d$ be functions on a neighbourhood of $x$ such that $dg_1, \dots, dg_d$ are a basis of $\Omega_{X/S} \otimes \kappa(x)$. Then there is an open neighbourhood $U$ of $x$ on which $g = (g_1, \dots, g_d) : U \to \mathbb{A}^d_S$ is étale.
2. The morphism $f$ is smooth at $x$ of relative dimension $d$ exactly when a neighbourhood $U$ of $x$ has an étale morphism $U \to \mathbb{A}^d_S$ over $S$.
:::

::: proof
1. We may take $S = \operatorname{Spec} A$ and $X = \operatorname{Spec} B$ with $B$ as in @eq:smo-standard, $n - r = d$, and $g_i \in B$. Let $G_i \in A[x_1, \dots, x_n]$ be a lift of $g_i$. The morphism $g$ makes $B$ an algebra over $A' = A[t_1, \dots, t_d]$, and
$$ B = A'[x_1, \dots, x_n]/(f_1, \dots, f_r,\ G_1 - t_1, \dots, G_d - t_d) . $$
There are $r + d = n$ equations in $n$ unknowns. The rows of the Jacobian matrix are the vectors $df_1, \dots, df_r, dG_1, \dots, dG_d$. In $\kappa(x)^n$ the vectors $df_i$ are independent, and the quotient by their span is $\Omega_{X/S} \otimes \kappa(x)$. The $dG_i$ give a basis of the quotient. So the determinant is not $0$ at $x$, and $g$ is étale near $x$ by @lem:smo-minor.
2. Let $f$ be smooth at $x$. Among the $dx_i$ there is a basis of $\Omega_{X/S} \otimes \kappa(x)$, so part 1 applies to coordinate functions. Conversely, a composition of an étale morphism and of $\mathbb{A}^d_S \to S$ is smooth of relative dimension $0 + d$, by @prop:smo-permanence.
:::

The functions $g_i$ are called *étale coordinates* at $x$. At a rational point $x$ of a smooth scheme over a field we can take the $g_i$ to be a regular system of parameters, since $\mathfrak{m}_x/\mathfrak{m}_x^2 \to \Omega_{X/k} \otimes \kappa(x)$ is then bijective.

::: example ex:smo-cubic-coordinates (Coordinates on a cubic curve)
Let $k$ have a characteristic different from $2$, and let $X$ be the curve $y^2 = x^3 - x$. The relation is $2y\,dy = (3x^2 - 1)\,dx$. Where $y \neq 0$, $dx$ is a basis of $\Omega_{X/k}$, and $x$ is an étale coordinate. Where $3x^2 - 1 \neq 0$, $y$ is an étale coordinate. The form
$$ \omega = \frac{dx}{2y} = \frac{dy}{3x^2 - 1} $$
is a basis of $\Omega_{X/k}$ on both sets, so $\Omega_{X/k}$ is free of rank $1$. The étale map $x$ is not injective: the points $(x, y)$ and $(x, -y)$ have the same image.
:::

::: check chk:smo-etale
1. Where is $x \mapsto x^3 - 3x$ étale as a morphism $\mathbb{A}^1_{\mathbb{C}} \to \mathbb{A}^1_{\mathbb{C}}$? Find the images of the other points.
2. Is $\operatorname{Spec}\mathbb{F}_p[x]/(x^p - x) \to \operatorname{Spec}\mathbb{F}_p$ étale? What about $\mathbb{F}_p[x]/(x^p - 1)$?
3. Find all primes $p$ for which $x^2 - x + 5$ gives an étale morphism over $\mathbb{F}_p$.
4. Give étale coordinates on $xy = 1$ and on the plane without the origin over $k$.
:::
