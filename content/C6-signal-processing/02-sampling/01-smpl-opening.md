---
title: The wrong tone
---

A program plays a tone of 7000 Hz, and a cheap recorder writes down 8000 numbers per second. When you play the numbers back, you hear 1000 Hz. The recorder has no fault. The numbers that it wrote are the correct numbers for 1000 Hz too.

You can check this by hand. A sample of the tone is $\cos(2\pi \cdot 7000 \cdot \frac{n}{8000})$ for an integer $n$. Since $7000 = 8000 - 1000$, the angle is $2\pi n - 2\pi \cdot 1000 \cdot \frac{n}{8000}$. The cosine does not see the $2\pi n$, and it does not see the sign. So the sample equals $\cos(2\pi \cdot 1000 \cdot \frac{n}{8000})$, for every $n$.

## Folding

In this chapter $F > 0$ is the sampling rate, that is, how many samples we take per second. The samples of a function $f$ of the time $t$ are the numbers $x[n] = f(\frac nF)$ for $n \in \mathbb{Z}$. The argument for 7000 Hz works for every multiple of the rate.

::: proposition prop:smpl-folding (Folding of a tone)
Let $F > 0$ and let $\nu$ be a real number. Put $r = \nu - F \lfloor \nu/F \rfloor$, so $0 \le r < F$. Let $\nu_0 = r$ and $s = 1$ if $r \le \frac F2$, and let $\nu_0 = F - r$ and $s = -1$ if $r > \frac F2$.

1. For all integers $j$ and $n$, $\cos(2\pi \nu \frac nF) = \cos(2\pi |\nu - jF| \frac nF)$.
2. Exactly one number in $[0, \frac F2]$ has the form $|\nu - jF|$ with an integer $j$. It is $\nu_0$.
3. For every integer $n$, $\sin(2\pi \nu \frac nF) = s \sin(2\pi \nu_0 \frac nF)$. If $\nu_0$ is $0$ or $\frac F2$, all these numbers are $0$.
4. Two different frequencies in $[0, \frac F2]$ have cosines with different samples.
:::

The proof of part 1 is the computation above. Part 2 says where the points $jF$ cut the line: each real number has a nearest one, and its distance to it is at most $\frac F2$. @exr:smpl-folding asks you for the details. At the edge there are two nearest points. For $\nu = \frac F2$ both $j = 0$ and $j = 1$ give the value $\frac F2$, but the value itself is still unique.

The frequency $\frac F2$ is the **folding frequency** of the rate $F$. The name comes from the graph in @fig:smpl-folding. Mark the frequencies on a strip of paper, and fold the strip at $\frac F2$, at $F$, at $\frac{3F}{2}$ and so on. Then all the frequencies with the same samples lie on top of each other.

::: algorithm alg:smpl-fold (Folded frequency)
1. input: a frequency $\nu$ and a rate $F > 0$.
2. Compute the rest $r = \nu - F\lfloor \nu/F \rfloor$.
3. If $r > \frac F2$, return the frequency $F - r$ and the sign $-1$.
4. output: otherwise the frequency $r$ and the sign $1$.
:::

```go file=examples/C6/sampling/fold.go region=fold
r := nu - F*math.Floor(nu/F) // 0 <= r < F
if r > F/2 {
    return F - r, -1
}
return r, 1
```

::: example ex:smpl-chord (A chord with one tone too high)
A chord has the frequencies $2000$, $3000$ and $4500$ Hz, in the ratio $4 : 6 : 9$. We sample it at $F = 8000$. The first two tones are below $4000$ Hz and stay as they are. For the third one $r = 4500 > 4000$, so $\nu_0 = 8000 - 4500 = 3500$. You hear $2000$, $3000$ and $3500$ Hz, in the ratio $4 : 6 : 7$. The new tone was in no instrument, and it does not even fit the chord.

If the third tone is $\sin(2\pi \cdot 4500\, t)$, its samples are those of $-\sin(2\pi \cdot 3500\, t)$. The ear does not notice the sign. A program that adds or compares signals does.
:::

The effect has the name [[aliasing]]: one list of samples has several frequencies behind it, and each is an alias of the others.

::: pitfall pit:smpl-too-late
No computation on the samples can undo folding. The lists for $7000$ Hz and for $1000$ Hz are equal, so every program gives the same answer for both. Whatever is done against aliasing must be done before the samples are taken (@sec:smpl-space).
:::

## A wheel in a film

A film takes $24$ pictures per second. A wheel with one white mark makes $23$ turns per second. Between two pictures the mark moves forward by $\frac{23}{24}$ of a turn. On the screen that looks the same as a move backward by $\frac{1}{24}$ of a turn. So the wheel seems to turn backward, once per second.

A turning mark has a direction, and a cosine has none. We describe the mark by $e^{2\pi i \nu t}$, where a positive $\nu$ means one direction and a negative $\nu$ the other. The samples of $e^{2\pi i \nu t}$ at the rate $F$ are those of $e^{2\pi i (\nu - jF)t}$ for every integer $j$. Now exactly one value $\nu - jF$ lies in $(-\frac F2, \frac F2]$, and its sign is the direction that you see. The sign $s$ in @prop:smpl-folding is the trace of this direction in a sine.

A wheel with $8$ equal spokes looks the same after each eighth of a turn. So the picture repeats $8$ times per turn. At $2.9$ turns per second the pattern has the frequency $23.2$, and $23.2 - 24 = -0.8$. You see the wheel turn backward at $\frac{0.8}{8} = 0.1$ turns per second.

::: check chk:smpl-opening
1. Which frequencies between $0$ and $30$ kHz sound as $1$ kHz when the rate is $8$ kHz?
2. The tone $\sin(2\pi \cdot 12000\, t)$ is sampled at $8000$ samples per second. What are the samples?
3. A film with $24$ pictures per second shows a wheel with one mark that makes $49$ turns per second. What do you see?
:::
