---
title: The scattering operator
---

Let $\Omega_\pm$ exist. A state $\psi = \Omega_- \varphi_-$ moves like $e^{-itH_0} \varphi_-$ in the far past. If $\psi \in \operatorname{ran} \Omega_+$ as well, then $\psi = \Omega_+ \varphi_+$ with $\varphi_+ = \Omega_+^* \psi$, since $\Omega_+^* \Omega_+ = I$, and $\psi$ moves like $e^{-itH_0} \varphi_+$ in the far future. The map $\varphi_- \mapsto \varphi_+$ is what an experiment measures: free states go in, free states come out.

::: definition def:scat-scattering-operator (Scattering operator)
The **scattering operator** of the pair $(H, H_0)$ is $S = \Omega_+^* \Omega_-$.
:::

$S$ is a contraction, since $\Omega_+^*$ and $\Omega_-$ are. It is built from $H$, but it acts on the free states, and it commutes with the free motion.

::: proposition prop:scat-commutes (The scattering operator commutes with $H_0$)
$e^{isH_0} S = S e^{isH_0}$ for all $s \in \mathbb{R}$. If $\operatorname{ran} \Omega_+ = \operatorname{ran} \Omega_-$, in particular if $\Omega_\pm$ are complete, then $S$ is unitary.
:::

::: proof
By part 2 of @thm:scat-intertwining with $-s$, $e^{-isH} \Omega_+ = \Omega_+ e^{-isH_0}$, and the adjoints give $\Omega_+^* e^{isH} = e^{isH_0} \Omega_+^*$. So
$$ e^{isH_0} S = \Omega_+^* e^{isH} \Omega_- = \Omega_+^* \Omega_- e^{isH_0} = S e^{isH_0} . $$
For an isometry $\Omega$, $\Omega \Omega^*$ is the orthogonal projection $P$ onto $\operatorname{ran} \Omega$: it is self-adjoint, $(\Omega \Omega^*)^2 = \Omega \Omega^*$, and it fixes $\Omega \varphi$. Let $P_\pm$ be the projections onto $\operatorname{ran} \Omega_\pm$. Then
$$ S^* S = \Omega_-^* P_+ \Omega_- , \qquad S S^* = \Omega_+^* P_- \Omega_+ . $$
If the ranges are equal, $P_+ \Omega_- = \Omega_-$ and $P_- \Omega_+ = \Omega_+$, so $S^* S = \Omega_-^* \Omega_- = I$ and $S S^* = I$.
:::

So $S$ maps $D(H_0)$ into itself and commutes with every spectral projection of $H_0$ (@exr:scat-commutes). In a multiplication form of $H_0$ (@thm:spub-multiplication-form) it acts on each energy separately. For $H_0 = -\Delta$ on $\mathbb{R}^3$ the Fourier transform writes $L^2(\mathbb{R}^3)$ as functions of the energy $\lambda = 4\pi^2 |\xi|^2$ with values in $L^2$ of the sphere of directions. Then $S$ acts at each $\lambda$ by an operator $S(\lambda)$ on $L^2(S^2)$, the **scattering matrix** [@yafaev1992]. In one dimension the space at the energy $k^2$ is spanned by $e^{ikx}$ and $e^{-ikx}$, and $S(k)$ is a $2 \times 2$ matrix whose entries are the transmission and reflection coefficients of the next section [@teschl2014]. Its unitarity contains $|r|^2 + |t|^2 = 1$, which we prove directly.

::: check chk:scat-scattering-operator
1. Show that $\lVert S \rVert \le 1$ and $S^* = \Omega_-^* \Omega_+$.
2. What is $S$ if $\Omega_+ = \Omega_-$?
:::
