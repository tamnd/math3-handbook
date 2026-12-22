---
title: Smoothing a noisy record
---

This section fixes the word *signal*, looks at the three smoothers of the opening, and finds the two properties that they share.

## Signals in discrete time

::: definition def:ltis-signal (Signals in discrete time)
A [signal]{.idx} in discrete time is a function $x \colon \mathbb{Z} \to \mathbb{C}$. We write its values with square brackets, $x[n]$, and call $n$ the time and $x[n]$ a sample. A signal is [finite]{.idx} if only finitely many samples are not $0$. The [energy]{.idx} of $x$ is $\sum_n \lvert x[n] \rvert^2$, a number or $\infty$. For $1 \le p < \infty$,
$$ \ell^p = \Big\{ x : \sum_{n \in \mathbb{Z}} \lvert x[n] \rvert^p < \infty \Big\}, \qquad \lVert x \rVert_p = \Big( \sum_{n \in \mathbb{Z}} \lvert x[n] \rvert^p \Big)^{1/p} , $$
and $\ell^\infty$ is the space of the bounded signals with $\lVert x \rVert_\infty = \sup_n \lvert x[n] \rvert$. The shift $S$ delays a signal by one step: $(Sx)[n] = x[n-1]$.
:::

In this book $\ell^p$ means $\ell^p(\mathbb{Z})$ with complex values, unless a chapter says otherwise. It is the space $L^p$ of the counting measure on $\mathbb{Z}$. So Hölder's and Minkowski's inequalities hold, and $\ell^p$ is a [[banach-space]]. The signals of finite energy are those in $\ell^2$, a Hilbert space with $\langle x, y \rangle = \sum_n \overline{x[n]}\, y[n]$. A signal in $\ell^p$ is in $\ell^r$ for every $r \ge p$, because its samples tend to $0$.

A sum over all $n \in \mathbb{Z}$ without further words is a sum that converges absolutely, so the order of its terms does not matter. When we use another kind of sum, we say so. Negative times are only a matter of the origin. A record that starts at the time $0$ becomes a signal on $\mathbb{Z}$ when we put $x[n] = 0$ for $n < 0$.

A record from an experiment is real. We allow complex values because the signal $e^{i\omega n} = \cos \omega n + i \sin \omega n$ is easier to handle than its two parts.

## A tone goes in, the same tone comes out

