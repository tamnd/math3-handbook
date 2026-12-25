---
title: Exercises
---

::: exercise exr:ramk-sqrt-5 {level=1}
Find the primes of $\mathbb{Z}[\sqrt{-5}]$ over $2$, $3$ and $5$ with @thm:ramk-kummer-dedekind. Give $e$ and $f$ for each.
:::

::: exercise exr:ramk-sqrt-10 {level=1}
Factor $(7)$ and $(13)$ in the ring of integers of $\mathbb{Q}(\sqrt{10})$. Are the factors of $(13)$ principal?
:::

::: exercise exr:ramk-zeta-7 {level=1}
Show that $2$ has the residue degree $3$ in $\mathbb{Q}(\zeta_7)$, with @thm:ramk-cyclotomic and also by factoring $\Phi_7(x)$ modulo $2$.
:::

::: exercise exr:ramk-sqrt-23 {level=1}
Which primes ramify in $\mathbb{Q}(\sqrt{-23})$? How do $2$, $3$ and $5$ factor there?
:::

::: exercise exr:ramk-cbrt7 {level=2}
Show that $\mathbb{Z}[\sqrt[3]{7}]$ is the ring of integers of $\mathbb{Q}(\sqrt[3]{7})$. Factor $2$, $3$, $5$ and $7$ in it.
:::

::: exercise exr:ramk-cbrt10 {level=2}
Let $\theta = \sqrt[3]{10}$, $K = \mathbb{Q}(\theta)$ and $b = (1 + \theta + \theta^2)/3$. Then $\mathcal{O}_K = \mathbb{Z}[b]$ (@ex:nfld-power-basis). Find the minimal polynomial of $b$, and factor $(3)$. Is $3$ totally ramified, as the factorization of $x^3 - 10$ modulo $3$ suggests?
:::

::: exercise exr:ramk-tower {level=2}
Prove @cor:ramk-tower.
:::

::: exercise exr:ramk-composite {level=2}
Let $K$ and $L$ be number fields, and let $p$ split completely in $K$ and in $L$. Show that $p$ splits completely in $KL$.
:::

::: exercise exr:ramk-i-sqrt5 {level=2}
Which primes split completely in $\mathbb{Q}(i, \sqrt5)$? What are $e$, $f$ and $g$ for the other primes, and why is no prime inert?
:::

::: exercise exr:ramk-eisenstein {level=2}
Let $K$ have degree $n$, and let $p$ be a prime.

1. Let $K = \mathbb{Q}(a)$, where the minimal polynomial of $a$ is Eisenstein at $p$. Show that $p$ is totally ramified in $K$.
2. Let $p\mathcal{O}_K = \mathfrak{p}^n$, and let $a \in \mathfrak{p}$ with $a \notin \mathfrak{p}^2$. Show that $K = \mathbb{Q}(a)$, and that the minimal polynomial of $a$ is Eisenstein at $p$.
:::

::: exercise exr:ramk-decomposition {level=3}
Prove @prop:ramk-decomposition. For part 1, let $\bar a$ generate $\ell^\times$. Choose $a \in \mathcal{O}_L$ in the class $\bar a$ that lies in $\sigma\mathfrak{P}$ for every $\sigma \notin D$, and study the polynomial $\prod_{\sigma \in G}(x - \sigma(a))$ modulo $\mathfrak{P}$.
:::

::: exercise exr:ramk-unramified {level=3}
Let $K = \mathbb{Q}(\sqrt{-5})$ and $L = K(i)$.

1. Show without @cor:ramk-tower that no prime of $K$ is ramified in $L$.
2. For the primes of $K$ over $2, 3, 5, 7, 11$ and $29$, check that a prime splits completely in $L$ exactly when it is a principal ideal.
:::

::: exercise exr:ramk-frobenius-23 {level=3}
Let $L$ be the splitting field of $x^3 - x - 1$, with the discriminant $-23$ of the polynomial.

1. Find the cycle lengths of the Frobenius elements for the primes $p \leq 31$ other than $23$. For each of them give $f$ and $g$ in $L$.
2. Show that $f$ is even exactly when $p$ is not a square modulo $23$.
3. Find $e$, $f$ and $g$ in $L$ for $p = 23$.
:::

::: exercise exr:ramk-three-quadratics {level=3}
Show that $(x^2 - 13)(x^2 - 17)(x^2 - 221)$ has a root modulo every prime and no rational root. Explain it with the decomposition groups of $\mathbb{Q}(\sqrt{13}, \sqrt{17})$.
:::

::: exercise exr:ramk-infinitely-many {level=3}
Let $K$ be a number field. Show without Chebotarev's theorem that infinitely many primes split completely in $K$. (Consider the prime divisors of the values $f(m)$ for a generator of the Galois closure.)
:::

::: exercise exr:ramk-root-everywhere {level=4 source=berendbilu1996}
Let $f(x) \in \mathbb{Z}[x]$ be a polynomial that has a root modulo every prime and no root in $\mathbb{Q}$.

1. Show that $(x^2 + x + 1)(x^3 - 2)$ is an example.
2. Show that every element of the Galois group of $f$ fixes a root of $f$. You may use Chebotarev's theorem.
3. Show that the degree of $f$ is at least $5$. (An irreducible polynomial of degree $n \geq 2$ is excluded by Burnside's lemma.)
:::

::: exercise exr:ramk-compute-23 {level=2 compute=true}
Count the shapes of splitting of the primes $p < 10000$, $p \neq 23$, in the field of a root of $x^3 - x - 1$. Compare the shares with Chebotarev's theorem, and list the first five primes that split completely.
:::

::: exercise exr:ramk-lean {level=2 lean=true}
Prove in Lean that the ideal $(5)$ of $\mathbb{Z}[i]$ is the product of the ideals $(2 + i)$ and $(2 - i)$, and that the two are different.

```lean
import Mathlib

example :
    Ideal.span {(5 : GaussianInt)} =
        Ideal.span {(⟨2, 1⟩ : GaussianInt)} *
          Ideal.span {(⟨2, -1⟩ : GaussianInt)} ∧
      Ideal.span {(⟨2, 1⟩ : GaussianInt)} ≠
        Ideal.span {(⟨2, -1⟩ : GaussianInt)} := by
  sorry
```
:::
