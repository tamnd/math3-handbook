---
title: The harmonic oscillator
---

Heisenberg's inequality bounds a product. The sum $\lVert xf \rVert^2 + \lVert \xi \hat f \rVert^2$ has a bound too, and this one is an eigenvalue problem. For $f \in \mathcal{S}(\mathbb{R})$ put
$$ A f = -f'' + 4\pi^2 x^2 f . $$ {#eq:uncp-oscillator}
In quantum mechanics this operator is, up to units, the energy of a particle on a spring, and it is called the *harmonic oscillator*. We find its eigenvalues from two operators of first order,
$$ C f = xf - \frac{1}{2\pi} f' , \qquad D f = xf + \frac{1}{2\pi} f' . $$ {#eq:uncp-ladder}
They are called the *creation* and the *annihilation* operator. Section 6.4 used $C$ on the Hermite functions, with $C h_n = \frac{1}{\sqrt{2\pi}} h_{n+1}$, and @exr:plch-oscillator gives $D h_n = \frac{2n}{\sqrt{2\pi}} h_{n-1}$.

Since $(xf)' = f + x f'$,
$$ C D f = x^2 f - \frac{1}{4\pi^2} f'' - \frac{1}{2\pi} f , \qquad D C f = x^2 f - \frac{1}{4\pi^2} f'' + \frac{1}{2\pi} f . $$ {#eq:uncp-commutator}
So $DC - CD = \frac1\pi I$ and $A = 4\pi^2 CD + 2\pi I = 4\pi^2 DC - 2\pi I$.

::: proposition prop:uncp-oscillator (The oscillator) {lean="none: Mathlib has no harmonic oscillator and no Hermite functions"}
Let $A$ be the operator @eq:uncp-oscillator on $\mathcal{S}(\mathbb{R})$.

1. $A h_n = 2\pi (2n + 1) h_n$ for $n \ge 0$. If $A f = \lambda f$ with $f \in \mathcal{S}(\mathbb{R})$ and $f \ne 0$, then $\lambda = 2\pi(2n + 1)$ for some $n$, and $f$ is a multiple of $h_n$.
2. $\widehat{A f} = A \hat f$ for $f \in \mathcal{S}(\mathbb{R})$.
3. For $f \in \mathcal{S}(\mathbb{R})$,
$$ \langle f, A f \rangle = 4\pi^2 \big( \lVert xf \rVert^2 + \lVert \xi \hat f \rVert^2 \big) \ge 2\pi \lVert f \rVert^2 , $$ {#eq:uncp-energy}
with equality exactly for the multiples of $h_0 = e^{-\pi x^2}$.
:::

::: proof
Part 1. Since $h_0' = -2\pi x h_0$, $D h_0 = 0$ and $A h_0 = 2\pi h_0$. Next, $A C = 4\pi^2 C D C + 2\pi C = C (4\pi^2 D C + 2\pi I) = C (A + 4\pi I)$. So if $A h_n = \lambda_n h_n$, then $A C h_n = (\lambda_n + 4\pi) C h_n$. Since $C h_n$ is a multiple of $h_{n+1}$, induction gives $\lambda_n = 2\pi(2n + 1)$.

Integration by parts gives $\langle f, A g \rangle = \langle A f, g \rangle$ on $\mathcal{S}(\mathbb{R})$. As $\langle f, Af \rangle \ge 0$, an eigenvalue $\lambda$ is real. If $A f = \lambda f$, then $\lambda \langle h_n, f \rangle = \langle h_n, A f \rangle = \langle A h_n, f \rangle = \lambda_n \langle h_n, f \rangle$. So $f \perp h_n$ for each $n$ with $\lambda_n \ne \lambda$. The Hermite functions are complete (@thm:plch-hermite-basis), so $f \ne 0$ requires $\lambda = \lambda_n$ for one $n$, and then $f$ is a multiple of $h_n$.

Part 2. By @prop:ftr-derivative, the transform of $-f''$ is $4\pi^2 \xi^2 \hat f$, and that of $4\pi^2 x^2 f$ is $-\hat f''$. The two terms change places.

Part 3. Integration by parts gives $\langle f, -f'' \rangle = \lVert f' \rVert^2 = 4\pi^2 \lVert \xi \hat f \rVert^2$. In the same way $\langle f, C g \rangle = \langle D f, g \rangle$, so
$$ \langle f, A f \rangle = 4\pi^2 \langle f, C D f \rangle + 2\pi \lVert f \rVert^2 = 4\pi^2 \lVert D f \rVert^2 + 2\pi \lVert f \rVert^2 . $$
This gives the inequality. Equality means $D f = 0$, that is $f' = -2\pi x f$, so $f = c \, e^{-\pi x^2}$.
:::

Each application of $C$ raises the eigenvalue by $4\pi$, and each application of $D$ lowers it by $4\pi$, until $D h_0 = 0$ stops the descent. @fig:uncp-oscillator shows the first four levels. Part 2 explains why $h_n$ is an eigenfunction of the Fourier transform as well. The transform commutes with $A$, so it maps the eigenspace of $\lambda_n$, which is a line, into itself.

::: figure fig:uncp-oscillator {fig=n8-uncp-oscillator width=0.75}
The parabola $4\pi^2 x^2$ and the levels $2\pi, 6\pi, 10\pi, 14\pi$ of the oscillator. On the level of $n$ stands the normalized Hermite function $e_n$, drawn from the level as its zero line.
:::

## The lowest level is Heisenberg's bound

Both inequalities say the same thing. By $2st \le s^2 + t^2$, @eq:uncp-heisenberg gives $\lVert xf \rVert^2 + \lVert \xi \hat f \rVert^2 \ge \frac{1}{2\pi} \lVert f \rVert^2$, which is @eq:uncp-energy.

Conversely, let $f \in \mathcal{S}(\mathbb{R})$, $f \ne 0$, and $f_t(x) = f(tx)$ for $t > 0$. A change of variable gives $\lVert f_t \rVert^2 = t^{-1} \lVert f \rVert^2$, $\lVert x f_t \rVert^2 = t^{-3} \lVert xf \rVert^2$ and $\lVert \xi \hat f_t \rVert^2 = t \, \lVert \xi \hat f \rVert^2$. We apply @eq:uncp-energy to $f_t$ and multiply by $t$:
$$ \frac{\lVert xf \rVert^2}{t^2} + t^2 \, \lVert \xi \hat f \rVert^2 \ge \frac{1}{2\pi} \lVert f \rVert^2 . $$ {#eq:uncp-dilated}
For $t^2 = \lVert xf \rVert / \lVert \xi \hat f \rVert$ the two terms on the left are equal, and their sum is $2 \lVert xf \rVert \lVert \xi \hat f \rVert$. This is Heisenberg's inequality. So the constant $4\pi$ in it comes from the lowest eigenvalue $2\pi$ of the oscillator.

::: check chk:uncp-oscillator
1. What is $\langle f, A f \rangle$ for $f = e_3$, the normalized Hermite function?
2. Compute $D C h_0$ from @eq:uncp-commutator, without derivatives.
3. For which $f \in \mathcal{S}(\mathbb{R})$ is $\lVert xf \rVert^2 + \lVert \xi \hat f \rVert^2 = \frac{1}{2\pi} \lVert f \rVert^2$?
:::
