---
title: What the operator remembers
---

The operator $U f = f \circ T$ of a system is an isometry of $L^2(\mu)$, and it is unitary if $T$ is invertible (@prop:mps-koopman). Which properties of the system can you find from the Hilbert space and the operator?

::: definition def:kpm-spectral-isomorphism (Spectral isomorphism)
A **spectral isomorphism** between the systems $(X, \mathcal{B}, \mu, T)$ and $(Y, \mathcal{C}, \nu, S)$ is a unitary map $W : L^2(\nu) \to L^2(\mu)$ with $W U_S = U_T W$. The two systems are *spectrally isomorphic* if there is one.
:::

This is weaker than being the same system. Call two systems *isomorphic modulo null sets* if there are measurable sets $X' \subseteq X$ and $Y' \subseteq Y$ of measure $1$ with $TX' \subseteq X'$ and $SY' \subseteq Y'$, and a bijection $\varphi : X' \to Y'$, measurable in both directions, with
$$ \varphi_*\mu = \nu , \qquad \varphi(Tx) = S\varphi(x) \quad \text{for } x \in X' . $$ {#eq:kpm-isomorphic}
Chapter 9 studies this relation. It gives a spectral isomorphism by $Wg = g \circ \varphi$. This $W$ is unitary because $\varphi_*\mu = \nu$ and $f = (f \circ \varphi^{-1}) \circ \varphi$, and $W U_S g = g \circ S \circ \varphi = g \circ \varphi \circ T = U_T W g$.

The rotations by $\alpha$ and by $-\alpha$ are isomorphic by $\varphi(x) = -x$. The doubling map and the one-sided Bernoulli shift with the weights $(\frac12, \frac12)$ are isomorphic by the binary digits (@prop:mps-digits).

::: proposition prop:kpm-spectral-properties (Spectral properties)
Let two systems, invertible or not and standard or not, be spectrally isomorphic. If one of them is ergodic, weakly mixing or mixing, then so is the other. They have the same eigenvalues, and the spaces of the eigenfunctions have the same dimensions.
:::

::: proof
Let $W$ be as in @def:kpm-spectral-isomorphism. If $U_S g = \lambda g$, then $U_T W g = W U_S g = \lambda W g$, and the same holds for $W^{-1}$. So $W$ maps the eigenfunctions of $S$ with the eigenvalue $\lambda$ onto those of $T$. This is the last statement.

By @thm:mps-ergodic-forms a system is ergodic exactly if the space of its invariant functions in $L^2$ has the dimension $1$. By @thm:wmx-eigenfunctions it is weakly mixing exactly if the constants are its only eigenfunctions, that is, if it is ergodic and has no eigenvalue but $1$.

Let $S$ be mixing. Then both systems are ergodic, so $W$ maps the constants to the constants, and their orthogonal complement to that of the constants in $L^2(\mu)$. By @prop:wmx-dense-family a system is mixing exactly if $\langle U^n f, h \rangle \to 0$ for all $f, h$ in this complement. The map $W$ keeps this condition.
:::

A property that passes through spectral isomorphisms is called a spectral property. An irrational rotation has the eigenvalue $e^{2\pi i\alpha}$ and the cat map has only the eigenvalue $1$, so they are not spectrally isomorphic. Nor is the doubling map spectrally isomorphic to the cat map: $U$ is unitary for the cat map only.

::: pitfall pit:kpm-spectral
A spectral isomorphism is a map of functions, and it need not come from a map of points. The operator $U_T$ satisfies $U_T(fg) = U_T f \cdot U_T g$, but $W$ need not keep products. @sec:kpm-lebesgue shows that the two-sided Bernoulli shifts with the weights $(\frac12, \frac12)$ and $(\frac13, \frac13, \frac13)$ are spectrally isomorphic. They are not isomorphic modulo null sets, because their entropies are different (Chapter 8).
:::

If $W$ keeps the products of bounded functions, and the spaces are standard, then $W$ does come from an isomorphism (@exr:kpm-multiplicative).

::: check chk:kpm-koopman
1. Why are the rotations by $\frac14$ and by $\frac34$ isomorphic?
2. Is the rotation of the circle by $\frac14$ spectrally isomorphic to the cyclic system $x \mapsto x + 1$ on $\{0, 1, 2, 3\}$ with equal weights?
3. Is it a spectral property that $U_T$ is unitary? Is it one that $T$ is invertible?
:::
