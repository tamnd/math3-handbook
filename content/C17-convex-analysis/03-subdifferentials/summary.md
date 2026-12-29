---
title: Summary
---

- A subgradient of $f$ at $x \in \operatorname{dom} f$ is a $y \in X^*$ with $f(u) \ge f(x) + \langle u - x, y \rangle$ for all $u$. The set $\partial f(x)$ is convex and weak-star closed (@def:cvsd-subdifferential).
- Let $f$ be convex on a normed space, finite and continuous at $x$. Then $f$ is Lipschitz near $x$, $\partial f(x)$ is nonempty and weak-star compact, and $f'(x; d) = \max_{y \in \partial f(x)} \langle d, y \rangle$ (@thm:cvsd-max-formula). Such an $f$ is Gâteaux differentiable at $x$ exactly when $\partial f(x)$ has one element (@cor:cvsd-gateaux).
- For a proper $f$ on a normed space, $y \in \partial f(x)$ exactly when $f(x) + f^*(y) = \langle x, y \rangle$. For $f \in \Gamma_0(X)$ this holds exactly when $x \in \partial f^*(y)$, with $x$ read in $X^{**}$ (@prop:cvsd-inverse).
- Let $f, g$ be convex on a locally convex space, and let $f$ be finite and continuous at a point of $\operatorname{dom} g$. Then $\partial (f + g) = \partial f + \partial g$ (@thm:cvsd-sum-rule). Let $A$ be a bounded linear map between normed spaces, and let $f$ be convex, finite and continuous at a point of the range of $A$. Then $\partial (f \circ A)(x) = A^* \partial f(A x)$ (@cor:cvsd-chain-rule). For finitely many convex functions that are finite and continuous at $x$, the subdifferential of the maximum is the convex hull of the subdifferentials of the active ones (@prop:cvsd-max-rule). Two sets in the plane that touch show that the sum rule can fail without the hypothesis (@ex:cvsd-sum-fails).
- For $f \in \Gamma_0(X)$, $x \in \operatorname{dom} f$ and $\varepsilon > 0$ the set $\partial_\varepsilon f(x)$ is nonempty (@sec:cvsd-epsilon), and its support function is $\inf_{t > 0} (f(x + t d) - f(x) + \varepsilon)/t$ (@thm:cvsd-epsilon-support). For $f, g \in \Gamma_0(X)$ and $x$ in both domains, $\partial (f + g)(x)$ is the intersection over $\varepsilon > 0$ of the weak-star closures of $\partial_\varepsilon f(x) + \partial_\varepsilon g(x)$ (@thm:cvsd-hiriart-urruty-phelps).
- Let $f$ be proper, lower semicontinuous and bounded below on a complete metric space, let $\varepsilon, \lambda > 0$ and $f(x_0) \le \inf f + \varepsilon$. Then some $z$ with $d(z, x_0) \le \lambda$ and $f(z) \le f(x_0)$ has $f(w) > f(z) - \frac{\varepsilon}{\lambda} d(w, z)$ for all $w \ne z$ (@thm:cvsd-ekeland). Let $X$ be a Banach space, $f \in \Gamma_0(X)$ and $y_0 \in \partial_\varepsilon f(x_0)$. Then some $z$ and $y \in \partial f(z)$ have $\lVert z - x_0 \rVert \le \sqrt{\varepsilon}$ and $\lVert y - y_0 \rVert \le \sqrt{\varepsilon}$ (@thm:cvsd-brondsted-rockafellar), so $\operatorname{dom} \partial f$ is dense in $\operatorname{dom} f$ (@cor:cvsd-dense-domain).
- A nonempty set of pairs lies in the graph of $\partial f$ for a proper, convex, lower semicontinuous $f$ exactly when it is cyclically monotone, and @eq:cvsd-rockafellar gives one such $f$ (@thm:cvsd-rockafellar). In $\mathbb{R}$ each monotone set is cyclically monotone (@prop:cvsd-real-line), and the rotation of the plane is monotone but not cyclically monotone.
- A convex continuous function on an open convex subset of a separable Banach space is Gâteaux differentiable on a dense $G_\delta$ set (@thm:cvsd-mazur). If $X$ is a Banach space with $X^*$ separable, this holds for Fréchet derivatives (@thm:cvsd-asplund). The norm of $\ell^1$ is Fréchet differentiable at no point (@ex:cvsd-ell-one).
- The duality mapping $J = \partial (\frac12 \lVert \cdot \rVert^2)$ has $J(x) = \{ y : \lVert y \rVert = \lVert x \rVert , \ \langle x, y \rangle = \lVert x \rVert^2 \} \ne \emptyset$ (@prop:cvsd-duality-mapping). For $x \ne 0$ the norm is Fréchet differentiable at $x$ exactly when each sequence of norm one functionals $y_n$ with $\langle x, y_n \rangle \to \lVert x \rVert$ converges in norm (@thm:cvsd-smulian). On a Banach space, $J$ is onto $X^*$ exactly when $X$ is reflexive (@prop:cvsd-onto).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\partial f(x)$ | subdifferential of $f$ at $x$ | @sec:cvsd-max-formula |
| $f'(x; d)$ | one-sided directional derivative of $f$ at $x$ in the direction $d$ | @sec:cvsd-max-formula |
| $N_C(x)$ | normal cone of $C$ at $x$ | @sec:cvsd-max-formula |
| $\partial_\varepsilon f(x)$ | $\varepsilon$-subdifferential of $f$ at $x$ | @sec:cvsd-epsilon |
| $J$ | duality mapping $\partial (\frac12 \lVert \cdot \rVert^2)$ | @sec:cvsd-duality-mapping |
