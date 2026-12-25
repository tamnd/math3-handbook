---
title: Exercises
---

::: exercise exr:nrmd-one-plus {level=1}
Let $\theta = \sqrt[3]{2}$ and $K = \mathbb{Q}(\theta)$. Find the norm and the trace of $1 + \theta$, once by @eq:nrmd-cubic-form and once from the minimal polynomial of $1 + \theta$.
:::

::: exercise exr:nrmd-not-defined {level=1}
Let $K = \mathbb{Q}(\sqrt3)$.

1. Why is $\operatorname{disc}(1, 2\sqrt3, 5)$ not defined?
2. Show that $\operatorname{disc}(1, 5\sqrt3) = 300$. What is the index of $5\sqrt3$?
:::

::: exercise exr:nrmd-cubic-formula {level=1}
Write @eq:nrmd-trinomial for $n = 3$, and compare the result with A5, @prop:cgal-cubic-formula. For which integers $b$ is the discriminant of $x^3 - 3x + b$ positive?
:::

::: exercise exr:nrmd-unit-test {level=1}
Is $2 + \sqrt3$ a unit of the ring of integers of $\mathbb{Q}(\sqrt3)$? Find its inverse. Answer the same question for $1 + \sqrt3$.
:::

::: exercise exr:nrmd-units {level=2}
Prove @prop:nrmd-units.

1. Let $\alpha \in \mathcal{O}_K$ with $\alpha \neq 0$. Show that $\operatorname{N}(\alpha)/\alpha$ is a product of algebraic integers and an element of $K$.
2. Show that a unit has norm $1$ or $-1$.
3. Show the converse with part 1.
:::

::: exercise exr:nrmd-biquadratic {level=2}
Let $\alpha = a + b\sqrt2 + c\sqrt3 + d\sqrt6$, with $a, b, c, d \in \mathbb{Q}$, be an integer of $\mathbb{Q}(\sqrt2, \sqrt3)$.

1. Take the trace to each of the three quadratic subfields, and show that $2a$, $2b$, $2c$ and $2d$ are integers.
2. Take the norm to $\mathbb{Q}(\sqrt2)$. Show that $a$ and $c$ are integers, and that $2b \equiv 2d \pmod 2$.
3. Deduce that $1, \sqrt2, \sqrt3, \frac{\sqrt2 + \sqrt6}{2}$ is an integral basis.
:::

::: exercise exr:nrmd-minus-283 {level=2}
Let $a$ be a root of $x^4 - x - 1$. Show that this polynomial is irreducible, that $K = \mathbb{Q}(a)$ has the discriminant $-283$, and that $\mathcal{O}_K = \mathbb{Z}[a]$. How many real roots does the polynomial have?
:::

::: exercise exr:nrmd-sign {level=2}
Prove @prop:nrmd-sign. Let $S = (\sigma_i(w_j))$. Compare the matrix $\overline{S}$ of the complex conjugates with $S$, and find a relation between $\overline{\det S}$ and $\det S$.
:::

::: exercise exr:nrmd-one-minus-zeta {level=2}
Let $\zeta = \zeta_5$ and $K = \mathbb{Q}(\zeta)$.

1. Show that $\operatorname{N}(1 - \zeta) = 5$.
2. Show that $(1 - \zeta^2)/(1 - \zeta)$ is a unit of $\mathcal{O}_K$, and find its inverse as a polynomial in $\zeta$.
3. Deduce that $5$ is $(1 - \zeta)^4$ times a unit.
:::

::: exercise exr:nrmd-cube-root-12 {level=2}
Let $\theta = \sqrt[3]{12}$. Find an integral basis and the discriminant of $\mathbb{Q}(\theta)$ without @prop:nrmd-pure-cubic. Use the number $\theta^2/2$ and @lem:nrmd-eisenstein for two polynomials.
:::

::: exercise exr:nrmd-trinomial {level=3}
Prove @prop:nrmd-trinomial. Let $f(x) = x^n + ax + b$ have the roots $a_1, \dots, a_n$.

1. For $b \ne 0$ show that $a_if'(a_i) = -(n - 1)a\,a_i - nb$.
2. Compute the product over $i$, first for $a \neq 0$ and then for $a = 0$.
3. Do the case $b = 0$ directly.
:::

::: exercise exr:nrmd-pure-cubic {level=3}
Prove @prop:nrmd-pure-cubic. Let $\theta' = \theta^2/k$ and $\Lambda = \mathbb{Z} + \mathbb{Z}\theta + \mathbb{Z}\theta'$.

