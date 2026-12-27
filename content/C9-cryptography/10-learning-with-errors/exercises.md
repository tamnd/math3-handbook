---
title: Exercises
---

::: exercise exr:latw-two-bases {level=1}
Show that the rows $(23, 14)$, $(37, 23)$ and the rows $(4, 1)$, $(1, 3)$ are two bases of the running lattice $L = \{(x, y) \in \mathbb{Z}^2 : y \equiv 3x \pmod{11}\}$. Find the integer matrix $U$ with $\det U = \pm 1$ that takes the second basis to the first, as in @prop:latw-bases.
:::

::: exercise exr:latw-dual {level=1}
Let $B$ have the rows $(1, 3)$ and $(3, -2)$.

1. Compute $D = (B^{-1})^{\mathsf T}$, and check that its rows lie in $\frac{1}{11}\{(u, v) \in \mathbb{Z}^2 : u + 3v \equiv 0 \pmod{11}\}$.
2. Turn the two rows of $B$ by a right angle and divide them by $11$. Show that you get a basis of $L^*$.
3. Prove the general fact of @sec:latw-opening: for a lattice $L$ in $\mathbb{R}^2$, the lattice $L$ turned by a right angle and divided by $\det L$ is $L^*$.
:::

::: exercise exr:latw-regev-decrypt {level=1}
Take the key of @ex:latw-regev-small: $q = 29$, $n = 2$ and the secret $s = (5, 11)$. Decrypt the ciphertexts $(u, v) = ((23, 21), 12)$ and $(u, v) = ((25, 27), 17)$. Each one was made from a vector $x$ with two entries $1$. Find $x$ from $u$ and the columns of $A$, and find the error sum $E$ in each case.
:::

::: exercise exr:latw-no-errors {level=1}
Let $q = 11$ and $n = 2$. Two samples without errors are $a = (5, 1)$ with $b = 7$ and $a = (2, 8)$ with $b = 3$.

1. Find the secret $s$ by Gaussian elimination modulo $11$.
2. Now the values are $b = 6$ and $b = 4$, with errors in $\{-1, 0, 1\}$. Do the same elimination. How far is its answer from your $s$, and why does an error of size $1$ move the answer so far?
:::

::: exercise exr:latw-shortest {level=2}
Prove @cor:latw-shortest. Apply Minkowski's theorem to a cube, and explain how you deal with the strict inequality in the theorem.
:::

::: exercise exr:latw-regev-correct {level=2}
Prove @prop:latw-regev-correct. First show that $c \equiv E + \mu \frac{q-1}{2} \pmod q$. Then treat $\mu = 0$ and $\mu = 1$ apart, and in the case $\mu = 1$ also the signs of $E$. Explain why the case $E = -130$ with $q = 521$ of @sec:latw-regev decrypts wrongly.
:::

::: exercise exr:latw-ajtai-hash {level=2}
Prove @prop:latw-ajtai-hash. For $A = (1, 2, 4, 7)$ and $q = 11$ as in @ex:latw-sis, find two different inputs $x, x' \in \{0, 1\}^4$ with $f_A(x) = f_A(x')$ other than the two pairs of the example.
:::

::: exercise exr:latw-transference {level=2}
Prove that $\lambda_1(L)\, \lambda_1(L^*) \le n$ for every lattice $L$ of full rank in $\mathbb{R}^n$. Compute both sides for the running lattice.
:::

::: exercise exr:latw-primal {level=2}
Prove @prop:latw-primal. For (a), use that $q\mathbb{Z}^m \subseteq \Lambda_q(A)$ and count the classes.
:::

::: exercise exr:latw-regev-numbers {level=2}
1. Let $n = 4$, $q = 97$ and $m = 20$, with errors in $\{-1, 0, 1\}$. Show that Regev's scheme always decrypts correctly, and that the bound @eq:latw-leftover says nothing.
2. With $n = 4$ and $q = 97$, find the least $m$ for which @eq:latw-leftover is at most $2^{-20}$. Show that no $m$ gives both this bound and the guarantee of @prop:latw-regev-correct for errors in $\{-1, 0, 1\}$.
3. Take part (b) of @thm:latw-regev-worst-case with $n = 256$ and the prime $q = 65537$. Compute $\alpha$, $\alpha q$ and the least $m$ for $c$ close to $0$. Compare the width $\alpha q \sqrt m$ of the noise with $q/4$, and check the condition $\alpha q > 2\sqrt n$ of part (a).
:::

