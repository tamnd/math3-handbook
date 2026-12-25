---
title: A packet hits a well
---

Let $H = -\frac{d^2}{dx^2} + V$ on $L^2(\mathbb{R})$ with $V(x) = -\operatorname{sech}^2 x$, and let $\psi(t) = e^{-itH} \psi_0$, where $\psi_0$ is a Gaussian packet far to the left of the well with mean wave number $k_0 = 0.4$. @fig:scat-opening shows what happens. The packet moves to the right with the speed $2 k_0$, as a free packet does, hits the well near $t = 60$ and splits. One part goes on to the right, the other returns, and both spread like free packets.

The well has the bound state $\psi_b = c \operatorname{sech}^\lambda x$ with $\lambda = \frac{\sqrt 5 - 1}{2}$ and energy $-\lambda^2 = -0.382$, as two derivatives show. The part of $\psi(t)$ along $\psi_b$ is $e^{0.382 i t} \langle \psi_b, \psi_0 \rangle \psi_b$, and it never leaves; here $|\langle \psi_b, \psi_0 \rangle|^2 = 3 \cdot 10^{-9}$, since $\psi_0$ starts far away. The rest leaves every bounded region, as the RAGE theorem predicts (@thm:ston-rage).

Two questions follow. First, is there a free state $\varphi_+$ with
$$ \lVert e^{-itH} \psi_0 - e^{-itH_0} \varphi_+ \rVert \to 0 \qquad (t \to \infty) , $$ {#eq:scat-asymptotic}
and how does it depend on $\psi_0$? This leads to the wave operators (@sec:scat-wave-operators) and to Cook's method for their existence (@sec:scat-cook). Second, is every state that leaves the well of this kind? This is asymptotic completeness (@sec:scat-completeness). The map from the free past of a state to its free future is the scattering operator (@sec:scat-scattering-operator).

In one dimension the free motion at the energy $k^2$ is a pair of plane waves $e^{\pm ikx}$, and the potential only mixes them. Two numbers, the transmission and reflection coefficients $t(k)$ and $r(k)$, say how much goes through and how much returns (@sec:scat-one-dimension). With them the transmitted mass is $\int |\hat\psi_0|^2 |t|^2$, which predicts the value $0.738$ that the packet of @fig:scat-opening approaches (@sec:scat-computing). Their poles in the complex plane are the bound states and the resonances (@sec:scat-resonances).

::: check chk:scat-opening
1. Check that $\operatorname{sech}^\lambda x$ solves $-u'' - \operatorname{sech}^2 x \, u = -\lambda^2 u$ when $\lambda(\lambda + 1) = 1$.
2. At $t = 120$ the mass right of the well is $0.7365$, while @ex:scat-packet predicts $0.7376$. Why do they differ?
:::
