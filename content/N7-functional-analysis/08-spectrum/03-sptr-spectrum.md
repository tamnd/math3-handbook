---
title: The spectrum
---

Section 8.1 found numbers $z$ for which $z - T$ has no bounded inverse, although $T$ has no eigenvalue. This section collects all such numbers into one set, and shows that the set is compact. In this section $X$ is a complex Banach space with $X \ne \{0\}$, and $T \in B(X)$.

## The resolvent and the spectrum

::: definition def:sptr-spectrum (Resolvent set and spectrum)
A number $z \in \mathbb{C}$ is in the **resolvent set** of $T$ if $z - T$ is a bijection of $X$ onto $X$ with a bounded inverse. Then we write
$$ R(z) = (z - T)^{-1} . $$
The map $z \mapsto R(z)$ on the resolvent set is the **resolvent of the operator** $T$. The set $\sigma(T)$ of the numbers $z$ that are not in the resolvent set is the **spectrum of the operator** $T$.
:::

::: lean def:sptr-spectrum
:::

By the bounded inverse theorem (@thm:omap-bounded-inverse), a bounded bijection of $X$ onto $X$ always has a bounded inverse. So $z \in \sigma(T)$ exactly when $z - T$ is not one to one or not onto. For a matrix, $z - A$ is onto exactly when it is one to one, so $\sigma(A)$ is the set of the eigenvalues.

