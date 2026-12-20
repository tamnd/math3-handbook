---
title: "Link: the torus as a surface of genus one"
---

G3 sorts the compact surfaces by their genus. This section places the complex points of a cubic in that list; later chapters do not use it.

## The torus as a surface of genus one {#sec:ctor-genus-surface link=G3}

G3, Chapter 10, defines a handle of a compact connected surface and says a surface has genus $g$ when it is a sphere with $g$ handles (@def:ggb-genus). Its Euler characteristic is $2 - 2g$ (@prop:ggb-genus-chi), and two such surfaces in $\mathbb{R}^3$ are diffeomorphic exactly when they have the same genus (@thm:ggb-classification). The torus of revolution of N2 (@eq:surf-torus, @fig:surf-torus) has genus 1.

Write $z = s\omega_1 + t\omega_2$ with real $s, t$. The map that sends $z + \Lambda$ to the point of @eq:surf-torus with $u = 2\pi s$ and $v = 2\pi t$ is well defined and smooth with a smooth inverse. So $\mathbb{C}/\Lambda$ is the torus of revolution (@fig:ctor-torus). By @thm:ell-uniformization and @prop:ell-torus-curve, the complex points of every elliptic curve over $\mathbb{C}$ form a surface homeomorphic to the torus, so of genus 1. The continuous bijection $\Phi$ from the compact torus onto $E(\mathbb{C})$ is a homeomorphism. The genus is defined for any nonsingular projective curve over $\mathbb{C}$. A classical formula, which we do not prove, gives the genus $(d - 1)(d - 2)/2$ for a nonsingular plane curve of degree $d$. So a line or a conic gives a sphere, and a cubic gives a torus.

::: definition def:ctor-genus-one (Curve of genus one)
Let $K$ be a subfield of $\mathbb{C}$. A **curve of genus one** over $K$ is a nonsingular plane cubic $C$ defined over $K$.
:::

Over $\mathbb{C}$ such a curve has a flex, since its Hessian curve meets it (@exr:cubc-nine-flexes). By @thm:glaw-cubic-to-weierstrass over $\mathbb{C}$ it then has a Weierstrass equation, so $C(\mathbb{C})$ is a torus, and the name fits. The arithmetic question is about $K$. If $C$ has a point of $C(K)$, then $C$ is an elliptic curve over $K$. When the point is a flex this is @thm:glaw-cubic-to-weierstrass. For any point it is a theorem we state without proof [@silverman2009, Proposition III.3.1].

Without a point the curve need not be elliptic over $K$. Selmer's cubic $3x^3 + 4y^3 + 5z^3 = 0$ is a curve of genus one over $\mathbb{Q}$, and it has no rational point (@prop:tdsc-selmer-cubic). Over $\mathbb{C}$ it is still a torus, and it has points over $\mathbb{R}$ and every $\mathbb{Q}_p$.

::: check chk:ctor-link-g3
1. What is the Euler characteristic of $\mathbb{C}/\Lambda$?
2. Is the Fermat cubic $x^3 + y^3 = z^3$ an elliptic curve over $\mathbb{Q}$? Name a rational point.
:::
