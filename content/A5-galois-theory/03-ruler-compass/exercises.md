---
title: Exercises
---

::: exercise exr:rcc-sqrt-2-sqrt-3 {level=1}
Show that $\sqrt{2 + \sqrt 3} = \frac{\sqrt 6 + \sqrt 2}{2}$. Describe a construction of a segment of length $\sqrt{2 + \sqrt 3}$ from a unit segment, and give a tower of quadratic extensions that contains it.
:::

::: exercise exr:rcc-which-polygons {level=1}
Which of the regular $n$-gons with $n = 6, 9, 10, 15$ and $18$ are constructible? For each one that is, say how to get it from the triangle and the pentagon.
:::

::: exercise exr:rcc-cos-22 {level=1}
Show that $\cos 22.5^\circ = \frac12\sqrt{2 + \sqrt 2}$, and that the angle of $22.5^\circ$ is constructible. What is the degree of $\cos 22.5^\circ$ over $\mathbb{Q}$?
:::

::: exercise exr:rcc-golden {level=1}
The diagonal of a regular pentagon with side 1 is the golden ratio $\phi = \frac{1 + \sqrt 5}{2}$. Show that $\phi = 1 + 2\cos 72^\circ$ and that $\phi^2 = \phi + 1$. Give the tower of quadratic extensions of length 1 that contains $\phi$.
:::

::: exercise exr:rcc-first-step {level=1}
Start from the points 0 and 1. Draw the line through them, the circle with centre 0 through 1, and the circle with centre 1 through 0. Find all the points where two of these three meet, and show that they lie over $\mathbb{Q}(\sqrt 3)$. Which field does @prop:rcc-new-point-degree predict?
:::

::: exercise exr:rcc-trisect-some {level=2}
Show that the angles of $90^\circ$, $45^\circ$ and $3\theta$, for every constructible angle $\theta$, can be trisected. Then use @eq:rcc-triple to show that the angle $\varphi$ with $\cos\varphi = \frac{11}{16}$ can be trisected. (Hint: look for a root $c = \frac{a}{4}$ of $4c^3 - 3c = \frac{11}{16}$ with an integer $a$.)
:::

::: exercise exr:rcc-nine-gon {level=2}
Show that $2\cos 40^\circ$ is a root of $x^3 - 3x + 1$, that this cubic is irreducible over $\mathbb{Q}$, and conclude that the regular 9-gon is not constructible. Check your answer against @lem:rcc-prime-power.
:::

::: exercise exr:rcc-fourth-root {level=2}
Show that $\sqrt[4]{2}$ is constructible and that $\sqrt[3]{2}$ is not. Is $\sqrt[4]{2} + \sqrt[3]{2}$ constructible? Is $\sqrt[3]{2}\cdot\sqrt[3]{4}$?
:::

::: exercise exr:rcc-cos-2pi-9 {level=2}
Find the degree of $\cos(2\pi/9)$ over $\mathbb{Q}$, and of $e^{2\pi i/9}$. Explain why the second is twice the first.
:::

::: exercise exr:rcc-quartic-tower {level=2}
Let $\beta$ be a root of $x^4 - 10x^2 + 1$. Show that $\beta$ is constructible by solving for $\beta^2$, and give a tower of quadratic extensions with $\beta$ at the top. Compare with $\sqrt 2 + \sqrt 3$.
:::

::: exercise exr:rcc-polygon-list {level=2 compute=true}
Use `Phi` and `Constructible` of the package `examples/A5/construct` to list, for $n \leq 300$, the $n$ for which $\varphi(n)$ is a power of 2. Check that it is the list of $n$ that pass @alg:rcc-polygon-test, and count them. Which is the smallest $n > 100$ on the list that is odd?
:::

::: exercise exr:rcc-lean-power-of-two {level=2 lean=true}
@thm:rcc-cube rests on the fact that 3 does not divide a power of 2. Prove it in Lean. The lemma `Nat.Prime.dvd_of_dvd_pow` says that a prime dividing $m^n$ divides $m$, and the tactic `omega` finishes a goal about divisibility by numerals.