1. Show that $\operatorname{disc}(1, \theta, \theta') = -27h^2k^2$.
2. Show that $\mathbb{Z}[\theta]$ and $\mathbb{Z}[\theta']$ are in $\Lambda$, and that no prime $p \mid hk$ divides $[\mathcal{O}_K : \Lambda]$.
3. Let $3 \nmid m$. Show that the polynomial $(x + m)^3 - m$ is Eisenstein at $3$ exactly when $m \not\equiv \pm 1 \pmod 9$.
4. Let $m \equiv \varepsilon = \pm 1 \pmod 9$. Put $\eta = \varepsilon\theta$ and $\nu = (\eta - 1)^2/3$, and write $\eta^3 = 1 + 9t$. Show that $\nu$ is a root of $x^3 - x^2 + (1 + 6t)x - 3t^2$. Then find the third basis element in $k(\nu + \eta)$, and finish the proof.
:::

::: exercise exr:nrmd-no-sum {level=3}
Let $M = \mathbb{Q}(i, \sqrt5)$ and $\omega = \frac{1 + \sqrt5}{2}$. By @ex:nrmd-i-sqrt5 the numbers $1, i, \omega, i\omega$ are an integral basis of $M$.

1. Let $\alpha = a + b$ be an integer of $M$ with $a \in \mathbb{Q}(i)$ and $b \in \mathbb{Q}(\sqrt5)$. Show that $\alpha = x + yi + z\omega$ with $x, y, z \in \mathbb{Z}$.
2. Show that $\operatorname{disc}(1, \alpha, \alpha^2, \alpha^3) = 400\,\bigl(y^2z^2(4y^2 + 5z^2)\bigr)^2$. Deduce that $\mathcal{O}_M \neq \mathbb{Z}[\alpha]$.
3. Show that $\mathcal{O}_M = \mathbb{Z}[i\omega]$. So $M$ has a power basis, but its generator is not of the form $a + b$.
:::

::: exercise exr:nrmd-81 {level=3}
Let $a$ be a root of $f(x) = x^3 - 3x + 1$ and $K = \mathbb{Q}(a)$.

1. Show that $d_K = 81$ and $\mathcal{O}_K = \mathbb{Z}[a]$.
2. Show that $a^2 - 2$ is a root of $f(x)$ too. Find the third root, and deduce that $K$ is a Galois extension of $\mathbb{Q}$.
3. Show for every cubic number field $K$: if $K$ is Galois over $\mathbb{Q}$, then $d_K$ is a square.
:::

::: exercise exr:nrmd-zeta-9 {level=3}
Let $\zeta = \zeta_9$, with the minimal polynomial $\Phi_9(x) = x^6 + x^3 + 1$. Show that $\operatorname{disc}\mathbb{Z}[\zeta] = -3^9 = -19683$, and that $\mathbb{Z}[\zeta]$ is the ring of integers of $\mathbb{Q}(\zeta)$.
:::

::: exercise exr:nrmd-many-monogenic {level=4 source=kedlaya2012}
Let $n \ge 2$. Show that there are infinitely many number fields $K$ of degree $n$ with $\mathcal{O}_K = \mathbb{Z}[a]$ for some $a$.

Kedlaya proves more: for every $n$ there are infinitely many irreducible monic polynomials of degree $n$ with a squarefree discriminant, also with exactly $r$ real roots, for every $r \le n$ with $n - r$ even. For the statement here there is an elementary way. Take $x^n - m$ with a squarefree $m > 1$ such that $m \equiv 1 + q \pmod{q^2}$ for every prime $q \mid n$.

1. Show that there are infinitely many such $m$.
2. Show that no prime divisor of $m$ divides the index of $\theta = \sqrt[n]{m}$.
3. Show that no prime $q \mid n$ divides the index. For $n = q^e$ use a shift by $m$. In general let $n = q^el$ with $q \nmid l$, and use the trace to $\mathbb{Q}(\theta^l)$.
:::

::: exercise exr:nrmd-all-cubics {level=2 compute=true}
Take all irreducible polynomials $x^3 + ax + b$ with $a, b \in \mathbb{Z}$, $\lvert a\rvert \le 5$ and $\lvert b\rvert \le 5$.

1. Compute an integral basis and the discriminant of each field with @alg:nrmd-basis.
2. How many polynomials have index $1$, and what are the other indexes?
3. How many different discriminants occur? Check @prop:nrmd-sign and @thm:nrmd-stickelberger for each of them.
:::

::: exercise exr:nrmd-lean {level=2 lean=true}
Let $T$ be the matrix of the multiplication by $\sqrt[3]{2}$ in the basis $1, \sqrt[3]{2}, \sqrt[3]{4}$. The matrix of the traces of the products of the three basis elements has the entries $\operatorname{tr}(T^{i+j})$ with $0 \le i, j \le 2$. Prove in Lean that its determinant is $-108$.

```lean
import Mathlib

example :
    (Matrix.of fun i j : Fin 3 =>
      Matrix.trace ((!![0, 0, 2; 1, 0, 0; 0, 1, 0] :
        Matrix (Fin 3) (Fin 3) ℤ) ^ (i.val + j.val))).det = -108 := by
  sorry
```
:::