::: exercise exr:latw-quadratic-form {level=3}
The running lattice holds the point $(1, 3)$ and $2 \cdot 1^2 + 3^2 = 11$.

1. Show that $2x^2 + y^2$ is a multiple of $11$ for every $(x, y)$ in the running lattice.
2. Apply Minkowski's theorem to the ellipse $2x^2 + y^2 < 22$ to show that $11 = 2x^2 + y^2$ for some integers $x$ and $y$.
3. Let $p$ be an odd prime for which $-2$ is a square modulo $p$. Prove that $p = 2x^2 + y^2$ for some integers $x$ and $y$.
:::

::: exercise exr:latw-babai {level=3}
Let the basis of @alg:latw-babai satisfy $\lvert b_{i+1}^* \rvert^2 \ge \frac12 \lvert b_i^* \rvert^2$ for every $i$, as an LLL-reduced basis does by @eq:latw-lll-decay. Prove that the output $w$ satisfies $\lvert t - w \rvert \le 2^{n/2} \operatorname{dist}(t, L)$. Compare the coefficients of $w$ and of a closest point $v$, and look at the largest index where they differ.
:::

::: exercise exr:latw-normal-form {level=3}
Prove @prop:latw-normal-form. Then show how a solver for the instance $(A', b')$ with the short secret gives back the original secret $s$, and how many samples the change costs.
:::

::: exercise exr:latw-subset-sum {level=3}
Let $q$ be a prime with $q > 2^{n^2}$, let $s \in \{0, 1\}^n$, and let one sample of LWE without errors be $a \in \mathbb{Z}_q^n$ uniform and $b = \langle s, a \rangle \bmod q$. Let $K$ be a large integer, and let $L \subset \mathbb{Z}^{n+2}$ have the basis rows $(e_i, 0, K a_i)$ for $i = 1, \ldots, n$, $(0, 1, K b)$ and $(0, 0, K q)$.

1. Show that $(s, -1, 0) \in L$, of length at most $\sqrt{n + 1}$.
2. Show that for each fixed $y \in \mathbb{Z}^n$ with $0 < \max_i \lvert y_i \rvert < q$, the probability over $a$ that $\langle y, a \rangle \equiv 0 \pmod q$ is $1/q$.
3. Let $R = 2^{(n+1)/2} \sqrt{n+1}$. Show that, except with probability at most $(2R + 1)^{n+1}/q$, every vector of $L$ of length at most $R$ with last entry $0$ is an integer multiple of $(s, -1, 0)$.
4. Conclude that for large $n$ and $K > R$, @alg:latw-lll finds $s$ for most $a$.
:::

::: exercise exr:latw-many-bits {level=3}
Let $S \in \mathbb{Z}_q^{\ell \times n}$ be a matrix of secrets and let the public key be $(A, B)$ with $B = SA + E \bmod q$, where $E \in \mathbb{Z}^{\ell \times m}$ has entries from $\chi$. To encrypt $\mu \in \{0, 1\}^\ell$, draw $x \in \{0, 1\}^m$ and send $u = A x^{\mathsf T}$ and $v = B x^{\mathsf T} + \mu^{\mathsf T} \frac{q-1}{2}$.

1. Write the decryption, and prove that it returns $\mu$ when each row of $E$ meets the condition of @prop:latw-regev-correct.
2. Fix two messages $\mu_0 \ne \mu_1$. Prove a bound like @thm:latw-regev-secure for them, with $2\ell$ algorithms for decision LWE, one for each row of $B$ and each message, and the leftover term for $\lvert Y \rvert = q^{n + \ell}$.
3. Let $n = 4$, $q = 521$ and $\ell = 4$. Find the least $m$ for which the leftover term is at most $2^{-20}$, and check that the scheme still always decrypts with errors in $\{-1, 0, 1\}$.
4. Compare the length of the key and of a ciphertext with $\ell$ copies of the scheme of @def:latw-regev.
:::

::: exercise exr:latw-search-decision {level=3}
1. In @thm:latw-search-decision let $n = 4$, $q = 97$, $m = 20$, $\varepsilon = 0.1$ and $\delta = 0.01$. Compute $N$, the number of runs of $\mathcal{D}$ and the number of samples.
2. The proof adds a fresh uniform $t$ to the secret in each batch. Give a distinguisher for which the proof fails without $t$.
3. Let $q = 16$. Which step of the proof fails, and for which guesses $g$?
:::

