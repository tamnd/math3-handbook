---
title: Fredholm operators
---

Let $A$ be self-adjoint, and let $D_A$ be $D(A)$ with the graph norm $\lVert x \rVert_A = (\lVert x \rVert^2 + \lVert A x \rVert^2)^{1/2}$. It is a Hilbert space by @prop:ubd-closed-graph-norm, and $A - \lambda$ is a bounded operator from $D_A$ to $\mathcal{H}$. Fredholm operators between Banach spaces (@def:fred-operator) then describe the essential spectrum without the spectral theorem.

::: proposition prop:essp-fredholm (Essential spectrum and Fredholm operators)
Let $A$ be self-adjoint and $\lambda \in \mathbb{R}$. Then $\lambda \notin \sigma_{ess}(A)$ if and only if $A - \lambda \colon D_A \to \mathcal{H}$ is a Fredholm operator. Its index (@def:fred-index) is then $0$.
:::

The proof is @exr:essp-fredholm. If $\lambda \in \sigma_d(A)$, the kernel is $\operatorname{ran} E(\{\lambda\})$ and the range is its orthogonal complement. Conversely, a closed range gives a bound $\lVert (A - \lambda) x \rVert \ge \delta \lVert x \rVert$ on the vectors of $D(A)$ orthogonal to the finite-dimensional kernel, and a singular Weyl sequence would violate it. The index is $0$ because $\operatorname{ran}(A - \lambda)^\perp = \ker(A - \lambda)$ for a self-adjoint operator and real $\lambda$.

The proposition gives a second proof of part 2 of @thm:essp-weyl. Let $B$ be relatively compact with respect to $A$, and let $C = A + B$ be self-adjoint on $D(A)$.

1. $B \colon D_A \to \mathcal{H}$ is compact, since $B = B (A - i)^{-1} \cdot (A - i)$ and $A - i \colon D_A \to \mathcal{H}$ is bounded.
2. The graph norms of $A$ and $C$ are equivalent on $D(A)$. The identity from $D_A$ to $D_C$ is bounded by step 1, since $\lVert C x \rVert \le \lVert A x \rVert + \lVert B x \rVert$, and it is a bijection of Hilbert spaces, so its inverse is bounded by @thm:omap-bounded-inverse.
3. For real $\lambda$, $C - \lambda = (A - \lambda) + B$ as operators from $D_A$ to $\mathcal{H}$. If $A - \lambda$ is a Fredholm operator, so is $C - \lambda$, with the same index, by @thm:fred-index-stable. By step 2 this is the Fredholm property of $C - \lambda$ from $D_C$ to $\mathcal{H}$.

So $\lambda \notin \sigma_{ess}(A)$ implies $\lambda \notin \sigma_{ess}(C)$, and the converse follows with $A = C + (-B)$, since $-B$ is relatively compact with respect to $C$: $-B (C - i)^{-1} = -B (A - i)^{-1} \cdot (A - i)(C - i)^{-1}$, and $(A - i)(C - i)^{-1}$ is bounded by step 2.

For operators that are not self-adjoint, $A - \lambda$ can be a Fredholm operator with a nonzero index, and several definitions of the essential spectrum compete. The right shift $S$ on $\ell^2(\mathbb{N})$ is an isometry, so for $|\lambda| < 1$ the kernel of $S - \lambda$ is $\{0\}$, while $\ker(S^* - \bar\lambda)$ is spanned by $(1, \bar\lambda, \bar\lambda^2, \ldots)$. So $S - \lambda$ has the index $-1$. For self-adjoint operators the proposition shows that the definitions agree.

::: check chk:essp-fredholm
1. Let $P$ be an orthogonal projection of infinite rank and corank. Is $P$ a Fredholm operator? Is $P - \frac12$?
2. In step 2, why is $D_C$ complete?
:::
