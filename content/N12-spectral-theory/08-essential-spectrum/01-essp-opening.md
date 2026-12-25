---
title: A well in the line
---

Let $H_V = -\frac{d^2}{dx^2} + V$ on $L^2(\mathbb{R})$ with $V = -c \operatorname{sech}^2 x$ and $c > 0$. The potential is bounded and real, so $H_V$ is self-adjoint on $H^2(\mathbb{R})$ by part 3 of @prop:sadj-sum-product. Write $s = \operatorname{sech} x$ and $t = \tanh x$, so that $s' = -st$, $t' = s^2$ and $t^2 = 1 - s^2$. Then
$$ s'' = s - 2s^3 , \qquad (s^2)'' = 4s^2 - 6s^4 , \qquad (st)'' = st - 6s^3 t . $$ {#eq:essp-sech-derivatives}
For $c = 2$ the first identity gives $-s'' - 2s^2 \cdot s = -s$, so $\operatorname{sech} x$ is an eigenfunction with the eigenvalue $-1$, as in @ex:ston-sech-well. For $c = 6$ the other two give $H_V s^2 = -4 s^2$ and $H_V (st) = -st$. So the deeper well has the eigenvalues $-4$ and $-1$, with an even and an odd eigenfunction.

These functions decay like $e^{-|x|}$ and $e^{-2|x|}$, so they are in $H^2(\mathbb{R})$. For $E = k^2 > 0$ the equation $H_V u = E u$ also has solutions, $(\tanh x - ik) e^{ikx}$ for $c = 2$ (@exr:essp-sech-one), but they do not decay and are not eigenfunctions. The free operator $H_0 = -\frac{d^2}{dx^2}$ has the spectrum $[0, \infty)$ and no eigenvalues (@prop:spub-laplacian). So it seems that the well adds eigenvalues below $0$ and keeps $[0, \infty)$.

Two questions follow. Is $[0, \infty)$ still in the spectrum, and why can a perturbation add points but not remove the half-line? Are there other eigenvalues below $0$? This chapter answers the first question for all potentials that decay at infinity. The part of the spectrum that cannot move is the essential spectrum, and Weyl's theorem says that it is the same for $H_0$ and $H_V$. @exr:essp-sech-family answers the second question for the wells $-n(n + 1) \operatorname{sech}^2 x$.

::: check chk:essp-opening
1. Show that $\lVert \operatorname{sech} \rVert^2 = 2$ and $\lVert \operatorname{sech}^2 \rVert^2 = \frac43$.
2. Why are the two eigenfunctions of the well $-6 \operatorname{sech}^2 x$ orthogonal? Give two reasons.
:::