::: theorem thm:sptr-closed-bounded (The spectrum is compact)
1. If $|z| > \lVert T \rVert$, then $z$ is in the resolvent set, and
$$ R(z) = \sum_{n=0}^{\infty} \frac{T^n}{z^{n+1}} , \qquad \lVert R(z) \rVert \le \frac{1}{|z| - \lVert T \rVert} . $$ {#eq:sptr-neumann}
2. Let $w$ be in the resolvent set, and let $|z - w| < 1/\lVert R(w) \rVert$. Then $z$ is in the resolvent set, and
$$ R(z) = \sum_{n=0}^{\infty} (w - z)^n R(w)^{n+1} . $$ {#eq:sptr-local}
3. The spectrum $\sigma(T)$ is closed, and it lies in the closed disc $|z| \le \lVert T \rVert$. So it is compact. The resolvent is continuous on the resolvent set.
:::

::: proof
For part 1, write $z - T = z (I - T/z)$, with $\lVert T/z \rVert < 1$. By the Neumann series (@prop:cmap-neumann), which holds for complex scalars with the same proof, $I - T/z$ has the bounded inverse $\sum_n T^n/z^n$, with norm at most $1/(1 - \lVert T \rVert/|z|)$. Divide by $z$.

For part 2, write
$$ z - T = (w - T) - (w - z) = (w - T) \big( I - (w - z) R(w) \big) . $$
The norm of $(w - z) R(w)$ is less than $1$. So the second factor has the inverse $\sum_n (w - z)^n R(w)^n$, again by @prop:cmap-neumann, and $z - T$ has the inverse $\sum_n (w - z)^n R(w)^n R(w)$, which is @eq:sptr-local.

For part 3, part 2 shows that the resolvent set is open, so $\sigma(T)$ is closed. Part 1 shows that it lies in the disc. A closed and bounded set of $\mathbb{C}$ is compact. With $q = |z - w| \lVert R(w) \rVert < 1$, @eq:sptr-local gives $\lVert R(z) - R(w) \rVert \le \sum_{n \ge 1} q^n \lVert R(w) \rVert = \lVert R(w) \rVert q/(1 - q)$, which tends to $0$ as $z \to w$.
:::

::: lean thm:sptr-closed-bounded
:::

Part 2 also gives a lower bound for the resolvent. The disc about $w$ with the radius $1/\lVert R(w) \rVert$ contains no point of $\sigma(T)$, so
$$ \lVert R(w) \rVert \ge \frac{1}{\operatorname{dist}(w, \sigma(T))} . $$ {#eq:sptr-distance}
The norm of the resolvent grows near the spectrum, as @fig:sptr-matrix showed for a matrix.

## Three parts of the spectrum

For a matrix, each point of the spectrum is an eigenvalue. For an operator, $z - T$ can fail to be invertible in three ways.

::: definition def:sptr-parts (Point, continuous and residual spectrum)
1. The **point spectrum** $\sigma_p(T)$ is the set of the $z \in \mathbb{C}$ for which $z - T$ is not one to one. These are the eigenvalues of $T$.
2. The **continuous spectrum** $\sigma_c(T)$ is the set of the $z$ for which $z - T$ is one to one and has a dense range, but is not onto.
3. The **residual spectrum** $\sigma_r(T)$ is the set of the $z$ for which $z - T$ is one to one and its range is not dense.
:::

::: lean def:sptr-parts
:::

The three sets are disjoint and lie in $\sigma(T)$. They cover it: if $z - T$ is one to one and onto, then it has a bounded inverse by the bounded inverse theorem, and $z \notin \sigma(T)$. So
$$ \sigma(T) = \sigma_p(T) \cup \sigma_c(T) \cup \sigma_r(T) . $$

## Approximate eigenvalues

::: definition def:sptr-approximate (Approximate eigenvalue)
A number $z \in \mathbb{C}$ is an **approximate eigenvalue** of $T$ if there are vectors $x_n \in X$ with $\lVert x_n \rVert = 1$ and $\lVert (z - T) x_n \rVert \to 0$. The vectors $x_n$ are **approximate eigenvectors**.
:::

::: lean def:sptr-approximate
:::

An approximate eigenvalue $z$ lies in $\sigma(T)$. Otherwise $1 = \lVert R(z) (z - T) x_n \rVert \le \lVert R(z) \rVert \lVert (z - T) x_n \rVert \to 0$. Each eigenvalue is an approximate eigenvalue, with $x_n$ a fixed eigenvector of norm $1$. A point $z$ of the continuous spectrum is an approximate eigenvalue as well. The range of $z - T$ is dense and not all of $X$, so it is not closed. By @thm:bop-closed-range, $z - T$ is not bounded below, and this gives the $x_n$.

@fig:sptr-approximate shows approximate eigenvectors of the multiplication $M$ for $z = \frac12$. Let $f_n = \sqrt{n} \, \mathbb{1}_{I_n}$ with $I_n = [\frac12 - \frac{1}{2n}, \frac12 + \frac{1}{2n}]$. Then $\lVert f_n \rVert = 1$, and $|\frac12 - x| \le \frac{1}{2n}$ on $I_n$, so
$$ \Big\lVert \Big( \frac12 - M \Big) f_n \Big\rVert^2 = n \int_{I_n} \Big| \frac12 - x \Big|^2 dx \le \frac{1}{4 n^2} . $$

::: figure fig:sptr-approximate {fig=n7-sptr-approximate width=0.8}
Left: the functions $f_n = \sqrt{n} \, \mathbb{1}_{I_n}$ for $n = 2$, $4$ and $8$, on intervals $I_n$ of length $1/n$ centred at $\frac12$. Each has the norm $1$ in $L^2[0, 1]$. Right: the products $(\frac12 - x) f_n(x)$, the images of $f_n$ under $\frac12 - M$, which shrink as $n$ grows.
:::

::: proposition prop:sptr-boundary (The boundary of the spectrum)
Each boundary point of $\sigma(T)$ is an approximate eigenvalue of $T$.
:::

::: lean prop:sptr-boundary
:::

@exr:sptr-boundary gives the proof, with the lower bound @eq:sptr-distance.

## The shifts and the multiplication

The spectra of the shifts on $\ell^2$ fill the closed unit disc $\overline{\mathbb{D}} = \{ z : |z| \le 1 \}$, but their parts differ. @fig:sptr-shift-parts shows the parts. Write $\mathbb{D} = \{ z : |z| < 1 \}$ for the open disc.

::: proposition prop:sptr-shift (The spectrum of the right shift)
For the right shift $S$ on $\ell^2$, $\sigma(S) = \overline{\mathbb{D}}$. The point spectrum is empty, the residual spectrum is $\mathbb{D}$, and the continuous spectrum is the unit circle.
:::

::: proof
Since $\lVert S \rVert = 1$, $\sigma(S)$ lies in $\overline{\mathbb{D}}$ by @thm:sptr-closed-bounded. By @ex:sptr-shift-no-eigenvalue, $S$ has no eigenvalue. Let $|z| \le 1$. By @prop:sptr-kernel-range and $(z - S)^* = \overline{z} - S^*$, the range of $z - S$ is dense exactly when $S^* y = \overline{z} y$ has only the solution $y = 0$. This equation says $y_{k+1} = \overline{z} \, y_k$, so $y = y_1 (1, \overline{z}, \overline{z}^2, \ldots)$.

If $|z| < 1$, this $y$ lies in $\ell^2$, so the range is not dense and $z \in \sigma_r(S)$. If $|z| = 1$, then $|y_k| = |y_1|$ for all $k$, and $y \in \ell^2$ forces $y = 0$. So the range is dense. Since $\sigma(S)$ is closed and contains $\mathbb{D}$, it contains the circle, and the circle is the continuous spectrum.
:::

::: lean prop:sptr-shift
:::

::: proposition prop:sptr-left-shift (The spectrum of the left shift)
For the left shift $S^*$ on $\ell^2$, $\sigma(S^*) = \overline{\mathbb{D}}$. The point spectrum is $\mathbb{D}$, with the eigenvectors $(1, z, z^2, \ldots)$, the continuous spectrum is the unit circle, and the residual spectrum is empty.
:::

::: proof
The equation $S^* x = z x$ says $x_{k+1} = z x_k$, so $x = x_1 (1, z, z^2, \ldots)$. This lies in $\ell^2$ with $x \ne 0$ exactly when $|z| < 1$ and $x_1 \ne 0$. So $\sigma_p(S^*) = \mathbb{D}$. Since $\lVert S^* \rVert \le 1$ and the spectrum is closed, $\sigma(S^*) = \overline{\mathbb{D}}$. Let $|z| = 1$. Then $z - S^*$ is one to one, and its range is dense by @prop:sptr-kernel-range, since $\overline{z} - S$ is one to one. So the circle is the continuous spectrum.
:::

::: lean prop:sptr-left-shift
:::

::: figure fig:sptr-shift-parts {fig=n7-sptr-shift-parts width=0.8}
The parts of the spectrum of the two shifts on $\ell^2$. Left, the right shift $S$: the open disc is residual spectrum and the circle is continuous spectrum. Right, the left shift $S^*$: the open disc is point spectrum, and the circle is again continuous spectrum.
:::

The two proofs used the adjoint twice. This is a general rule. On a Hilbert space $H$, part 5 of @thm:sptr-adjoint shows that $z - T$ has a bounded inverse exactly when $(z - T)^* = \overline{z} - T^*$ has one, since $T^{**} = T$. So
$$ \sigma(T^*) = \{ \overline{z} : z \in \sigma(T) \} . $$
By @prop:sptr-kernel-range, if $z \in \sigma_r(T)$, then $\overline{z} \in \sigma_p(T^*)$, as for the two shifts.

::: proposition prop:sptr-multiplication (The spectrum of $M$)
For the multiplication $M$ on $L^2[0, 1]$, $\sigma(M) = \sigma_c(M) = [0, 1]$.
:::

::: proof
Let $z \notin [0, 1]$. The function $h(x) = 1/(z - x)$ is continuous on $[0, 1]$, with $|h| \le 1/\operatorname{dist}(z, [0, 1])$, and the multiplication by $h$ is a bounded inverse of $z - M$. So $\sigma(M) \subseteq [0, 1]$. Let $z \in [0, 1]$. Take intervals $I_n \subseteq [0, 1]$ of length $1/n$ that contain $z$. As for $z = \frac12$ above, $f_n = \sqrt{n} \, \mathbb{1}_{I_n}$ gives $\lVert (z - M) f_n \rVert \le 1/n$. So $z$ is an approximate eigenvalue, and $z \in \sigma(M)$. By @ex:sptr-multiplication-no-eigenvalue, $z - M$ is one to one. Since $M^* = M$, its range is dense by @prop:sptr-kernel-range. So $z \in \sigma_c(M)$.
:::

::: lean prop:sptr-multiplication
:::

::: check chk:sptr-spectrum
1. Let $P$ be the orthogonal projection of a Hilbert space onto a closed subspace that is neither $\{0\}$ nor the whole space. Find $\sigma(P)$ and $R(z)$.
2. Find the spectrum of $2 S$ on $\ell^2$ and its three parts.
3. Show directly that each approximate eigenvalue $z$ of $T$ satisfies $|z| \le \lVert T \rVert$.
:::
