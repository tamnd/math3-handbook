---
title: Guessing the ground state
---

Let $A = -\frac{d^2}{dx^2} + x^4$ on $L^2(\mathbb{R})$, the operator of @thm:essp-confining with $V = x^4$. Its form is $q(u) = \lVert u' \rVert^2 + \lVert x^2 u \rVert^2$ on $Q(A) = \{ u \in H^1(\mathbb{R}) : x^2 u \in L^2 \}$, and its spectrum is a sequence of eigenvalues. By part 1 of @thm:qfrm-representation the lowest one is
$$ \mu_1 = \inf \Big\{ \frac{q(u)}{\lVert u \rVert^2} : u \in Q(A) , \ u \ne 0 \Big\} . $$
So every trial function $u \ne 0$ in $Q(A)$ gives the upper bound $\mu_1 \le q(u) / \lVert u \rVert^2$, the Rayleigh quotient of $u$.

::: example ex:mmax-gaussian (Gaussian trial functions)
*The quartic oscillator.* Let $u_a(x) = e^{-a x^2/2}$ with $a > 0$. Integration by parts gives $\int x^{2j + 2} e^{-a x^2} \, dx = \frac{2j + 1}{2a} \int x^{2j} e^{-a x^2} \, dx$, so $\lVert x u_a \rVert^2 = \frac{1}{2a} \lVert u_a \rVert^2$ and $\lVert x^2 u_a \rVert^2 = \frac{3}{4a^2} \lVert u_a \rVert^2$. Since $u_a' = -a x u_a$,
$$ E(a) = \frac{q(u_a)}{\lVert u_a \rVert^2} = \frac{a}{2} + \frac{3}{4a^2} . $$
$E'(a) = \frac12 - \frac{3}{2a^3}$ vanishes at $a = 3^{1/3}$, where $E = \frac34 \cdot 3^{1/3} \approx 1.0817$. The true value $\mu_1 = 1.0603620905$ of @sec:krel-computing is $2$ percent lower.

*Hydrogen.* Let $H = -\Delta - 1/|x|$ on $H^2(\mathbb{R}^3)$ (@ex:essp-hydrogen) and $u_a(x) = e^{-a |x|^2/2}$. With polar coordinates (@thm:cvar-polar), $\lVert u_a \rVert^2 = (\pi/a)^{3/2}$, $\lVert \nabla u_a \rVert^2 = a^2 \lVert |x| u_a \rVert^2 = \frac{3a}{2} \lVert u_a \rVert^2$ and $\int |u_a|^2 / |x| \, dx = 4\pi \int_0^\infty r e^{-a r^2} \, dr = 2\pi / a$. So
$$ \frac{\langle u_a, H u_a \rangle}{\lVert u_a \rVert^2} = \frac{3a}{2} - 2 \sqrt{\frac{a}{\pi}} , $$
which is least at $a = \frac{4}{9\pi}$, with the value $-\frac{2}{3\pi} \approx -0.2122$. By @eq:qfrm-bottom, $\inf \sigma(H) \le -0.2122$. Since $\sigma_{ess}(H) = [0, \infty)$, the bottom of the spectrum is an eigenvalue. It is $-\frac14$, with the eigenfunction $e^{-|x|/2}$ (Chapter 10), and the Gaussian, which has the wrong shape at $0$ and at infinity, misses it by $15$ percent (@fig:mmax-opening).
:::

Three questions remain. Is there a similar rule for the higher eigenvalues, when the eigenfunctions below are unknown? How do we get lower bounds? And when the essential spectrum starts at $0$, as for hydrogen, how many eigenvalues lie below it? The min-max principle answers the first, Temple's inequality the second, and Glazman's lemma turns the third into a search for trial functions.

::: check chk:mmax-opening
1. Show that the odd trial $x e^{-ax^2/2}$ has the Rayleigh quotient $\frac{3a}{2} + \frac{15}{4a^2}$ for $-\frac{d^2}{dx^2} + x^4$, and find its least value.
2. One trial function bounds only $\mu_1$. Which subspace of dimension $2$ should give $\mu_2 \le 3.85$, and why?
:::
