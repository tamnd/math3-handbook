---
title: Exercises
---

::: exercise exr:lieh-abelian {level=1}
Let $\mathfrak{g}$ be abelian of dimension $n$. Find $\dim H^q(\mathfrak{g}, k)$ for all $q$.
:::

::: exercise exr:lieh-d-squared {level=1}
Prove $d^2m = 0$ for $m \in M = C^0(\mathfrak{g}, M)$ from @eq:lieh-low. Where does the bracket enter?
:::

::: exercise exr:lieh-center {level=1}
Compute $HH^0(M_n(k))$ from the definition.
:::

::: exercise exr:lieh-kxk {level=1}
Let $A = k \times k$ with the basis $1$ and $e = (1, 0)$. Let a first order deformation have the identity $1$. Then it is given by $e \ast e = e + t(\alpha + \beta e)$. Find $e' = e + t(\gamma + \delta e)$ with $e' \ast e' = e'$. Conclude that the deformation is trivial.
:::

::: exercise exr:lieh-commutator {level=2}
Compute $\dim H^1(\mathfrak{g}, k)$ for the Lie algebra of all $n \times n$ matrices, and for that of the strictly upper triangular ones, with $n \geq 2$.
:::

::: exercise exr:lieh-inner {level=2}
Let $D$ be a derivation of $M_n(k)$. Show that $D(a) = ba - ab$ for $b = \sum_i D(E_{i1})E_{1i}$. What is the dimension of the space of derivations?
:::

::: exercise exr:lieh-euler {level=2}
Let $\dim \mathfrak{g} \geq 1$ and let $\dim M$ be finite. Show that $\sum_q (-1)^q\dim H^q(\mathfrak{g}, M) = 0$.
:::

::: exercise exr:lieh-affine {level=2}
Write down the brackets of an extension of $\mathfrak{b}$ by the module $k_1$ of @ex:lieh-affine that does not split. Prove directly that it does not split.
:::

::: exercise exr:lieh-trace {level=2}
Show that the trace gives an isomorphism $HH_0(M_n(k)) \cong k$. Find $\dim HH_0(k[G])$ for a finite group $G$.
:::

::: exercise exr:lieh-product {level=2}
Show that $HH^n(A \times B) \cong HH^n(A) \oplus HH^n(B)$ for all $n$.
:::

::: exercise exr:lieh-truncated {level=3}
Let $A = k[x]/(x^m)$ with $m \geq 2$. Extend the proof of @prop:lieh-dual-numbers to find $\dim HH^n(A)$ for all $n$. For which fields are all these dimensions equal?
:::

::: exercise exr:lieh-obstructed {level=3}
Let $S = k[x, y, z]$ and $m_1(a, b) = y\,\frac{\partial a}{\partial y}\frac{\partial b}{\partial z} + \frac{\partial a}{\partial x}\frac{\partial b}{\partial y}$. Show that $m_1$ is a cocycle. Show that the deformation $ab + tm_1(a, b)$ does not extend to $S[t]/(t^3)$.
:::

::: exercise exr:lieh-char-p {level=3}
Let $k$ have characteristic $p > 2$, let $V = V(p)$, and let $W$ be the span of $u^p$ and $v^p$. Show that $W$ is a trivial submodule of the $\mathfrak{sl}_2$-module $V$ and has no complement. Which group $H^1(\mathfrak{sl}_2, M)$ is therefore not $0$?
:::

::: exercise exr:lieh-morita {level=3}
Show that $HH^n(M_r(A)) \cong HH^n(A)$ for all $n$ and $r \geq 1$.
:::

::: exercise exr:lieh-poisson {level=4 source=kontsevich2003}
A *Poisson bracket* on $S = \mathbb{R}[x_1, \dots, x_n]$ is a Lie bracket that is a derivation in each variable. Show that $m_1 = \tfrac12\{\ ,\ \}$ is a cocycle, and that a deformation with this $m_1$ exists if all $\{x_i, x_j\}$ are constant. Kontsevich proved that every Poisson manifold of finite dimension has a canonical deformation quantization. What does his theorem say about the obstructions of $m_1$?
:::

::: exercise exr:lieh-happel {level=4 source=buchweitzgreenmadsensolberg2005}
Let $q \in k$ be different from $0$ and not a root of unity. Let $A$ have the generators $x, y$ and the relations $x^2 = y^2 = 0$ and $xy = -qyx$. Show that $\dim A = 4$, that $A$ has infinite global dimension, and that $\dim HH^0(A) = 2$. Happel asked whether an algebra of finite dimension with $HH^n(A) = 0$ for all large $n$ has finite global dimension. The cited paper answers no. Compare its example with $A$.
:::

::: exercise exr:lieh-nilpotent {level=2 compute=true}
The nilpotent Lie algebras of dimension $4$ are the abelian one, $\mathfrak{h} \oplus k$, and the one with the basis $x, y, z, w$ and the brackets $[x, y] = z$, $[x, z] = w$. Compute $\dim H^q(\mathfrak{g}, k)$ for all three with @alg:lieh-ce, over $\mathbb{Q}$ and over $\mathbb{F}_p$ for $p = 2, 3, 5$. Which symmetry do you see?
:::

::: exercise exr:lieh-lean {level=2 lean=true}
Mathlib has the invariants of a Lie module as `LieModule.maxTrivSubmodule`. Prove in Lean that a homomorphism of Lie modules maps invariants to invariants.
:::

::: lean exr:lieh-lean
:::
