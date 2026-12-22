---
title: Exercises
---

::: exercise exr:idfn-norm-three {level=1}
Let $\mathfrak{p}_3 = (3, 1 + \sqrt{-5})$ in $\mathbb{Z}[\sqrt{-5}]$. Show that its norm is $3$. Find the Hermite normal form of $\mathfrak{p}_3^2$, and a generator of this ideal.
:::

::: exercise exr:idfn-minus-six {level=1}
Let $\mathfrak{a} = (2, \sqrt{-6})$ and $\mathfrak{b} = (3, \sqrt{-6})$ in $\mathbb{Z}[\sqrt{-6}]$.

1. Show that $\mathfrak{a}^2 = (2)$ and that $\mathfrak{a}$ is not principal.
2. Use $\mathfrak{a}$ and $\mathfrak{b}$ to explain the two factorizations $6 = 2 \cdot 3 = -(\sqrt{-6})^2$.
:::

::: exercise exr:idfn-prime-norm {level=1}
Show that an ideal of $\mathcal{O}_K$ whose norm is a prime number is a prime ideal. Is the norm of every prime of $K$ a prime number?
:::

::: exercise exr:idfn-gauss-four {level=1}
Find all ideals of norm $4$ in $\mathbb{Z}[i]$, and all ideals of norm $5$.
:::

::: exercise exr:idfn-primes {level=2}
Prove @prop:idfn-primes. You may use @exr:nfld-infinitely-many-primes.
:::

::: exercise exr:idfn-norm-inside {level=2}
Show that $\operatorname{N}\mathfrak{a} \in \mathfrak{a}$ for every nonzero ideal $\mathfrak{a}$ of $\mathcal{O}_K$. Is $\operatorname{N}\mathfrak{a}$ always the least positive integer in $\mathfrak{a}$?
:::

::: exercise exr:idfn-finite {level=2}
Prove @prop:idfn-finite with @exr:idfn-norm-inside.
:::

::: exercise exr:idfn-pid-gcd {level=2}
Let $R$ be a principal ideal domain, and let $(a, b) = (g)$ with $a, b \in R$.

1. Show that $g$ is a greatest common divisor of $a$ and $b$, and that $g = ra + sb$ with $r, s \in R$.
2. Show that $2$ and $1 + \sqrt{-5}$ have the greatest common divisor $1$ in $\mathbb{Z}[\sqrt{-5}]$, but that $1$ is not of the form $2r + (1 + \sqrt{-5})s$.
:::

::: exercise exr:idfn-prime-to-six {level=2}
Find an ideal of $\mathbb{Z}[\sqrt{-5}]$ in the class of $\mathfrak{p}_2 = (2, 1 + \sqrt{-5})$ with a norm prime to $6$. Which $\lambda \in \mathbb{Q}(\sqrt{-5})$ carries $\mathfrak{p}_2$ to it?
:::

::: exercise exr:idfn-minus-13 {level=2}
Show that the only integer solutions of $y^2 + 13 = x^3$ are $(17, 70)$ and $(17, -70)$. Use that $\operatorname{Cl}(\mathbb{Q}(\sqrt{-13}))$ has order $2$ (@prop:idfn-class-26).
:::

::: exercise exr:idfn-units-modulo {level=3}
Let $\mathfrak{a}$ be a nonzero ideal of $\mathcal{O}_K$.

1. Show that $\mathcal{O}_K/\mathfrak{a}$ has $\operatorname{N}\mathfrak{a}\prod_{\mathfrak{p} \mid \mathfrak{a}}\bigl(1 - \frac{1}{\operatorname{N}\mathfrak{p}}\bigr)$ units.
2. State the analogue of Euler's theorem $a^{\varphi(m)} \equiv 1 \pmod m$ for ideals.
3. How many units has $\mathbb{Z}[\sqrt{-5}]/(6)$?
:::

::: exercise exr:idfn-class-prime-to {level=3}
Let $\mathfrak{b}$ be a nonzero ideal of $\mathcal{O}_K$. Show that every class of $\operatorname{Cl}(K)$ contains an ideal of $\mathcal{O}_K$ that is coprime to $\mathfrak{b}$.
:::

