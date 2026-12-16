---
title: "The exponential, the logarithm and growth with a ceiling"
---

This section treats three functions that describe growth: $e^x$, $\ln x$ and a new function that grows towards a ceiling.

## The exponential and the logarithm

The function $e^x$ of S18 is defined for every real number $x$, and its values are positive. It increases on the whole number line. Its graph crosses the $y$-axis at $(0, 1)$, since $e^0 = 1$, and passes through $(1, e)$ with $e \approx 2.718$. Far to the left the values come close to 0. Far to the right they grow without bound, and fast: $e^{10} \approx 22\,026$.

The natural logarithm $\ln x$ is the inverse of $e^x$. For $x > 0$, the number $\ln x$ is the exponent $y$ with $e^y = x$. So $\ln x$ is defined only for $x > 0$, and it takes every real value. Its graph crosses the $x$-axis at $(1, 0)$, since $\ln 1 = 0$, and passes through $(e, 1)$.

::: proposition prop:twf-mirror (Mirror images)
A point $(a, b)$ lies on the graph of $y = e^x$ if and only if the point $(b, a)$ lies on the graph of $y = \ln x$. So the two graphs are mirror images in the line $y = x$.
:::

::: proof
The point $(a, b)$ lies on the graph of $e^x$ when $b = e^a$. Then $b > 0$, and $a$ is the exponent that turns $e$ into $b$, so $a = \ln b$. This says that $(b, a)$ lies on the graph of $\ln x$. Conversely, if $a = \ln b$ with $b > 0$, then $e^a = b$ by the definition of the logarithm. The reflection in the line $y = x$ maps each point $(a, b)$ to $(b, a)$, so it maps one graph onto the other.
:::

@fig:twf-exp-log shows the pair. Each feature of one graph has a mirror feature on the other. The exponential comes close to the $x$-axis on the left; the logarithm comes close to the $y$-axis from below. The exponential grows fast on the right, and the logarithm grows slowly. To reach the value 10, the logarithm needs $x = e^{10} \approx 22\,026$.

::: figure fig:twf-exp-log {fig=s24-twf-exp-log width=0.6}
The graphs of $y = e^x$ and $y = \ln x$ are mirror images in the dashed line $y = x$. The points $(0, 1)$ and $(1, 0)$ correspond, and so do $(1, e)$ and $(e, 1)$.
:::

Neither function is even or odd. The logarithm fails because its domain is not symmetric about 0. The exponential fails because $e^{-1} \approx 0.368$ is neither $e^1$ nor $-e^1$.

::: example ex:twf-exp-fast (The exponential beats the cube)
Compare $e^x$ and $x^3$. At $x = 2$ we get $e^2 \approx 7.39 < 8$, and at $x = 4$ we get $e^4 \approx 54.6 < 64$. But at $x = 5$ we get $e^5 \approx 148.4 > 125$, and at $x = 10$ we get $e^{10} \approx 22\,026 > 1000$. From $x = 5$ on, the exponential stays ahead. N1 Calculus proves that $e^x$ eventually overtakes every power of $x$, however high. Chapter 8 of this book shows it with tables.
:::

## Growth with a ceiling

A rumour spreads in a school of 1000 students. At the start one student knows it. Each day, each student who knows the rumour tells it to others. At first the number of students who know it grows like an exponential, since each new listener becomes a new teller. But the school has only 1000 students. Late in the story most of the people that a teller meets know the rumour already, and the growth slows down. The number of students who know the rumour cannot pass 1000.

No power, exponential or logarithm behaves like this. We need a function that grows like $e^x$ at first and then levels off below a ceiling.

::: definition def:twf-logistic (The logistic function)
The **logistic function** is
$$ L(x) = \frac{1}{1 + e^{-x}}. $$
:::

For every $x$ the denominator $1 + e^{-x}$ is larger than 1, so $L(x)$ is defined and lies between 0 and 1. At $x = 0$ we get $L(0) = \frac{1}{1 + 1} = \frac{1}{2}$. Some values:

| $x$ | $-4$ | $-2$ | $-1$ | 0 | 1 | 2 | 4 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $L(x)$ | $0.0180$ | $0.1192$ | $0.2689$ | $0.5$ | $0.7311$ | $0.8808$ | $0.9820$ |

