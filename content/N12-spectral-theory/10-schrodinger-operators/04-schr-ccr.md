---
title: The canonical commutation relations
---

Let $Q$ be multiplication by $x$ on its maximal domain in $L^2(\mathbb{R})$, and $P = -i \frac{d}{dx}$ on $H^1(\mathbb{R})$, the multiplier $2\pi\xi$. Both are self-adjoint, and on $\mathcal{S}(\mathbb{R})$
$$ (QP - PQ) f = -i x f' + i (x f)' = i f , \qquad a = \frac{Q + iP}{\sqrt 2} , \qquad H = P^2 + Q^2 . $$
In quantum mechanics $Q$ is the position and $P$ the momentum of a particle on a line. The relation $[Q, P] = i$ has no bounded solution, by Wielandt's theorem (@thm:ubd-wielandt), and for unbounded operators it ignores domains. Its exponentiated form avoids both problems. The groups are $(e^{itQ} f)(x) = e^{itx} f(x)$ and $(e^{isP} f)(x) = f(x + s)$, since $P$ is the multiplier $2\pi\xi$ and $e^{2\pi i s\xi}$ is the multiplier of translation by $s$. So
$$ (e^{isP} e^{itQ} f)(x) = e^{it(x + s)} f(x + s) = e^{ist} (e^{itQ} e^{isP} f)(x) . $$

::: definition def:schr-ccr (Canonical commutation relations)
Self-adjoint operators $P$ and $Q$ on a Hilbert space $\mathcal{H}$ satisfy the **canonical commutation relations** in Weyl's form if
$$ e^{isP} e^{itQ} = e^{ist} e^{itQ} e^{isP} \qquad \text{for all } s, t \in \mathbb{R} . $$ {#eq:schr-weyl}
The pair is irreducible if no closed subspace other than $0$ and $\mathcal{H}$ is invariant under all $e^{isP}$ and $e^{itQ}$.
:::

Differentiating @eq:schr-weyl in $s$ and $t$ at $0$, where this makes sense, gives $[Q, P] = i$ back. The pair above is irreducible, and up to unitary equivalence it is the only one.

*Theorem of Stone and von Neumann.* Let $P, Q$ be an irreducible pair on a separable Hilbert space $\mathcal{H}$ that satisfies @eq:schr-weyl. Then there is a unitary $U : \mathcal{H} \to L^2(\mathbb{R})$ with $U e^{isP} U^{-1} f = f(\cdot + s)$ and $U e^{itQ} U^{-1} f = e^{itx} f$. A pair that is not irreducible is an orthogonal sum of copies of this one.

Von Neumann proved it in 1931 [@vonneumann1931]; [@hall2013, Chapter 14] gives a proof. It explains why Heisenberg's matrices [@heisenberg1925] and Schrödinger's waves gave the same answers. In the basis $\varphi_n$, @chk:schr-ladder gives $Q$ the entries $\sqrt{n/2}$ and $\sqrt{(n+1)/2}$ next to the diagonal, and $H$ is diagonal with the entries $2n + 1$, as Heisenberg found.

The oscillator in $\mathbb{R}^n$ is $H = -\Delta + |x|^2 = \sum_j \big( -\partial_j^2 + x_j^2 \big)$ on $\mathcal{S}(\mathbb{R}^n)$, a sum of $n$ copies of the oscillator on the line. For a multi-index $k = (k_1, \ldots, k_n)$ with $|k| = k_1 + \cdots + k_n$, let $\varphi_k(x) = \varphi_{k_1}(x_1) \cdots \varphi_{k_n}(x_n)$. Then $H \varphi_k = (2|k| + n) \varphi_k$.

::: proposition prop:schr-oscillator-n (The oscillator in $n$ dimensions)
The closure $\bar H$ of $-\Delta + |x|^2$ on $\mathcal{S}(\mathbb{R}^n)$ is self-adjoint, and the $\varphi_k$ form an orthonormal basis of eigenvectors. Its spectrum is $\{ 2N + n : N \ge 0 \}$, and the eigenvalue $2N + n$ has the multiplicity
$$ \# \{ k : |k| = N \} = \binom{N + n - 1}{n - 1} . $$ {#eq:schr-oscillator-multiplicity}
:::

@exr:schr-oscillator-n proves it, as in the proof of @prop:spub-oscillator.

::: example ex:schr-degeneracy-three (Degeneracies in $\mathbb{R}^3$)
For $n = 3$ the multiplicity of $2N + 3$ is $\binom{N + 2}{2} = \frac{(N + 1)(N + 2)}{2}$: the levels $3, 5, 7, 9$ have the multiplicities $1, 3, 6, 10$ (@fig:schr-degeneracy). With $\varphi_0(x_1)\varphi_0(x_2)\varphi_0(x_3) = \pi^{-3/4} e^{-|x|^2/2}$ and @ex:schr-first-hermite, the level $5$ is spanned by $x_j e^{-|x|^2/2}$ for $j = 1, 2, 3$, and the level $7$ by $(2x_j^2 - 1) e^{-|x|^2/2}$ and $x_i x_j e^{-|x|^2/2}$ for $i < j$. Rotations commute with $H$ and preserve each eigenspace; the level $7$ splits under them as $6 = 5 + 1$: the harmonic polynomials $x_i x_j$ and $x_1^2 - x_2^2$, $x_1^2 + x_2^2 - 2x_3^2$ of degree $2$, and $|x|^2 - \frac32$, each times $e^{-|x|^2/2}$. @sec:schr-radial explains the numbers $5$ and $1$.
:::

::: figure fig:schr-degeneracy {fig=n12-schr-degeneracy width=0.95}
(a) The levels $2N + 3$ of the oscillator in $\mathbb{R}^3$ for $N = 0, \ldots, 3$, each with one dot for every multi-index $k$ with $|k| = N$: $1, 3, 6, 10$ dots. (b) The $10$ multi-indices with $|k| = 3$ as points $(k_1, k_2)$ of a triangle, labelled with $k_3 = 3 - k_1 - k_2$.
:::

::: check chk:schr-ccr
1. Check @eq:schr-weyl for $P = -i \frac{d}{dx}$ and $Q = x$ on $f = \varphi_0$ at $x = 0$.
2. Find the multiplicity of the eigenvalue $2N + 1$ of the oscillator in $\mathbb{R}^1$ from @eq:schr-oscillator-multiplicity.
:::
