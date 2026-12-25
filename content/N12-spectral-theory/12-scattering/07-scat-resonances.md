---
title: Resonances
---

Since $f_+ = a \overline{f_-} + b f_-$ and $W(f_-, \overline{f_-}) = 2ik$, the transmission coefficient is
$$ t(k) = \frac{2ik}{W(f_-(\cdot, k), f_+(\cdot, k))} . $$ {#eq:scat-t-wronskian}
For $\operatorname{Im} k > 0$ the Volterra equation still defines $f_\pm$, now decaying at $\pm\infty$, and the right side continues $t$ there. A zero of the Wronskian at such a $k$ makes $f_+$ a multiple of $f_-$, a solution that decays at both ends, so $k^2$ is an eigenvalue of $H$. Since $H$ is self-adjoint, $k^2$ is real, so $k = i\kappa$ with $\kappa > 0$ and $k^2 = -\kappa^2 < 0$. The poles of $t$ in the upper half plane are the bound states, as for the point interaction.

If $V$ has compact support, the Volterra equation runs over a bounded interval, $f_\pm$ are entire functions of $k$, and $t$ is meromorphic in $\mathbb{C}$. Its poles in the lower half plane have no eigenvectors: there $f_+$ grows at $+\infty$. They still shape the scattering on the real line.

::: definition def:scat-resonance (Scattering resonance)
Let $V$ have compact support. A **scattering resonance** of $H$ is a pole $k$ of the continuation of $t$ with $\operatorname{Im} k < 0$.
:::

::: example ex:scat-two-barriers (Two point barriers)
Put barriers $\alpha \delta$ at $0$ and at $d$, with $\alpha > 0$, and let $\beta = \alpha / (2ik)$. The plane wave coefficients $(A, B)$ of $u = A e^{ikx} + B e^{-ikx}$ immediately left of a barrier at $x_0$ become, immediately right of it,
$$ M_{x_0} \begin{pmatrix} A \\ B \end{pmatrix} , \qquad M_{x_0} = \begin{pmatrix} 1 + \beta & \beta e^{-2ikx_0} \\ -\beta e^{2ikx_0} & 1 - \beta \end{pmatrix} , $$
by the jump condition, as in the proof of @prop:scat-delta. Here $\det M_{x_0} = 1$. A wave from the left has the coefficients $(1, r)$ on the far left and $(t, 0)$ on the far right, so $t = 1 / M_{22}$ for $M = M_d M_0$, and
$$ t(k) = \frac{1}{(1 - \beta)^2 - \beta^2 e^{2ikd}} = \frac{(2ik)^2}{(2ik - \alpha)^2 - \alpha^2 e^{2ikd}} . $$ {#eq:scat-two-barriers}
The poles solve $(2ik - \alpha)^2 = \alpha^2 e^{2ikd}$. For real $k \ne 0$ the left side has modulus $4k^2 + \alpha^2 > \alpha^2$, and for $\operatorname{Im} k > 0$ it is even larger while the right side is smaller, so all poles lie in the lower half plane. As $\alpha \to \infty$ the equation tends to $e^{2ikd} = 1$, and the poles approach $k = n\pi/d$. Expanding to second order in $1/\alpha$ gives
$$ k_n = \frac{n\pi}{d + 2/\alpha} - i \, \frac{2 n^2 \pi^2}{\alpha^2 d^3} + O(\alpha^{-3}) . $$
For $d = 1$ and $\alpha = 20$, Newton's method gives $k_1 = 2.8619 - 0.0360i$, $k_2 = 5.7552 - 0.1330i$ and $k_3 = 8.6956 - 0.2664i$ (@fig:scat-poles, @exr:scat-resonance-strength).
:::

::: figure fig:scat-poles {fig=n12-scat-poles width=0.95}
The first three poles of @eq:scat-two-barriers with $d = 1$ in the lower half plane, as $\alpha$ grows from $3$ to $60$. The dots mark $\alpha = 5, 10, 20, 40$. As $\alpha$ grows the poles move up to the real axis near $n\pi$.
:::

Near a pole $k_n$ close to the real axis, $|t|^2$ has a sharp peak (@fig:scat-resonance). Write $k_n^2 = E_r - \frac{i}{2} \Gamma$. Since $t$ has a simple pole there and $E - k_n^2 \approx 2k_n (k - k_n)$, near $E_r$
$$ |t(k)|^2 \approx \frac{P \, (\Gamma/2)^2}{(E - E_r)^2 + (\Gamma/2)^2} , $$ {#eq:scat-breit-wigner}
the curve of Breit and Wigner, with the height $P \le 1$ and the width $\Gamma$ at half height. For two equal barriers $P$ is close to $1$. A packet with energy near $E_r$ placed between the barriers leaks out slowly: its probability inside decays like $e^{-\Gamma t}$, as $|e^{-itk_n^2}|^2 = e^{-\Gamma t}$. These long lived states between the barriers are what the resonances describe. For $\alpha = 20$ the first resonance has $E_r = 8.189$ and $\Gamma = 0.412$, so it lives for about $1/\Gamma = 2.4$ units of time, while a free wave at that energy crosses the cavity in $d/(2k) = 0.17$.

::: figure fig:scat-resonance {fig=n12-scat-resonance width=0.95}
$|t(k)|^2$ of two barriers $20 \, \delta$ at $0$ and $1$ against $k$. The peaks lie near $\operatorname{Re} k_n$ of @fig:scat-poles and widen as $n$ grows, as $|\operatorname{Im} k_n|$ does.
:::

For potentials that decay fast but have no compact support, and in higher dimensions, the resonances are the poles of the continued resolvent $R_H(z)$ as an operator between weighted spaces. Their number in large discs, their distribution and their effect on the decay of waves are the subject of the book of Dyatlov and Zworski [@dyatlovzworski2019].

::: check chk:scat-resonances
1. Find the energy and the width of the second peak in @fig:scat-resonance from $k_2$.
2. Why can a pole of $t$ in the lower half plane not be an eigenvalue?
:::
