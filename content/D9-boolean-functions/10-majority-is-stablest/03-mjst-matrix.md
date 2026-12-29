---
title: A function of two variables
---

Borell's theorem in @sec:mjst-borell compares $\mathbb{E}[J(f(G), g(G'))]$ with $J(\mathbb{E} f, \mathbb{E} g)$ for $J = \Lambda_\rho$. If $J$ were concave and $G = G'$, Jensen's inequality would give this at once. But $J$ is not concave, and $G \ne G'$. This section finds the property of $J$ that takes the place of concavity.

A small computation shows what the property must be. Fix $a, b \in (0, 1)$ and vectors $u, v \in \mathbb{R}^n$, and let $f(x) = a + \varepsilon \langle u, x \rangle$ and $g(y) = b + \varepsilon \langle v, y \rangle$. For a $\rho$-correlated pair, $\mathbb{E}\langle u, G \rangle = 0$, $\mathbb{E}\langle u, G \rangle^2 = \lvert u \rvert^2$ and $\mathbb{E}[\langle u, G \rangle \langle v, G' \rangle] = \rho \langle u, v \rangle$. So Taylor's formula suggests
$$ \mathbb{E}[J(f(G), g(G'))] \approx J(a, b) + \frac{\varepsilon^2}{2} \Big( J_{aa} \lvert u \rvert^2 + 2 \rho J_{ab} \langle u, v \rangle + J_{bb} \lvert v \rvert^2 \Big) , $$
with the second derivatives of $J$ at $(a, b)$. These $f$ and $g$ leave $[0, 1]$ for large $x$, so this is only a guide: the bracket must be at most $0$ for all $u$ and $v$. For $n = 1$ this says that a $2 \times 2$ matrix is negative semidefinite. Its entries are $J_{aa}$, $\rho J_{ab}$, $\rho J_{ab}$ and $J_{bb}$, not the entries of the Hessian.

::: lemma lem:mjst-matrix (The matrix of the quadrant function) {lean="none: planned for Math3/D9/Ch10Stablest.lean, which is not written yet"}
Let $-1 < \rho < 1$, $J = \Lambda_\rho$, and $(a, b) \in (0, 1)^2$ with $s = \Phi^{-1}(a)$ and $t = \Phi^{-1}(b)$.

1. $J$ has continuous second derivatives on $(0, 1)^2$, and
$$ J_{aa} = -\frac{\rho \, \varphi_\rho(s, t)}{\varphi(s)^2} , \qquad J_{ab} = \frac{\varphi_\rho(s, t)}{\varphi(s) \varphi(t)} , \qquad J_{bb} = -\frac{\rho \, \varphi_\rho(s, t)}{\varphi(t)^2} . $$
2. For all $u, v \in \mathbb{R}^n$,
$$ J_{aa} \lvert u \rvert^2 + 2 \rho J_{ab} \langle u, v \rangle + J_{bb} \lvert v \rvert^2 = -\rho \, \varphi_\rho(s, t) \, \Big\lvert \frac{u}{\varphi(s)} - \frac{v}{\varphi(t)} \Big\rvert^2 . $$ {#eq:mjst-matrix}
So for $0 \le \rho < 1$ the left side is at most $0$, and the matrix with the rows $(J_{aa}, \rho J_{ab})$ and $(\rho J_{ab}, J_{bb})$ is negative semidefinite. For $-1 < \rho < 0$ it is positive semidefinite.
:::

::: proof
*Part 1.* The function $\Phi$ has the derivative $\varphi > 0$, so its inverse is differentiable with $ds/da = 1/\varphi(s)$, and the same holds for $t$. Let $\sigma = \sqrt{1 - \rho^2}$ and $q = (t - \rho s)/\sigma$. By @eq:mjst-derivatives, $J_a = \Phi(q)$. The chain rule gives
$$ J_{aa} = \varphi(q) \cdot \frac{-\rho}{\sigma} \cdot \frac{1}{\varphi(s)} , \qquad J_{ab} = \varphi(q) \cdot \frac{1}{\sigma} \cdot \frac{1}{\varphi(t)} . $$
By part 1 of @prop:jd-bivariate-normal, $\varphi_\rho(s, t) = \varphi(s) \varphi(q)/\sigma$. So $\varphi(q)/\sigma = \varphi_\rho(s, t)/\varphi(s)$, and this gives $J_{aa}$ and $J_{ab}$. The symmetry $J(a, b) = J(b, a)$ gives $J_{bb}$. All three are continuous, since $s$, $t$ and $\varphi_\rho$ are continuous.

*Part 2.* Write $p = \varphi_\rho(s, t)$, $\alpha = 1/\varphi(s)$ and $\beta = 1/\varphi(t)$. By part 1 the left side of @eq:mjst-matrix is
$$ -\rho p \alpha^2 \lvert u \rvert^2 + 2 \rho p \alpha \beta \langle u, v \rangle - \rho p \beta^2 \lvert v \rvert^2 = -\rho p \, \lvert \alpha u - \beta v \rvert^2 . $$
Here $p > 0$. So the sign of the left side is the sign of $-\rho$, or it is $0$. For $n = 1$ the left side is the quadratic form of the matrix at the vector $(u, v)$, which gives the two statements on the matrix.
:::

By part 1 the Hessian of $J$ has the determinant $J_{aa} J_{bb} - J_{ab}^2 = (\rho^2 - 1) \varphi_\rho(s, t)^2/(\varphi(s)^2 \varphi(t)^2) < 0$. So $J$ is not concave on any nonempty open subset of $(0, 1)^2$ (@exr:mjst-not-concave). The book of O'Donnell calls a function with the property of part 2 *$\rho$-concave* and it has the lemma as an exercise [@odonnell2014, Exercise 11.28]. For $\rho = 1$ the matrix is the Hessian, and the property is concavity.

For $\rho = \frac{1}{2}$ at the centre $a = b = \frac{1}{2}$, part 1 gives $J_{aa} = J_{bb} = -1/\sqrt{3}$ and $J_{ab} = 2/\sqrt{3}$, so $J$ curves up along the diagonal. Indeed, on the diagonal $a \mapsto \Lambda_\rho(a, a)$ has the second derivative $J_{aa} + 2J_{ab} + J_{bb} = 2(1 - \rho) \varphi_\rho(s, s)/\varphi(s)^2 > 0$ for every $a$, so it is convex. @fig:mjst-surface shows $J$ for $\rho = \frac{1}{2}$ by its level curves, and two of its sections.

::: figure fig:mjst-surface {fig=d9-mjst-surface width=0.9 panels=2}
The function $J = \Lambda_{1/2}$ on the unit square. (a) The level curves $J = 0.1, 0.2, \dots, 0.9$, with the diagonal $a = b$ dashed. (b) Two sections: $a \mapsto J(a, \frac{1}{2})$, solid, is concave, and $a \mapsto J(a, a)$, dashed, is convex. Both pass through $J(\frac{1}{2}, \frac{1}{2}) = \frac{1}{3}$.
:::

::: check chk:mjst-matrix

Let $-1 < \rho < 0$. Use @eq:mjst-matrix to find the sign of $J_{aa}$. Which of the two sections of @fig:mjst-surface changes its kind?
:::
