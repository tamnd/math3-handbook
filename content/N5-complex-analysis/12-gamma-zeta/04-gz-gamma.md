---
title: The gamma function
---

N1 defined the [[gamma-function]] for real $x > 0$ by Euler's integral (@def:gamma-function) and proved $\Gamma(n + 1) = n!$ (@prop:gamma-factorial). This section takes complex arguments and continues $\Gamma$ to the whole plane except the integers $n \le 0$.

## Euler's integral for complex arguments

For $t > 0$ and $z \in \mathbb{C}$ let $t^{z - 1} = e^{(z - 1) \ln t}$. Then $|t^{z - 1}| = t^{x - 1}$ with $x = \operatorname{Re} z$. So for $\operatorname{Re} z > 0$ the [[improper-integral]]
$$ \Gamma(z) = \int_0^\infty t^{z - 1} e^{-t} \, dt $$ {#eq:gz-euler-integral}
converges absolutely, and it agrees with @def:gamma-function on the real axis.

::: proposition prop:gz-gamma-holomorphic (Euler's integral is holomorphic)
The function $\Gamma$ of @eq:gz-euler-integral is holomorphic on the half plane $\operatorname{Re} z > 0$. It satisfies $\Gamma(z + 1) = z \Gamma(z)$ there, and $\Gamma(\bar z) = \overline{\Gamma(z)}$.
:::

::: proof
Let $\Gamma_n(z) = \int_{1/n}^{n} t^{z - 1} e^{-t} \, dt$. The integrand is continuous in $(t, z)$ and holomorphic in $z$, so $\Gamma_n$ is entire by @prop:cif-integral-holomorphic. Fix $0 < a < b$. On the strip $a \le \operatorname{Re} z \le b$,
$$ |\Gamma(z) - \Gamma_n(z)| \le \int_0^{1/n} t^{a - 1} \, dt + \int_n^\infty t^{b - 1} e^{-t} \, dt , $$
and both integrals tend to $0$. So $\Gamma_n \to \Gamma$ uniformly on each such strip, and $\Gamma$ is holomorphic by @thm:cif-weierstrass. Integration by parts on $[\frac1n, n]$ gives
$$ \int_{1/n}^{n} t^{z} e^{-t} \, dt = \Big[ -t^{z} e^{-t} \Big]_{1/n}^{n} + z \int_{1/n}^{n} t^{z - 1} e^{-t} \, dt , $$
and the boundary terms tend to $0$ for $\operatorname{Re} z > 0$. This is $\Gamma(z + 1) = z \Gamma(z)$. The conjugate of $t^{z - 1}$ is $t^{\bar z - 1}$, since $\ln t$ is real, which gives the last identity.
:::

::: lean prop:gz-gamma-holomorphic
:::

The value $\Gamma(\frac12)$ comes from the Gaussian integral (@thm:gaussian-integral). The substitution $t = u^2$ gives
$$ \Gamma\big( \tfrac12 \big) = \int_0^\infty t^{-1/2} e^{-t} \, dt = 2 \int_0^\infty e^{-u^2} \, du = \sqrt\pi . $$ {#eq:gz-gamma-half}

## The continuation

::: theorem thm:gz-gamma-continuation (Continuation of the gamma function)
The function $\Gamma$ has a unique continuation to a holomorphic function on $\mathbb{C} \setminus \{0, -1, -2, \dots\}$. The continuation satisfies $\Gamma(z + 1) = z \Gamma(z)$ for all $z$ in this set, and for each integer $n \ge 0$,
$$ \Gamma(z) = \frac{\Gamma(z + n + 1)}{z (z + 1) \cdots (z + n)} , \qquad \operatorname{Re} z > -n - 1 . $$ {#eq:gz-gamma-shift}
:::

::: proof
For each $n \ge 0$ the right side of @eq:gz-gamma-shift is holomorphic on the half plane $\operatorname{Re} z > -n - 1$ minus the points $0, -1, \dots, -n$. By $\Gamma(z + 1) = z \Gamma(z)$, applied $n + 1$ times, it equals $\Gamma$ on $\operatorname{Re} z > 0$. The formulas for $n$ and $n + 1$ agree on the common domain, by the identity theorem, since this domain is connected and contains the right half plane. So together they define one holomorphic function on $\mathbb{C} \setminus \{0, -1, -2, \dots\}$. The identity $\Gamma(z + 1) = z \Gamma(z)$ holds on the right half plane, so it holds on the whole connected domain. Any other continuation agrees with this one by the identity theorem.
:::

::: lean thm:gz-gamma-continuation
:::

The theorem uses a functional equation to cross the boundary of the half plane. The integral itself diverges for $\operatorname{Re} z \le 0$, so it gives no information there, but the equation does.

::: proposition prop:gz-gamma-residues (Poles of the gamma function)
Each point $-n$, with $n \ge 0$ an integer, is a simple pole of $\Gamma$, with
$$ \operatorname{Res}(\Gamma, -n) = \frac{(-1)^n}{n!} . $$
So $\Gamma$ is a [[meromorphic-function]] on $\mathbb{C}$.
:::

::: proof
By @eq:gz-gamma-shift, $(z + n) \Gamma(z) = \frac{\Gamma(z + n + 1)}{z (z + 1) \cdots (z + n - 1)}$ near $-n$. The right side is holomorphic at $-n$, with the value $\frac{\Gamma(1)}{(-n)(-n + 1) \cdots (-1)} = \frac{(-1)^n}{n!}$. This is not $0$, so the pole is simple, and the residue follows from @prop:res-simple-pole.
:::

::: lean prop:gz-gamma-residues
:::

## Pictures of the gamma function

@fig:gz-gamma-real shows $\Gamma$ on the real line. Between two poles the sign is constant, and it alternates from one interval to the next, as @eq:gz-gamma-shift shows. The turning values become small as $x \to -\infty$.

::: figure fig:gz-gamma-real {fig=n5-gz-gamma-real width=0.52}
The gamma function on the real line, with the poles at $0, -1, -2, -3, -4$ (dashed). Between two poles the graph has one turning point: $(-0.504, -3.545)$, $(-1.573, 2.302)$, $(-2.611, -0.888)$ and $(-3.635, 0.245)$. On the positive axis the minimum is $(1.462, 0.886)$.
:::

In the complex plane $|\Gamma|$ is large near the poles and small far from the real axis. By @eq:gz-euler-integral, $|\Gamma(x + iy)| \le \Gamma(x)$ for $x > 0$. @fig:gz-gamma-modulus shows level curves of $|\Gamma|$.

::: figure fig:gz-gamma-modulus {fig=n5-gz-gamma-modulus width=0.6}
Level curves $|\Gamma(z)| = c$ for $c = \frac12, 1, 2, 4$ on the rectangle $-4.5 \le \operatorname{Re} z \le 3.5$, $|\operatorname{Im} z| \le 2$. The curve $|\Gamma| = 1$ (accent) passes through $1$ and $2$. The hollow dots are the poles $0, -1, -2, -3, -4$, which the large levels surround with small loops.
:::

::: check chk:gz-gamma
1. Compute $\Gamma(-\frac12)$ and $\Gamma(-\frac32)$ from @eq:gz-gamma-half.
2. Find the residue of $\Gamma$ at $-3$.
3. Show that $\Gamma(x) > 0$ for $x > 0$, and find the sign of $\Gamma$ on $(-3, -2)$.
:::