Let us write the three smoothers side by side:
$$ y[n] = \frac{x[n-1] + x[n] + x[n+1]}{3}, \qquad y[n] = \frac{x[n-1] + 2 x[n] + x[n+1]}{4}, \qquad y[n] = 0.9\, y[n-1] + 0.1\, x[n] . $$ {#eq:ltis-three}
The third line gives $y[n]$ only when $y[n-1]$ is known. For a record that starts at the time $0$ we start from rest, with $y[n] = 0$ for $n < 0$, and compute $y[0], y[1], y[2], \dots$ in turn.

Put the tone $x[n] = e^{i\omega n}$ into the second smoother. Here $\omega$ is the frequency in radians per sample. Because $x[n-1] = e^{-i\omega} x[n]$ and $x[n+1] = e^{i\omega} x[n]$,
$$ y[n] = \Big( \frac14 e^{-i\omega} + \frac12 + \frac14 e^{i\omega} \Big) e^{i\omega n} = \frac{1 + \cos \omega}{2}\, e^{i\omega n} = \cos^2\!\Big( \frac{\omega}{2} \Big)\, e^{i\omega n} . $$ {#eq:ltis-cos-squared}
The output is the same tone, multiplied by a number that does not depend on $n$. A slow tone, with $\omega$ near $0$, passes almost unchanged. The fastest tone has $\omega = \pi$ and is $1, -1, 1, -1, \dots$. The smoother removes it.

The average of three neighbors does the same with the number $\frac13(1 + 2\cos\omega)$. At $\omega = \pi$ this is $-\frac13$. So the plain average lets a third of the fastest tone pass, with the opposite sign, and it removes the tone with $\cos \omega = -\frac12$ instead.

For the recursion we look for an output of the form $y[n] = c\, e^{i\omega n}$. The equation asks for $c = 0.9\, c\, e^{-i\omega} + 0.1$, so
$$ c = \frac{0.1}{1 - 0.9\, e^{-i\omega}} . $$ {#eq:ltis-recursion-factor}
This number is $1$ at $\omega = 0$ and $\frac{0.1}{1.9} = \frac{1}{19}$ at $\omega = \pi$. In between it is not real. The size $\lvert c \rvert$ says how large the tone comes out, and the angle of $c$ says how late.

::: example ex:ltis-smoothers (Three smoothers on one record)
The record of @fig:ltis-smoothers is $x[n] = \cos \frac{2\pi n}{100} + w[n]$. The $w[n]$ are independent normal random numbers with mean $0$ and standard deviation $0.4$. We compare the outputs with the cosine over the 300 samples $100 \le n < 400$. The root mean square error of the record is $0.386$. The average of three neighbors reduces it to $0.217$, and the weights $\frac14, \frac12, \frac14$ to $0.229$. The recursion gives $0.350$, which looks poor. But most of this error is delay: against the cosine moved by 8 samples the error is $0.128$, the smallest of the three.

The tone of the signal has $\omega = \frac{2\pi}{100}$. There @eq:ltis-recursion-factor has the size $0.859$ and the angle $-0.507$. So the output lags by $0.507/\omega = 8.07$ samples, and its height falls to $86$ percent. Section 1.6 returns to this delay.
:::

## The two shared properties

The three smoothers are maps from signals to signals. Each of them has the following two properties.

::: definition def:ltis-lti (Linear time-invariant system)
Let $V$ be a vector space of signals with $S(V) = V$. A [system]{.idx} on $V$ is a map $T$ from $V$ to the signals. A **linear time-invariant system** is a linear map $T$ with
$$ T(Sx) = S(Tx) \qquad \text{for all } x \in V . $$
:::

Linear means $T(ax + by) = a\,Tx + b\,Ty$: we may split an input into parts and add the outputs. Time-invariant means that a delay of the input by one step delays the output by one step and changes nothing else. By repetition, and because $S$ is invertible on $V$, the same holds for a move by any number of steps in either direction. We write LTI for *linear time-invariant*.

The first two smoothers are LTI on the space of all signals. The recursion is LTI on the space $V$ of the signals that are $0$ before some time, where the time may depend on the signal. For such an input the start from rest gives exactly one output, and this output depends linearly on $x$. If the input comes one step later, the whole computation runs one step later.

Two small changes destroy the properties. The system $y[n] = x[n]^2$ is time-invariant but not linear. The system $y[n] = x[2n]$ keeps every second sample. It is linear, but it is not time-invariant: for $x = Sz$ it gives $z[2n - 1]$, while the delayed output is $z[2n - 2]$. The first exercises give more cases.

Why does a tone keep its frequency? The tone $e_\omega[n] = e^{i\omega n}$ satisfies $S e_\omega = e^{-i\omega} e_\omega$, so it is an [[eigenvector]] of the shift. An LTI system $T$ whose space contains $e_\omega$ then has $S(Te_\omega) = T(Se_\omega) = e^{-i\omega}\, Te_\omega$. So $y = Te_\omega$ satisfies $y[n-1] = e^{-i\omega} y[n]$ for all $n$, that is, $y[n] = y[0]\, e^{i\omega n}$. The two properties of @def:ltis-lti are enough for this. Section 1.5 computes the number $y[0]$ for each frequency.

::: check chk:ltis-opening
1. Put $x[n] = \cos \pi n$ into each of the three smoothers. What comes out?
2. For which tone $e^{i\omega n}$ with $0 \le \omega \le \pi$ is the output of the average of three neighbors $0$? How many samples does one period of this tone have?
3. Is $y[n] = n\, x[n]$ linear? Is it time-invariant?
:::
