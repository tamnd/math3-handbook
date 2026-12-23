---
title: "Weyl's theorem"
---

A compact operator maps a weakly null sequence to a null sequence (@prop:fred-weak-to-norm). So a compact perturbation changes $(A - \lambda) x_n$ by terms that tend to $0$ along a singular Weyl sequence, and keeps the essential spectrum. For unbounded $A$ the perturbation needs to be compact only relative to $A$.

::: definition def:essp-relatively-compact (Relatively compact perturbation)
Let $A$ be self-adjoint, and let $B$ be an operator with $D(A) \subset D(B)$. $B$ is a **relatively compact perturbation** of $A$, or relatively compact with respect to $A$, if $B (A - i)^{-1}$ is compact.
:::

Then $B (A - z)^{-1}$ is compact for every $z \in \rho(A)$ by part 2 of @prop:fred-ideal, which we use below without comment, since $B (A - z)^{-1} = B (A - i)^{-1} \cdot (A - i)(A - z)^{-1}$ and $(A - i)(A - z)^{-1} = I + (z - i)(A - z)^{-1}$ is bounded. So a compact operator $B$ is relatively compact.

::: theorem thm:essp-weyl (Weyl's theorem on the essential spectrum)
1. Let $A$ and $C$ be self-adjoint, and let $(A - i)^{-1} - (C - i)^{-1}$ be compact. Then $\sigma_{ess}(C) = \sigma_{ess}(A)$.
2. Let $A$ be self-adjoint, let $B$ be relatively compact with respect to $A$, and let $C = A + B$ be self-adjoint on $D(A)$. Then $\sigma_{ess}(C) = \sigma_{ess}(A)$.
:::

This is **Weyl's theorem on the essential spectrum** [@weyl1909].

::: proof
*Part 1.* The hypothesis is symmetric in $A$ and $C$, so it is enough to show $\sigma_{ess}(A) \subset \sigma_{ess}(C)$. Let $\lambda \in \sigma_{ess}(A)$, let $(x_n)$ be a Weyl sequence for $\lambda$ (@thm:essp-weyl-criterion), and let $K = (A - i)^{-1} - (C - i)^{-1}$. For $x \in D(A)$,
$$ (A - i)^{-1} x - \frac{x}{\lambda - i} = \frac{1}{\lambda - i} (A - i)^{-1} (\lambda - A) x , $$
and $\lVert (A - i)^{-1} \rVert \le 1$, so $\lVert (A - i)^{-1} x_n - (\lambda - i)^{-1} x_n \rVert \le \lVert (A - \lambda) x_n \rVert \to 0$. Also $K x_n \to 0$ by @prop:fred-weak-to-norm. Let $y_n = (C - i)^{-1} x_n \in D(C)$. Then
$$ y_n - \frac{x_n}{\lambda - i} = \Big( (A - i)^{-1} x_n - \frac{x_n}{\lambda - i} \Big) - K x_n \to 0 , \qquad (C - \lambda) y_n = x_n - (\lambda - i) y_n \to 0 . $$
So $\lVert y_n \rVert \to |\lambda - i|^{-1} > 0$. Also $y_n \rightharpoonup 0$, since $\langle w, y_n \rangle = \langle ((C - i)^{-1})^* w, x_n \rangle \to 0$ for every $w$. For large $n$ the vectors $z_n = y_n / \lVert y_n \rVert$ form a singular Weyl sequence for $C$ and $\lambda$, and $\lambda \in \sigma_{ess}(C)$ by @thm:essp-weyl-criterion.

*Part 2.* For $y \in \mathcal{H}$ put $x = (A - i)^{-1} y \in D(A) = D(C)$. Then $(C - i) x - (A - i) x = B x$, and applying $(C - i)^{-1}$ gives
$$ (A - i)^{-1} y - (C - i)^{-1} y = (C - i)^{-1} B (A - i)^{-1} y . $$ {#eq:essp-resolvent-difference}
The right side is a bounded operator times a compact one, so part 1 applies.
:::

The discrete spectrum can change completely: a compact $B$ can add, remove and move eigenvalues outside $\sigma_{ess}$ (@fig:essp-weyl).

::: figure fig:essp-weyl {fig=n12-essp-weyl width=0.95}
The spectra of the free Jacobi operator $(A u)(n) = u(n + 1) + u(n - 1)$ on $\ell^2(\mathbb{Z})$ and of $A + B$ for three operators $B$ of finite rank: $B = -2 \delta_0$, $B = 3 \delta_0 - 3 \delta_{10}$ and $B = -\delta_0 - \delta_1$, where $\delta_m$ is the multiplication by the indicator of $\{m\}$. Every row has the essential spectrum $[-2, 2]$ (thick). The eigenvalues outside it differ: $-2\sqrt2$, then two eigenvalues near $\pm \sqrt{13}$, then one eigenvalue $-\frac52$.
:::

::: corollary cor:essp-compact-resolvent (Compact resolvent)
Let $A$ be self-adjoint in an infinite-dimensional space. Then $A$ has compact resolvent if and only if $\sigma_{ess}(A) = \emptyset$. In particular, if $A$ has compact resolvent and $B$ is as in part 2 of @thm:essp-weyl, then $A + B$ has compact resolvent.
:::

The proof is @exr:essp-compact-resolvent. For the converse, an interval $[-N, N]$ meets $\sigma(A)$ in finitely many points, so $(A - i)^{-1} E([-N, N])$ has finite rank. The rest has the norm $\lVert (A - i)^{-1} E(\mathbb{R} \setminus [-N, N]) \rVert \le \sup_{|t| > N} |t - i|^{-1} = (1 + N^2)^{-1/2}$, so $(A - i)^{-1}$ is a norm limit of finite rank operators, and it is compact by part 1 of @prop:fred-ideal.

::: example ex:essp-diagonal-weyl (A compact diagonal operator)
Let $A e_n = \frac1n e_n$ as in @ex:essp-parts. Then $A$ is compact: the image of the unit ball lies within $\frac{1}{N + 1}$ of its image under the truncation to $e_1, \ldots, e_N$, a bounded set in a space of dimension $N$, so it is totally bounded. So $A = 0 + A$ is a compact perturbation of the zero operator. On an infinite-dimensional space the zero operator has the eigenvalue $0$ of infinite multiplicity, so $\sigma_{ess}(0) = \{0\}$, and @thm:essp-weyl gives $\sigma_{ess}(A) = \{0\}$ again. The same argument shows that $\sigma_{ess}(T) = \{0\}$ for every compact self-adjoint $T$ (@exr:essp-compact).
:::

::: check chk:essp-weyl
1. Let $A$ be self-adjoint and $B$ bounded and self-adjoint. Why is $A + B$ self-adjoint on $D(A)$? If $B$ has finite rank, why does part 2 of @thm:essp-weyl apply?
2. In @fig:essp-weyl, the potential $-2\delta_0$ gives the eigenvalue $-2\sqrt2$ with the eigenvector $u(n) = r^{|n|}$. Find $r$.
:::