::: exercise exr:latw-ajtai {level=4 source=ajtai1996}
Fill in the plan of @thm:latw-ajtai that follows the theorem. Let $L$ have the basis $B$ and let $S$ be a set of $n$ independent vectors of $L$, all of length at most $\ell$. Draw $v_1, \ldots, v_m$ from $D_{L, s}$, and let $a_i = v_i B^{-1} \bmod q$ be the columns of $A$.

1. Show that a solution $z$ of SIS for $A$ gives the vector $w = \frac1q \sum_i z_i v_i$ of $L$, with $\lvert w \rvert \le \beta \sqrt m \max_i \lvert v_i \rvert / q$.
2. Show that $A$ is within $m \varepsilon/(1 - \varepsilon)$ of uniform when $s \ge q\, \eta_\varepsilon(L)$.
3. Take as given that $S$ allows sampling from $D_{L, s}$ for every $s \ge \ell \sqrt{\ln n}$, and that the samples have length at most $s \sqrt n$ except with negligible probability. For which $q$ is $\lvert w \rvert \le \ell/2$?
4. Explain why the steps stop only when $\ell$ is at most $\beta \cdot \mathrm{poly}(n)\, \lambda_n(L)$, using @eq:latw-smoothing-upper. What must one still prove so that the new vectors $w$ span $\mathbb{R}^n$?
:::

::: exercise exr:latw-peikert {level=4 source=peikert2009}
This exercise works out the test of @sec:latw-worst-case. Let $M$ be a lattice of full rank in $\mathbb{R}^n$, and let $\mathcal{O}$ solve $\mathrm{BDD}_d$ on $M$.

1. Let $P$ be the cell of a basis of $M$. Show that $\mathcal{O}'(x) = \mathcal{O}(x \bmod P) + (x - x \bmod P)$ also solves $\mathrm{BDD}_d$, and that $\mathcal{O}'(x + u) = \mathcal{O}'(x) + u$ for every $u \in M$.
2. The test draws $z$ uniformly from the ball of radius $d$ about $0$, and accepts if $\mathcal{O}'(z) = 0$. Show that it always accepts when $\lambda_1(M) > 2d$.
3. Let $u \in M$ be nonzero. Show that the uniform laws on the balls of radius $d$ about $0$ and about $-u$ have total variation at most $n \lvert u \rvert/(2d)$. Use the ball of radius $d - \lvert u \rvert/2$ about $-u/2$.
4. Show that the test accepts with probability at most $\frac12 + \frac{n \lvert u \rvert}{4d}$. Conclude that the test tells $\lambda_1(M) \le d/n$ from $\lambda_1(M) > 2d$.
5. Explain in words why, combined with @prop:latw-bdd-lwe for $L = M^*$, the test needs a modulus $q$ about $2^{n/2}$.
:::

::: exercise exr:latw-nonce-compute {level=2 compute=true}
Program @alg:latw-nonce-attack, or use the Go package of the chapter. Use the curve of @ex:latw-nonce.

1. With nonces below $K = 256$, run $200$ trials for each $m$ from $4$ to $10$, and compare your rates with the table of @ex:latw-nonce.
2. Repeat with $K = 128$ (three known bits) and with $K = 512$ (one known bit). How many signatures does each case need for a success rate of at least $95$ percent?
3. Compare your numbers with the count of wrong short vectors $1020\, (K/1021)^m$, and explain the result for $K = 512$.
:::

::: exercise exr:latw-lean {level=2 lean=true}
Prove in Lean that a convex symmetric set in the plane of area more than $44 = 4 \det L$ contains a nonzero point of the running lattice. Map the running lattice onto $\mathbb{Z}^2$ by the linear map $(x, y) \mapsto (x, (y - 3x)/11)$, which divides areas by $11$, and use Mathlib's form of Minkowski's theorem, `exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure`.

```lean
import Mathlib.MeasureTheory.Group.GeometryOfNumbers
import Mathlib.MeasureTheory.Measure.Lebesgue.EqHaar
import Mathlib.Algebra.Module.ZLattice.Basic

open MeasureTheory in
example (C : Set (Fin 2 → ℝ))
    (hsym : ∀ x ∈ C, -x ∈ C) (hconv : Convex ℝ C)
    (hvol : 44 < volume C) :
    ∃ p : Fin 2 → ℤ, p ≠ 0 ∧ (11 : ℤ) ∣ p 1 - 3 * p 0 ∧
      (fun i => (p i : ℝ)) ∈ C := by
  sorry
```
:::
