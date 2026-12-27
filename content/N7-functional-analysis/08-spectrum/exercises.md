---
title: Exercises
---

::: exercise exr:sptr-integral-adjoint {level=1}
Let $k$ be continuous on $[0, 1]^2$, and let $(T_k f)(x) = \int_0^1 k(x, y) f(y) \, dy$ on $L^2[0, 1]$.

1. Show that $T_k^*$ is the integral operator with the kernel $\overline{k(y, x)}$.
2. Show that $(V + V^*) f = \langle 1, f \rangle \, 1$ for the Volterra operator $V$, where $1$ is the constant function.
3. Deduce that $2 \operatorname{Re} \langle f, V f \rangle = |\langle 1, f \rangle|^2$, so that $W(V)$ lies in the half-plane $\operatorname{Re} z \ge 0$.
:::

::: exercise exr:sptr-diagonal {level=1}
Let $(d_k)$ be a bounded sequence of complex numbers, and let $D x = (d_1 x_1, d_2 x_2, \ldots)$ on $\ell^2$.

1. Show that $\sigma_p(D) = \{ d_k : k \ge 1 \}$.
2. Show that $\sigma(D)$ is the closure of this set. For $z$ outside it, write down $(z - D)^{-1}$.
3. For $d_k = 1/k$, find the three parts of $\sigma(D)$.
:::

::: exercise exr:sptr-isometry {level=1}
Let $T \in B(H)$ be an isometry, $\lVert T x \rVert = \lVert x \rVert$ for all $x$.

1. Show that $T^* T = I$, with the polarization identity.
2. Show that $T T^*$ is the orthogonal projection onto the closed subspace $T(H)$.
3. Show that $T$ is unitary exactly when $T(H) = H$.
4. Find $\sigma(S^* S)$ and $\sigma(S S^*)$ for the right shift $S$.
:::

::: exercise exr:sptr-shift-other-spaces {level=2}
Let $L x = (x_2, x_3, \ldots)$ be the left shift on $\ell^1$ and on $\ell^\infty$.

1. On $\ell^1$, show that $\sigma_p(L) = \mathbb{D}$ and $\sigma(L) = \overline{\mathbb{D}}$.
2. On $\ell^\infty$, show that $\sigma_p(L) = \overline{\mathbb{D}}$.
3. By @ex:sptr-shift-ell1, the left shift on $\ell^\infty$ is the dual map of the right shift $S$ on $\ell^1$. Show that $S$ has no eigenvalues, and that the range of $z - S$ is not dense in $\ell^1$ for $|z| \le 1$. Use a functional that vanishes on the range.
:::