```lean
example (n : ℕ) : ¬ (3 ∣ 2 ^ n) := by
  sorry
```
:::

::: lean exr:rcc-lean-power-of-two
:::

::: exercise exr:rcc-phi-power-two {level=3}
Let $n \geq 3$. Show that $\varphi(n)$ is a power of 2 exactly when $n = 2^k p_1 \cdots p_r$ with $p_1, \dots, p_r$ distinct Fermat primes. (Use $\varphi(n) = \prod p^{a-1}(p - 1)$ over the prime powers $p^a$ that divide $n$ exactly.)
:::

::: exercise exr:rcc-trisect-criterion {level=3}
Let an angle $\varphi$ be given by the points 0, 1 and $e^{i\varphi}$, and let $F = \mathbb{Q}(\cos\varphi, \sin\varphi)$ hold the coordinates of the given points.

1. Show that @thm:rcc-tower holds with $\mathbb{Q}$ replaced by $F$: a point is constructible from 0, 1 and $e^{i\varphi}$ exactly when it lies at the top of a tower of quadratic extensions of $F(i)$.
2. Show that $\varphi$ can be trisected exactly when $4x^3 - 3x - \cos\varphi$ has a root in $F$. (Hint: a cubic over a field with no root there is irreducible, and a root of degree 3 cannot lie in a tower of degree $2^n$.)
:::

::: exercise exr:rcc-fermat-form {level=3}
1. Show that if $2^m + 1$ is prime then $m$ is a power of 2.
2. Show that $641 = 5 \cdot 2^7 + 1 = 5^4 + 2^4$, and deduce that $641$ divides $2^{32} + 1$. (Hint: $5 \cdot 2^7 \equiv -1$ mod 641, so $5^4 \cdot 2^{28} \equiv 1$; then use $5^4 \equiv -2^4$.)
3. Show that two distinct numbers $2^{2^j} + 1$ and $2^{2^k} + 1$ are coprime.
:::

::: exercise exr:rcc-countable {level=3}
Prove that the set of constructible numbers is countable, by listing the constructions. Deduce that some real number is not constructible. Then show that the field of constructible numbers is not a finite extension of $\mathbb{Q}$, but that every one of its elements is algebraic.
:::

::: exercise exr:rcc-wantzel {level=4 source=wantzel1837}
Wantzel's paper of 1837 has no fields and no degrees of extensions. It works with equations and chains of square roots.

1. Suppose a root of an equation with rational coefficients is given by a chain of square roots of length $n$, each one of a number built from the ones before. Show that the chain gives a tower of quadratic extensions, and that the degree of the irreducible equation of the root divides $2^n$. This is @thm:rcc-wantzel in his language.
2. Apply this to $x^3 - 2 = 0$ and to $4x^3 - 3x - a = 0$, where $a = \cos 3\theta$. Show that the cubic has no rational root for $a = \pm\frac12, \pm\frac14, \pm\frac34$, and that it has one for $a = \pm\frac{11}{16}$. Compare with @exr:rcc-trisect-some.
3. Show from @lem:rcc-prime-power that the regular $p$-gon with $p$ prime needs $p - 1$ to be a power of 2, and that the regular $p^2$-gon with $p$ odd is never constructible.
:::

::: exercise exr:rcc-gauss {level=4 source=gauss1801}
In the last section of the Disquisitiones Arithmeticae, Gauss states that the regular $n$-gon can be constructed when $n$ is a power of 2 times distinct primes of the form $2^m + 1$. He also claims that no other $n$ works, without printing a proof.

1. Check his list of the $n \leq 300$ with the program of @exr:rcc-polygon-list.
2. Show that the claim he did not prove is @thm:rcc-polygon-necessary.
3. Let $\zeta = e^{2\pi i/17}$, and let $S = \{1, 2, 4, 8, 9, 13, 15, 16\}$ be the nonzero squares mod 17. Show that $\sum_{k \in S}\zeta^k$ and the sum of $\zeta^k$ over the other eight nonzero residues are the roots of $x^2 + x - 4$. This is the first step of Gauss's construction of the 17-gon.
:::
