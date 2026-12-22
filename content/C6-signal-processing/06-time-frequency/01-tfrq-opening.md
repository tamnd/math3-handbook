---
title: Two whistles
---

Let $f$ be a real signal and let $r(t) = f(-t)$ be the same signal backwards. A change of variable gives
$$ \hat r(\xi) = \int_{\mathbb{R}} f(-t) \, e^{-2\pi i t \xi} \, dt = \hat f(-\xi) = \overline{\hat f(\xi)} , $$ {#eq:tfrq-reversal}
where the last step holds since $f$ is real. So $|\hat r| = |\hat f|$. A real signal and its reversal have the same energy at each frequency, and only the phases differ.

For a record $x[0], \dots, x[N-1]$ of real numbers the same holds. The reversed record $y[n] = x[N - 1 - n]$ has the discrete transform $Y[k] = e^{2\pi i k/N} \, \overline{X[k]}$, by the change of variable $n \to N - 1 - n$. The block signal $(3, 5, 4, 8, 13, 11, 7, 5)$ and its reversal $(5, 7, 11, 13, 8, 4, 5, 3)$ have the same eight moduli.

The transform loses nothing: it has an inverse. But it stores the times of the notes in the phases of all its values together, where we cannot read them. To see the times we cut.

::: example ex:tfrq-pieces (Cutting the whistle)
Sample the rising whistle $\cos\big(2\pi (500 t + 500 t^2)\big)$ of @fig:tfrq-whistles $8000$ times a second. Take pieces of $256$ samples, or $32$ ms. The transform of a piece has a value for each multiple of $\frac{8000}{256} = 31.25$ Hz. With the Hann window (@def:fftp-window) on each piece, the largest modulus is at these frequencies:

| Middle of the piece | Rising whistle | Falling whistle |
| --- | --- | --- |
| $0.266$ s | $781.25$ Hz | $1218.75$ Hz |
| $0.516$ s | $1031.25$ Hz | $968.75$ Hz |
| $0.766$ s | $1281.25$ Hz | $718.75$ Hz |

The phase of the rising whistle has the derivative $2\pi (500 + 1000 t)$, so its frequency at the time $0.266$ s is $766$ Hz. The table is right up to one step of $31.25$ Hz.
:::

How long should a piece be? In a piece of $L$ seconds the frequency of this whistle moves by $1000 L$ Hz, so a long piece mixes many notes. But a piece of $L$ seconds cannot tell apart frequencies that are much closer than $\frac1L$ Hz, so a short piece blurs each note. The two effects balance for $1000 L = \frac1L$, that is $L = 0.0316$ s, or $253$ samples. The next section replaces this estimate by an exact statement.

::: check chk:tfrq-opening
1. Let $r(t) = f(-t)$ for a complex signal $f$. Is $|\hat r| = |\hat f|$ still true?
2. A record is made of two halves $u$ and $v$. How do the transforms of $(u, v)$ and $(v, u)$, both of length $N$, differ?
3. A whistle rises by $4000$ Hz in one second. Which length of the pieces balances the two effects?
:::
