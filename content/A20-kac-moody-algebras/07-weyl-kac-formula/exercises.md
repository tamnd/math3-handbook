---
title: Exercises
---

Unless an exercise says otherwise, $A$ is a symmetrizable generalized Cartan matrix with a standard form, $\rho$ is a Weyl vector, and $\widehat{\mathfrak{sl}}_2$ has the indices $0, 1$ and the degrees $(a, b)$ of @sec:wkch-opening.

::: exercise exr:wkch-rank-one {level=1}
Let $A = (2)$, so $\mathfrak{g}(A) = \mathfrak{sl}_2$, and let $\langle \Lambda, \alpha^\vee \rangle = m \in \mathbb{Z}_{\ge 0}$. Write @eq:wkch-character-formula for $L(\Lambda)$ with $x = e^{\alpha/2}$, and show that $\operatorname{ch} L(\Lambda) = x^m + x^{m-2} + \dots + x^{-m}$.
:::

::: exercise exr:wkch-sign-det {level=1}
For $\widehat{\mathfrak{sl}}_2$, write the matrices of $r_0$ and $r_1$ on $\mathfrak{h}^*$ in the basis $\alpha_0, \alpha_1, \Lambda_0$, and check that $\det r_i = -1$, as @lem:wkch-sign says.
:::

::: exercise exr:wkch-sl3-terms {level=1}
For $\mathfrak{sl}_3$ put $u = e^{-\alpha_1}$ and $v = e^{-\alpha_2}$. Write the six terms $\varepsilon(w) e^{w\rho - \rho}$ of @eq:wkch-denominator as monomials in $u, v$, and check the identity by expanding $(1 - u)(1 - v)(1 - uv)$.
:::

::: exercise exr:wkch-trivial {level=1}
(a) The trivial module $\mathbb{C}$ is an integrable quotient of $M(0)$. Deduce @eq:wkch-denominator from @thm:wkch-character-formula. (b) The proof in @sec:wkch-denominator does not use that $L(0) = \mathbb{C}$ (@exr:ihwm-trivial). Why is that fact not needed?
:::

::: exercise exr:wkch-rho-shift {level=2}
Let $A$ be any generalized Cartan matrix and $w \in W$. Show that $\rho - w\rho = \sum_{\alpha \in N(w^{-1})} \alpha$, where $N(w^{-1})$ is the set of positive roots that $w^{-1}$ makes negative (@eq:rirt-inversions). Use induction on $\ell(w)$ and the proof of @prop:rirt-length.
:::

::: exercise exr:wkch-stabilizer {level=2}
Let $\Lambda \in P_+$ and $w \in W$ with $w(\Lambda + \rho) = \Lambda + \rho$. Show that $w = 1$. Reduce to a real weight with the same values on the $\alpha_i^\vee$, move it to $\mathfrak{h}_{\mathbb{R}}$ with the form, and use @lem:rirt-chamber.
:::

::: exercise exr:wkch-rank-two-mult {level=2}
Let $A = \begin{pmatrix} 2 & -a \\ -a & 2 \end{pmatrix}$ with $a \ge 2$. Use @thm:wkch-gabber-kac to show that $\mathfrak{n}_-$ agrees with the free Lie algebra on $f_1, f_2$ in the degrees $(k, l)$ with $k, l \le a$. Deduce that $(2, 2)$ has multiplicity $1$ for $a \ge 2$, and that $(3, 3)$ has multiplicity $3$ for $a \ge 3$. Check the first value with @eq:wkch-recursion.
:::

::: exercise exr:wkch-kostant-type {level=2}
Let $\Lambda \in P_+$, and write $w \cdot \Lambda = w(\Lambda + \rho) - \rho$. Show that $\operatorname{ch} L(\Lambda) = \sum_{w \in W} \varepsilon(w) \operatorname{ch} M(w \cdot \Lambda)$, and explain why the sum is defined in $\mathcal{E}$. For $\mathfrak{sl}_3$ and $\Lambda = \omega_1 + \omega_2$, compute $\dim L(\Lambda)_0$ by @eq:wkch-kostant.
:::

::: exercise exr:wkch-lambda-one {level=2}
For $\widehat{\mathfrak{sl}}_2$ and $\Lambda = \Lambda_1$, find the four exponents $\Lambda_1 + \rho - w(\Lambda_1 + \rho)$ with $1 \le \ell(w) \le 2$. Use @eq:wkch-kostant to find $\dim L(\Lambda_1)_{\Lambda_1 - (a, b)}$ for $(a, b) = (0, 2), (1, 1), (1, 2), (2, 2), (2, 3)$.
:::

