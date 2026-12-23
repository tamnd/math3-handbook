---
title: Fresnel integrals
---

The Fresnel integrals $\int_0^\infty \cos(x^2) \, dx$ and $\int_0^\infty \sin(x^2) \, dx$ come from the optics of diffraction. The integrands do not tend to $0$ as $x \to \infty$, but they oscillate faster and faster, and the integrals converge. A sector of angle $\frac{\pi}{4}$ turns them into the Gaussian integral. @exr:cint-fresnel sketched this computation, and here we give it in full.

## The sector

Let $R > 0$. The sector contour runs along $[0, R]$, then along the arc $A_R(\theta) = R e^{i\theta}$ for $0 \le \theta \le \frac{\pi}{4}$, and back to $0$ along the ray through $e^{i\pi/4}$, as in @fig:res-sector. On the ray $z = t e^{i\pi/4}$ we have $z^2 = i t^2$, so $e^{-z^2} = e^{-it^2} = \cos(t^2) - i \sin(t^2)$.

::: figure fig:res-sector {fig=n5-res-sector width=0.5}
The sector contour with $R = 2$: the segment $[0, R]$, the arc from $R$ to $R e^{i\pi/4}$ and the ray back to $0$. On the arc $|e^{-z^2}| = e^{-R^2 \cos 2\theta}$, which is $e^{-4} \approx 0.018$ at $\theta = 0$ and rises to $1$ at $\theta = \frac{\pi}{4}$. On the ray $e^{-z^2}$ has the modulus $1$.
:::

::: proposition prop:res-fresnel (The Fresnel integrals) {lean="none: the Fresnel integrals are not in Mathlib; the proof is long"}
$$ \int_0^\infty \cos(x^2) \, dx = \int_0^\infty \sin(x^2) \, dx = \frac12 \sqrt{\frac{\pi}{2}} = \sqrt{\frac{\pi}{8}} \approx 0.6267 . $$
:::

::: proof
The function $e^{-z^2}$ is entire, so its integral around the sector is $0$ by Cauchy's theorem (@thm:cint-cauchy-disc):
$$ \int_0^R e^{-x^2} \, dx + \int_{A_R} e^{-z^2} \, dz - e^{i\pi/4} \int_0^R e^{-it^2} \, dt = 0 . $$
On the arc, $|e^{-z^2}| = e^{-R^2 \cos 2\theta}$. The function $\cos 2\theta$ is concave on $[0, \frac{\pi}{4}]$, so it lies above its chord, $\cos 2\theta \ge 1 - \frac{4\theta}{\pi}$. Hence
$$ \Big| \int_{A_R} e^{-z^2} \, dz \Big| \le \int_0^{\pi/4} e^{-R^2 (1 - 4\theta/\pi)} R \, d\theta = \frac{\pi}{4R} \big( 1 - e^{-R^2} \big) < \frac{\pi}{4R} . $$
As $R \to \infty$, the first integral tends to $\frac{\sqrt\pi}{2}$ (@thm:gaussian-integral) and the second tends to $0$. So the third term has a limit, and
$$ \int_0^\infty e^{-it^2} \, dt = \frac{\sqrt\pi}{2} e^{-i\pi/4} = \frac{\sqrt\pi}{2\sqrt2} (1 - i) . $$
The real part gives $\int_0^\infty \cos(t^2) \, dt$, and the imaginary part gives $-\int_0^\infty \sin(t^2) \, dt$.
:::

The proof also shows that the improper integrals converge. We chose the sector so that one side carries the known integral and the other side carries the unknown one. The length estimate by itself does not remove the arc, since its bound $\frac{\pi R}{4}$ grows. The integrand is small on most of the arc, as in Jordan's lemma.

## When the method fails

Each method of this chapter has three parts. They are a function of $z$ that agrees with the integrand on the line, a closed curve that contains the line, and estimates that remove the rest of the curve. Each part can fail.

- The integrand may have no useful holomorphic extension. The function $\frac{1}{1 + |x|^3}$ is not the restriction of a holomorphic function to the line, since $|x|$ is not. Its integral over $\mathbb{R}$ is twice $\int_0^\infty \frac{dx}{1 + x^3}$, which a sector of angle $\frac{2\pi}{3}$ computes (@exr:res-sector-cubic).
- The extension may grow off the line. The function $\frac{\sin z}{z}$ is entire, but $|\sin z|$ grows like $\frac12 e^{|y|}$, and the arc integrals do not tend to $0$. The function $\frac{e^{iz}}{z}$ of @prop:res-dirichlet-integral repairs this.
- The curve may give no new equation. The function $e^{-z^2}$ is entire, so every closed curve gives $0$. On a half circle the arc integral does not tend to $0$, since $|e^{-z^2}| = e^{-R^2 \cos 2\theta}$ is large near $\theta = \frac{\pi}{2}$. On a rectangle the top side carries the unknown integral again, as in @prop:res-gaussian-fourier. So the Gaussian integral itself comes from the polar coordinates of N1, and the contour methods use it as an input.

The book of Mitrinović and Kečkić [@mitrinovic1984] collects many integrals and sums that the method does reach, with the curves that work for them.

::: check chk:res-fresnel
1. Why does the sector in @prop:res-fresnel have the angle $\frac{\pi}{4}$?
2. Prove that $\cos 2\theta \ge 1 - \frac{4\theta}{\pi}$ on $[0, \frac{\pi}{4}]$.
3. What goes wrong with a sector of angle $\frac{\pi}{2}$?
:::