As $x$ grows, $e^{-x}$ comes close to 0, so $L(x)$ comes close to $\frac{1}{1 + 0} = 1$. As $x$ goes far to the left, $e^{-x}$ grows without bound, so $L(x)$ comes close to 0. The lines $y = 0$ and $y = 1$ are horizontal asymptotes of the graph, in the sense of S17. As $x$ increases, $e^{-x}$ decreases, the denominator decreases, and the fraction increases. So $L$ increases on the whole number line.

::: proposition prop:twf-logistic (Symmetry of the logistic function)
For every real $x$, $L(-x) = 1 - L(x)$. So the graph of $L$ goes to itself under the half turn about the point $(0, \frac{1}{2})$.
:::

::: proof
Multiply the numerator and the denominator of $L(-x) = \frac{1}{1 + e^{x}}$ by $e^{-x}$:
$$ L(-x) = \frac{e^{-x}}{e^{-x} + 1} = \frac{(1 + e^{-x}) - 1}{1 + e^{-x}} = 1 - \frac{1}{1 + e^{-x}} = 1 - L(x). $$
The half turn about $(0, \frac{1}{2})$ maps the point $(x, y)$ to $(-x, 1 - y)$. If $y = L(x)$, then $1 - y = L(-x)$ by the identity, so the image point lies on the graph again.
:::

So the logistic function is not even and not odd, but it has a symmetry of its own: its graph looks the same after a half turn about its middle point. @fig:twf-logistic shows the S shape. For $x$ far below 0 the term $e^{-x}$ is much larger than 1, so $L(x) = \frac{1}{1 + e^{-x}}$ is close to $\frac{1}{e^{-x}} = e^x$. On the far left the logistic curve and the exponential curve almost agree. The ceiling takes over near $x = 0$.

::: figure fig:twf-logistic {fig=s24-twf-logistic width=0.85}
The logistic function $L(x) = \frac{1}{1 + e^{-x}}$ lies between its asymptotes $y = 0$ and $y = 1$, and passes through $(0, \frac{1}{2})$. The thin curve $y = e^x$ follows it on the left and leaves it near $x = -1$.
:::

::: example ex:twf-rumour (The rumour)
A model for the rumour is
$$ N(t) = \frac{1000}{1 + 999 e^{-t}}, $$
where $N(t)$ is the number of students who know the rumour after $t$ days. At the start $N(0) = \frac{1000}{1000} = 1$. Some values, rounded:

| $t$ (days) | 0 | 2 | 4 | 6 | 8 | 10 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $N(t)$ | 1 | 7.3 | 51.8 | 287.7 | 749.0 | 956.6 | 993.9 |
| $e^t$ | 1 | 7.4 | 54.6 | 403.4 | 2981 | 22026 | 162755 |

For the first four days $N(t)$ and $e^t$ are close. After that the exponential runs away, and $N(t)$ levels off below 1000. Half the school knows the rumour when $999 e^{-t} = 1$, that is, at $t = \ln 999 \approx 6.9$ days. Chapter 2 shows that $N(t) = 1000\,L(t - \ln 999)$: the graph of $N$ is the graph of $L$ shifted to the right by $\ln 999$ and stretched upward by the factor 1000.
:::

Logistic curves describe many processes that grow and then stop: a population of animals on an island with limited food, the sales of a new phone, the spread of an illness in a town. The ceiling is called the carrying capacity in biology. In each case, the early growth looks exponential, and a forecast made with an exponential overshoots.

::: pitfall pit:twf-never-reaches (The ceiling is never reached)
$L(x) < 1$ for every $x$, since the denominator $1 + e^{-x}$ is always larger than 1. So "the logistic function reaches 1 at $x = 10$" is false, even though $L(10) \approx 0.99995$. In the model of the rumour, $N(t)$ comes close to 1000 but never equals it. A real school is different: after some days every student knows. The model describes the trend, not the last student.
:::

::: check chk:twf-exp-log
1. Solve $e^x = 5$ and $\ln x = -2$. Mark the two answers on the graphs of @fig:twf-exp-log.
2. Compute $L(3)$ and $L(-3)$ to four decimal places, and check that they add up to 1.
3. Show that $L(x) = \frac{e^x}{e^x + 1}$.
4. In the model of the rumour, after how many days do 900 students know it?
:::
