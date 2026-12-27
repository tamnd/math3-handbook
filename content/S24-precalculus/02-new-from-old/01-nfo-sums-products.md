---
title: "Sums and products"
---

Two functions $f$ and $g$ give a number at each $x$ where both are defined. We can add the two numbers or multiply them, and so we get two new functions.

## Adding heights

::: definition def:nfo-sum-product (Sum and product)
Let $f$ and $g$ be functions. The **sum of two functions** $f + g$ and the **product of two functions** $fg$ are the functions with
$$ (f + g)(x) = f(x) + g(x), \qquad (fg)(x) = f(x)\, g(x). $$
Both are defined at the numbers $x$ that are in the domain of $f$ and in the domain of $g$.
:::

So the domain of $f + g$ is the set of numbers that the two domains share. For $f(x) = \sqrt{x}$ and $g(x) = \ln (3 - x)$, the first function needs $x \ge 0$ and the second needs $x < 3$. The sum $\sqrt{x} + \ln (3 - x)$ is defined for $0 \le x < 3$.

On a graph, the sum is a matter of heights. Above each $x$, the point of $f + g$ is as high as the two points of $f$ and of $g$ together. A negative height counts downward. @fig:nfo-add-heights adds $y = x$ and $y = \frac{1}{x}$ for $x > 0$, with the heights drawn as bars at three points.

::: figure fig:nfo-add-heights {fig=s24-nfo-add-heights width=0.8}
The graph of $y = x + \frac{1}{x}$ for $x > 0$ (solid) and its parts $y = x$ and $y = \frac{1}{x}$ (dashed). At $x = \frac{1}{2}$, 1 and 3, the bar of $\frac{1}{x}$ (light) stands on top of the bar of $x$ (dark). The lowest point is $(1, 2)$.
:::

Three things can be read from the figure without any computation.

1. Near 0, the part $\frac{1}{x}$ is large and $x$ is small, so the sum looks like $\frac{1}{x}$: it shoots up.
2. For large $x$, the part $\frac{1}{x}$ is small, so the sum looks like $x$. The graph comes close to the line $y = x$ from above, which is a [[slant-asymptote|slant asymptote]].
3. Between these two regimes the sum has a lowest point. It looks to be at $x = 1$, with the height 2.

The third reading needs a proof. For $x > 0$,
$$ x + \frac{1}{x} - 2 = \frac{x^2 - 2x + 1}{x} = \frac{(x - 1)^2}{x} \ge 0, $$
with equality only at $x = 1$. So $x + \frac{1}{x} \ge 2$ for every $x > 0$. Chapter 3 proves the same inequality with the mean inequality.

The sum $x + \sin x$ in @fig:nfo-opening works in the same way. Since $-1 \le \sin x \le 1$, the sum lies between the lines $y = x - 1$ and $y = x + 1$. It touches the upper line where $\sin x = 1$ and the lower line where $\sin x = -1$, and it crosses the line $y = x$ at the zeros of $\sin x$, the multiples of $\pi$.

::: example ex:nfo-sum-table (A sum from a table)
Let $f(x) = 2^x$ and $g(x) = 2^{-x}$. Then
$$ \begin{array}{c|ccccc} x & -2 & -1 & 0 & 1 & 2 \\ \hline 2^x & 0.25 & 0.5 & 1 & 2 & 4 \\ 2^{-x} & 4 & 2 & 1 & 0.5 & 0.25 \\ 2^x + 2^{-x} & 4.25 & 2.5 & 2 & 2.5 & 4.25 \end{array} $$
The sum is even, because replacing $x$ by $-x$ swaps the two parts. Its graph is a valley with the lowest point $(0, 2)$, and on each side it grows like the larger part. The same computation as for $x + \frac{1}{x}$, with $t = 2^x$, gives $2^x + 2^{-x} = t + \frac{1}{t} \ge 2$.
:::

## Multiplying heights

A product is harder to read than a sum, but signs and sizes help. The product $f(x) g(x)$ is 0 where one factor is 0. It is positive where the factors have the same sign, and negative where they have opposite signs. And if one factor stays between $-1$ and 1, the product is no larger in size than the other factor.

::: proposition prop:nfo-envelope (A wave between two curves)
Let $h$ be a function, and let $g$ be a function with $-1 \le g(x) \le 1$ for all $x$. Then
$$ -|h(x)| \le h(x)\, g(x) \le |h(x)| $$
for all $x$ where $h$ and $g$ are defined. The product equals $|h(x)|$ where $g(x) = 1$ and $h(x) \ge 0$.
:::

