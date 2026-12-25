---
title: The wavelet
---

Let $(V_j)$ be a multiresolution analysis with the scaling function $\varphi$ and the filter $h$. The details between two scales form the space
$$ W_j = \{ f \in V_{j + 1} : f \perp V_j \} , \qquad V_{j + 1} = V_j \oplus W_j . $$ {#eq:wvlt-details}
For Haar the function $\psi = \mathbf{1}_{[0, 1/2)} - \mathbf{1}_{[1/2, 1)}$ and its translates span $W_0$. We look for such a function in general. It lies in $V_1$, so it has a filter too. The right choice is to reverse $h$, to change every second sign, and to move the result:
$$ g[n] = (-1)^n \, \overline{h[1 - n]} , \qquad \psi(x) = \sqrt2 \sum_{n \in \mathbb{Z}} g[n] \, \varphi(2x - n) . $$ {#eq:wvlt-psi}
For Haar this gives $g[0] = \frac{1}{\sqrt2}$ and $g[1] = -\frac{1}{\sqrt2}$, so $\psi$ is the Haar wavelet. Let $m_1 = \frac{1}{\sqrt2} \hat g$. With $l = 1 - n$ in the sum,
$$ m_1(\omega) = \frac{1}{\sqrt2} \sum_l (-1)^{1 - l} \, \overline{h[l]} \, e^{-i(1 - l)\omega} = -e^{-i\omega} \, \overline{m_0(\omega + \pi)} . $$ {#eq:wvlt-m1}
Where $h$ passes a frequency, $g$ stops it. So $g$ is a high-pass filter.

::: lemma lem:wvlt-unitary (A unitary matrix) {lean="none: the unitary matrix of the two filters needs their responses m_0 and m_1 as functions in L^2 of the circle with the conjugate mirror condition almost everywhere, which the Lean files do not develop"}
Let $h$ be a conjugate mirror filter. For almost every $\omega$ the matrix
$$ M(\omega) = \begin{pmatrix} m_0(\omega) & m_0(\omega + \pi) \\ m_1(\omega) & m_1(\omega + \pi) \end{pmatrix} $$ {#eq:wvlt-matrix}
is unitary. The map that sends a pair $(a, d) \in \ell^2(\mathbb{Z}) \times \ell^2(\mathbb{Z})$ to the sequence
$$ c[n] = \sum_k h[n - 2k] \, a[k] + \sum_k g[n - 2k] \, d[k] $$ {#eq:wvlt-synthesis}
is a unitary map onto $\ell^2(\mathbb{Z})$.
:::

::: proof
The rows of $M$ have norm $1$ by @eq:wvlt-cmf and @eq:wvlt-m1. By @eq:wvlt-m1 and the period $2\pi$ their product is
$$ m_0(\omega) \, \overline{m_1(\omega)} + m_0(\omega + \pi) \, \overline{m_1(\omega + \pi)} = -e^{i\omega} m_0(\omega) \, m_0(\omega + \pi) + e^{i\omega} m_0(\omega + \pi) \, m_0(\omega) = 0 . $$
So $M(\omega)$ is unitary. For finite sequences $a$, $d$ the transform of @eq:wvlt-synthesis is
$$ \tfrac{1}{\sqrt2} \, \hat c(\omega) = m_0(\omega) \, \hat a(2\omega) + m_1(\omega) \, \hat d(2\omega) . $$ {#eq:wvlt-synthesis-hat}
Since $\hat a(2\omega)$ and $\hat d(2\omega)$ have the period $\pi$, the values at $\omega$ and $\omega + \pi$ together are
$$ \tfrac{1}{\sqrt2} \, \big( \hat c(\omega), \ \hat c(\omega + \pi) \big) = \big( \hat a(2\omega), \ \hat d(2\omega) \big) \, M(\omega) . $$ {#eq:wvlt-pair}
A unitary matrix keeps the norm of a row, so $\frac12 |\hat c(\omega)|^2 + \frac12 |\hat c(\omega + \pi)|^2 = |\hat a(2\omega)|^2 + |\hat d(2\omega)|^2$. We integrate over $[0, \pi]$ and use Parseval's identity: $\lVert c \rVert^2 = \lVert a \rVert^2 + \lVert d \rVert^2$. So the map extends to an isometry on all pairs, and @eq:wvlt-pair still holds. It is onto: for a given $c$ solve @eq:wvlt-pair with $M(\omega)^{-1} = M(\omega)^*$. The solution at $\omega + \pi$ is the same as at $\omega$, since the two entries on the left of @eq:wvlt-pair and the two columns of $M$ change places. So it consists of functions of $2\omega$, and they are in $L^2$.
:::

::: theorem thm:wvlt-mallat-meyer (Mallat and Meyer) {lean="none: Mallat and Meyer's theorem needs a multiresolution analysis on L^2 of the line, which Mathlib does not have"}
Let $(V_j)$ be a multiresolution analysis with the scaling function $\varphi$ and the filter $h$, and let $\psi$ be the function in @eq:wvlt-psi. For each $j$ the functions $\psi_{j, k}$, $k \in \mathbb{Z}$, are an orthonormal basis of $W_j$. All functions $\psi_{j, k}$, $j, k \in \mathbb{Z}$, together are an orthonormal basis of $L^2(\mathbb{R})$.
:::

::: proof
By @eq:wvlt-refinement and @eq:wvlt-psi, moved by $k$,
$$ \varphi_{0, k} = \sum_n h[n - 2k] \, \varphi_{1, n} , \qquad \psi_{0, k} = \sum_n g[n - 2k] \, \varphi_{1, n} . $$ {#eq:wvlt-two-scale}
So the function $\sum_k a[k] \varphi_{0, k} + \sum_k d[k] \psi_{0, k}$ has in the orthonormal basis $\varphi_{1, n}$ of $V_1$ the coefficients $c[n]$ of @eq:wvlt-synthesis. By part 2 of @prop:wvlt-refinement $h$ is a conjugate mirror filter, so by @lem:wvlt-unitary the map $(a, d) \mapsto c$ is unitary and onto. Unitary maps send orthonormal bases to orthonormal bases. So the $\varphi_{0, k}$ and the $\psi_{0, k}$ together are an orthonormal basis of $V_1$. The $\varphi_{0, k}$ are one of $V_0$, and hence the $\psi_{0, k}$ are one of $W_0$. The unitary map $f \mapsto 2^{j/2} f(2^j x)$ sends $V_0$, $V_1$ and $W_0$ to $V_j$, $V_{j + 1}$ and $W_j$, which gives the first claim for every $j$.

For $i < j$ the space $W_i$ lies in $V_{i + 1} \subseteq V_j$, and $W_j$ is orthogonal to $V_j$. So all $\psi_{j, k}$ are orthonormal. To prove that they are complete, let $f \in L^2(\mathbb{R})$ and $J > 0$. From @eq:wvlt-details,
$$ P_J f - P_{-J} f = \sum_{j = -J}^{J - 1} \sum_k \langle \psi_{j, k}, f \rangle \, \psi_{j, k} . $$ {#eq:wvlt-telescope}
As $J \to \infty$, $P_J f \to f$, because the spaces grow and their union is dense. The right side converges in $L^2$, since the coefficients of an orthonormal system are square summable. So $P_{-J} f$ has a limit too. The limit lies in every space $V_j$, hence it is $0$. So $f = \sum_{j, k} \langle \psi_{j, k}, f \rangle \, \psi_{j, k}$.
:::

A **wavelet** is a function $\psi$ for which the $\psi_{j, k}$ are an orthonormal basis of $L^2(\mathbb{R})$. By @thm:wvlt-mallat-meyer every multiresolution analysis gives one. The sum over the fine scales is a sum of details, as for averages and differences: $P_{j + 1} f = P_j f + \sum_k \langle \psi_{j, k}, f \rangle \, \psi_{j, k}$.

::: example ex:wvlt-two-extremes (The wavelets of Haar and Shannon)
For $\varphi = \operatorname{sinc}$ we have $\hat\varphi = \mathbf{1}_{[-1/2, 1/2]}$, and @eq:wvlt-refinement-hat gives $m_0(\omega) = 1$ for $|\omega| < \frac\pi2$ and $0$ for $\frac\pi2 < |\omega| \le \pi$. So by @eq:wvlt-m1
$$ \hat\psi(\xi) = m_1(\pi\xi) \, \hat\varphi\big( \tfrac\xi2 \big) = -e^{-i\pi\xi} \, \mathbf{1}_{\{1/2 < |\xi| \le 1\}}(\xi) , \qquad \psi(x) = \operatorname{sinc}(y) - 2 \operatorname{sinc}(2y) , \quad y = x - \tfrac12 . $$
The function $\psi_{j, k}$ of Shannon occupies exactly the octave $2^{j - 1} < |\xi| \le 2^j$, but it decays only like $\frac{1}{|x|}$. So its spread is infinite. For Haar it is the other way round: $\psi$ lives on $[0, 1)$, but $|\hat\psi(\xi)|$ is of the size $\frac{1}{|\xi|}$ and $\Delta(\hat\psi) = \infty$.
:::

These are the same two extremes as in @sec:tfrq-balian-low. There the Balian-Low theorem said that no orthonormal basis of moved and modulated windows lies between them. For wavelets there is no such obstacle. With a smooth function in place of the box for $\hat\varphi$, Meyer found an orthonormal wavelet $\psi$ in the Schwartz space [@daubechies1992, Chapter 4]. In @sec:wvlt-daubechies we shall meet continuous wavelets with compact support.

The difference lies in the shape of the boxes (@fig:wvlt-tilings). The box of $\psi_{j, k}$ has the width $2^{-j}$ and the height $2^{j - 1}$ on each side of the frequency $0$. Fine scales see high frequencies for a short time, and coarse scales see low frequencies for a long time. This suits signals with short clicks and long slow parts. A long tone of high frequency suits it badly.

::: figure fig:wvlt-tilings {fig=c6-wvlt-tilings width=0.95}
Which part of the plane of time (across) and frequency (up) does one basis vector describe? Left: single samples, sharp in time only. Middle: a Gabor system, with equal boxes. Right: wavelets, whose boxes halve their width when the frequency doubles. All boxes have the same area. Each dark box is an example for one basis vector.
:::

::: check chk:wvlt-basis
1. For the filter $h[0], h[1], h[2], h[3]$, which $g[n]$ are nonzero, and on which interval does $\psi$ live if $\varphi$ lives on $[0, 3]$?
2. Let $\hat\varphi$ be continuous with $\hat\varphi(0) = 1$, and let $h$ be finite. Why is $\int \psi = 0$?
3. In which octave does Shannon's $\psi_{3, k}$ live?
:::
