---
title: Why no good basis exists
---

Can the atoms $g_{na, mb}$ form an orthonormal basis of $L^2(\mathbb{R})$, for a window $g$ with a small box? Such a basis needs $ab = 1$: for $ab > 1$ there is no frame, and for $ab < 1$ there is always a surplus [@grochenig2001, Chapter 7]. We begin with two bases that exist (@fig:tfrq-extremes).

::: example ex:tfrq-extremes (Two orthonormal bases)
Let $a = b = 1$.

1. Let $g = \mathbf{1}_{[0, 1)}$. For fixed $n$ the functions $e^{2\pi i m t} \mathbf{1}_{[n, n + 1)}(t)$ are an orthonormal basis of $L^2([n, n + 1))$, so all together are one of $L^2(\mathbb{R})$. The spread is $\Delta(g) = \frac{1}{\sqrt{12}}$. But $|\hat g(\xi)| = \frac{|\sin \pi\xi|}{\pi |\xi|}$, and
$$ \int_{-R}^R \xi^2 \, |\hat g(\xi)|^2 \, d\xi = \frac{1}{\pi^2} \int_{-R}^R \sin^2 \pi\xi \, d\xi = \frac{1}{\pi^2} \Big( R - \frac{\sin 2\pi R}{2\pi} \Big) . $$ {#eq:tfrq-box-energy}
This grows without bound, so $\Delta(\hat g) = \infty$.
2. Let $g$ be the function with $\hat g = \mathbf{1}_{[-1/2, 1/2)}$, that is $g(t) = \frac{\sin \pi t}{\pi t}$. The transform of $g_{n, m}$ is $e^{-2\pi i n \xi} \, \hat g(\xi - m)$, because $e^{2\pi i n m} = 1$. So by part 1 and Plancherel's theorem this is an orthonormal basis too. Now $\Delta(\hat g) = \frac{1}{\sqrt{12}}$ and $\Delta(g) = \infty$.
:::

::: figure fig:tfrq-extremes {fig=c6-tfrq-extremes width=0.95}
The windows of two orthonormal bases (left) and their transforms (right). The box $\mathbf{1}_{[-1/2, 1/2)}$ (top) is short in time, and its transform decays only like $\frac{1}{|\xi|}$. For $\frac{\sin \pi t}{\pi t}$ (bottom) the roles are exchanged.
:::

A jump of the window costs an infinite spread of its transform. Could a smoother window do better? The answer is the **Balian-Low theorem**.

::: theorem thm:tfrq-balian-low (Balian and Low) {lean="none: Mathlib has no Balian-Low theorem, which needs the Zak transform and its zeros"}
Let $g \in L^2(\mathbb{R})$ and $ab = 1$. If the Gabor system of $g$ with the steps $a$, $b$ is an orthonormal basis of $L^2(\mathbb{R})$, then
$$ \Delta(g) = \infty \quad \text{or} \quad \Delta(\hat g) = \infty . $$ {#eq:tfrq-balian-low}
:::

::: proof
The proof is Battle's [@battle1988]. We compare the operators of position and of frequency on the basis.

The map $f(t) \mapsto \sqrt a \, f(at)$ is unitary. It sends $g_{na, mb}$ to $e^{2\pi i m t} \sqrt a \, g(at - na)$, the atom for the window $\sqrt a \, g(a \, \cdot)$ and the steps $1$ and $1$. It changes the two spreads only by the factors $\frac1a$ and $a$. So we may take $a = b = 1$.

Suppose that both spreads are finite. Then the functions $u(t) = t \, g(t)$ and $v$ with $\hat v(\xi) = \xi \, \hat g(\xi)$ are in $L^2(\mathbb{R})$. The first claim is
$$ \langle u, g_{n, m} \rangle = \langle g_{-n, -m}, u \rangle , \qquad \langle v, g_{n, m} \rangle = \langle g_{-n, -m}, v \rangle , \qquad n, m \in \mathbb{Z} . $$ {#eq:tfrq-battle}
With $t = s + n$ and $e^{2\pi i m n} = 1$,
$$ \langle u, g_{n, m} \rangle = \int_{\mathbb{R}} t \, \overline{g(t)} \, e^{2\pi i m t} g(t - n) \, dt = \int_{\mathbb{R}} (s + n) \, \overline{g(s + n)} \, e^{2\pi i m s} g(s) \, ds = \langle g_{-n, -m}, u \rangle + n \, \langle g_{-n, -m}, g \rangle . $$
The last term is $0$: for $n = 0$ because of the factor $n$, and for $n \ne 0$ because $g_{-n, -m}$ and $g = g_{0, 0}$ are orthogonal. For $v$ we use the transforms. By Plancherel's theorem and the substitution $\xi = \eta + m$,
$$ \langle v, g_{n, m} \rangle = \int_{\mathbb{R}} \xi \, \overline{\hat g(\xi)} \, e^{-2\pi i n \xi} \hat g(\xi - m) \, d\xi = \langle g_{-n, -m}, v \rangle + m \, \langle g_{-n, -m}, g \rangle , $$
and again the last term is $0$.

The atoms are an orthonormal basis, so Parseval's identity (@thm:hilb-parseval) and @eq:tfrq-battle give
$$ \langle u, v \rangle = \sum_{n, m} \langle u, g_{n, m} \rangle \, \langle g_{n, m}, v \rangle = \sum_{n, m} \langle g_{-n, -m}, u \rangle \, \langle v, g_{-n, -m} \rangle = \langle v, u \rangle . $$
So $\langle u, v \rangle$ is real. But the function with the transform $2\pi i \xi \hat g$ is $2\pi i v$, and the first part of @eq:uncp-cs for $f = g$ says
$$ \lVert g \rVert^2 = -2 \operatorname{Re} \langle u, 2\pi i v \rangle = 4\pi \operatorname{Im} \langle u, v \rangle = 0 . $$
This contradicts $\lVert g \rVert = 1$.
:::

The theorem holds for frames as well: if a Gabor system with $ab = 1$ is a frame, then $\Delta(g) = \infty$ or $\Delta(\hat g) = \infty$. We state this without proof; see [@benedetto1994] and [@grochenig2001, Chapter 8]. In particular Gabor's choice, the Gaussian window with $ab = 1$, does not give a frame. For $ab < 1$ the obstacle is gone, as @prop:tfrq-smooth-tight shows. So for exponentials we must choose between an orthonormal basis and a good window.

::: check chk:tfrq-balian-low
1. Compute the integral in @eq:tfrq-box-energy for $R = 100$.
2. The cosine bump of @ex:tfrq-cosine-bump has two finite spreads. Why does it not contradict the theorem?
3. Where does the proof use that the atoms are complete?
:::
