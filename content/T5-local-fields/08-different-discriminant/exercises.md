---
title: Exercises
---

::: exercise exr:ldif-quartic-five {level=1}
Find the different and the discriminant of $\mathbb{Q}_5(\sqrt[4]5)$ over $\mathbb{Q}_5$, once from a derivative and once from @thm:ldif-exponent. Do the same for $\mathbb{Q}_p(\sqrt[n]p)$ with $p \nmid n$.
:::

::: exercise exr:ldif-quadratic {level=1}
Let $m \neq 1$ be a squarefree whole number. Find the discriminant of $\mathbb{Q}(\sqrt m)$ from its local parts, and compare it with the result of T2.
:::

::: exercise exr:ldif-zeta-sixteen {level=1}
Compute $d(L/\mathbb{Q}_2)$ for $L = \mathbb{Q}_2(\zeta_{16})$ in two ways: from the polynomial $x^8 + 1$ and with Hilbert's formula.
:::

::: exercise exr:ldif-cbrt-twelve {level=1}
Find the discriminant of $\mathbb{Q}(\sqrt[3]{12})$ from its completions. What is the index of $\mathbb{Z}[\sqrt[3]{12}]$ in the ring of integers?
:::

::: exercise exr:ldif-quadratic-eisenstein {level=2}
Let $x^2 + ax + b$ be an Eisenstein polynomial over $\mathbb{Z}_2$. Show that the field of a root has $d = 2$ if $v_2(a) = 1$, and $d = 3$ if $v_2(a) \geq 2$. Which of the six ramified quadratic extensions of $\mathbb{Q}_2$ belong to the first case?
:::

::: exercise exr:ldif-trace {level=2}
Let the residue extension of $L/K$ be separable. Show that $\operatorname{Tr}_{L/K}(\mathcal{O}_L) = \mathcal{O}_K$ if and only if $L/K$ is tame.
:::

::: exercise exr:ldif-composite {level=2}
Let $E_1$ and $E_2$ be number fields in $\mathbb{C}$ with discriminants $d_1$ and $d_2$ that have no common prime factor, and let $E = E_1E_2$.

1. Show that $\mathfrak{D}_{E/\mathbb{Q}} = \mathfrak{D}_{E_1/\mathbb{Q}}\,\mathfrak{D}_{E_2/\mathbb{Q}}\,\mathcal{O}_E$. Hint: compute the exponent of a prime $\mathfrak{P}$ of $E$ over $p$. The completion $E_\mathfrak{P}$ is the composite of the completions of $E_1$ and $E_2$.
2. Conclude that $\lvert d_E \rvert = \lvert d_1 \rvert^{[E : E_1]}\,\lvert d_2 \rvert^{[E : E_2]}$.
3. Find the discriminant of $\mathbb{Q}(\zeta_{15})$.
:::

::: exercise exr:ldif-fifth-roots {level=2}
Compute the discriminant of $\mathbb{Q}(\sqrt[5]m)$ for $2 \leq m \leq 10$. Which of these fields are equal?
:::

::: exercise exr:ldif-outside-two {level=2}
1. Recall why no number field $E \neq \mathbb{Q}$ is unramified at all primes.
2. Find all quadratic fields that are unramified outside $2$.
3. Show without a list of fields that no cubic field is unramified outside $2$. Use @thm:ldif-exponent and @eq:geon-lower.
:::

::: exercise exr:ldif-upper-cyclotomic {level=2}
Let $L = \mathbb{Q}_p(\zeta_{p^n})$. Compute $v_{\mathbb{Q}_p}(\mathfrak{D}_{L/\mathbb{Q}_p})$ with @eq:ldif-upper from the orders of the groups $G^v$ in @prop:lrmg-cyclotomic. Conclude that
$$ d(L/\mathbb{Q}_p) = p^{n - 1}\bigl( n(p - 1) - 1 \bigr) . $$
:::

::: exercise exr:ldif-bound-reached {level=3}
1. Let $K$ be a finite extension of $\mathbb{Q}_p$ and $e \geq 1$. Find a totally ramified extension $L/K$ of degree $e$ with $d(L/K) = e - 1 + v_L(e)$.
2. Show that the bound in @eq:ldif-finite is reached for $S = \{p\}$ if $n$ is a power of $p$.
3. For which $n$ is there a totally ramified extension $L/\mathbb{Q}_p$ of degree $n$ with $d(L/\mathbb{Q}_p) = n(1 + \lfloor \log_p n \rfloor) - 1$?
:::

::: exercise exr:ldif-degree-p {level=3}
1. Which numbers are the exponent $d(L/\mathbb{Q}_p)$ of a totally ramified extension of degree $p$? Give a polynomial for each of them.
2. Which of them belong to Galois extensions?
:::

::: exercise exr:ldif-s3 {level=3}
Let $m > 1$ be cube-free, and let $E$ be the splitting field of $x^3 - m$ over $\mathbb{Q}$. Show that
$$ d_E = -3^a\prod_{q \mid m,\ q \neq 3} q^4 , \qquad a = \begin{cases} 11 & \text{if } 3 \mid m , \\ 3 & \text{if } m \equiv \pm1 \pmod 9 , \\ 7 & \text{otherwise.} \end{cases} $$
Check @ex:ldif-sextic.
:::

