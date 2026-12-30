---
title: Infinitely small numbers
---

F2 ends its section on ultraproducts with a positive number below all $1/n$. This section uses such numbers for analysis.

## The extended field

Let $\mathfrak{R}$ be the real field with a symbol for each relation on $\mathbb{R}$ and for each function $\mathbb{R}^k \to \mathbb{R}$. Let $U$ be a nonprincipal ultrafilter on $\mathbb{N}$, and let ${}^*\mathbb{R}$ be the universe of the ultrapower $\mathfrak{R}^{\mathbb{N}} / U$. The elements of ${}^*\mathbb{R}$ are called **nonstandard real numbers**. We regard $\mathbb{R}$ as a subset by the diagonal map, so $\mathfrak{R} \preccurlyeq \mathfrak{R}^{\mathbb{N}} / U$. In particular ${}^*\mathbb{R}$ is an ordered field that contains $\mathbb{R}$.

For $A \subseteq \mathbb{R}$ let ${}^*A$ be the meaning of the symbol of $A$ in the ultrapower. By Section 3.2 this is the set of the classes $[a]$ with $a(i) \in A$ for $U$-almost all $i$. A function $f \colon A \to \mathbb{R}$ gives a function ${}^*f \colon {}^*A \to {}^*\mathbb{R}$ with ${}^*f([a]) = [i \mapsto f(a(i))]$, by @prop:ulpr-definable-sets. A sentence about $\mathbb{R}$, $A$ and $f$ is true if and only if it is true about ${}^*\mathbb{R}$, ${}^*A$ and ${}^*f$. This is called *transfer*.

An element $x \in {}^*\mathbb{R}$ is *finite* if $\lvert x \rvert < r$ for some real $r$. It is *infinitely small* if $\lvert x \rvert < r$ for each real $r > 0$. We write $x \approx y$, and call $x$ and $y$ *infinitely near*, if $x - y$ is infinitely small. If $x \approx y$ and $y \approx z$, then $x \approx z$, since $\lvert x - z \rvert < r/2 + r/2$ for each real $r > 0$. The element $\varepsilon = [(1, \tfrac{1}{2}, \tfrac{1}{3}, \dots)]$ is positive and infinitely small, and $1/\varepsilon = [(1, 2, 3, \dots)]$ is not finite.

::: proposition prop:ulpr-standard-part (Standard part)
1. For each finite $x \in {}^*\mathbb{R}$ there is exactly one real number $r$ with $x \approx r$. It is called the **standard part** of $x$, written $\operatorname{st}(x)$.
2. Let $x$ and $y$ be finite. Then $x + y$ and $xy$ are finite, $\operatorname{st}(x + y) = \operatorname{st}(x) + \operatorname{st}(y)$ and $\operatorname{st}(xy) = \operatorname{st}(x) \operatorname{st}(y)$. If $x \leq y$, then $\operatorname{st}(x) \leq \operatorname{st}(y)$.
:::

::: proof
1. Let $S = \{s \in \mathbb{R} : s \leq x\}$. Since $x$ is finite, $S$ is not empty and has an upper bound in $\mathbb{R}$. Let $r = \sup S$ (@def:reals-complete-field), and let $t > 0$ be real. Then $r + t \notin S$, so $x < r + t$. Some $s \in S$ has $s > r - t$, so $x \geq s > r - t$. Hence $\lvert x - r \rvert < t$ for each real $t > 0$. If $x \approx r$ and $x \approx r'$ with real $r$ and $r'$, then $\lvert r - r' \rvert < t$ for each real $t > 0$, so $r = r'$.
2. Let $x = r + \delta$ and $y = s + \delta'$ with real $r$, $s$ and infinitely small $\delta$, $\delta'$. Then $(x + y) - (r + s) = \delta + \delta'$, and this is infinitely small. Next, $xy - rs = r \delta' + s \delta + \delta \delta'$. For each real $t$ with $0 < t < 1$ we have $\lvert \delta \rvert < t$ and $\lvert \delta' \rvert < t$, so the absolute value is less than $(\lvert r \rvert + \lvert s \rvert + 1) t$. Since $t$ is arbitrary, $xy \approx rs$. A number that is infinitely near a real number is finite. Finally, suppose $r > s$ and let $t = (r - s)/2$. Then $x > r - t = s + t > y$. So $x \leq y$ implies $r \leq s$.
:::

::: lean prop:ulpr-standard-part
:::

The number $1/\varepsilon$ can serve as a magnification, as in @fig:ulpr-hyperreal.

