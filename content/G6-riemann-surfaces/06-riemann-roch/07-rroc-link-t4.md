---
title: "Link: curves of genus one"
---

This section is for readers of T4. The later chapters do not depend on it.

## Nonsingular cubics are not rational {#sec:rroc-link-t4-cubics link=T4}

Let $\mathbb{K}$ be a subfield of $\mathbb{C}$. In T4 a curve of genus one over $\mathbb{K}$ is a nonsingular plane cubic $C$ defined over $\mathbb{K}$ (@def:ctor-genus-one). Its complex points form a smooth projective plane curve $C(\mathbb{C})$ of degree $3$. By @prop:rroc-cubic-genus this is a compact Riemann surface of genus $1$, so the name agrees with topology. In the other direction, @prop:rroc-genus-one-cubic shows that each compact Riemann surface of genus $1$ is such a curve over $\mathbb{C}$.

T4 proves that $y^2 = x^3 - x$ has no parametrization by rational functions over $\mathbb{Q}$ (@thm:cubc-not-rational), with an argument about its rational points. Section 1.6 there says that the general case needs the genus. Here is the argument for subfields of $\mathbb{C}$.

*A parametrization would be a map from the sphere.* Let $f(x, y) = 0$ be the affine equation of $C$. Suppose that $\varphi, \psi \in \mathbb{K}(t)$ are not both constant and $f(\varphi, \psi) = 0$. They are meromorphic functions on $\mathbb{P}^1$. As in part 1 of @thm:divl-linear-system-map, $t \mapsto (\varphi(t) : \psi(t) : 1)$ extends to a holomorphic map $\mathbb{P}^1 \to C(\mathbb{C})$, which is not constant. This contradicts @prop:rroc-cubic-genus.

*The function field.* The function field $\mathbb{K}(x, y)$ of $C$ is therefore not $\mathbb{K}(t)$ for any $t$, as in @cor:cubc-function-field. For otherwise $x = \varphi(t)$ and $y = \psi(t)$ would be such a parametrization. Even over $\mathbb{C}$ the curve has no rational parametrization, so the reason is not a lack of points. Over a field of characteristic $p > 0$ the statement is true too, but the genus must then be defined without topology, and our proof does not apply.
