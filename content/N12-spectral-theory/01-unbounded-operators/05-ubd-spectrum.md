---
title: Spectrum and resolvent
---

For a bounded operator the spectrum is a nonempty compact set (@thm:sptr-closed-bounded, @thm:sptr-nonempty). For an unbounded operator the definition reads the same, but both facts fail. The derivative on $[0, 1]$ has an empty spectrum with one boundary condition and spectrum $\mathbb{C}$ with none.

## The definition

::: definition def:ubd-spectrum (Spectrum of a closed operator)
Let $A$ be an operator in $\mathcal{H}$. A number $z \in \mathbb{C}$ is in the resolvent set $\rho(A)$ if $z - A$ is a bijection of $D(A)$ onto $\mathcal{H}$ with a bounded inverse
$$ R(z) = (z - A)^{-1} \colon \mathcal{H} \to D(A) \subset \mathcal{H} . $$ {#eq:ubd-resolvent}
The complement $\sigma(A) = \mathbb{C} \setminus \rho(A)$ is the spectrum of $A$. When $A$ is closed, the inverse is bounded as soon as it exists (see below). So the **spectrum of a closed operator** $A$ is the set of the $z$ for which $z - A$ is not a bijection of $D(A)$ onto $\mathcal{H}$.
:::

Here $z - A$ is the operator $x \mapsto z x - A x$ on $D(A)$. The eigenvalues are the $z$ for which $z - A$ is not one to one, and the point, continuous and residual parts of $\sigma(A)$ are defined as in @def:sptr-parts.

Let $A$ be closed and let $z - A$ be a bijection of $D(A)$ onto $\mathcal{H}$. The pairs $(x, z x - A x)$ converge exactly when the pairs $(x, A x)$ do, so $z - A$ is closed. The graph of its inverse is its own graph with the two coordinates swapped, so it is closed as well. The inverse is defined on all of $\mathcal{H}$, so it is bounded by the closed graph theorem (@thm:omap-closed-graph). The converse needs no closed graph theorem.

::: proposition prop:ubd-not-closed (Operators that are not closed)
If $\rho(A)$ is not empty, then $A$ is closed. So an operator that is not closed has $\sigma(A) = \mathbb{C}$.
:::

::: proof
Let $z \in \rho(A)$. The bounded operator $R(z)$ on $\mathcal{H}$ is closed, so the graph of its inverse $z - A$ is closed, by the swap of coordinates. If $x_n \in D(A)$, $x_n \to x$ and $A x_n \to y$, then $(z - A) x_n \to z x - y$, so $x \in D(A)$ and $z x - A x = z x - y$, that is, $A x = y$.
:::

By @ex:ubd-cc-not-closed, the derivative $A_c$ on $C_c^\infty(0, 1)$ has $\sigma(A_c) = \mathbb{C}$ because it is not closed. A closable operator is therefore studied through its closure.

## The resolvent

::: theorem thm:ubd-resolvent-analytic (The resolvent is analytic)
Let $A$ be closed and $w \in \rho(A)$.

1. If $|z - w| < 1 / \lVert R(w) \rVert$, then $z \in \rho(A)$ and
$$ R(z) = \sum_{k=0}^{\infty} (w - z)^k R(w)^{k+1} . $$ {#eq:ubd-resolvent-series}
So $\rho(A)$ is open, $\sigma(A)$ is closed, and $\lVert R(w) \rVert \ge 1 / \operatorname{dist}(w, \sigma(A))$.
2. For $z, w \in \rho(A)$ the resolvent identity holds:
$$ R(z) - R(w) = (w - z) R(z) R(w) , $$ {#eq:ubd-resolvent-identity}
and $R(z) R(w) = R(w) R(z)$.
3. The map $z \mapsto R(z)$ is analytic on $\rho(A)$, with the derivative $R'(z) = -R(z)^2$.
:::

::: proof
1. On $D(A)$,
$$ z - A = (z - w) + (w - A) = \big( I - (w - z) R(w) \big) (w - A) . $$
The operator $T = (w - z) R(w)$ is bounded with $\lVert T \rVert < 1$, so $I - T$ is a bijection of $\mathcal{H}$ with the inverse $\sum_k T^k$ (@thm:sptr-closed-bounded with $z = 1$). And $w - A$ is a bijection of $D(A)$ onto $\mathcal{H}$. So $z - A$ is a bijection of $D(A)$ onto $\mathcal{H}$, with the bounded inverse $R(w) (I - T)^{-1} = \sum_k (w - z)^k R(w)^{k+1}$. The open disc of radius $1 / \lVert R(w) \rVert$ about $w$ lies in $\rho(A)$, which gives the open set and the bound on the distance.

2. The resolvent $R(w)$ maps $\mathcal{H}$ into $D(A)$, and $R(z) (z - A) x = x$ for $x \in D(A)$. So
$$ R(z) - R(w) = R(z) \big( (w - A) - (z - A) \big) R(w) = (w - z) R(z) R(w) . $$
Swapping $z$ and $w$ gives $R(w) - R(z) = (z - w) R(w) R(z)$, and adding the two identities gives $R(z) R(w) = R(w) R(z)$ when $z \ne w$.

3. By @eq:ubd-resolvent-series, $R$ is a power series in $z - w$ with coefficients in the bounded operators, convergent in norm near each $w$. Its coefficient of $(z - w)^1$ is $-R(w)^2$.
:::

The proof is that of N7 for bounded operators, with one change: the step $z - A = (z - w) + (w - A)$ needs no bound on $A$, because $w - A$ is inverted as a whole. What fails is the bound $\lVert R(z) \rVert \le 1/(|z| - \lVert A \rVert)$ for large $z$, which made the spectrum bounded, and Liouville's theorem, which made it nonempty.

## Three derivatives

::: proposition prop:ubd-spectrum-examples (Empty, discrete and full spectrum)
For the operators of @eq:ubd-four-domains on $L^2(0, 1)$:

1. $\sigma(A_0) = \varnothing$, and for every $z \in \mathbb{C}$
$$ R(z) f(x) = - \int_0^x e^{z (x - s)} f(s) \, ds . $$ {#eq:ubd-volterra-resolvent}
2. $\sigma(A_{max}) = \mathbb{C}$, and every $z$ is an eigenvalue, with the eigenvector $e^{z x}$.
3. $\sigma(A_{per}) = 2 \pi i \mathbb{Z}$, and each $2 \pi i k$ is an eigenvalue, with the eigenvector $e^{2 \pi i k x}$.
4. $\sigma(A_c) = \mathbb{C}$.
:::

::: proof
1. Let $f \in L^2(0, 1)$ and let $u = R(z) f$ be given by @eq:ubd-volterra-resolvent. Then $u(x) = -e^{z x} \int_0^x e^{-z s} f(s) \, ds$ is absolutely continuous with $u(0) = 0$, and by @thm:ldiff-ftc
$$ u'(x) = -f(x) + z u(x) $$
almost everywhere. So $u' \in L^2$, $u \in D(A_0)$ and $(z - A_0) u = f$. If $(z - A_0) u = 0$ with $u \in D(A_0)$, then $(e^{-z x} u)' = 0$, so $e^{-z x} u$ is constant and equal to $u(0) = 0$. Hence $z - A_0$ is a bijection, and $z \in \rho(A_0)$ since $A_0$ is closed (@ex:ubd-derivative-closed).

2. The function $e^{z x}$ lies in $H^1(0, 1)$ with $(e^{z x})' = z e^{z x}$, so $(z - A_{max}) e^{z x} = 0$.

3. The function $e^{z x}$ satisfies $u(0) = u(1)$ exactly when $e^z = 1$, that is, $z \in 2 \pi i \mathbb{Z}$. Every solution of $u' = z u$ is a multiple of $e^{z x}$, so these are the eigenvalues. Let $e^z \ne 1$ and $f \in L^2(0, 1)$. Let $R_0$ be the resolvent of part 1. The solutions of $(z - A_{max}) u = f$ differ by elements of the kernel of $z - A_{max}$, so they are the functions $u = R_0 f + c e^{z x}$ with $c \in \mathbb{C}$. Such a $u$ lies in $D(A_{per})$ exactly when $u(0) = c$ equals $u(1) = (R_0 f)(1) + c e^z$, that is, when
$$ c (1 - e^z) = (R_0 f)(1) , $$
which has exactly one solution $c$. So $z - A_{per}$ is a bijection, and $z \in \rho(A_{per})$ since $A_{per}$ is closed.

4. $A_c$ is not closed (@ex:ubd-cc-not-closed), so this is @prop:ubd-not-closed.
:::

The four operators differ only in their domains, and their spectra are as far apart as they can be. Adding the boundary condition $u(0) = 0$ to $A_{max}$ removes every eigenvalue, and replacing it by $u(0) = u(1)$ brings back a discrete set of them. @exr:ubd-boundary-spectrum moves this set with the condition $u(1) = \alpha u(0)$.

## How large the resolvent is

The spectrum of $A_0$ is empty, but its resolvent is not small. Let $z = a + i b$ and let $U$ be the multiplication by $e^{i b x}$, which is unitary on $L^2(0, 1)$. From @eq:ubd-volterra-resolvent, $R(z) = U R(a) U^{-1}$, so $\lVert R(z) \rVert$ depends only on $a = \operatorname{Re} z$. At $a = 0$, $-R(0)$ is the Volterra operator $f \mapsto \int_0^x f$ of N7, whose norm is $2/\pi$. For $a < 0$ the kernel decays and the norm tends to $0$ like $1/|a|$. For $a > 0$ the kernel $e^{a (x - s)}$ reaches $e^{a}$ at the corner $x = 1$, $s = 0$, and
$$ \lVert R(z) \rVert \sim \frac{e^{a}}{2 a} \qquad (a = \operatorname{Re} z \to \infty) , $$ {#eq:ubd-resolvent-growth}
as @exr:ubd-resolvent-norm shows (@fig:ubd-resolvent). So $\lVert R(z) \rVert$ is huge far from the spectrum, which is empty. For a bounded normal operator, and for the self-adjoint operators of Chapter 2, $\lVert R(z) \rVert = 1 / \operatorname{dist}(z, \sigma(A))$. For $A_0$ the lower bound of @thm:ubd-resolvent-analytic says nothing, since the distance to the empty set is infinite.

::: figure fig:ubd-resolvent {fig=n12-ubd-resolvent width=0.85}
The norm of the resolvent $R(z)$ of $A_0$ against $a = \operatorname{Re} z$, on a logarithmic scale. It is the same on each vertical line of the plane. The dashed curves are $e^{a}/(2a)$ for $a > 0$ and $1/|a|$ for $a < 0$, and the dot is the norm $2/\pi$ of the Volterra operator at $a = 0$.
:::

::: pitfall
"The spectrum is empty" does not mean "the resolvent is small". The size of $\lVert R(z) \rVert$ is what decides how the truncations of Section 1.8 behave, and there it shows up as eigenvalues of the truncated matrices that run away to infinity.
:::

::: check chk:ubd-spectrum
1. Why is $\sigma(A) = \mathbb{C}$ for every operator $A$ that is not closable?
2. Let $A$ be closed with $\rho(A) \ne \varnothing$. Show that $R(z)$ is one to one, with the range $D(A)$.
3. What is $\sigma(A_0 + 5)$, the operator $u \mapsto u' + 5 u$ on $D(A_0)$?
:::