::: proof
From $|g(x)| \le 1$ we get $|h(x) g(x)| = |h(x)|\, |g(x)| \le |h(x)|$. A number whose size is at most $|h(x)|$ lies between $-|h(x)|$ and $|h(x)|$. If $g(x) = 1$ and $h(x) \ge 0$, then $h(x) g(x) = h(x) = |h(x)|$.
:::

The two curves $y = |h(x)|$ and $y = -|h(x)|$ are the envelope of the product. For $x \sin x$ the envelope is $y = \pm x$, and this is the right half of @fig:nfo-opening. When $h$ shrinks, the swings shrink with it. @fig:nfo-damped shows $e^{-x/4} \sin x$, a wave whose height falls by a factor $e^{-\pi/2} \approx 0.21$ in each period of length $2\pi$. Such a damped wave describes a guitar string after it is plucked, or a door with a closer that swings back and forth less and less.

::: figure fig:nfo-damped {fig=s24-nfo-damped width=0.85}
The damped wave $y = e^{-x/4} \sin x$ (solid) for $0 \le x \le 4\pi$, inside its envelope $y = \pm e^{-x/4}$ (dashed). It has the zeros of $\sin x$, and it touches the upper envelope at $x = \frac{\pi}{2}$ and $x = \frac{5\pi}{2}$.
:::

::: example ex:nfo-x-exp (The product $x e^{-x}$)
Let $p(x) = x e^{-x}$. The factor $e^{-x}$ is always positive, so $p(x)$ has the sign of $x$: it is negative for $x < 0$, zero at 0, and positive for $x > 0$. For $x < 0$ both factors grow in size as $x$ moves left, so $p(x)$ falls steeply. For $x > 0$ a table shows the fight between the factors:
$$ \begin{array}{c|cccccc} x & 0.5 & 1 & 2 & 3 & 5 & 10 \\ \hline x e^{-x} & 0.303 & 0.368 & 0.271 & 0.149 & 0.034 & 0.000454 \end{array} $$
The factor $x$ wins near 0, and $e^{-x}$ wins far out, so the graph rises to a highest point near $x = 1$ and then falls toward 0. Chapter 12 makes such a sketch complete.
:::

## Even and odd parts

The parity of the parts gives the parity of a product. For example, $x \sin x$ is a product of two odd functions, and its graph in @fig:nfo-opening is symmetric in the $y$-axis.

::: proposition prop:nfo-parity (Parity of sums and products)
Let $f$ and $g$ have domains that are symmetric about 0.

1. If $f$ and $g$ are both even, then $f + g$ and $fg$ are even.
2. If $f$ and $g$ are both odd, then $f + g$ is odd and $fg$ is even.
3. If $f$ is even and $g$ is odd, then $fg$ is odd.
:::

::: proof
We prove the second statement; the others are alike. If $f(-x) = -f(x)$ and $g(-x) = -g(x)$, then
$$ \begin{gathered} (f + g)(-x) = -f(x) - g(x) = -(f + g)(x), \\ (fg)(-x) = (-f(x))(-g(x)) = f(x) g(x) = (fg)(x). \end{gathered} $$
So $f + g$ is odd and $fg$ is even.
:::

The rules are the rules of signs: write $+$ for even and $-$ for odd, and multiply. So $x^2 \sin x$ is odd, $\sin x \cos x$ is odd, and $\sin^2 x$ is even. A sum of an even and an odd function is in general neither, as $x^2 + x$ shows.

::: pitfall pit:nfo-not-compose (A product is not a composition)
The product $(fg)(x) = f(x) g(x)$ multiplies two values. The composition $f(g(x))$ puts the value of $g$ into $f$. For $f(x) = \sin x$ and $g(x) = x^2$, the product is $x^2 \sin x$ and the composition is $\sin (x^2)$. Their graphs differ completely, as @sec:nfo-compositions shows.
:::

::: check chk:nfo-sums-products
1. Find the domain of $\sqrt{x + 2} + \frac{1}{x}$.
2. Between which two lines does the graph of $y = 2x + \cos x$ lie? Where does it touch them?
3. Is $x^3 \cos x$ even, odd or neither? And $x + \cos x$?
4. Where is $(x - 2) e^{x}$ positive?
:::
