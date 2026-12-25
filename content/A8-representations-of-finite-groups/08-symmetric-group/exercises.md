---
title: Exercises
---

::: exercise exr:symr-five-classes {level=1}
Write each partition of $5$ as the cycle type of a permutation in $S_5$, and give the size of each class with @prop:symr-centralizer-order. Which classes lie in $A_5$?
:::

::: exercise exr:symr-z-221 {level=1}
Compute $z_{(2, 2, 1)}$. List the elements of the centralizer of $(1\ 2)(3\ 4)$ in $S_5$, and find the size of its class.
:::

::: exercise exr:symr-dim-m32 {level=1}
Show that $\dim M^{(3, 2)} = 10$. Compute $\xi^{(3, 2)}$ on the seven classes of $S_5$ by counting fixed tabloids.
:::

::: exercise exr:symr-incomparable {level=1}
Show that any two partitions of $5$ are comparable in the dominance order. Find all the pairs of partitions of $6$ that are not comparable.
:::

::: exercise exr:symr-centralizer-count {level=2}
Prove @prop:symr-centralizer-order in another way. Write the cycles of a permutation of type $\lambda$ as brackets of the lengths $\lambda_1, \lambda_2, \dots$, and fill the brackets with $1, \dots, n$ in all $n!$ ways. Show that each permutation of type $\lambda$ arises from exactly $z_\lambda$ fillings.
:::

::: exercise exr:symr-transpose-min {level=2}
Prove @prop:symr-dominance-transpose in another way. Show that $\lambda'_1 + \dots + \lambda'_j = \min_{r \ge 0}\left(rj + \sum_{i > r}\lambda_i\right)$, and use this formula to compare $\lambda'$ and $\mu'$.
:::

::: exercise exr:symr-hook-character {level=2}
Show that $\chi^{(2, 1^{n - 2})} = \varepsilon(\pi - 1)$, where $\pi$ is the permutation character on $n$ points. Compute its values at a transposition and at an $n$-cycle.
:::

::: exercise exr:symr-rational-powers {level=2}
Prove @cor:symr-rational in another way. Let $\sigma \in S_n$ have order $m$. Show that $\sigma^k$ is conjugate to $\sigma$ for each $k$ prime to $m$. Average $\chi(\sigma^k)$ over these $k$, and show that $\chi(\sigma)$ is rational for every character $\chi$.
:::

::: exercise exr:symr-sum-z {level=2}
Show that $\sum_\lambda 1/z_\lambda = 1$ and, for $n \ge 2$, $\sum_\lambda \varepsilon(\lambda)/z_\lambda = 0$, with the sums over the partitions of $n$. Here $\varepsilon(\lambda)$ is the sign of a permutation of cycle type $\lambda$.
:::

::: exercise exr:symr-s4-matrices {level=2}
Compute $\langle \xi^\lambda, \xi^\mu \rangle$ for all partitions $\lambda$ and $\mu$ of $4$ by counting matrices (@prop:symr-gram). Use @prop:symr-triangular to write each $\xi^\lambda$ as a sum of the $\chi^\mu$.
:::

::: exercise exr:symr-lean-inverse {level=2 lean=true}
Mathlib writes the cycle type of a permutation $\sigma$ as `σ.cycleType`, and `Equiv.Perm.isConj_iff_cycleType_eq` says that two permutations are conjugate exactly when they have the same cycle type. Use it to show that every permutation is conjugate to its inverse, so that the characters of $S_n$ are real.

```lean
import Mathlib.GroupTheory.Perm.Cycle.Type

example {n : ℕ} (σ : Equiv.Perm (Fin n)) : IsConj σ σ⁻¹ := by
  sorry
```
:::

::: lean exr:symr-lean-inverse
:::

::: exercise exr:symr-s6-table {level=2 compute=true}
Use @alg:symr-gram-schmidt to compute the table of $S_6$ from the characters $\xi^\lambda$. Check that the rows are orthonormal, that the degrees are $1, 5, 9, 10, 5, 16, 10, 5, 9, 5, 1$, and that only $\chi^{(3, 2, 1)}$ vanishes at all odd permutations.
:::

