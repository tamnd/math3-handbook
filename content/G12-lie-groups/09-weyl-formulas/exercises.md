---
title: Exercises
---

::: exercise exr:wint-so3-means {level=1}
Write @eq:wint-class for $SO(3)$. Compute the means of $\operatorname{tr} g$, $(\operatorname{tr} g)^2$ and $(\operatorname{tr} g)^3$. What do they count?
:::

::: exercise exr:wint-torus {level=1}
What do @thm:wint-character-formula, @thm:wint-highest-weight and @cor:wint-dimension say if $G$ is a torus?
:::

::: exercise exr:wint-su3-dimensions {level=1}
Find the dimensions of $V(3, 0)$, $V(2, 1)$ and $V(2, 2)$ for $SU(3)$.
:::

::: exercise exr:wint-dominant-lists {level=1}
List the dominant weights in $X^*(T)$ and the dimensions for $SO(3)$, $SO(4)$ and $U(2)$.
:::

::: exercise exr:wint-fourth-moment {level=2}
Compute the mean of $|\operatorname{tr} g|^4$ on $U(n)$ for each $n \ge 1$. Show with @eq:wint-un-dimension that $S^2\mathbb{C}^n$ and $\Lambda^2\mathbb{C}^n$ are irreducible for $n \ge 2$.
:::

::: exercise exr:wint-angle-densities {level=2}
Find the density of the angles of a random element of $Sp(1)$, $SO(3)$ and $SO(4)$.
:::

::: exercise exr:wint-eight-eight {level=2}
Split $V(1, 1) \otimes V(1, 1)$ for $SU(3)$ by hand with @alg:wint-tensor.
:::

::: exercise exr:wint-powers {level=2}
Find the weights of $\Lambda^k\mathbb{C}^n$ and $S^k\mathbb{C}^n$ under $U(n)$, and show that both are irreducible. Count the patterns of $S^k\mathbb{C}^n$.
:::

::: exercise exr:wint-sp2 {level=2}
Prove the dimension formula for $Sp(2)$ in @ex:wint-dimensions. Find representations of dimension $4$, $5$, $10$, $14$ and $16$.
:::

::: exercise exr:wint-so5-so4 {level=2}
Restrict the representations of $SO(5)$ of dimension $5$ and $10$ to $SO(4)$.
:::

::: exercise exr:wint-zero-weight {level=2}
Find the multiplicity of the weight $0$ in $V(a, b)$ for $SU(3)$. Count patterns.
:::

::: exercise exr:wint-quotient-group {level=3}
Let $Z$ be a finite subgroup of the center of $G$. Show that the irreducible representations of $G/Z$ are the $V(\lambda)$ with $e^\lambda = 1$ on $Z$. Which $V(a, b)$ are representations of $SU(3)/Z(SU(3))$?
:::

::: exercise exr:wint-cartan-product {level=3}
1. Show that $V(\lambda) \otimes V(\mu)$ contains $V(\lambda + \mu)$ exactly once, and that all other parts $V(\nu)$ satisfy $\nu < \lambda + \mu$.
2. When does $V(\lambda) \otimes V(\mu)$ contain the trivial representation, and how often?
:::

::: exercise exr:wint-multiplicity {level=3}
Show that $V(\nu)$ occurs in $V(\lambda) \otimes V(\mu)$ exactly
$$ n_\nu = \sum_{w \in W} \det(w) \, \dim V(\lambda)_{w(\nu + \rho) - (\mu + \rho)} $$
times. Conclude that $n_\nu = \dim V(\lambda)_{\nu - \mu}$ if $\mu + \kappa$ is dominant for all weights $\kappa$ of $V(\lambda)$.
:::

::: exercise exr:wint-permutations {level=4 source=rains1998}
Rains [@rains1998] proved that $M_k(n)$ is the number of the permutations of $1, \dots, k$ with no increasing subsequence longer than $n$. Prove these cases.

1. $M_k(n) = k!$ for $k \le n$. For formal sums of partitions let $U$ add $1$ to one part in all possible ways, and let $D$ take $1$ away. Show that $DU - UD = 1$.
2. $M_{n+1}(n) = (n + 1)! - 1$.
3. $M_k(2)$ is the Catalan number $\frac{1}{k + 1}\binom{2k}{k}$.
:::

::: exercise exr:wint-power-traces {level=4 source=diaconisshahshahani1994}
Let $j \ge 1$ and $p_j(g) = \operatorname{tr} g^j$ on $U(n)$.

1. Show that $p_jA_\rho = \sum_{i=1}^n A_{\rho + j\theta_i}$, and conclude that the mean of $|p_j|^2$ is $\min(j, n)$.
2. Show that the mean of $p_j\overline{p_k}$ is $0$ for $j \ne k$.
3. Let $Z$ be a complex normal variable whose real and imaginary parts are independent, each with mean $0$ and variance $\frac12$. Show that $|\operatorname{tr} g|^{2k}$ has the same mean as $|Z|^{2k}$ if $n \ge k$.

Diaconis and Shahshahani [@diaconisshahshahani1994] proved that for $n \to \infty$ the traces $p_1, p_2, \dots$ become independent, and $p_j$ gets the distribution of $\sqrt j\,Z$.
:::

::: exercise exr:wint-count {level=2 compute=true}
How many irreducible representations of $SU(3)$ have a dimension of at most $1000$?
:::

::: exercise exr:wint-even {level=1 lean=true}
Show in Lean that $(a + 1)(b + 1)(a + b + 2)$ is even for all natural numbers $a$ and $b$. So @eq:wint-su3-dimension is an integer.

```lean
import Mathlib.Algebra.Group.Nat.Even

example (a b : ℕ) : Even ((a + 1) * (b + 1) * (a + b + 2)) := by
  sorry
```
:::

::: lean exr:wint-even
:::
