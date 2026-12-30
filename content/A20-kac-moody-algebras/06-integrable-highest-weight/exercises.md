---
title: Exercises
---

Unless an exercise says otherwise, $A$ is a generalized Cartan matrix, $\mathfrak{g} = \mathfrak{g}(A)$, and $\widehat{\mathfrak{sl}}_2$ has the indices $0, 1$ and the degrees $(a, b)$ of @sec:ihwm-opening.

::: exercise exr:ihwm-first-weights {level=1}
For $\widehat{\mathfrak{sl}}_2$, use @eq:ihwm-weights-l0 to list the weights $\Lambda_0 + m\alpha_1 - n\delta$ of $L(\Lambda_0)$ with $n \le 1$. Give their multiplicities, and say which of them are maximal weights.
:::

::: exercise exr:ihwm-trivial {level=1}
Show that $L(0)$ is the trivial module $\mathbb{C}$, for every generalized Cartan matrix.
:::

::: exercise exr:ihwm-integrable-quotient {level=1}
Let $V$ be an integrable module and $N \subseteq V$ a submodule. Show that $N$ and $V/N$ are integrable.
:::

::: exercise exr:ihwm-tensor-character {level=1}
Let $V$ and $W$ be in $\mathcal{O}$, and assume that $V \otimes W$ is in $\mathcal{O}$ (@exr:ihwm-category-closed). Here $x \in \mathfrak{g}$ acts by $x \otimes 1 + 1 \otimes x$. Show that $\operatorname{ch}(V \otimes W) = \operatorname{ch} V \operatorname{ch} W$.
:::

::: exercise exr:ihwm-verma-not-integrable {level=2}
Show that $M(\Lambda)$ is never integrable. Then let $V$ be a highest weight module with highest weight $\Lambda$ and highest weight vector $v$. Show that $V$ is integrable exactly when $\Lambda \in P_+$ and $f_i^{\langle \Lambda, \alpha_i^\vee \rangle + 1} v = 0$ for all $i$.
:::

::: exercise exr:ihwm-adjoint {level=2}
Show that the adjoint module of $\mathfrak{g}(A)$ is in $\mathcal{O}$ exactly when $A$ is of finite type. Use @cor:rirt-finite-dimensional.
:::

::: exercise exr:ihwm-primitive {level=2}
Let $\Lambda \in \mathfrak{h}^*$ with $m = \langle \Lambda, \alpha_i^\vee \rangle \in \mathbb{Z}_{\ge 0}$. Show that $u = f_i^{m+1} v_\Lambda \in M(\Lambda)$ is not $0$ and that $\mathfrak{n}_+ u = 0$. Conclude that $M(\Lambda)$ is reducible for each $\Lambda \in P_+$.
:::

::: exercise exr:ihwm-finite-dimensional {level=2}
Let $A$ be indecomposable of affine type. Show that $L(\Lambda)$ has finite dimension only when $\Lambda$ has level $0$ and $\dim L(\Lambda) = 1$. Hint: compute the trace of $K$.
:::

::: exercise exr:ihwm-strings-infinite {level=2}
Let $A$ be indecomposable of affine type, and let $\Lambda \in P_+$ have level $k > 0$. Show that $\Lambda - n\delta$ is a weight of $L(\Lambda)$ for all $n \ge 0$, so that $L(\Lambda)$ has infinite dimension. Then show that $L(\Lambda)$ has only finitely many dominant maximal weights.
:::

::: exercise exr:ihwm-form-unique {level=2}
Let $\Lambda \in \mathfrak{h}^*_{\mathbb{R}}$. Show that $M(\Lambda)$ has a contravariant hermitian form $H$ with $H(v_\Lambda, v_\Lambda) = 1$, and that each contravariant hermitian form on $M(\Lambda)$ is a real multiple of $H$. Show that the radical of $H$ is $M'(\Lambda)$.
:::

::: exercise exr:ihwm-tensor-top {level=2}
Let $A$ be symmetrizable and $\Lambda, \Lambda' \in P_+$. Show that $L(\Lambda) \otimes L(\Lambda')$ contains $L(\Lambda + \Lambda')$ exactly once. Show also that it contains $L(\Lambda + \Lambda' - \alpha_i)$ once if $\langle \Lambda, \alpha_i^\vee \rangle$ and $\langle \Lambda', \alpha_i^\vee \rangle$ are both positive, and not at all otherwise.
:::

::: exercise exr:ihwm-gram-determinants {level=2 compute=true}
For $L(\Lambda_0)$ of $\widehat{\mathfrak{sl}}_2$, choose a basis of each degree $(a, b)$ as the program of @sec:ihwm-examples does. Go through the vectors $f_0 u$ with $u$ in the basis of $(a - 1, b)$, then the $f_1 u$ with $u$ in the basis of $(a, b - 1)$. Keep each vector that is independent of the vectors kept before. For $a \le 5$ and $|a - b| \le 1$, compute the determinants of the Gram matrices of $H$. Why does the determinant depend on the basis, while its sign does not?
:::

::: exercise exr:ihwm-no-composition {level=3}
For $\widehat{\mathfrak{sl}}_2$, show that $M(0)$ has an infinite strictly decreasing chain of submodules. Conclude that $M(0)$ has no composition series. Hint: start with $f_1 v_0$, and use @exr:ihwm-primitive again and again.
:::

::: exercise exr:ihwm-not-unitary {level=3}
For $\widehat{\mathfrak{sl}}_2$ and $\Lambda = -\Lambda_0$, find a vector of $L(\Lambda)$ with $H(u, u) < 0$. Show that the form is indefinite on the degree $(2, 1)$. Which step of the proof of part 1 of @thm:ihwm-unitary fails here, and how does @eq:ihwm-unitary look for $u = f_0 v$?
:::

::: exercise exr:ihwm-category-closed {level=3}
Show that $\mathcal{O}$ is closed under finite direct sums, submodules, quotients and tensor products. Show by examples that an infinite direct sum of modules in $\mathcal{O}$, and the module $\bigoplus_\lambda (V_\lambda)^*$ with $(x\varphi)(u) = -\varphi(xu)$, need not be in $\mathcal{O}$.
:::

::: exercise exr:ihwm-lean-primitive {level=2 lean=true}
In Mathlib, `IsSl2Triple.HasPrimitiveVectorWith t m μ` says that $m \ne 0$, $[h, m] = \mu m$ and $[e, m] = 0$. Find the lemma that computes $[e, f^{n+1} m]$, and use it to state and prove in Lean that $[e, f^{n+1} m] = 0$ when $\mu = n$. The lemma `pow_toEnd_f_eq_zero_of_eq_nat` then gives $f^{n+1} m = 0$. Which of its hypotheses fails for $L(\Lambda)$, and what replaces it in @thm:ihwm-integrable?
:::
