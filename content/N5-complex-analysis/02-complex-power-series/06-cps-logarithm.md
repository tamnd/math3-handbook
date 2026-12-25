---
title: Logarithms
---

On the real line the exponential is one to one, and its inverse is the [[natural-logarithm]] $\ln$ (@def:log). The complex exponential is not one to one, by @thm:cps-exp-periodic, so the equation $e^w = z$ has many solutions. For $z \ne 0$, write $z = |z| e^{i\theta}$ with an argument $\theta$ of $z$. Then
$$ e^w = z \iff w = \ln |z| + i(\theta + 2\pi k) \text{ for an integer } k . $$ {#eq:cps-all-logs}
Indeed, $e^w = z$ means $e^{\operatorname{Re} w} = |z|$, and $\operatorname{Im} w$ is an argument of $z$. These numbers are the logarithms of $z$. They lie on a vertical line, at the distance $2\pi$ from each other. The number $0$ has no logarithm. To get a function we must choose one logarithm for each $z$, and we want the choice to be continuous.

::: definition def:cps-branch-log (Branch of the logarithm)
Let $U \subseteq \mathbb{C} \setminus \{0\}$ be open. A **branch of the logarithm** on $U$ is a continuous function $L \colon U \to \mathbb{C}$ with $e^{L(z)} = z$ for all $z \in U$.
:::

::: lean def:cps-branch-log
:::

## Two facts about branches

::: theorem thm:cps-branches (Branches of the logarithm)
Let $L$ be a branch of the logarithm on an open set $U$.

1. The function $L$ is holomorphic on $U$, with $L'(z) = 1/z$.
2. If $U$ is a region and $L_1$ is another branch on $U$, then $L_1 = L + 2\pi i k$ for one integer $k$.
:::

::: proof
1. Fix $z \in U$ and let $h \ne 0$ be small, with $z + h \in U$. Put $w = L(z)$ and $w_h = L(z + h)$. Then $e^{w_h} - e^{w} = h \ne 0$, so $w_h \ne w$, and
$$ \frac{L(z + h) - L(z)}{h} = \frac{w_h - w}{e^{w_h} - e^{w}} . $$
As $h \to 0$, $w_h \to w$ by the continuity of $L$. The quotient $(e^{w_h} - e^w)/(w_h - w)$ tends to the derivative $e^w = z$ of the exponential at $w$, and $z \ne 0$. So the difference quotient of $L$ tends to $1/z$.
2. The function $k(z) = (L_1(z) - L(z))/(2\pi i)$ is continuous on $U$. Its values are integers, since $e^{L_1(z)} = e^{L(z)}$ and @thm:cps-exp-periodic. A continuous function with integer values on a connected set is constant (@prop:mcon-constant).
:::

::: lean thm:cps-branches
:::

So a branch on a region is fixed by its value at one point.

## The principal logarithm

The principal argument $\operatorname{Arg} z \in (-\pi, \pi]$ of Chapter 1 is continuous on the slit plane
$$ \mathbb{C}^- = \mathbb{C} \setminus (-\infty, 0] , $$
and jumps by $2\pi$ across the negative real axis (@def:hol-argument).

::: definition def:cps-principal-log (Principal logarithm)
The **principal logarithm** is the function on $\mathbb{C} \setminus \{0\}$ with
$$ \operatorname{Log} z = \ln |z| + i \operatorname{Arg} z . $$ {#eq:cps-principal-log}
:::

::: lean def:cps-principal-log
:::

By @eq:cps-all-logs, $e^{\operatorname{Log} z} = z$ for all $z \ne 0$. On the slit plane $\operatorname{Log}$ is continuous, since $\ln |z|$ and $\operatorname{Arg} z$ are. So it is a branch of the logarithm on $\mathbb{C}^-$, and by @thm:cps-branches it is holomorphic there, with derivative $1/z$. On the positive real axis it is the natural logarithm. It is the inverse of the exponential on the strip of @prop:cps-exp-strip: $\operatorname{Log}(e^w) = w$ exactly when $-\pi < \operatorname{Im} w \le \pi$.

On the negative real axis $\operatorname{Log}$ is not continuous: $\operatorname{Log}(-1) = i\pi$, but points below $-1$ have logarithms close to $-i\pi$.

Other cuts give other branches. For a real $\alpha$, let $\arg_\alpha z$ be the argument of $z$ in $(\alpha, \alpha + 2\pi]$. Then $\ln |z| + i \arg_\alpha z$ is a branch of the logarithm on the plane without the ray of the angle $\alpha$ from $0$. For $\alpha = -\pi$ it is $\operatorname{Log}$.

## No logarithm on the punctured plane

@fig:cps-log-branch follows the argument of $e^{it}$ continuously as $t$ runs from $0$ to $2\pi$. It starts at $0$ and ends at $2\pi$, although the point has come back to $1$. A continuous logarithm would have to come back to its first value. The proof turns this picture into an argument.

::: figure fig:cps-log-branch {fig=n5-cps-log-branch width=0.65}
The argument of the point $e^{it}$ of the unit circle, for $0 \le t \le 2\pi$. Followed continuously, it is $t$, and it gains $2\pi = 6.283$ after one turn (solid). The principal argument $\operatorname{Arg} e^{it}$ (dashed) agrees with it up to $t = \pi$, and then jumps down by $2\pi$.
:::

::: proposition prop:cps-no-global-log (No logarithm on the punctured plane)
There is no continuous function $L$ on the unit circle $|z| = 1$ with $e^{L(z)} = z$. In particular there is no branch of the logarithm on $\mathbb{C} \setminus \{0\}$, and none on any open set that contains the unit circle.
:::

::: proof
Suppose that $L$ is such a function. For real $t$, the numbers $L(e^{it})$ and $it$ are both logarithms of $e^{it}$. By @thm:cps-exp-periodic,
$$ L(e^{it}) = it + 2\pi i \, k(t) $$
for an integer $k(t)$. The function $k(t) = (L(e^{it}) - it)/(2\pi i)$ is continuous on the interval $[0, 2\pi]$ and has integer values, so it is constant by @prop:mcon-constant. But $e^{i \cdot 0} = e^{2\pi i}$, so $L(e^{i \cdot 0}) = L(e^{2\pi i})$, that is $2\pi i \, k(0) = 2\pi i + 2\pi i \, k(2\pi)$. This gives $k(0) = 1 + k(2\pi)$, a contradiction.
:::

::: lean prop:cps-no-global-log
:::

Chapter 3 shows that a branch exists on each region without holes that does not contain $0$.

## The series of $\operatorname{Log}(1 + z)$

The real series of $\ln(1 + x)$ from N1 extends to the unit disc.

::: proposition prop:cps-log-series (The series of the logarithm)
For $|z| < 1$,
$$ \operatorname{Log}(1 + z) = \sum_{n=1}^{\infty} \frac{(-1)^{n+1} z^n}{n} = z - \frac{z^2}{2} + \frac{z^3}{3} - \cdots . $$ {#eq:cps-log-series}
:::

::: proof
The series has the radius $1$. Call its sum $g(z)$. By @thm:cps-holomorphic,
$$ g'(z) = \sum_{n=1}^{\infty} (-1)^{n+1} z^{n-1} = \frac{1}{1 + z} . $$
Let $h(z) = (1 + z) e^{-g(z)}$ on the disc. Then $h'(z) = e^{-g(z)} - (1 + z) g'(z) e^{-g(z)} = 0$. A function with derivative $0$ on a region is constant (@thm:hol-zero-derivative), so $h(z) = h(0) = 1$, and $e^{g(z)} = 1 + z$. Thus $g(z)$ is a branch of the logarithm of $1 + z$ on the disc.

For $|z| < 1$ the point $1 + z$ lies in the slit plane, so $\operatorname{Log}(1 + z)$ is a second such branch. Both vanish at $z = 0$, so they agree by @thm:cps-branches.
:::

::: lean prop:cps-log-series
:::

With $-z$ in place of $z$ the proposition gives $-\operatorname{Log}(1 - z) = \sum_{n \ge 1} z^n/n$ for $|z| < 1$.

::: pitfall pit:cps-log-identities
The number $\operatorname{Log} z + \operatorname{Log} w$ is a logarithm of $zw$, but it need not be the principal one. For $z = w = -1$ it is $2\pi i$, while $\operatorname{Log}(1) = 0$. So formulas for $\ln$ that rest on $\ln(xy) = \ln x + \ln y$ fail for $\operatorname{Log}$ in general. So does the formula $\operatorname{Log}(e^w) = w$, which holds only for $-\pi < \operatorname{Im} w \le \pi$. The safe rule is that two logarithms of the same number differ by an integer multiple of $2\pi i$.
:::

::: check chk:cps-logarithm
1. Compute $\operatorname{Log}(-3i)$ and $\operatorname{Log}(\sqrt3 + i)$.
2. Find all $w$ with $e^w = 1 + i$.
3. Give a branch of the logarithm on the plane without the ray $[0, i\infty)$ of the positive imaginary axis, and its value at $-1$.
:::
