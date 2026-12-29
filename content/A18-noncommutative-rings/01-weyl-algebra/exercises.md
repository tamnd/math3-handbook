---
title: Exercises
---

::: exercise exr:weya-normal-cube {level=1}
Write $\partial^3 x$ and $\partial x^3$ in normal order in $A_1(k)$. Check both answers: apply each side to $x^2$ in $k[x]$.
:::

::: exercise exr:weya-bracket-square {level=1}
Let $f \in k[x]$. Use @lem:weya-brackets and @eq:weya-leibniz to show that $[\partial^2, f(x)] = 2 f'(x)\, \partial + f''(x)$ in $A_1(k)$.
:::

::: exercise exr:weya-euler-falling {level=1}
Let $E = x \partial$ in $A_1(k)$. Show that $E(E - 1) = x^2 \partial^2$. Then use @ex:weya-euler-cube to show that $E(E - 1)(E - 2) = x^3 \partial^3$.
:::

::: exercise exr:weya-bernstein-count {level=1}
List the monomials $x^a \partial^b$ of $A_2(k)$ that lie in $B_2$. Check that there are $\binom{6}{4}$ of them, as @prop:weya-graded says.
:::

::: exercise exr:weya-dpow-xpow {level=2}
Let $k$ be any field. Show that for all integers $a, b \geq 0$, in $A_1(k)$,

$$ \partial^a x^b = \sum_{j=0}^{\min(a, b)} j! \binom{a}{j} \binom{b}{j}\, x^{b-j} \partial^{a-j} . $$

Use it to write $\partial^3 x^3$ in normal order.
:::

::: exercise exr:weya-kx-module {level=2}
Let $A_1(k)$ act on $k[x]$ through the map $\theta$ of @prop:weya-operators. Show that $k[x]$ is a simple $A_1(k)$-module when $k$ has characteristic $0$. When $k$ has characteristic $p$, show that $x^p k[x]$ is a submodule other than $0$ and $k[x]$.
:::

::: exercise exr:weya-fourier {level=2}
Show that there is an automorphism $\varphi$ of $A_1(k)$ with $\varphi(x) = \partial$ and $\varphi(\partial) = -x$. Show that $\varphi$ has order $4$ when the characteristic of $k$ is not $2$, and order $2$ when it is $2$.
:::

::: exercise exr:weya-gauge {level=2}
Let $f \in k[x]$. Show that there is an automorphism $\psi_f$ of $A_1(k)$ with $\psi_f(x) = x$ and $\psi_f(\partial) = \partial + f(x)$. Show that $\psi_g \circ \psi_f = \psi_{f+g}$, and find the inverse of $\psi_f$.
:::

::: exercise exr:weya-units {level=2}
Let $k$ be any field. Show that the units of $A_n(k)$ are the nonzero constants.
:::

::: exercise exr:weya-xp-ideal {level=2}
Let $k$ have characteristic $p > 0$. Show that $A_n x_1^p$ is a two-sided ideal of $A_n(k)$, and that it is not $0$ and not $A_n(k)$.
:::

::: exercise exr:weya-keller-char-p {level=2}
Let $k$ be an algebraic closure of the field $\mathbb{F}_p$, and let $f(t) = t + t^p$. Show that $f'(t) = 1$, but that the map $f \colon k \to k$ is not injective. So $f$ has no polynomial inverse. Explain why @def:weya-two-conjectures asks for characteristic $0$.
:::

::: exercise exr:weya-alpoege-compute {level=2 compute=true}
Let $F$ be the map of @thm:weya-keller-counterexample. Use the functions `Alpoege`, `Jacobian`, `Det3` and `Eval` of `examples/A18/weyl`, or any program with exact rational arithmetic.

1. Find the total degree of each $F_j$, and check that $\det J_F = -2$ as a polynomial.
2. Check that $F$ sends the three points of @thm:weya-keller-counterexample to $(-\tfrac14, 0, 0)$.
3. With `Dual` and `ApplyDer`, find the derivations $D_1, D_2, D_3$ of @eq:weya-new-relation for this $F$. Check that $D_i(F_j) = \delta_{ij}$, and that $D_i$ applied to the coefficients of $D_j$ equals $D_j$ applied to the coefficients of $D_i$.
:::

::: exercise exr:weya-cyclic {level=3}
Let $M = A_1 / A_1 x$, a left $A_1(k)$-module, and let $e_b$ be the class of $\partial^b$.

1. Show that the elements $\partial^b x^a$ form a basis of $A_1(k)$. Use the anti-automorphism $\tau$ of @sec:weya-noetherian.
2. Show that $e_0, e_1, e_2, \dots$ form a basis of $M$, and find $\partial e_b$ and $x e_b$.
3. Show that $M$ is simple when $k$ has characteristic $0$.
:::

::: exercise exr:weya-hasse {level=3}
Let $k$ be any field. For $c \geq 0$ let $\partial^{(c)}$ be the linear map of $k[x]$ with $\partial^{(c)}(x^m) = \binom{m}{c} x^{m-c}$, read as $0$ for $m < c$.

1. Show that $[\partial^{(c)}, x] = \partial^{(c-1)}$ for $c \geq 1$. Deduce that $\partial^{(c)} \in D_c(k[x])$.
2. Show that $c!\, \partial^{(c)} = \theta(\partial^c)$.
3. Let $k$ have characteristic $p$. Show that $\partial^{(p)}$ does not lie in $\theta(A_1(k))$.
:::

::: exercise exr:weya-not-fg {level=4}
Let $k$ have characteristic $p > 0$, let $S = k[x]$, and let $q = p^r$ with $r \geq 1$.

1. For $\varphi \in \operatorname{End}_k(S)$ and $s \in S$, show that $[\varphi, s^q]$ is the result of $q$ applications of the map $\psi \mapsto [\psi, s]$ to $\varphi$.
2. Deduce that each element of $D_m(S)$ with $m < q$ commutes with the multiplication by $x^q$.
3. Show that the map $\partial^{(q)}$ of @exr:weya-hasse does not commute with $x^q$.
4. Show that $D(S)$ is not finitely generated as a ring, nor as a $k$-algebra.
:::

::: exercise exr:weya-lean {level=2 lean=true}
In Mathlib, `Polynomial.derivative` is the derivative on `K[X]`, and `LinearMap.mulLeft K X` is the multiplication by `X`. Prove the relation $\partial x - x \partial = 1$ of @eq:weya-product-rule, first on one polynomial and then as an identity of linear maps.

```lean
open Polynomial

example {K : Type*} [CommRing K] (f : K[X]) :
    derivative (X * f) - X * derivative f = f := by
  sorry

example {K : Type*} [CommRing K] :
    (derivative : K[X] →ₗ[K] K[X]) ∘ₗ LinearMap.mulLeft K (X : K[X])
      - LinearMap.mulLeft K (X : K[X]) ∘ₗ derivative = LinearMap.id := by
  sorry
```

Why does this hold over every commutative ring, while @prop:weya-operators needs characteristic $0$ for injectivity?
:::
