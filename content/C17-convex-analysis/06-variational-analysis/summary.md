---
title: Summary
---

- For $f(x) = \lvert x_1 \rvert - \lvert x_2 \rvert$ the convex hull of the limits of gradients at $0$ is $[-1, 1]^2$, which contains $0$. The limits of Fréchet subgradients form $[-1, 1] \times \{ -1, 1 \}$, which does not (@sec:vrnl-opening).
- Let $f$ be Lipschitz with the constant $L$ on an open set $U$ of a Banach space, and let $x \in U$. Then $f^\circ(x; \cdot)$ is sublinear and $L$-Lipschitz, and $f^\circ$ is upper semicontinuous on $U \times X$. The set $\partial_C f(x)$ is nonempty, convex and weak-star compact in the ball of radius $L$, and $f^\circ(x; \cdot)$ is its support function. Its graph is closed for norm and weak-star limits, and $0 \in \partial_C f(x)$ at local minima and maxima. It is the convex subdifferential for $f$ convex on a convex $U$, and $\{ f'(x) \}$ for $f$ strictly differentiable at $x$ (@prop:vrnl-clarke-properties).
- For $f$, $g$ Lipschitz near $x$, $\partial_C (f + g)(x) \subseteq \partial_C f(x) + \partial_C g(x)$ (@prop:vrnl-clarke-sum). For $f$ Lipschitz on an open set that contains $[x, y]$, some $u \in (x, y)$ and $\xi \in \partial_C f(u)$ have $f(y) - f(x) = \langle y - x, \xi \rangle$ (@thm:vrnl-lebourg). For $f$ locally Lipschitz on $\mathbb{R}^n$ and a null set $N$, $\partial_C f(x)$ is the convex hull of the limits of $\nabla f(x_k)$ with $x_k \to x$ outside $N$; this is stated (@thm:vrnl-gradient-formula).
- In $\mathbb{R}^n$, $\partial_L f(x)$ comes from the limiting normal cone of $\operatorname{epi} f$ (@def:vrnl-limiting-subdifferential). For $f$ lower semicontinuous and $x \in \operatorname{dom} f$ it is the set of the limits of $v_k \in \hat\partial f(x_k)$ with $x_k \to x$ and $f(x_k) \to f(x)$. Then $0 \in \hat\partial f(x)$ at local minimizers, both sets are the convex ones for convex $f$, and $\lVert v \rVert \le L$ for $f$ $L$-Lipschitz near $x$ (@prop:vrnl-limiting-subgradients).
- Let $A, B \subseteq \mathbb{R}^n$ be closed, and let $x \in A \cap B$ be locally extremal (@def:vrnl-locally-extremal). Then a unit vector $v$ has $v \in N_A(x)$ and $-v \in N_B(x)$ (@thm:vrnl-extremal).
- For $f$ lower semicontinuous with $x \in \operatorname{dom} f$ and $g$ Lipschitz near $x$, $\partial_L (f + g)(x) \subseteq \partial_L f(x) + \partial_L g(x)$ (@thm:vrnl-sum-rule). For $f$ Lipschitz near $x$ in $\mathbb{R}^n$, $\partial_L f(x)$ is nonempty and compact, $f^\circ(x; \cdot)$ is its support function, and $\partial_C f(x) = \operatorname{conv} \partial_L f(x)$ (@thm:vrnl-clarke-hull).
- Let $X$, $Y$ be Banach spaces and $F \colon X \to Y$ strictly differentiable at $\bar x$ with a derivative $A$ onto $Y$, and let $c$ be a constant of the open mapping theorem for $A$. Then $F$ is metrically regular at $\bar x$ for $F(\bar x)$ with every $\kappa > c$ (@thm:vrnl-lyusternik-graves). If $F(\bar x) = 0$ and $M = F^{-1}(0)$, then $T_M(\bar x) = \ker A$ (@cor:vrnl-tangent-space). If moreover $f$ is Fréchet differentiable at a local minimizer $\bar x$ of $f$ on $M$, then exactly one $y^* \in Y^*$ has $f'(\bar x) = y^* \circ A$ (@thm:vrnl-lagrange).
- Let $F \colon \mathbb{R}^n \rightrightarrows \mathbb{R}^m$ have a closed graph and $\bar y \in F(\bar x)$. Then $F$ is metrically regular at $\bar x$ for $\bar y$ if and only if $0 \in D^* F(\bar x \mid \bar y)(w)$ only for $w = 0$. A constant $\kappa$ of regularity gives $\lVert w \rVert \le \kappa \lVert v \rVert$ for $v \in D^* F(\bar x \mid \bar y)(w)$ (@thm:vrnl-mordukhovich). For $C^1$ maps $g$, $h$ with $g(\bar x) \le 0$ and $h(\bar x) = 0$, the map $x \mapsto \{ (y, z) : g(x) \le y , \ h(x) = z \}$ is metrically regular at $\bar x$ for $(0, 0)$ if and only if the Mangasarian-Fromovitz condition holds at $\bar x$ (@cor:vrnl-mfcq).
- Let $f_k \xrightarrow{e} f$ on $\mathbb{R}^n$ with $f$ proper, and let $f_k(x) \ge \phi(\lVert x \rVert)$ for a nondecreasing $\phi$ with $\phi(t) \to \infty$. Then $\inf f_k \to \inf f$, which is finite and attained. Limit points of $\varepsilon_k$-minimizers with $\varepsilon_k \downarrow 0$ minimize $f$, and they converge when the minimizer is unique (@thm:vrnl-minima).
- For $f_k, f \in \Gamma_0(\mathbb{R}^n)$, $f_k \xrightarrow{e} f$ if and only if $M_{\lambda f_k} \to M_{\lambda f}$ pointwise for every $\lambda > 0$ (@thm:vrnl-envelopes), and if and only if $f_k^* \xrightarrow{e} f^*$ (@cor:vrnl-wijsman).
- Let $f$ be proper and lower semicontinuous on $\mathbb{R}^n$, let $a, b > 0$, and let $(x_k)$ be bounded with $x_0 \in \operatorname{dom} f$ and $f(x_{k+1}) + a \lVert x_{k+1} - x_k \rVert^2 \le f(x_k)$. Let some $w_{k+1} \in \partial_L f(x_{k+1})$ have $\lVert w_{k+1} \rVert \le b \lVert x_{k+1} - x_k \rVert$. Let $f(x_{k_j}) \to f(\tilde x)$ whenever $x_{k_j} \to \tilde x$, and let $f$ have the KL property at each limit point. Then $\sum_k \lVert x_{k+1} - x_k \rVert < \infty$, and $(x_k)$ converges to a critical point (@thm:vrnl-finite-length).
- Proper lower semicontinuous semialgebraic functions have the KL property at each point of $\operatorname{dom} \partial_L f$ with $\varphi(s) = c s^{1 - \theta}$, $\theta \in [0, 1) \cap \mathbb{Q}$; this is stated (@thm:vrnl-semialgebraic-kl). So projected gradient steps with $0 < \gamma < 1/L$ for least squares on the vectors with at most $s$ nonzero entries converge when every $s$ columns of $A$ are linearly independent.

## Symbols


| Symbol | Meaning | Section |
| --- | --- | --- |
| $f^\circ(x; v)$ | generalized directional derivative of $f$ at $x$ in the direction $v$ | @sec:vrnl-clarke |
| $\partial_C f(x)$ | Clarke subdifferential of $f$ at $x$ | @sec:vrnl-clarke |
| $\hat N_C(x)$ | Fréchet normal cone of $C$ at $x$ | @sec:vrnl-normals |
| $N_C(x)$ | limiting normal cone of $C$ at $x$ | @sec:vrnl-normals |
| $\hat\partial f(x)$ | set of Fréchet subgradients of $f$ at $x$ | @sec:vrnl-normals |
| $\partial_L f(x)$ | limiting subdifferential of $f$ at $x$ | @sec:vrnl-normals |
| $F \colon X \rightrightarrows Y$ | set-valued map from $X$ to $Y$ | @sec:vrnl-regularity |
| $\operatorname{gph} F$ | graph of a set-valued map | @sec:vrnl-regularity |
| $\operatorname{reg} F(\bar x \mid \bar y)$ | modulus of metric regularity | @sec:vrnl-regularity |
| $D^* F(\bar x \mid \bar y)$ | coderivative of $F$ at $\bar x$ for $\bar y$ | @sec:vrnl-coderivative |
| $f_k \xrightarrow{e} f$ | epi-convergence | @sec:vrnl-epi |