::: exercise exr:symr-row-column-sort {level=3}
Prove part 1 of @lem:symr-row-column in another way. Move the numbers of $s$ inside each column, step by step for the rows $i = 1, 2, \dots$ of $t$. At step $i$, put the numbers of the first $i$ rows of $t$ into the first $i$ rows of the new filling.
:::

::: exercise exr:symr-unique-orbits {level=3}
Prove part 3 of @thm:symr-unique-common without the Mackey formula. Use reciprocity to write $\langle \xi^\lambda, \varepsilon\xi^{\lambda'} \rangle = \langle \operatorname{Res}_{S_{\lambda'}}\xi^\lambda, \varepsilon \rangle$. Then show that $\varepsilon$ occurs in the permutation character of an orbit of $S_{\lambda'}$ on tabloids exactly when the stabilizer is $1$, and find the only such orbit.
:::

::: exercise exr:symr-split-direct {level=3}
Prove parts 1 and 2 of @prop:symr-alternating-split without Clifford theory. Show that $\langle \operatorname{Res}\chi, \operatorname{Res}\chi \rangle_{A_n} = 1 + \langle \chi, \varepsilon\chi \rangle$. When $\chi = \varepsilon\chi$, write $\operatorname{Res}\chi = \theta_1 + \theta_2$, and show that conjugation by $(1\ 2)$ swaps $\theta_1$ and $\theta_2$.
:::

::: exercise exr:symr-s5-gram-schmidt {level=3}
Compute the rows $\chi^{(2, 2, 1)}$, $\chi^{(2, 1^3)}$ and $\chi^{(1^5)}$ of the table of $S_5$ by the Gram-Schmidt process, from the characters $\xi^\lambda$ and the rows found in @sec:symr-tables. Check the result against @prop:symr-conjugate.
:::

::: exercise exr:symr-frobenius-formula {level=4 source=frobenius1900}
For a list $\alpha = (\alpha_1, \dots, \alpha_k)$ of integers with sum $n$, let $\xi^\alpha = \xi^\mu$ when the $\alpha_i \ge 0$ sort to the partition $\mu$, and $\xi^\alpha = 0$ when some $\alpha_i < 0$. Let $\lambda$ have $k$ parts, and put $\delta = (k - 1, k - 2, \dots, 0)$.

1. Show that $\xi^\alpha$ at a permutation of cycle type $\rho$ is the coefficient of $x_1^{\alpha_1} \cdots x_k^{\alpha_k}$ in $\prod_j (x_1^{\rho_j} + \dots + x_k^{\rho_j})$.
2. Put $\omega_\lambda = \sum_{w \in S_k}\varepsilon(w)\,\xi^{\lambda + \delta - w(\delta)}$, where $w(\delta)_i = \delta_{w(i)}$. Show that the term of each $w \ne 1$ has a partition strictly dominating $\lambda$. Deduce that $\omega_\lambda = \chi^\lambda + \sum_{\mu \triangleright \lambda} c_\mu\chi^\mu$ with integers $c_\mu$.
3. Check that $\omega_\lambda = \chi^\lambda$ for all the partitions of $4$. Frobenius proved that $\omega_\lambda = \chi^\lambda$ in general.
:::

::: exercise exr:symr-column-sums {level=4 source=young1901}
For a filling $t$ of $(2, 2)$, let $e_t = \sum_q \varepsilon(q)\{qt\}$ in $M^{(2, 2)}$, with the sum over the permutations $q$ that map each column of $t$ onto itself. Let $t_1$ have the rows $1, 2$ and $3, 4$, and let $t_2$ have the rows $1, 3$ and $2, 4$.

1. Show that $\sigma e_t = e_{\sigma t}$ for $\sigma \in S_4$.
2. Show that $e_{t_1}$ and $e_{t_2}$ span a submodule of $M^{(2, 2)}$ of dimension $2$, and find the matrices of $(1\ 2)$, $(2\ 3)$ and $(3\ 4)$ in this basis.
3. Show that its character is $\chi^{(2, 2)}$.
:::
