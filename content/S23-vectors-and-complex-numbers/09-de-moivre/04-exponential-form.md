---
title: The exponential form
---

The number $\cos\theta + i\sin\theta$ comes up in every formula of this chapter. Its rules look like the rules of powers: the product adds the angles, and the $n$-th power multiplies the angle by $n$. For a real base $a > 0$ we have the same rules $a^x a^y = a^{x + y}$ and $(a^x)^n = a^{nx}$. This suggests that we write $\cos\theta + i\sin\theta$ as a power with exponent $i\theta$.

## The definition

::: definition def:moivre-exp-i-theta (The number $e^{i\theta}$)
For a real number $\theta$, let
$$ e^{i\theta} = \cos\theta + i\sin\theta. $$ {#eq:moivre-euler}
A nonzero complex number written as $z = re^{i\theta}$ with $r > 0$ and $\theta$ real is in **exponential form**.
:::

::: lean def:moivre-exp-i-theta
:::

The exponential form is the polar form with a shorter name. So $r = |z|$ and $\theta$ is an argument of $z$. The number $e^{i\theta}$ itself is the point of the unit circle at the angle $\theta$ (@fig:moivre-unit-circle-exp). Here @eq:moivre-euler is a definition. We did not compute $e$ to the power $i\theta$, since we have no meaning yet for a power with a complex exponent. Some reasons for this choice come at the end of the section.

::: figure fig:moivre-unit-circle-exp {fig=s23-moivre-unit-circle-exp width=0.55}
The point $e^{i\theta}$ on the unit circle, with its legs $\cos\theta$ and $\sin\theta$, for $\theta = 55^\circ$. Its mirror image in the real axis is $e^{-i\theta}$.
:::

Some values: $e^{i \cdot 0} = 1$, $e^{i\pi/2} = i$, $e^{i\pi} = -1$ and $e^{2\pi i} = 1$. The equation $e^{i\pi} + 1 = 0$ contains the five numbers $0$, $1$, $i$, $\pi$ and $e$.

## Rules for the exponential form

::: proposition prop:moivre-exp-rules (Rules for $e^{i\theta}$)
For real numbers $\alpha$, $\beta$, $\theta$ and every integer $n$:

1. $e^{i\alpha} e^{i\beta} = e^{i(\alpha + \beta)}$;
2. $|e^{i\theta}| = 1$ and $\dfrac{1}{e^{i\theta}} = e^{-i\theta} = \overline{e^{i\theta}}$;
3. $(e^{i\theta})^n = e^{in\theta}$;
4. $e^{i\alpha} = e^{i\beta}$ when and only when $\alpha - \beta = 2\pi k$ for an integer $k$.
:::

::: proof
Rule 1 is @thm:polar-product for two numbers of modulus $1$. For rule 2, $|e^{i\theta}|^2 = \cos^2\theta + \sin^2\theta = 1$, and $e^{-i\theta} = \cos\theta - i\sin\theta$ is the conjugate. By rule 1, $e^{i\theta} e^{-i\theta} = e^{0} = 1$. Rule 3 is @thm:moivre-formula. Rule 4 is @prop:polar-equal for two numbers of modulus $1$.
:::

::: lean prop:moivre-exp-rules
:::

With these rules, we compute in exponential form as with powers of real numbers:
$$ re^{i\alpha} \cdot se^{i\beta} = rs\, e^{i(\alpha + \beta)}, \qquad \frac{re^{i\alpha}}{se^{i\beta}} = \frac{r}{s} e^{i(\alpha - \beta)}, \qquad (re^{i\theta})^n = r^n e^{in\theta}. $$

::: example ex:moivre-exp-compute
We have $1 + i = \sqrt{2}e^{i\pi/4}$, so $(1 + i)^{20} = 2^{10} e^{5\pi i} = 1024 e^{i\pi} = -1024$, as in the opening of the chapter. Also $-2 + 2i = 2\sqrt{2}\, e^{3\pi i/4}$ and $2e^{i\pi/3} \cdot 3e^{i\pi/6} = 6e^{i\pi/2} = 6i$.
:::

If we add and subtract $e^{i\theta}$ and $e^{-i\theta}$, we get @prop:moivre-z-plus-inverse for $n = 1$ in a new form:
$$ \cos\theta = \frac{e^{i\theta} + e^{-i\theta}}{2}, \qquad \sin\theta = \frac{e^{i\theta} - e^{-i\theta}}{2i}. $$ {#eq:moivre-cos-sin-exp}

::: pitfall pit:moivre-exp-equal (Equal powers, different angles)
From $e^{i\alpha} = e^{i\beta}$ we cannot conclude $\alpha = \beta$. For example, $e^{0} = e^{2\pi i} = 1$. For real numbers, $e^x = e^y$ gives $x = y$, but this is false for $e^{i\theta}$. Rule 4 of @prop:moivre-exp-rules gives the correct conclusion: $\alpha = \beta + 2\pi k$ for an integer $k$. Always write the $2\pi k$ when you solve an equation such as $e^{3i\theta} = e^{i\pi/2}$.
:::

## Why the letter $e$

The definition @eq:moivre-euler agrees with two properties of the real function $e^{x}$.

::: remark rem:moivre-euler-limit (A limit)
For real $x$, $(1 + x/n)^n$ comes close to $e^x$ as $n$ grows. Try the same with $x = i\theta$. The number $1 + i\theta/n$ has modulus $\sqrt{1 + \theta^2/n^2}$, which is close to $1$, and an argument close to $\theta/n$. By @thm:moivre-formula, $(1 + i\theta/n)^n$ has modulus close to $1$ and argument close to $\theta$. So it comes close to $\cos\theta + i\sin\theta$ (@fig:moivre-euler-limit).
:::

::: figure fig:moivre-euler-limit {fig=s23-moivre-euler-limit width=0.95}
The powers of $w = 1 + i\pi/n$, joined in order from $1$ to $w^n$. (a) $n = 4$. (b) $n = 16$. (c) $n = 64$. As $n$ grows, $w^n$ comes close to $-1 = e^{i\pi}$, and the path comes close to the upper half of the unit circle.
:::

::: remark rem:moivre-derivative (A derivative)
For real $k$, the function $e^{kt}$ has the derivative $ke^{kt}$. Now let $f(t) = e^{it} = \cos t + i\sin t$, and take the derivative of the real part and of the imaginary part:
$$ f'(t) = -\sin t + i\cos t = i(\cos t + i\sin t) = ie^{it}. $$
So the rule holds with $k = i$. As a motion, $e^{it}$ moves round the unit circle, and its velocity $ie^{it}$ is the position turned through a right angle (@fig:moivre-velocity).
:::

::: figure fig:moivre-velocity {fig=s23-moivre-velocity width=0.5}
The point $e^{it}$ moves round the unit circle with velocity $ie^{it}$. The velocity is the position turned through a quarter turn, so it is tangent to the circle and has length $1$.
:::

University texts define $e^{w}$ for every complex number $w$ by a power series, and then prove @eq:moivre-euler as a theorem. Mathlib does the same. Its theorem `Complex.exp_mul_I` states $e^{x i} = \cos x + i\sin x$.

::: check chk:moivre-exp
1. Write $-3i$ and $1 - \sqrt{3}i$ in exponential form.
2. Compute $\left(e^{i\pi/12}\right)^{8}$ in Cartesian form.
3. Find all real $\theta$ with $e^{3i\theta} = i$.
:::