::: exercise exr:ldif-noether {level=3}
Let $L/K$ be a totally ramified cyclic extension of degree $e$ with the group $G$ and with a separable residue extension.

1. Let $L/K$ be tame, and let $K$ contain a root of unity of order $e$. Find a $y \in \mathcal{O}_L$ whose conjugates $\sigma(y)$, $\sigma \in G$, are a basis of $\mathcal{O}_L$ over $\mathcal{O}_K$. Hint: use a uniformizer with $\Pi^e \in K$, and add its powers.
2. Suppose that such a $y$ exists. Show that $L/K$ is tame.
:::

::: exercise exr:ldif-index {level=3}
Let $x \in \mathcal{O}_L$ with $L = K(x)$ and the minimal polynomial $g(X)$, and let $j = v_K(\det M)$, where $M$ is the matrix that expresses $1, x, \dots, x^{n - 1}$ in a basis of $\mathcal{O}_L$ over $\mathcal{O}_K$.

1. Show that $v_K(\operatorname{disc}g) = v_K(\mathfrak{d}_{L/K}) + 2j$.
2. Find $j$ for the polynomials $x^2 - 5$ and $x^3 - 12$ over $\mathbb{Q}_2$.
:::

::: exercise exr:ldif-conductors {level=4 source=serre1979}
Let $L/K$ be a Galois extension of local fields with an abelian group $G$, and let $\hat G$ be the group of the homomorphisms $\chi : G \to \mathbb{C}^\times$. For $\chi \neq 1$ let $v(\chi)$ be the largest number $v$ for which $\chi$ is not trivial on $G^v$, and let $c(\chi) = v(\chi) + 1$. Let $c(1) = 0$.

1. Show that $c(\chi)$ is a whole number.
2. Let $L/K$ be cyclic of degree $p^2$ and totally ramified, with the upper breaks $v_1 < v_2$. Compute $d(L/K)$ with @eq:ldif-upper, and show that it is $\sum_\chi c(\chi)$.
3. Show for all abelian $G$ that $v_K(\mathfrak{d}_{L/K}) = \sum_{\chi \in \hat G} c(\chi)$.
4. Check this for $\mathbb{Q}_3(\zeta_9)$.
:::

::: exercise exr:ldif-compute-cubic {level=2 compute=true}
Take the polynomials $x^3 + bx^2 + cx + d$ with $-1 \leq b \leq 1$, $-5 \leq c \leq 5$ and $1 \leq d \leq 6$. Keep the irreducible ones, and compute the discriminant of each field with @alg:ldif-discriminant. For how many polynomials is $\mathbb{Z}[x]/(h)$ the ring of integers? Which discriminants with $\lvert d_E \rvert \leq 100$ occur?
:::

::: exercise exr:ldif-lean-gaussian {level=1 lean=true}
In Mathlib `differentIdeal A B` is the different of `B` over `A`. The theorem `aeval_derivative_mem_differentIdeal` is part 1 of @prop:ldif-derivative. Let $L$ be a number field that is generated by an integer $x$ with the minimal polynomial $X^2 + 1$. Prove that $2$ lies in the different.

```lean
import Mathlib.RingTheory.DedekindDomain.Different
import Mathlib.NumberTheory.NumberField.Basic

open Polynomial NumberField

example (L : Type*) [Field L] [NumberField L] (x : 𝓞 L)
    (hx : Algebra.adjoin ℚ {(x : L)} = ⊤) (hm : minpoly ℤ x = X ^ 2 + 1) :
    (2 : 𝓞 L) ∈ differentIdeal ℤ (𝓞 L) := by
  sorry
```
:::

## Talk about it

- Two students computed the discriminant of the same cubic field. One used an integral basis, and the other one used the completions. What does each of them know at the end that the other one does not know?
- The different is an ideal of the larger ring, and the discriminant is an ideal of the smaller one. Which of the two would you keep if you could keep only one? Look at @pit:ldif-global before you decide.
- Compare @fig:ldif-hilbert and @fig:ldif-upper. What stays the same, and what changes, if $L$ is replaced by a larger extension?
- Hermite's theorem gives finitely many fields for a bounded discriminant, and @thm:ldif-finite for given ramified primes. Why is the second theorem false for the separable extensions of $\mathbb{F}_p(t)$ of degree $p$?
- *Teach it.* Explain in five minutes why $-2700$ becomes $-300$ for $\mathbb{Q}(\sqrt[3]{10})$. Use @fig:ldif-opening, and let your listener treat $\mathbb{Q}(\sqrt[3]{17})$.
- Project: choose a set of two primes, for example $\{2, 5\}$ or $\{3, 7\}$. Search for cubic fields that are unramified outside your set with the program of this chapter. Make a table with a polynomial, the discriminant and the places over the two primes. Which exponents of the theorem occur, and which do not?
