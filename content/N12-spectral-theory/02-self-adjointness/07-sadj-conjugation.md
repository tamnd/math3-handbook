---
title: Conjugations
---

Computing deficiency indices can be hard, but often one only wants to know that a self-adjoint extension exists. Von Neumann found a symmetry that guarantees $n_+ = n_-$. The model is complex conjugation $u \mapsto \bar u$ on $L^2$, which commutes with every differential operator with real coefficients.

::: definition def:sadj-conjugation (Conjugations)
A *conjugation* on $\mathcal{H}$ is a map $C : \mathcal{H} \to \mathcal{H}$ that is conjugate linear, $C(\lambda x + y) = \bar\lambda C x + C y$, with $C^2 = 1$ and $\langle C x, C y \rangle = \langle y, x \rangle$ for all $x, y \in \mathcal{H}$.
:::

So $C$ is a bijection that preserves norms, and it maps an orthonormal system to an orthonormal system, since $\langle C e_j, C e_k \rangle = \langle e_k, e_j \rangle$. On $L^2(X, \mu)$, $C u = \bar u$ is a conjugation, and so is $C u(x) = \overline{u(\phi(x))}$ for a measure preserving map $\phi$ with $\phi \circ \phi = \mathrm{id}$.

::: theorem thm:sadj-von-neumann-conjugation (Von Neumann's theorem on conjugations)
Let $A$ be symmetric and $C$ a conjugation with $C D(A) \subset D(A)$ and $A C x = C A x$ for $x \in D(A)$. Then $n_+ = n_-$, and $A$ has a self-adjoint extension.
:::

::: proof
First, $C$ commutes with $A^*$ in the same sense. Let $y \in D(A^*)$ and $x \in D(A)$. Using $\langle C u, C v \rangle = \langle v, u \rangle$ and $C^2 = 1$ twice,
$$ \langle C y, A x \rangle = \langle C A x, y \rangle = \langle A C x, y \rangle = \overline{\langle y, A C x \rangle} = \overline{\langle A^* y, C x \rangle} = \langle C x, A^* y \rangle = \langle C A^* y, x \rangle . $$
So $C y \in D(A^*)$ and $A^* C y = C A^* y$. If $A^* u = i u$, then $A^* C u = C(i u) = -i C u$, so $C$ maps $K_+$ into $K_-$, and in the same way $K_-$ into $K_+$. Since $C^2 = 1$, $C$ maps $K_+$ onto $K_-$, and it takes an orthonormal basis of $K_+$ to an orthonormal basis of $K_-$. Hence $n_+ = n_-$. The closure $\bar A$ has the same deficiency subspaces, so it has a self-adjoint extension by @thm:sadj-extensions, and this is an extension of $A$.
:::

::: example ex:sadj-real-sturm-liouville (Real Sturm-Liouville operators)
Let $I$ be an open interval, $p > 0$ of class $C^1$ and $q$ continuous and real on $I$, and let $\tau u = -(p u')' + q u$ on $C_c^\infty(I)$ in $L^2(I)$. Two integrations by parts show that it is symmetric, and $\tau \bar u = \overline{\tau u}$ because $p$ and $q$ are real. By @thm:sadj-von-neumann-conjugation with $C u = \bar u$, every such operator has equal deficiency indices and a self-adjoint extension, whatever its behaviour at the ends of $I$. For example $-\frac{d^2}{dx^2}$ on $C_c^\infty(0, \infty)$ has the indices $(1, 1)$: the solutions of $-u'' = \pm i u$ that are square integrable at $\infty$ are the multiples of $e^{-\omega x}$ and of $e^{-\bar \omega x}$, with $\omega = \frac{1 - i}{\sqrt 2}$ and $\omega^2 = -i$.
:::

The momentum $-i \frac{d}{dx}$ does not commute with $u \mapsto \bar u$, since the factor $-i$ changes sign. On $(0, 1)$ the conjugation $C u(x) = \overline{u(1 - x)}$ works instead: $-i \frac{d}{dx} \overline{u(1 - x)} = i \, \overline{u'(1 - x)} = \overline{(-i u')(1 - x)}$. It maps $e^{-x}$ to $e^{x - 1}$, from $K_+$ onto $K_-$, as in @ex:sadj-momentum-extensions. On $(0, \infty)$ there is no reflection of the interval onto itself, and the indices $(1, 0)$ show that no conjugation commutes with the momentum there.

::: check chk:sadj-conjugation
1. Check that $C u(x) = \overline{u(1 - x)}$ is a conjugation on $L^2(0, 1)$.
2. Does multiplication by $i$ commute with $C u = \bar u$?
3. Check that $e^{-\omega x}$ with $\omega = \frac{1 - i}{\sqrt 2}$ solves $-u'' = i u$ and is square integrable on $(0, \infty)$.
:::
