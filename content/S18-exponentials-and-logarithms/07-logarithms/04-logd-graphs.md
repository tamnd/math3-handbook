---
title: "The graph of a logarithm"
---

For a fixed base $b$, every positive number $x$ has a logarithm $\log_b x$. So the logarithm is a function of $x$, and it has a graph. In this section we draw it as the mirror image of the graph of $b^x$.

## The logarithm as an inverse

::: definition def:logd-function (Logarithmic function)
Let $b > 0$ with $b \ne 1$. The **logarithmic function** with the base $b$ is the function $x \mapsto \log_b x$, with the domain of all numbers $x > 0$.
:::

By @thm:expf-shape the function $f(x) = b^x$ is one-to-one, and by @thm:expf-range its range is the set of all positive numbers. So $f$ has an [[inverse-of-function|inverse]] $f^{-1}$, with the domain of all positive numbers (@def:finv-inverse). For $y > 0$, $f^{-1}(y)$ is the number $x$ with $b^x = y$, and this is $\log_b y$. So the logarithmic function is the inverse of the exponential function.

::: theorem thm:logd-inverse (The logarithm is the inverse of the power)
Let $b > 0$ with $b \ne 1$, and let $f(x) = b^x$. Then $f^{-1}(x) = \log_b x$ for every $x > 0$, and:

1. the [[function-domain|domain]] of $\log_b$ is the set of all positive numbers;
2. the [[function-range|range]] of $\log_b$ is the set of all real numbers;
3. the graph of $y = \log_b x$ is the mirror image of the graph of $y = b^x$ in the line $y = x$;
4. for $b > 1$ the function $\log_b$ is increasing, and for $0 < b < 1$ it is decreasing.
:::

::: proof
The first statement is the argument above. The domain of $f^{-1}$ is the range of $f$, which is the set of all positive numbers by @thm:expf-range. The range of $f^{-1}$ is the domain of $f$, which is the set of all real numbers: every real $t$ is the logarithm $\log_b b^t$ (@prop:logd-cancel). Part 3 is @thm:finv-mirror. For part 4, $f$ is increasing for $b > 1$ (@thm:expf-shape) and decreasing for $0 < b < 1$, and the inverse of an increasing or decreasing function has the same property (@prop:finv-increasing).
:::

@fig:logd-mirror shows the mirror for the base 2. The point $(3, 8)$ on the graph of $2^x$ becomes the point $(8, 3)$ on the graph of $\log_2 x$. The point $(0, 1)$ becomes $(1, 0)$. The horizontal asymptote $y = 0$ of $2^x$ at the left end becomes a vertical line $x = 0$ at the bottom.

::: figure fig:logd-mirror {fig=s18-logd-mirror width=0.6}
The graphs of $y = 2^x$ and $y = \log_2 x$ are mirror images in the dashed line $y = x$. The points $(0, 1)$, $(1, 2)$ and $(2, 4)$ on the first graph match the points $(1, 0)$, $(2, 1)$ and $(4, 2)$ on the second.
:::

Part 4 is useful for inequalities. For $b > 1$ and $0 < u < v$ we have $\log_b u < \log_b v$, and for $0 < b < 1$ the order turns round. For example, $\log_2 5 < \log_2 8 = 3$, and $\log_{1/2} 5 > \log_{1/2} 8 = -3$.

## The asymptote and the slow growth

::: proposition prop:logd-asymptote (Down along the y-axis, slowly up)
Let $b > 1$, and let $n$ be a whole number. Then $\log_b x < -n$ for every $x$ with $0 < x < b^{-n}$, and $\log_b x > n$ for every $x > b^n$.
:::

::: proof
Let $0 < x < b^{-n}$. Since $\log_b$ is increasing (@thm:logd-inverse), $\log_b x < \log_b b^{-n} = -n$. In the same way, $x > b^n$ gives $\log_b x > \log_b b^n = n$.
:::

So near the $y$-axis the graph of $\log_b x$ falls below every number. The $y$-axis is a [[vertical-asymptote|vertical asymptote]] of the graph, from the right side only, since the domain contains no $x \le 0$ (compare @def:rfn-vertical). On the right, the graph rises above every number, so it has no horizontal asymptote. But it rises slowly. To reach the height $n$, the graph of $\log_2 x$ must go out to $x = 2^n$. @fig:logd-slow shows that $\log_2 x$ is only 10 at $x = 1024$. The common logarithm is only 6 at a million.

