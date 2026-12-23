---
title: The Peano kernel
---

N1 proved that the trapezoidal error on one panel is $\int w f''$ for a weight $w$ that keeps one sign (@lem:num-trapezoid-panel), and deduced the constant $\frac{1}{12}$. The proof of Simpson's error needed a separate trick. G. Peano found that one argument covers every rule: an error functional that vanishes on polynomials of degree $m$ is an integral of $f^{(m + 1)}$ against a fixed function. That function is the subject of this section.

## The kernel

Let $E(f) = I(f) - Q_n(f)$ be the error of a rule on $[a, b]$ with nodes in $[a, b]$. For an integer $m \ge 0$ and a point $t$ write $(x - t)_+^{m}$ for the function of $x$ that is $(x - t)^{m}$ when $x > t$ and $0$ otherwise. It has $m - 1$ continuous derivatives, and for $m = 0$ it is a step.

::: definition def:qdr-peano-kernel (Peano kernel)
Let $E$ be the error of a rule of degree of exactness at least $m$. The **Peano kernel** of $E$ of the order $m$ is
$$ K(t) = \frac{1}{m!} \, E\bigl( x \mapsto (x - t)_+^{m} \bigr) , \qquad a \le t \le b , $$
where $E$ acts on $(x - t)_+^{m}$ as a function of $x$.
:::

::: lean def:qdr-peano-kernel
:::

