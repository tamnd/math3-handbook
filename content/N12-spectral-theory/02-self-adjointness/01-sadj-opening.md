---
title: Momentum on an interval
---

Let $\mathcal{H} = L^2(0, 1)$ and let $A_0 = -i \frac{d}{dx}$ with the domain $C_c^\infty(0, 1)$, which is dense in $\mathcal{H}$. For $u, v \in C_c^\infty(0, 1)$ an integration by parts has no boundary terms, so
$$ \langle v, A_0 u \rangle = \int_0^1 \overline{v} \, (-i u') \, dx = \int_0^1 \overline{(-i v')} \, u \, dx = \langle A_0 v, u \rangle . $$ {#eq:sadj-momentum-symmetric}
An operator with this property is called symmetric. Does $A_0$, like a symmetric matrix, have an orthonormal basis of eigenvectors?

It has no eigenvectors at all: if $-i u' = z u$ then $u = c e^{izx}$, and this function has compact support in $(0, 1)$ only when $c = 0$. The trouble is the domain. Let us enlarge it to functions that need not vanish at the ends. Fix $\theta \in [0, 2\pi)$ and let $A_\theta = -i \frac{d}{dx}$ on
$$ D(A_\theta) = \{ u \in H^1(0, 1) : u(1) = e^{i\theta} u(0) \} . $$ {#eq:sadj-momentum-theta}
For $u, v \in D(A_\theta)$ an integration by parts gives $\langle v, A_\theta u \rangle - \langle A_\theta v, u \rangle = -i \big( \overline{v(1)} u(1) - \overline{v(0)} u(0) \big) = -i \, \overline{v(0)} u(0) \big( |e^{i\theta}|^2 - 1 \big) = 0$. So $A_\theta$ is symmetric as well, and $A_0 \subset A_\theta$ (the functions in $C_c^\infty(0, 1)$ vanish at both ends). Now $-i u' = \lambda u$ with $u(1) = e^{i\theta} u(0)$ holds for $u = e^{i\lambda x}$ exactly when $e^{i\lambda} = e^{i\theta}$. The eigenvalues are $\lambda_k = \theta + 2\pi k$, $k \in \mathbb{Z}$, with the eigenfunctions $e^{i(\theta + 2\pi k)x} = e^{i\theta x} e^{2\pi i k x}$. Multiplication by $e^{i\theta x}$ is unitary on $L^2(0, 1)$, and the functions $e^{2\pi i k x}$ form a complete orthonormal system by N8. So the eigenfunctions of $A_\theta$ form a [[complete-orthonormal-system|complete orthonormal system]], and $A_\theta$ is diagonal with the real eigenvalues $\theta + 2\pi k$. @fig:sadj-opening shows them as $\theta$ moves.

Enlarge the domain once more, to all of $H^1(0, 1)$, and call the operator $A_{\max}$. Then every $z \in \mathbb{C}$ is an eigenvalue, with the eigenfunction $e^{izx}$. For $z = i$ the eigenfunction $e^{-x}$ gives $\langle e^{-x}, A_{\max} e^{-x} \rangle = i \lVert e^{-x} \rVert^2$, which is not real, so $A_{\max}$ is not symmetric.

So we have a chain $A_0 \subset A_\theta \subset A_{\max}$ of three operators with the same formula. The spectrum of $A_\theta$ is the set $\theta + 2\pi \mathbb{Z}$; we prove this in @sec:sadj-examples. The spectrum of $A_{\max}$ is $\mathbb{C}$. The operator $A_0$ is not closed. Its closure $\bar A_0$ has the domain $H^1_0(0, 1)$ of the $u \in H^1(0, 1)$ with $u(0) = u(1) = 0$ (@exr:sadj-derivative-adjoint). Its spectrum is $\mathbb{C}$ too, since the range of $\bar A_0 - z$ is orthogonal to $e^{i \bar z x}$.

Which of the operators $A_\theta$ is the momentum of a particle on $[0, 1]$? Each one is: $A_\theta$ describes a particle on a ring, where a magnetic flux through the ring adds the phase $e^{i\theta}$ on each turn. The mathematics cannot choose among them, but it can tell us that there is exactly a circle of choices. The minimal operator $A_0$ has two "defects", the solutions $e^{-x}$ and $e^{x}$ of $A_{\max} u = \pm i u$. @sec:sadj-deficiency counts them by the deficiency indices $(1, 1)$, and @sec:sadj-extensions turns them into the circle of conditions.

::: check chk:sadj-opening
1. Show that $A_{\max}$ is not symmetric by computing $\langle v, A_{\max} u \rangle - \langle A_{\max} v, u \rangle$ for $u = v = 1 + x$.
2. What are the eigenvalues of $A_\pi$, and which is the smallest in absolute value?
3. Is $\frac{1}{2}$ an eigenvalue of $\bar A_0$? Is it in the spectrum of $\bar A_0$?
:::
