---
title: Sine, cosine and their relatives
---

The series of the sine and the cosine in N1 have infinite radius, so they define functions on the whole plane.

::: definition def:cps-sin-cos (Complex sine and cosine)
The **complex sine** and the **complex cosine** are the functions on $\mathbb{C}$ with
$$ \sin z = \sum_{k=0}^{\infty} \frac{(-1)^k z^{2k+1}}{(2k + 1)!} , \qquad \cos z = \sum_{k=0}^{\infty} \frac{(-1)^k z^{2k}}{(2k)!} . $$ {#eq:cps-sin-cos}
The complex hyperbolic sine and cosine are $\sinh z = (e^z - e^{-z})/2$ and $\cosh z = (e^z + e^{-z})/2$.
:::

::: lean def:cps-sin-cos
:::

The series in @eq:cps-sin-cos are the parts of the series of $e^{iz}$ of odd and of even degree, as in the proof of @prop:cps-euler-formula, but now with a complex $z$. So
$$ e^{iz} = \cos z + i \sin z , \qquad \cos z = \frac{e^{iz} + e^{-iz}}{2} , \qquad \sin z = \frac{e^{iz} - e^{-iz}}{2i} $$ {#eq:cps-sin-cos-exp}
for all complex $z$. The cosine is even and the sine is odd. Term by term differentiation gives $\sin' = \cos$ and $\cos' = -\sin$, so both functions are holomorphic on $\mathbb{C}$. The formulas @eq:cps-sin-cos-exp also show that $\cos(iz) = \cosh z$ and $\sin(iz) = i \sinh z$.

## The identities hold

Each identity between the sine, the cosine and the exponential that N1 proved for real numbers holds for complex numbers. The formulas @eq:cps-sin-cos-exp and the addition rule of the exponential give
$$ \cos^2 z + \sin^2 z = \frac{(e^{iz} + e^{-iz})^2 - (e^{iz} - e^{-iz})^2}{4} = \frac{4 e^{iz} e^{-iz}}{4} = 1 , $$
and in the same way
$$ \sin(z + w) = \sin z \cos w + \cos z \sin w , \qquad \cos(z + w) = \cos z \cos w - \sin z \sin w . $$ {#eq:cps-addition}
The period $2\pi i$ of the exponential gives the period $2\pi$ of $\sin z$ and $\cos z$, since $e^{i(z + 2\pi)} = e^{iz} e^{2\pi i} = e^{iz}$.

## Real and imaginary parts

The addition formulas @eq:cps-addition with $z = x$ and $w = iy$ give the real and imaginary parts:
$$ \sin(x + iy) = \sin x \cosh y + i \cos x \sinh y , \qquad \cos(x + iy) = \cos x \cosh y - i \sin x \sinh y . $$ {#eq:cps-sin-parts}
With $\cosh^2 y = 1 + \sinh^2 y$ and $\sin^2 x + \cos^2 x = 1$, the moduli are
$$ |\sin(x + iy)|^2 = \sin^2 x + \sinh^2 y , \qquad |\cos(x + iy)|^2 = \cos^2 x + \sinh^2 y . $$ {#eq:cps-sin-modulus}
On the real line both functions are bounded by $1$. In the plane they are not bounded at all: on the imaginary axis $|\sin(iy)| = |\sinh y|$, which grows like $e^{|y|}/2$, and in general $|\sin z| \le \cosh(\operatorname{Im} z)$. Chapter 4 proves that a bounded holomorphic function on $\mathbb{C}$ is constant, so this must happen.

@fig:cps-sin-rectangle shows the image of a rectangle under the sine. By @eq:cps-sin-parts a horizontal line $y = b > 0$ goes to the upper half of the ellipse with the semi-axes $\cosh b$ and $\sinh b$, with the foci $\pm 1$.

::: figure fig:cps-sin-rectangle {fig=n5-cps-sin-rectangle width=0.8}
(a) The rectangle $-\pi/2 \le x \le \pi/2$, $0 \le y \le 1$ with a grid. (b) Its image under $\sin z$, the upper half of the ellipse with the semi-axes $\cosh 1 = 1.543$ and $\sinh 1 = 1.175$. The horizontal grid lines go to half ellipses with the foci $\pm 1$, and the vertical ones to arcs of hyperbolas with the same foci.
:::

## The zeros

::: proposition prop:cps-trig-zeros (The zeros of the sine and the cosine are real)
The zeros of $\sin z$ in $\mathbb{C}$ are the numbers $k\pi$, and the zeros of $\cos z$ are the numbers $\pi/2 + k\pi$, for integers $k$.
:::

::: proof
By @eq:cps-sin-modulus, $\sin(x + iy) = 0$ means $\sin^2 x + \sinh^2 y = 0$. Both terms are $\ge 0$, so $\sinh y = 0$ and $\sin x = 0$. The first gives $y = 0$, and the second gives $x = k\pi$ by @prop:elem-periodic. The cosine has $\cos z = \sin(\pi/2 - z)$ by @eq:cps-addition, so its zeros are the numbers $\pi/2 - k\pi$.
:::

::: lean prop:cps-trig-zeros
:::

## The tangent and the hyperbolic functions

The tangent $\tan z = \sin z / \cos z$ is holomorphic off the zeros $\pi/2 + k\pi$ of the cosine, with the period $\pi$. Near each zero of the cosine, $|\tan z| \to \infty$; Chapter 5 calls such points poles. As $\operatorname{Im} z \to \infty$, $\tan z \to i$, since
$$ \tan z = -i \, \frac{e^{2iz} - 1}{e^{2iz} + 1} $$
and $|e^{2iz}| = e^{-2 \operatorname{Im} z} \to 0$. The function $\cosh z = \cos(iz)$ has the zeros $i(\pi/2 + k\pi)$, and $\sinh z$ has the zeros $ik\pi$.

::: check chk:cps-trigonometric
1. Compute $\cos i$ and $\sin(\pi/2 + i)$ as real numbers.
2. Show that $\sin \bar z = \overline{\sin z}$ for all $z$.
3. Find all $z$ with $\cos z = 3$.
:::