::: exercise exr:wkch-tensor {level=2}
Let $\Lambda, \Lambda' \in P_+$, and write $L(\Lambda) \otimes L(\Lambda') = \bigoplus_\mu m_\mu L(\mu)$ as in @prop:ihwm-tensor. Show that for $\mu \in P_+$ the number $m_\mu$ is the coefficient of $e^{\mu + \rho}$ in $e^\rho R \operatorname{ch} L(\Lambda) \operatorname{ch} L(\Lambda')$. For $\widehat{\mathfrak{sl}}_2$ find $m_\mu$ in $L(\Lambda_0) \otimes L(\Lambda_0)$ for $\mu = 2\Lambda_0$, $2\Lambda_0 - \alpha_0$ and $2\Lambda_0 - \delta$.
:::

::: exercise exr:wkch-principal-level-three {level=2}
For $\widehat{\mathfrak{sl}}_2$ and $\Lambda = 2\Lambda_0 + \Lambda_1$, use @prop:wkch-principal to show that
$$ F_\Lambda(q) = \prod_{n \ge 1} \frac{1}{1 - q^{2n-1}} \cdot \prod_{n \ge 1} \frac{1}{(1 - q^{5n-4})(1 - q^{5n-1})} , $$
and find its coefficients up to $q^6$.
:::

::: exercise exr:wkch-table-four {level=2 compute=true}
Use the program `examples/A20/character` to compute the root multiplicities $m(k, l)$ for $a_{12} = a_{21} = -4$ up to height $14$. Check the symmetries $m(k, l) = m(l, k)$ and $m(k, l) = m(k, 4k - l)$, and explain the second one by $r_2$.
:::

::: exercise exr:wkch-freudenthal {level=3 source=kac1990}
Let $\Lambda \in P_+$, $V = L(\Lambda)$ and $d_\lambda = \dim V_\lambda$. Prove Freudenthal's formula
$$ \big(|\Lambda + \rho|^2 - |\lambda + \rho|^2\big) d_\lambda = 2 \sum_{\alpha \in \Delta_+} \operatorname{mult}\alpha \sum_{k \ge 1} (\lambda + k\alpha \mid \alpha)\, d_{\lambda + k\alpha} . $$
Take the trace of the Casimir operator on $V_\lambda$. Check the formula for $\Lambda_0$ of $\widehat{\mathfrak{sl}}_2$ and $\lambda = \Lambda_0 - \delta$.
:::

::: exercise exr:wkch-peterson {level=3 source=kac1990}
For $\beta \in Q_+ \setminus \{0\}$ put $c_\beta = \sum_{k \ge 1} \frac{1}{k} \operatorname{mult}(\beta/k)$, where $\operatorname{mult}(\beta/k) = 0$ if $\beta/k$ is not a root. Prove Peterson's recursion
$$ (\beta \mid \beta - 2\rho)\, c_\beta = \sum_{\beta' + \beta'' = \beta} (\beta' \mid \beta'')\, c_{\beta'} c_{\beta''} , $$
the sum over ordered pairs in $Q_+ \setminus \{0\}$. Apply the operator $e^\lambda \mapsto |\lambda|^2 e^\lambda$ to @eq:wkch-denominator. Check it for $\beta = \delta$ and $\beta = 2\delta$ in $\widehat{\mathfrak{sl}}_2$.
:::

::: exercise exr:wkch-garland-lepowsky {level=4 source=garlandlepowsky1976}
Let $\Lambda \in P_+$ and $L = L(\Lambda)$. The chains $C_k = \Lambda^k \mathfrak{n}_- \otimes L$, with the boundary of Lie algebra homology, compute the homology $H_k = H_k(\mathfrak{n}_-, L)$, and $\mathfrak{h}$ acts on all of it. (a) Show that each weight space of $C_k$ has finite dimension, that a given weight occurs in only finitely many $C_k$, and that $R \operatorname{ch} L = \sum_k (-1)^k \operatorname{ch} H_k$. (b) For $A = (2)$ compute $H_0$ and $H_1$, and check that $H_k = \bigoplus_{\ell(w) = k} \mathbb{C}_{w(\Lambda + \rho) - \rho}$. (c) Garland and Lepowsky proved this formula for $H_k$ for every symmetrizable $A$. Granted it, deduce @eq:wkch-character-formula for $L(\Lambda)$.
:::

::: exercise exr:wkch-lean-two-generators {level=2 lean=true}
For the matrix with $a_{12} = a_{21} = -3$ the positive roots of height at most $3$ are $(1, 0)$, $(0, 1)$, $(1, 1)$, $(2, 1)$, $(1, 2)$. Prove in Lean, by `ring`, that
$$ (1 - u)(1 - v)(1 - uv)(1 - u^2 v)(1 - u v^2) $$
equals its expansion in a commutative ring. Find the part of degree at most $3$, and compare it with the terms of @eq:wkch-denominator of height at most $3$.
:::