::: figure fig:logd-slow {fig=s18-logd-slow width=1}
The slow growth of the logarithm. (a) The graph of $y = \log_2 x$ for $0 < x \le 1100$. It reaches the height 10 only at $x = 1024$. (b) Near the $y$-axis the same graph falls steeply, through $\left(\frac{1}{2}, -1\right)$ and $\left(\frac{1}{16}, -4\right)$. It reaches $-10$ at $x = \frac{1}{1024}$.
:::

::: pitfall pit:logd-ceiling
A student looks at @fig:logd-slow and says: "The graph of $\log_2 x$ flattens out, so it stays below some ceiling, such as 12." This is false. By @prop:logd-asymptote, $\log_2 x > 12$ for every $x > 2^{12} = 4096$, and in the same way for every height. Slow growth is not the same as a ceiling.
:::

## The family of logarithms

@fig:logd-family shows the logarithms to the bases 2, $e$, 10 and $\frac{1}{2}$. All graphs pass through $(1, 0)$, because $\log_b 1 = 0$, and through $(b, 1)$, because $\log_b b = 1$. A larger base gives a flatter graph for $x > 1$.

::: figure fig:logd-family {fig=s18-logd-family width=0.85}
The graphs of $y = \log_2 x$, $y = \ln x$, $y = \log x$ and $y = \log_{1/2} x$. All pass through $(1, 0)$. The graph of $\log_{1/2} x$ is the mirror image of the graph of $\log_2 x$ in the $x$-axis.
:::

::: proposition prop:logd-flip (The base 1/b)
Let $b > 0$ with $b \ne 1$. Then $\log_{1/b} x = -\log_b x$ for every $x > 0$.
:::

::: proof
Put $t = -\log_b x$. Then $\left(\frac{1}{b}\right)^t = b^{-t} = b^{\log_b x} = x$, by @prop:logd-cancel. So $t$ is the exponent that turns $\frac{1}{b}$ into $x$, that is, $t = \log_{1/b} x$.
:::

So the graph of $\log_{1/b} x$ is the [[reflection-x-axis|reflection in the x-axis]] of the graph of $\log_b x$ (@thm:tr-mirror-x). In particular every logarithmic function with a base between 0 and 1 is decreasing, with the same domain, range and asymptote.

## Moved graphs

The moves of S17 act on logarithms as on every graph. The graph of $y = \log_2 (x - 3)$ is the graph of $\log_2 x$ moved 3 to the right. Its domain is $x > 3$, and its vertical asymptote is the line $x = 3$.

::: example ex:logd-shift
Find the domain, the asymptote and two points of $g(x) = \log_2 (x - 3) + 1$.

The logarithm needs $x - 3 > 0$, so the domain is $x > 3$, and the asymptote is the line $x = 3$. At $x = 4$, $g(4) = \log_2 1 + 1 = 1$. At $x = 7$, $g(7) = \log_2 4 + 1 = 3$. The graph is the graph of $\log_2 x$ moved 3 to the right and 1 up (@fig:logd-shift). Where does it cross the $x$-axis? We need $\log_2 (x - 3) = -1$, so $x - 3 = \frac{1}{2}$ and $x = 3.5$.
:::

::: figure fig:logd-shift {fig=s18-logd-shift width=0.85}
The graph of $y = \log_2 x$ and the moved graph $y = \log_2 (x - 3) + 1$, with the asymptote $x = 3$. The points $(1, 0)$ and $(4, 2)$ move to $(4, 1)$ and $(7, 3)$. The moved graph crosses the $x$-axis at $x = 3.5$.
:::

::: check chk:logd-graphs
1. Give the domain and the range of $y = \log_5 x$. Through which point with the height 1 does its graph pass?
2. Which is larger, $\log_3 10$ or $\log_3 9$? Which is larger, $\log_{1/3} 10$ or $\log_{1/3} 9$?
3. Find the domain and the asymptote of $y = \log (x + 2)$.
4. For which $x$ is $\log_2 x > 20$?
:::
