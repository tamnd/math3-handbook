---
title: Exercises
---

::: exercise exr:wchf-dims-sl3 {level=1}
1. Find $\dim L(a, b)$ for $\mathfrak{sl}_3$ and all $a, b \geq 0$ with $a + b \leq 3$.
2. Why is $\tfrac12(a + 1)(b + 1)(a + b + 2)$ always an integer?
:::

::: exercise exr:wchf-product-sl2 {level=1}
Let $x = e^{\omega_1}$ for $\mathfrak{sl}_2$.

1. Write $\operatorname{ch}(V(2) \otimes V(1))$ as a Laurent polynomial in $x$.
2. Decompose $V(2) \otimes V(1)$ into irreducible modules.
:::

::: exercise exr:wchf-rho-g2 {level=1}
Let $\alpha_1$ be the short simple root of $G_2$. List the positive roots, and show that $\rho = 5\alpha_1 + 3\alpha_2$. Then check with $\langle\alpha_1, \alpha_2\rangle = -1$ and $\langle\alpha_2, \alpha_1\rangle = -3$ that $\langle\rho, \alpha_1\rangle = \langle\rho, \alpha_2\rangle = 1$.
:::

::: exercise exr:wchf-tensor-other-side {level=2}
Decompose $L(1, 1) \otimes L(1, 0)$ for $\mathfrak{sl}_3$ again, now with the weights of $L(1, 0)$ added to $(1, 1) + \rho$. Compare the work with that in @ex:wchf-tensor-adjoint.
:::

::: exercise exr:wchf-rho-pairs {level=2}
Prove @prop:wchf-rho in another way, without computing $s_i\rho$.

1. Show that $\sum \langle\beta, \alpha_i\rangle = 0$, where $\beta$ runs through the positive roots other than $\alpha_i$. Pair $\beta$ with $s_i\beta$.
2. Deduce that $\langle\rho, \alpha_i\rangle = 1$ and $\rho = \omega_1 + \dots + \omega_\ell$.
:::

::: exercise exr:wchf-casimir-lowest {level=2}
Let $\lambda \in \Lambda^+$, and let $w_0$ be the longest element of $W$.

1. Compute the value of the Casimir element of the Killing form on $L(\lambda)$ from a vector $u \neq 0$ of weight $w_0\lambda$. Show that the answer is the number of @prop:wchf-casimir-value.
2. Compute the Casimir element of the form $\operatorname{tr}(xy)$ of $\mathfrak{sl}_3$ on the vector $e_1 \in \mathbb{C}^3$ from the matrices $E_{ij}$. Compare with @eq:wchf-casimir-sl3.
:::

::: exercise exr:wchf-zero-weight {level=2}
Use Freudenthal's formula to show that the weight $0$ of the module $L(1, 1)$ of $\mathfrak{sl}_3$ has multiplicity $2$.
:::

::: exercise exr:wchf-a2-denominator {level=2}
Prove the denominator identity for $A_2$ by multiplying out the product. Write $a = e^{\alpha_1/2}$ and $b = e^{\alpha_2/2}$, and find the element $w$ for each of the six terms.
:::

::: exercise exr:wchf-g2-dims {level=2}
For $G_2$ make a table with the numbers $(\lambda + \rho, \alpha)$ for the six positive roots $\alpha$ and for $\lambda = 0$, $(1, 0)$, $(0, 1)$, $(2, 0)$ and $(1, 1)$. Use $(\alpha_1, \alpha_1) = 2$. Deduce the dimensions $7$, $14$, $27$ and $64$.
:::

::: exercise exr:wchf-linked {level=2}
This exercise proves one direction of @thm:wchf-harish-chandra.