::: exercise exr:sptr-dual-spectrum {level=2}
Let $X$ be a complex Banach space and $T \in B(X)$. Show that $\sigma(T') = \sigma(T)$. Use @thm:sptr-adjoint as a model for the inverse of $(z - T)'$, and @thm:bop-closed-range for the other inclusion.
:::

::: exercise exr:sptr-multiplication-continuous {level=2}
Let $g$ be continuous on $[0, 1]$, and let $M_g f = g f$ on $L^2[0, 1]$.

1. Show that $M_g^* = M_{\overline{g}}$, and that $\sigma(M_g) = g([0, 1])$.
2. Show that $z$ is an eigenvalue of $M_g$ exactly when the set $\{ g = z \}$ has positive length.
3. For $g(x) = \min(2x, 1)$, find the three parts of $\sigma(M_g)$.
:::

::: exercise exr:sptr-weighted-shift {level=2}
Let $(a_k)$ be a bounded sequence of positive numbers, and let $Z x = (0, a_1 x_1, a_2 x_2, \ldots)$ on $\ell^2$.

1. For $a_k = 1/k$, show that $\lVert Z^n \rVert = 1/n!$, that $\sigma(Z) = \{ 0 \}$, and that $Z$ has no eigenvalues. Which part of the spectrum contains $0$?
2. For the weights $2, 1, 2, 1, \ldots$, find $\lVert Z^n \rVert$ and $r(Z)$.
:::

::: exercise exr:sptr-bilateral-shift {level=2}
Let $\ell^2(\mathbb{Z})$ be the Hilbert space of the two-sided sequences $(x_k)_{k \in \mathbb{Z}}$ with $\sum_k |x_k|^2 < \infty$, and let $(U x)_k = x_{k-1}$.

1. Show that $U$ is unitary, and that $U^*$ is the shift $(U^* x)_k = x_{k+1}$.
2. Show that $\sigma(U)$ lies on the unit circle. For $|z| < 1$, write $z - U = - U (I - z U^*)$.
3. Show that $U$ has no eigenvalues.
4. Let $|z| = 1$, and let $x$ have the entries $z^{-k}/\sqrt{n}$ for $1 \le k \le n$ and $0$ elsewhere. Compute $\lVert (z - U) x \rVert$, and deduce that $\sigma(U) = \sigma_c(U)$ is the unit circle. Compare with @prop:sptr-shift.
:::

::: exercise exr:sptr-jordan-three {level=2}
Let $J$ be the $3 \times 3$ matrix with the entries $1$ directly above the diagonal and $0$ elsewhere.

1. Show that $e^{it} J$ is unitarily equivalent to $J$, and deduce that $W(J)$ is a closed disc about $0$.
2. Show that the radius of this disc is the largest eigenvalue of $\frac12 (J + J^*)$, and find it.
:::

::: exercise exr:sptr-products {level=3}
Let $A, C \in B(X)$ for a complex Banach space $X \ne \{0\}$.

1. Let $I - A C$ have the inverse $E$. Show that $I + C E A$ is the inverse of $I - C A$.
2. Deduce that $\sigma(A C) \cup \{ 0 \} = \sigma(C A) \cup \{ 0 \}$.
3. Show that $A C - C A \ne I$. Assume the contrary, and compare the points of the nonempty compact set $\sigma(C A)$ with the least and the greatest real part.
:::

::: exercise exr:sptr-radius-rules {level=3}
Let $A, C \in B(X)$ for a complex Banach space $X$.

1. Show that $r(A C) = r(C A)$, with Gelfand's formula.
2. Let $A C = C A$. Show that $r(A C) \le r(A) r(C)$ and $r(A + C) \le r(A) + r(C)$. For the sum, bound $\lVert (A + C)^n \rVert$ by the binomial theorem.
3. Find $2 \times 2$ matrices $A$ and $C$ with $r(A) = r(C) = 0$ and $r(A + C) = r(A C) = 1$.
:::

::: exercise exr:sptr-self-adjoint {level=3}
Prove @thm:sptr-self-adjoint. Let $T$ be self-adjoint, with $a$ and $b$ as there.

1. Let $z = s + i t$ with $t \ne 0$. Show that $\lVert (z - T) x \rVert \ge |t| \lVert x \rVert$, from the imaginary part of $\langle x, (z - T) x \rangle$.
2. Show that $\lVert (z - T) x \rVert \ge \operatorname{dist}(z, [a, b]) \lVert x \rVert$ for all $z \in \mathbb{C}$.
3. Deduce from part 2 and @prop:sptr-kernel-range that $z - T$ is invertible for $z \notin [a, b]$.
4. Let $P = b - T$, so that $\langle x, P x \rangle \ge 0$. Show that $|\langle y, P x \rangle|^2 \le \langle x, P x \rangle \langle y, P y \rangle$. Take unit vectors $x_n$ with $\langle x_n, P x_n \rangle \to 0$ and $y = P x_n$, and show that $b$ is an approximate eigenvalue. Treat $a$ in the same way.
:::

::: exercise exr:sptr-boundary {level=3}
Prove @prop:sptr-boundary. Let $z$ be a boundary point of $\sigma(T)$, and let $z_n \notin \sigma(T)$ tend to $z$.

1. Show that $\lVert R(z_n) \rVert \to \infty$.
2. Choose unit vectors $y_n$ with $\lVert R(z_n) y_n \rVert \ge \frac12 \lVert R(z_n) \rVert$, and let $x_n = R(z_n) y_n / \lVert R(z_n) y_n \rVert$. Show that $(z - T) x_n \to 0$.
3. For the right shift $S$ on $\ell^2$, show that $\lVert (z - S) x \rVert \ge |1 - |z|| \, \lVert x \rVert$. Deduce that the boundary of $\sigma(S)$ lies on the unit circle, and that $\sigma(S) = \overline{\mathbb{D}}$, since $0 \in \sigma(S)$.
:::

::: exercise exr:sptr-numerical-range-operators {level=3}
For an operator, $W(T)$ need not be closed.

1. Show that $W(M) = (0, 1)$ for the multiplication $M$ on $L^2[0, 1]$. For $0 < t < 1$, use the function $\sqrt{n} \, \mathbb{1}_I$ for an interval $I$ of length $1/n$ with the midpoint $t$.
2. Let $T = S + S^*$ on $\ell^2$. Show that $\langle x, T x \rangle = 2 \operatorname{Re} \sum_{k \ge 1} \overline{x_{k+1}} \, x_k$, and that $|\langle x, T x \rangle| < 2$ for each unit vector $x$.
3. Let $u$ have the entries $1/\sqrt{n}$ for $k \le n$ and $0$ elsewhere, and let $v_k = (-1)^k u_k$. Find $\langle u, T u \rangle$ and $\langle v, T v \rangle$. Deduce that $W(T) = (-2, 2)$. Use the unit vectors on a path from $u$ to $v$.
4. Deduce that $-2$ and $2$ lie in $\sigma(T)$ but are not eigenvalues of $T$.
:::

::: exercise exr:sptr-toeplitz-hausdorff {level=4 source=toeplitz1918}
Let $H$ be a complex Hilbert space and $T \in B(H)$.

1. Prove that $W(T)$ is convex [@hausdorff1919]. Take unit vectors $u$ and $v$, let $E$ be their span and $P$ the orthogonal projection onto $E$, and apply @exr:cip-numerical-range to the operator $P T$ on $E$.
2. Let $z$ have the distance $d > 0$ from the closure $\overline{W(T)}$. Show that $\lVert (z - T) x \rVert \ge d \lVert x \rVert$ and $\lVert (\overline{z} - T^*) x \rVert \ge d \lVert x \rVert$.
3. Deduce that $\sigma(T) \subseteq \overline{W(T)}$.
4. Show that $\overline{W(S)} = \overline{\mathbb{D}}$ for the right shift, and that $W(S) = \mathbb{D}$.
:::

::: exercise exr:sptr-gelfand-ring {level=4 source=gelfand1941}
Let $A$ be a complex Banach algebra with a unit $1$. That is, $A$ is a Banach space with an associative bilinear product such that $\lVert a b \rVert \le \lVert a \rVert \lVert b \rVert$ and $\lVert 1 \rVert = 1$. Let $\sigma(a)$ be the set of the $z$ for which $z 1 - a$ has no inverse in $A$.

1. Show that $\sigma(a)$ is compact and lies in the disc of radius $\lVert a \rVert$.
2. Show that $\sigma(a)$ is not empty and that $\max \{ |z| : z \in \sigma(a) \} = \lim_n \lVert a^n \rVert^{1/n}$. Use functionals $f \in A^*$ in place of $f(\cdot \, x)$.
3. Let $A$ be the algebra of the continuous functions on the unit circle with the maximum norm, and let $B$ be the closure in $A$ of the polynomials in $z$. Show that the spectrum of the function $z$ is the circle in $A$ and the closed disc $\overline{\mathbb{D}}$ in $B$. Use the maximum modulus principle.
:::

::: exercise exr:sptr-volterra-compute {level=2 compute=true}
Discretize $V$ on $L^2[0, 1]$ at the midpoints of $N = 800$ equal cells: let $V_N$ have the entries $h = 1/N$ below the diagonal, $h/2$ on it and $0$ above it.

1. Compute $\lVert V_N^n \rVert$ for $n \le 20$ by the power method on $(V_N^n)^* V_N^n$, and compare it with the bound $1/n!$ of @prop:bop-volterra-powers.
2. Tabulate the estimates $\lVert V_N^n \rVert^{1/n}$ of $r(V)$ beside $(1/n!)^{1/n}$, and describe how fast they tend to $0$.
3. Tabulate $n! \lVert V_N^n \rVert$. What do you observe?
:::

::: exercise exr:sptr-lean {level=2 lean=true}
In Mathlib, `spectrum ℂ a` is the spectrum of an element $a$ of a complex algebra, and `spectrum.nonempty a` says that it is not empty for a nontrivial complex Banach algebra.

1. State in Lean that for each $a$ there is a $z \in \mathbb{C}$ with `¬ IsUnit (algebraMap ℂ A z - a)`, and prove it with `spectrum.nonempty a`.
2. Which hypothesis of `spectrum.nonempty` matches the condition $X \ne \{0\}$ of @thm:sptr-nonempty, and which matches the completeness of $X$? Apply the result to $A = B(X)$.
:::

::: lean exr:sptr-lean
:::
