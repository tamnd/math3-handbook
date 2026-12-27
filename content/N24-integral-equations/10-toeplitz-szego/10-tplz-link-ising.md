---
title: "Link: magnets"
---

This section connects the chapter with a model of a magnet and with the computation of signals in C6. Nothing later depends on it. The statements on the magnet are given in words and without proofs. They are in [@mccoywu1973] and in the survey [@deiftitskrasovsky2013].

## The plane Ising model {#sec:tplz-link-magnet}

At each point $(i, j)$ of a square lattice sits a small magnet, a *spin*, which points up or down. We write $\sigma_{i,j} = 1$ or $-1$. Neighbors prefer the same direction, and the strength of this preference is a number $J_1 > 0$ in one direction of the lattice and $J_2 > 0$ in the other. Heat disturbs the order. At the temperature $T$ each arrangement of the spins has a probability that decreases with its energy, divided by $k_B T$, where $k_B$ is the constant of Boltzmann.

How strongly does one spin depend on another one that is far away? The answer is the mean value of the product of the two spins. If it tends to 0 with the distance, there is no order over long distances. If it tends to a positive number $M^2$, the material is a magnet without help from outside, and $M$ is its *spontaneous magnetization*.

For two spins on a diagonal of the lattice this mean value is a Toeplitz determinant:
$$ \langle \sigma_{1,1} \, \sigma_{1+n, 1+n} \rangle = D_n(\varphi) , \qquad \varphi(z) = \Big( \frac{1 - k/z}{1 - kz} \Big)^{1/2} , \qquad k = \Big( \sinh \frac{2J_1}{k_B T} \, \sinh \frac{2J_2}{k_B T} \Big)^{-1} . $$ {#eq:tplz-ising}
The number $k$ increases with the temperature. The value $k = 1$ belongs to the *critical temperature* $T_c$.

## Three cases {#sec:tplz-link-magnet-cases}

*Below the critical temperature.* Here $0 < k < 1$. The logarithm $b = \frac12 \log(1 - \frac kz) - \frac12 \log(1 - kz)$ has the coefficients $b_0 = 0$ and $b_l = \frac{k^l}{2l}$, $b_{-l} = - \frac{k^l}{2l}$ for $l \ge 1$. So $G = 1$, and the strong limit theorem gives
$$ \lim_{n \to \infty} D_n(\varphi) = \exp \Big( - \sum_{l=1}^{\infty} \frac{k^{2l}}{4l} \Big) = (1 - k^2)^{1/4} , \qquad M = (1 - k^2)^{1/8} . $$ {#eq:tplz-magnetization}
For $J_1 = J_2$ the formula gives these values:

| $T / T_c$ | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 | 0.95 |
| --- | --- | --- | --- | --- | --- | --- |
| $k$ | 0.1250 | 0.2363 | 0.3814 | 0.5582 | 0.7647 | 0.8789 |
| $M$ | 0.9980 | 0.9928 | 0.9805 | 0.9544 | 0.8959 | 0.8311 |

The magnetization stays above 0.98 up to $T = 0.7 \, T_c$, and then it falls to 0 with the exponent $\frac18$.

*At the critical temperature.* For $k = 1$ the quotient is $\frac{1 - 1/z}{1 - z} = - \frac1z$. So $\varphi = e^{-i(\theta - \pi)/2}$ for $0 < \theta < 2\pi$. This is a jump with $\beta = - \frac12$. By @thm:tplz-fisher-hartwig the correlation decreases like $n^{-1/4}$. Up to $\theta \mapsto -\theta$ it is the symbol of @ex:tplz-jump, and the table there has the correlations at the critical temperature.

*Above the critical temperature.* For $k > 1$ we take the factors $-\frac kz$ and $-kz$ out of the numerator and the denominator. This gives $\varphi = \frac1z \, \big( \frac{1 - z/k}{1 - 1/(kz)} \big)^{1/2}$ with the correct sign of the root. The factor $\frac1z$ turns once around 0. By @exr:tplz-winding-one, used for $\tilde\varphi$, the determinants tend to 0, and there is no magnet.

Lars Onsager announced the formula for $M$ in 1948 and never published a proof. The question for the correct limit of $D_n / G^n$ came to Szegő in this way, and it led to his paper of 1952. The first published computation of $M$ is by Chen Ning Yang, with another method [@yang1952]. Elliott Montroll, Renfrey Potts and John Ward used Toeplitz determinants and the strong limit theorem in 1963 [@montrollpottsward1963].

## Toeplitz systems {#sec:tplz-link-toeplitz-systems link=C6}

C6 meets the matrices $T_n(a)$ when it undoes a filter or predicts a signal (@def:fftp-toeplitz). There the symbol is the transform of the filter. A product with $T_n(a)$ costs of the order of $n \log n$ operations with the fast Fourier transform (@prop:fftp-toeplitz-product). Our program in @alg:tplz-determinant does not use this and needs of the order of $n^3$.

To solve $T_n(a) x = y$ for $a > 0$, C6 uses the conjugate gradient method with a circulant matrix $C_n$ as a helper. Most eigenvalues of $C_n^{-1} T_n(a)$ are close to 1 (@thm:fftp-circulant-preconditioner). This agrees with @thm:tplz-distribution: the eigenvalues of $C_n$ are close to the values of $a$ at $n$ equally spaced points, and the eigenvalues of $T_n(a)$ have the same distribution for large $n$. The theorem of C6 says more, because it compares the two matrices themselves.