1. Let $\kappa \in \Lambda$, let $\alpha_i$ be a simple root, and put $\kappa' = s_i(\kappa + \rho) - \rho$. Show that $\kappa' = \kappa - k\alpha_i$ with $k = \langle\kappa + \rho, \alpha_i\rangle$.
2. Show that $\chi_\kappa = \chi_{\kappa'}$. Use @lem:hwm-simple-step for $k \geq 1$.
3. Show that $\chi_\kappa = \chi_{w(\kappa + \rho) - \rho}$ for all $w \in W$ and all $\kappa \in H^*$. For fixed $z$, first show that $\chi_\kappa(z)$ is a polynomial in the coordinates of $\kappa$.
:::

::: exercise exr:wchf-strings {level=3}
Prove @thm:wchf-freudenthal with modules of $\mathfrak{sl}_2$ in place of @eq:wchf-trace-step. Let $V = L(\lambda)$, let $\mu \in \Lambda$ and $\alpha \in \Phi^+$, and let $e, h, f$ be the triple of $\alpha$.

1. In $V(m)$ with the basis $v_0, \dots, v_m$ show that $efv_i = (i + 1)(m - i)v_i$, and that this number is the sum of the eigenvalues of $h$ on $v_0, \dots, v_i$.
2. Decompose $\bigoplus_{k \in \mathbb{Z}} V_{\mu + k\alpha}$ under $e, h, f$. Show that the trace of $ef$ on $V_\mu$ is $\sum_{k \geq 0} \langle\mu + k\alpha, \alpha\rangle\, m(\mu + k\alpha)$. Take care of the summands $V(m)$ without a vector in $V_\mu$.
3. Prove Freudenthal's formula.
:::

::: exercise exr:wchf-laplacian {level=3}
Prove @thm:wchf-character-formula without Verma modules. Work with complex coefficients in the group ring of $\tfrac12\Lambda$, and write $\chi = \operatorname{ch} L(\lambda)$. Define linear maps by $\Delta(e^\mu) = (\mu, \mu)e^\mu$ and $\nabla_\alpha(e^\mu) = (\mu, \alpha)e^\mu$, and a bilinear map by $B(e^\mu, e^\nu) = (\mu, \nu)e^{\mu + \nu}$.

1. Show that $\Delta(fg) = \Delta(f)g + 2B(f, g) + f\Delta(g)$.
2. Let $G_\alpha = \sum_\mu g_\alpha(\mu)e^\mu$ with the traces $g_\alpha(\mu)$ of the proof of @thm:wchf-freudenthal. Show that $(1 - e^{-\alpha})G_\alpha = \nabla_\alpha(\chi)$ and $(\lambda, \lambda + 2\rho)\chi = \Delta(\chi) + \sum_{\alpha \in \Phi^+} (1 + e^{-\alpha})G_\alpha$.
3. Deduce that $\Delta(D\chi) = \lvert\lambda + \rho\rvert^2D\chi$.
4. Prove the character formula.
:::

::: exercise exr:wchf-q-dimension {level=3}
Let $\lambda \in \Lambda^+$. For a weight $\mu = \lambda - \sum k_i\alpha_i$ of $L(\lambda)$ call $\sum k_i$ its depth. Let $d_j$ be the sum of the multiplicities of the weights of depth $j$.

1. Apply the denominator identity to the dual root system $\Phi^\vee$, and prove for real $q > 0$ with $q \neq 1$ that
$$ \sum_{j \geq 0} d_jq^j = \prod_{\alpha \in \Phi^+} \frac{1 - q^{\langle\lambda + \rho, \alpha\rangle}}{1 - q^{\langle\rho, \alpha\rangle}} . $$
2. Deduce @thm:wchf-dimension by a limit.
3. Find all $d_j$ for the module $L(2, 2)$ of $\mathfrak{sl}_3$.
:::

::: exercise exr:wchf-kostant-recursion {level=3}
Prove @prop:wchf-kostant from the character formula without dividing by $D$.

1. Show that $\sum_{w \in W} \varepsilon(w)\,m_\lambda(\mu + \rho - w\rho)$ is $\varepsilon(u)$ if $\mu + \rho = u(\lambda + \rho)$ for some $u \in W$, and $0$ otherwise.
2. Show that $\sum_{w \in W} \varepsilon(w)\,p(\gamma - (\rho - w\rho))$ is $1$ for $\gamma = 0$ and $0$ for all other $\gamma \in Q$. Use only @lem:wchf-verma-character and the denominator identity.
3. Show that the right side of @eq:wchf-kostant has the property of part 1. Deduce the proposition by induction from the highest weight down.
:::

::: exercise exr:wchf-kostant-source {level=4 source=kostant1959}
Kostant's paper expresses multiplicities by the partition function. Here are two consequences of his formula.

1. Let $\lambda \in \Lambda^+$ and $\gamma = \sum k_i\alpha_i \in Q^+$, and suppose that $\langle\lambda, \alpha_j\rangle \geq k_i$ for all $i$ and $j$. Show that $m_\lambda(\lambda - \gamma) = p(\gamma)$. So near the highest weight, $L(\lambda)$ looks like the Verma module.
2. Let $\mathfrak{g} = \mathfrak{sl}_3$, and let $\mu = \lambda - k\alpha_1 - l\alpha_2$ be dominant with $\lambda = (a, b)$ and $k, l \geq 0$. Show that $m_\lambda(\mu) = \min(k, l, a, b) + 1$.
3. Check part 2 for the five dominant weights of $L(2, 2)$.
:::

::: exercise exr:wchf-adjoint-zero {level=4 source=freudenthal1954}
Freudenthal's paper computes characters from the action of the Casimir element. Let $\mathfrak{g}$ be simple, so $\Phi$ is irreducible.

1. Let $\theta$ be the highest root, so $\mathfrak{g} \cong L(\theta)$. Show from Freudenthal's formula at $\mu = 0$ that $\dim H = \sum_{\alpha \in \Phi} (\alpha, \alpha)$, and prove this equation also from @eq:rtsp-form-as-sum.
2. Call the roots of the smallest length short. Show that exactly one short root $\theta_s$ is dominant.
3. Show that the nonzero weights of $L(\theta_s)$ are the short roots, with multiplicity $1$. Then show that the weight $0$ has the multiplicity $N_s/(1 + \langle\rho, \theta_s\rangle)$, where $N_s$ is the number of the short roots.
4. Find $\dim L(\theta_s)$ for $B_n$, $C_n$, $F_4$ and $G_2$. For $F_4$ use the roots $\pm\varepsilon_i$, $\pm\varepsilon_i \pm \varepsilon_j$ and $\tfrac12(\pm\varepsilon_1 \pm \varepsilon_2 \pm \varepsilon_3 \pm \varepsilon_4)$, with $\rho = \tfrac12(11, 5, 3, 1)$.
:::

::: exercise exr:wchf-compute {level=2 compute=true}
1. Write a program for @alg:wchf-freudenthal. Find the multiplicities of the dominant weights of the modules $L(2, 2)$ and $L(3, 3)$ of $\mathfrak{sl}_3$. Check the dimensions $27$ and $64$.
2. Write a program for @alg:wchf-dimension. Find $\dim L(\omega_8)$ and $\dim L(\omega_1)$ for $E_8$.
:::

::: exercise exr:wchf-lean {level=2 lean=true}
Prove in Lean that the product over the three positive roots of $\mathfrak{sl}_3$ in the Weyl dimension formula is $27$ at $(2, 2)$ and $64$ at $(3, 3)$.

```lean
import Mathlib

example :
    ((2 + 1) / 1 * ((2 + 1) / 1) * ((2 + 2 + 2) / 2) : ℚ) = 27 ∧
      ((3 + 1) / 1 * ((3 + 1) / 1) * ((3 + 3 + 2) / 2) : ℚ) = 64 := by
  sorry
```
:::
