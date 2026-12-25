---
title: Exercises
---

::: exercise exr:sepn-multiple-roots {level=1}
Find the multiple roots of $f = x^4 - 2x^3 + 2x - 1$ over $\mathbb{Q}$ by computing $\gcd(f, f')$. Then factor $f$ and give the multiplicity of each root.
:::

::: exercise exr:sepn-f3-cubic {level=1}
Is $x^3 + x + 1$ separable over $\mathbb{F}_3$? Is it irreducible? Factor it over $\mathbb{F}_3$.
:::

::: exercise exr:sepn-sqrt23-normal {level=1}
Show that $\mathbb{Q}(\sqrt 2, \sqrt 3)/\mathbb{Q}$ is normal and separable. List its K-embeddings into $\mathbb{C}$, and check @prop:sepn-aut-equality.
:::

::: exercise exr:sepn-derivatives {level=1}
Compute the formal derivatives of $x^{10} + x^5 + 1$ over $\mathbb{F}_5$, of $x^6 + x^3 + x$ over $\mathbb{F}_3$, and of $x^4 + x^2$ over $\mathbb{F}_2$. Which of the three polynomials are separable?
:::

::: exercise exr:sepn-artin-schreier {level=2}
Let $p$ be a prime. Show that $f = x^p - x - 1$ is separable over $\mathbb{F}_p$. If $\alpha$ is a root, show that $\alpha + 1$ is a root too, and list all the roots in terms of $\alpha$.
:::

::: exercise exr:sepn-primitive-i-fourth-root {level=2}
Let $\alpha = \sqrt[4]{2}$ and $L = \mathbb{Q}(\alpha, i)$. Show that $[L : \mathbb{Q}] = 8$ and that $\alpha + i$ is a primitive element of $L/\mathbb{Q}$. (List the eight values $i^a\alpha \pm i$ and show they are distinct.)
:::

::: exercise exr:sepn-degree-two {level=2}
Show that every extension of degree 2 is normal. In characteristic not 2, show that it is also separable and has the form $K(\sqrt d)$. In characteristic 2, give an extension of degree 2 that is not separable.
:::

::: exercise exr:sepn-normal-closure-fourth-root {level=2}
Find the normal closure $M$ of $\mathbb{Q}(\sqrt[4]{2})/\mathbb{Q}$ inside $\mathbb{C}$ and its degree over $\mathbb{Q}$. How many K-embeddings does $\mathbb{Q}(\sqrt[4]{2})$ have into $M$, and how many automorphisms?
:::

::: exercise exr:sepn-squarefree-compute {level=2 compute=true}
Use `SquareFree` and `SquareFreeFp` of the package `examples/A5/separable` to find the square-free factorizations of $x^6 - 3x^5 + 6x^3 - 3x^2 - 3x + 2$ over $\mathbb{Q}$ and of $x^9 + x^6 + 2x^3 + 2$ over $\mathbb{F}_3$. Check each answer by multiplying out.
:::

::: exercise exr:sepn-lean-separable {level=2 lean=true}
Prove in Lean that $x^3 - 2$ is separable over $\mathbb{Q}$. The lemma `Polynomial.separable_X_pow_sub_C` says that $x^n - a$ is separable when $n \neq 0$ and $a \neq 0$ in the field, and `norm_num` proves both facts.

```lean
open Polynomial in
example : (X ^ 3 - C (2 : ℚ)).Separable := by
  sorry
```
:::

::: lean exr:sepn-lean-separable
:::

::: exercise exr:sepn-higher-multiplicity {level=3}
Let $K$ have characteristic $p$ and let $\alpha$ be a root of $f$ of multiplicity $m$. Show that $\alpha$ is a root of $f'$ of multiplicity at least $m - 1$, with equality when $p \nmid m$, and at least $m$ when $p \mid m$. Give an example where $\alpha$ is a root of $f'$ of multiplicity larger than $m$.
:::

::: exercise exr:sepn-normal-embeddings {level=3}
Let $L/K$ be finite and let $M$ be a normal extension of $K$ that contains $L$. Show that $L/K$ is normal exactly when every K-embedding $\sigma \colon L \to M$ has $\sigma(L) = L$.
:::

::: exercise exr:sepn-bad-c {level=3}
Let $\theta = \sqrt[3]{2}$. Find all $c \in \mathbb{C}$ for which two of the six numbers $\omega^a\theta + c\omega^b$, with $a \in \{0, 1, 2\}$ and $b \in \{1, 2\}$, coincide. Show that none is rational except $c = 0$, so that $\theta + c\omega$ is a primitive element of $\mathbb{Q}(\theta, \omega)$ for every nonzero $c \in \mathbb{Q}$.
:::

::: exercise exr:sepn-infinitely-many {level=3}
In @prop:sepn-no-primitive, show that the fields $K(s + ct)$ for $c \in K$ are pairwise distinct. (If $K(s + ct) = K(s + c't)$ with $c \neq c'$, show that $s$ and $t$ lie in it, and compare degrees.) Conclude that $L/K$ has infinitely many intermediate fields.
:::

::: exercise exr:sepn-perfect-extension {level=3}
Let $K$ be perfect and $L/K$ algebraic. Show that $L/K$ is separable. If $L/K$ is finite, show that $L$ is perfect too.
:::

::: exercise exr:sepn-steinitz {level=4 source=steinitz1910}
Prove Steinitz's theorem: a finite extension $L/K$ has a primitive element exactly when it has finitely many intermediate fields. For one direction, use @exr:sepn-artin. For the other, treat finite $K$ apart, and for infinite $K$ show that the fields $K(\alpha + c\beta)$, $c \in K$, cannot all differ.
:::

::: exercise exr:sepn-artin {level=4 source=artin1944}
Let $L = K(\gamma)$ be finite, and let $E$ be an intermediate field. Let $g = m_{\gamma, E}$ and let $E_0$ be the field generated over $K$ by the coefficients of $g$. Show that $E_0 = E$, by comparing $[L : E_0]$ and $[L : E]$. Conclude that $L/K$ has at most as many intermediate fields as $m_{\gamma, K}$ has monic divisors in $L[x]$. This is Artin's route to the primitive element theorem.
:::