::: figure fig:ulpr-hyperreal {fig=f8-ulpr-hyperreal width=0.95}
The line ${}^*\mathbb{R}$ with a microscope at the real point $r$. The numbers infinitely near $r$ all have the standard part $r$. The magnification is $1/\varepsilon$, and the points $r - \varepsilon$, $r$, $r + \varepsilon$ and $r + 2\varepsilon$ stand apart in the lens. The picture leaves out the numbers that are not finite, and the point $r + \varepsilon^2$, which even this lens does not separate from $r$.
:::

## Continuity

::: theorem thm:ulpr-continuity (Continuity with infinitely near points)
Let $A \subseteq \mathbb{R}$ be nonempty and $f \colon A \to \mathbb{R}$.

1. $f$ is continuous at $a \in A$ if and only if ${}^*f(x) \approx f(a)$ for each $x \in {}^*A$ with $x \approx a$.
2. $f$ is uniformly continuous on $A$ if and only if ${}^*f(x) \approx {}^*f(y)$ for all $x, y \in {}^*A$ with $x \approx y$.
:::

::: proof
We prove part 2. Let $f$ be uniformly continuous, let $x \approx y$ in ${}^*A$, and let $e > 0$ be real. There is a real $\delta > 0$ such that the sentence "if $u, v \in A$ and $\lvert u - v \rvert < \delta$, then $\lvert f(u) - f(v) \rvert < e$" is true. By transfer it is true for ${}^*A$ and ${}^*f$. Since $\lvert x - y \rvert < \delta$, we get $\lvert {}^*f(x) - {}^*f(y) \rvert < e$. This holds for each $e$, so ${}^*f(x) \approx {}^*f(y)$.

Conversely, suppose that $f$ is not uniformly continuous. Then there are a real $e > 0$ and, for each $i \in \mathbb{N}$, points $x(i), y(i) \in A$ with $\lvert x(i) - y(i) \rvert < 1/(i + 1)$ and $\lvert f(x(i)) - f(y(i)) \rvert \geq e$. By the theorem of Łoś, $\lvert [x] - [y] \rvert < \varepsilon$, so $[x] \approx [y]$, and $\lvert {}^*f([x]) - {}^*f([y]) \rvert \geq e$. So ${}^*f([x]) \not\approx {}^*f([y])$.

The proof of part 1 is the same, with the real number $a$ in place of $v$, $y$ and $y(i)$.
:::

::: lean thm:ulpr-continuity
:::

In part 1 one of the points is a real number in $A$. In part 2 both points run through ${}^*A$, and they need not be near any point of $A$.

::: example ex:ulpr-one-over-x (The function $1/x$ on $(0, 1)$)
Let $f(x) = 1/x$ on $A = (0, 1)$. If $a \in A$ is real and $x \approx a$, then $\operatorname{st}(x) = a \neq 0$ and $f(x) - f(a) = (a - x)/(ax)$ is infinitely small. So $f$ is continuous at each point. Now take $x = \varepsilon$ and $y = \varepsilon + \varepsilon^2$ in ${}^*A$. They are infinitely near, and
$$ \frac{1}{\varepsilon} - \frac{1}{\varepsilon + \varepsilon^2} = \frac{\varepsilon^2}{\varepsilon^2 (1 + \varepsilon)} = \frac{1}{1 + \varepsilon} , $$
which has the standard part $1$. So $f$ is not uniformly continuous. In the entry with $\varepsilon = 0.1$ the points are $0.1$ and $0.11$, and their values $10$ and $9.09\dots$ differ by $1/1.1$. Both points are near $0$, which is not in $A$.
:::

If each point of ${}^*A$ is near a point of $A$, this cannot happen. So we get the theorem of Heine and Cantor, which N1 proves with subsequences (@thm:heine-cantor).

::: corollary cor:ulpr-heine-cantor (Heine and Cantor)
A continuous function $f \colon [a, b] \to \mathbb{R}$ is uniformly continuous.
:::

::: proof
Let $x \approx y$ in ${}^*[a, b]$. By transfer $a \leq x \leq b$, so $x$ is finite. Let $r = \operatorname{st}(x) = \operatorname{st}(y)$. Then $a \leq r \leq b$ by @prop:ulpr-standard-part. Since $f$ is continuous at $r$, we get ${}^*f(x) \approx f(r) \approx {}^*f(y)$.
:::

::: lean cor:ulpr-heine-cantor
:::

::: check chk:ulpr-hyperreals
1. Find the standard part of $(3 + \varepsilon)^2$ and of $\dfrac{2 + \varepsilon}{1 - \varepsilon}$.
2. Is there a smallest positive infinitely small number? A largest one?
3. Which sentence of N1 about $\mathbb{R}$ is false in ${}^*\mathbb{R}$: that positive numbers have square roots, or that nonempty bounded sets have least upper bounds? Why does transfer not give both?
:::