::: exercise exr:idfn-minus-14 {level=3}
Work in $\mathbb{Z}[\sqrt{-14}]$, where $81 = 3^4 = (5 + 2\sqrt{-14})(5 - 2\sqrt{-14})$.

1. Show that $3$ and $5 \pm 2\sqrt{-14}$ are irreducible. So $81$ has factorizations of the lengths $4$ and $2$.
2. Let $\mathfrak{p} = (3, 1 + \sqrt{-14})$. Show that $\mathfrak{p}^4 = (5 + 2\sqrt{-14})$, and find the order of $[\mathfrak{p}]$.
:::

::: exercise exr:idfn-extension {level=3}
Prove @lem:idfn-extension. Hint: for $x \in \mathfrak{a}\mathcal{O}_L \cap K$ look at $x\mathfrak{a}^{-1}$.
:::

::: exercise exr:idfn-gcd {level=3}
Let $a, b \in \mathcal{O}_K$, not both $0$, and assume that some power of the ideal $(a, b)$ is principal. This is so for all $a, b$ when $\operatorname{Cl}(K)$ is finite.

1. Show that there are a number field $L \supseteq K$ and $g, r, s \in \mathcal{O}_L$ such that $g$ divides $a$ and $b$ in $\mathcal{O}_L$ and $g = ra + sb$.
2. Show that every common divisor of $a$ and $b$ in $\mathcal{O}_L$ divides $g$.
3. Find $r$ and $s$ for $a = 2$, $b = 1 + \sqrt{-5}$ and $g = \sqrt 2$.
:::

::: exercise exr:idfn-carlitz-converse {level=4 source=carlitz1960}
Assume that every class of $\operatorname{Cl}(K)$ contains a prime of $K$.

1. Let $c \in \operatorname{Cl}(K)$ have the finite order $m \geq 3$. Use a prime in $c$ and a prime in $c^{-1}$ to find an integer with factorizations of the lengths $2$ and $m$.
2. Let $\operatorname{Cl}(K)$ have more than two elements, all with $c^2 = 1$. Find an integer with factorizations of the lengths $2$ and $3$.
3. Conclude for finite $\operatorname{Cl}(K)$: if $\mathcal{O}_K$ is a half-factorial domain, then $\operatorname{Cl}(K)$ has at most two elements.
4. Find a rational integer with factorizations of the lengths $2$ and $6$ in $\mathbb{Z}[\sqrt{-26}]$.
:::

::: exercise exr:idfn-compute {level=2 compute=true}
Write a program for ideals of imaginary quadratic fields. Find all ideals of norm at most $50$ in the ring of integers of $\mathbb{Q}(\sqrt{-23})$ and sort them into classes. How many classes are there, and how many ideals has each? Which numbers $m \leq 50$ are norms of ideals, but not norms of elements?
:::

::: exercise exr:idfn-lean {level=2 lean=true}
Prove that the ideal $(a)$ of $\mathbb{Z}[i]$ has the norm $x^2 + y^2$ for $a = x + yi$. The library has `Ideal.absNorm_span_singleton` for the norm of a principal ideal and `Algebra.norm_eq_matrix_det` for the norm as a determinant in a basis. The basis $1, i$ is given.

```lean
import Mathlib.RingTheory.Ideal.Norm.AbsNorm
import Mathlib.NumberTheory.Zsqrtd.GaussianInt
import Mathlib.RingTheory.DedekindDomain.PID

/-- The basis `1, i` of the Gaussian integers. -/
noncomputable def basisOneI : Module.Basis (Fin 2) ℤ GaussianInt :=
  .ofEquivFun
    { toFun := fun z => ![z.re, z.im]
      invFun := fun v => ⟨v 0, v 1⟩
      map_add' := fun x y => by ext i; fin_cases i <;> simp
      map_smul' := fun c x => by ext i; fin_cases i <;> simp
      left_inv := fun x => by simp
      right_inv := fun v => by ext i; fin_cases i <;> simp }

example (a : GaussianInt) :
    Ideal.absNorm (Ideal.span {a}) = (a.re ^ 2 + a.im ^ 2).natAbs := by
  sorry
```
:::