::: theorem thm:qdr-peano (Peano kernel theorem) {lean="none: the proof needs the Peano kernel of a rule and Taylor's theorem with the integral remainder, and it is long"}
Let $E$ be the error of a rule on $[a, b]$ with nodes in $[a, b]$ and degree of exactness at least $m$, and let $f \in C^{m + 1}[a, b]$. Then
$$ E(f) = \int_a^b K(t) \, f^{(m + 1)}(t) \, dt . $$ {#eq:qdr-peano}
If $K$ does not change sign on $[a, b]$, there is a $\xi \in [a, b]$ with
$$ E(f) = \frac{E(x^{m + 1})}{(m + 1)!} \, f^{(m + 1)}(\xi) . $$ {#eq:qdr-peano-mean}
:::

::: proof
Taylor's formula with the integral remainder, which follows from the fundamental theorem of calculus by $m$ integrations by parts, gives for $x \in [a, b]$
$$ f(x) = q(x) + \frac{1}{m!} \int_a^x (x - t)^{m} f^{(m + 1)}(t) \, dt = q(x) + \frac{1}{m!} \int_a^b (x - t)_+^{m} f^{(m + 1)}(t) \, dt , $$
where $q$ is the Taylor polynomial of degree $m$ at $a$. Apply $E$. Since $E(q) = 0$, only the integral term is left. The rule part of $E$ evaluates this term at the nodes, which gives $\sum_j w_j \frac{1}{m!} \int_a^b (x_j - t)_+^{m} f^{(m + 1)}(t) \, dt$. The integral part gives a double integral over $x$ and $t$ of a bounded function that is continuous except on the line $x = t$, so the order of integration can be changed. In both parts $E$ passes inside the integral over $t$, and
$$ E(f) = \int_a^b \frac{1}{m!} E\bigl( (x - t)_+^{m} \bigr) f^{(m + 1)}(t) \, dt = \int_a^b K(t) f^{(m + 1)}(t) \, dt . $$
If $K$ keeps one sign, the mean value theorem for integrals gives a $\xi$ with $E(f) = f^{(m + 1)}(\xi) \int_a^b K$. To find $\int_a^b K$, apply @eq:qdr-peano to $f = x^{m + 1}/(m + 1)!$, whose derivative of the order $m + 1$ is 1: $\int_a^b K = E(x^{m + 1})/(m + 1)!$.
:::

The constant in @eq:qdr-peano-mean needs no integral: it is the error of the rule on one monomial. When $K$ changes sign, @eq:qdr-peano still gives the sharp bound $\lvert E(f) \rvert \le \max \lvert f^{(m + 1)} \rvert \int_a^b \lvert K \rvert$.

## The trapezoidal and Simpson rules

For the trapezoidal rule on $[0, 1]$ and $m = 1$,
$$ K(t) = \int_0^1 (x - t)_+ \, dx - \frac{1}{2} \bigl( (0 - t)_+ + (1 - t)_+ \bigr) = \frac{(1 - t)^{2}}{2} - \frac{1 - t}{2} = -\frac{t (1 - t)}{2} , $$
which is $\le 0$, with $\int_0^1 K = -\frac{1}{12}$. So $E(f) = -\frac{1}{12} f''(\xi)$. On a panel of width $h$ the substitution $x = c + sh$ multiplies the kernel by $h^{2}$ and the integral by $h$, so $E = -\frac{h^{3}}{12} f''(\xi)$, and the composite rule has
$$ I(f) - T_n(f) = -\frac{(b - a) h^{2}}{12} f''(\xi) , $$ {#eq:qdr-trapezoid-exact}
where the panel values $f''(\xi_k)$ were averaged into one value by the intermediate value theorem. This sharpens @thm:trapezoidal-error from a bound to an equality.

For Simpson's rule on $[-1, 1]$ the degree is 3, so take $m = 3$. A computation in @exr:qdr-simpson-kernel gives
$$ K(t) = -\frac{(1 - \lvert t \rvert)^{3} (1 + 3 \lvert t \rvert)}{72} , \qquad \int_{-1}^{1} K = -\frac{1}{90} . $$
The constant also follows from @eq:qdr-peano-mean without the kernel: $E(x^{4}) = \frac{2}{5} - \frac{1}{3}(1 + 0 + 1) = -\frac{4}{15}$, and $-\frac{4}{15}/4! = -\frac{1}{90}$. On a double panel of half width $h$ the error is $-\frac{h^{5}}{90} f^{(4)}(\xi)$, and the composite rule has $I - S_n = -\frac{(b - a) h^{4}}{180} f^{(4)}(\xi)$, again an equality. @fig:qdr-peano-kernels draws both kernels.

::: figure fig:qdr-peano-kernels {fig=c1-qdr-peano-kernels width=0.95}
The Peano kernels of two rules. (a) The trapezoidal rule on $[0, 1]$ with $m = 1$: $K(t) = -t(1 - t)/2$, with minimum $-\frac{1}{8}$. (b) Simpson's rule on $[-1, 1]$ with $m = 3$: $K(t) = -(1 - \lvert t \rvert)^{3}(1 + 3\lvert t \rvert)/72$, with minimum $-\frac{1}{72}$, drawn 9 times taller than in (a). Both keep one sign, so the mean value form @eq:qdr-peano-mean applies.
:::

A non-example: Simpson's rule is also exact for linear functions, so it has a kernel of the order $m = 1$. For $0 \le t \le 1$ that kernel is $\frac{(1 - t)^{2}}{2} - \frac{1 - t}{3} = \frac{(1 - t)(1 - 3t)}{6}$, which changes sign at $t = \frac{1}{3}$, and it is even in $t$. The mean value form fails for it. Its integral is $E(x^{2})/2 = 0$, so the mean value form would give $E(f) = 0$ for every $f$, which is false, since $E(x^{4}) = -\frac{4}{15}$. The kernel of the highest order is the useful one.

## Using the error formula

The equality @eq:qdr-trapezoid-exact says more than a bound. If $f'' > 0$ on $[a, b]$, the trapezoidal rule is too large, and the midpoint rule, whose kernel is positive (@exr:qdr-midpoint-kernel), is too small. So the two rules bracket the integral. For $\int_0^1 e^{x}$ with one panel the midpoint rule gives $1.6487$, the trapezoidal rule $1.8591$, and $e - 1 = 1.7183$ lies between them.

::: pitfall pit:qdr-peano-sign
The mean value form @eq:qdr-peano-mean holds only when the kernel keeps one sign. For many rules of high degree it does not. Then use the bound with $\int \lvert K \rvert$, which is larger than $\lvert \int K \rvert$, or check the sign of the kernel numerically before quoting an error constant.
:::

::: check chk:qdr-peano
1. Find the kernel of the order $m = 0$ for the rule $Q(f) = f(0)$ on $[0, 1]$, and deduce $E(f) = \frac{1}{2} f'(\xi)$.
2. Why is $\int_a^b K = E(x^{m + 1})/(m + 1)!$?
3. Use @eq:qdr-peano-mean to find the error constant of the $\frac{3}{8}$ rule on $[0, 3]$, given that its kernel of the order 3 keeps one sign.
:::
