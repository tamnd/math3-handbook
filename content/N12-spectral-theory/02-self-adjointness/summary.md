---
title: Summary
---

- The formula $-i \frac{d}{dx}$ on $(0, 1)$ gives a symmetric operator on $C_c^\infty(0, 1)$, whose closure has the whole plane as spectrum, and a circle of self-adjoint operators $A_\theta$ with the conditions $u(1) = e^{i\theta} u(0)$ and the eigenvalues $\theta + 2\pi k$ (@sec:sadj-opening).
- The adjoint of a densely defined operator is closed, its graph is $(J \Gamma(A))^\perp$ (@prop:sadj-adjoint-graph), $A$ is closable if and only if $D(A^*)$ is dense, and then $\bar A = A^{**}$ (@thm:sadj-closable). Moreover $\ker A^* = (\operatorname{ran} A)^\perp$.
- A symmetric operator satisfies $A \subset A^*$, a self-adjoint one $A = A^*$. Self-adjoint operators are maximal among symmetric ones (@prop:sadj-maximal). A symmetric $A$ is self-adjoint if and only if $\operatorname{ran}(A \pm i) = \mathcal{H}$ (@thm:sadj-basic-criterion). The spectrum of a self-adjoint operator is real, with $\lVert R(z) \rVert \le \frac{1}{|\operatorname{Im} z|}$.
<!-- mhb:allow W002 the standard name of the property, not a hedge -->
- Real multiplication operators, $-i \frac{d}{dx}$ on $H^1(\mathbb{R})$ and $-\Delta$ on $H^2(\mathbb{R}^n)$ are self-adjoint, the oscillator on $C_c^\infty(\mathbb{R})$ is essentially self-adjoint, and one real point $\lambda$ with $\operatorname{ran}(A - \lambda) = \mathcal{H}$ is enough (@prop:sadj-real-point).
- The deficiency subspaces $K_\pm = \ker(A^* \mp i)$ measure how far a closed symmetric operator is from self-adjoint, and $D(A^*) = D(A) \oplus K_+ \oplus K_-$ (@thm:sadj-von-neumann-formula). The Cayley transform of a symmetric operator is an isometry, unitary exactly for self-adjoint operators (@prop:sadj-cayley).
- The self-adjoint extensions of a closed symmetric operator correspond to the unitary maps from $K_+$ onto $K_-$, and exist if and only if $n_+ = n_-$ (@thm:sadj-extensions). The momentum on $(0, 1)$ has a circle of them and on $(0, \infty)$ none; $-\frac{d^2}{dx^2}$ on $(0, 1)$ has a family of real dimension $4$, with the Dirichlet, Neumann, periodic and Robin conditions.
- A symmetric operator that commutes with a conjugation has equal indices and so a self-adjoint extension (@thm:sadj-von-neumann-conjugation), as every real Sturm-Liouville operator does.
- For $\tau = -\frac{d^2}{dx^2} + q$ on $(0, \infty)$, either every solution of $\tau u = z u$ is square integrable for every $z$ or, for $\operatorname{Im} z \ne 0$, exactly one up to a factor (@thm:sadj-weyl-alternative). In the limit point case no condition at $\infty$ is needed (@cor:sadj-weyl-self-adjoint). It holds when $q$ is bounded below, fails for $q = -x^4$, and the end $0$ of $\frac{c}{x^2}$ is limit point exactly for $c \ge \frac{3}{4}$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $J$ | the map (x, y) to (-y, x) on the sum of two copies of H | @sec:sadj-adjoint |
| $K_+$, $K_-$ | the deficiency subspaces ker(A* - i) and ker(A* + i) | @sec:sadj-deficiency |
| $n_+$, $n_-$ | the deficiency indices, the dimensions of K_+ and K_- | @sec:sadj-deficiency |
| $V$ | the Cayley transform of a symmetric operator | @sec:sadj-deficiency |
| $C$ | a conjugation | @sec:sadj-conjugation |
| $\tau$ | the expression -u'' + q u | @sec:sadj-weyl |
