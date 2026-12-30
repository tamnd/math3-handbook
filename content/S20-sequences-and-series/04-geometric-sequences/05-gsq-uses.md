---
title: "Paper, music and money"
---

Geometric sequences appear whenever each step multiplies by the same number. Here are three examples.

## Paper sizes

Fold a sheet of A4 paper in half across its long side, and you get A5. Fold that in half, and you get A6. All sheets of the A series have the same shape, and only one shape of rectangle allows this.

::: proposition prop:gsq-paper (Half a sheet with the same shape)
Let a rectangle have the short side $w$ and the long side $l$. Cut it in half across the long side. The two halves have the same shape as the whole rectangle exactly when $\frac{l}{w} = \sqrt2$.
:::

::: proof
Each half has the sides $w$ and $\frac{l}{2}$. If $\frac{l}{2} > w$, the long side of the half is $\frac{l}{2}$, and its ratio $\frac{l/2}{w} = \frac{l}{2w}$ is less than $\frac{l}{w}$. So the shapes differ. Otherwise the long side of the half is $w$, and the shapes agree exactly when $\frac{w}{l/2} = \frac{l}{w}$, that is, when $l^2 = 2w^2$. This means $\frac{l}{w} = \sqrt2$. In this case $\frac{l}{2} = \frac{w}{\sqrt2} < w$, as we assumed.
:::

In the A series, the sheet A0 has an area of $1 \text{ m}^2$ and sides in the ratio $\sqrt2$ [@kuhn2025]. Each next size is half of the one before it, as @fig:gsq-paper shows.

::: figure fig:gsq-paper {fig=s20-gsq-paper width=0.5}
A sheet of A0 cut into A1, A2, A3, A4, A5 and A6. Each cut halves the sheet across its long side, and each piece has the same shape as A0.
:::

::: example ex:gsq-paper (The sides of A4)
Compute the sides of A0 and A4.

For A0, $w \cdot l = 1$ and $l = \sqrt2 \, w$, so $\sqrt2 \, w^2 = 1$ and $w = 2^{-1/4} \approx 0.841$ m, $l = 2^{1/4} \approx 1.189$ m. The long side of each size is the short side of the size before it, so the short sides of A0, A1, A2, $\dots$ form a geometric sequence with ratio $\frac{1}{\sqrt2}$. Four steps down, the short side of A4 is $2^{-1/4} \cdot \left(\frac{1}{\sqrt2}\right)^4 = 2^{-9/4} \approx 0.2102$ m and the long side is $2^{-7/4} \approx 0.2973$ m. In whole millimetres, A0 is 841 by 1189 and A4 is 210 by 297, the sizes of the standard [@kuhn2025].
:::

## A scale with equal steps

A note that sounds an octave higher than another note has twice its frequency. A scale with equal steps splits the octave into 12 steps, the semitones, and each step multiplies the frequency by the same factor $r$. Twelve steps double the frequency, so $r^{12} = 2$ and
$$ r = 2^{1/12} \approx 1.0595. $$
The 13 frequencies from a note $f$ to its octave $2f$ form a geometric sequence: in the language of @prop:gsq-insert, the notes between are the 11 geometric means of $f$ and $2f$.

::: example ex:gsq-scale (Thirteen notes)
Suppose a string sounds at 220 Hz. Find the frequencies of the 13 notes from it to its octave, and compare the 8th note with $\frac32 \cdot 220$.

The note $k$ steps up has the frequency $220 \cdot 2^{k/12}$ Hz, for $k = 0, 1, \dots, 12$: 220, 233.1, 246.9, and so on up to 440. The 8th note, 7 steps up, has $220 \cdot 2^{7/12} \approx 329.6$ Hz. The ratio $\frac32$ would give 330 Hz. The two are close, but not equal, because $2^{7/12}$ is not a fraction: $2^{7/12} = \frac{p}{q}$ would give $2^7 q^{12} = p^{12}$, and this is false. The number of factors 2 in $p^{12}$ is a multiple of 12, but in $2^7 q^{12}$ it is 7 more than a multiple of 12.
:::

@fig:gsq-scale shows the 13 frequencies. The gaps grow, because each is a fixed percent of a larger number.

::: figure fig:gsq-scale {fig=s20-gsq-scale width=0.85}
The 13 frequencies $220 \cdot 2^{k/12}$ for $k = 0$ to 12, as dots over a line from 200 Hz to 450 Hz. The gaps grow from 13.1 Hz to 24.7 Hz. The mark at 330 Hz is $\frac32 \cdot 220$, a little to the right of the dot for $k = 7$.
:::

## Savings: simple and compound interest

Lan and Minh each put 1000 in a savings account at 5 % a year. Lan gets [[simple-interest|simple interest]]: each year adds 5 % of the first 1000, that is, 50. Minh gets [[compound-interest|compound interest]]: each year adds 5 % of what is in the account, so it multiplies the amount by 1.05.

After $n$ years Lan has $L_n = 1000 + 50n$ and Minh has $M_n = 1000 \cdot 1.05^n$. Lan's amounts form an arithmetic sequence with common difference 50, and Minh's a geometric sequence with ratio 1.05. The table and @fig:gsq-interest compare them.

| years | 0 | 10 | 20 | 30 |
|---|---|---|---|---|
| Lan | 1000 | 1500 | 2000 | 2500 |
| Minh | 1000 | 1628.89 | 2653.30 | 4321.94 |

::: figure fig:gsq-interest {fig=s20-gsq-interest width=0.62}
The amounts of Lan (hollow dots, simple interest) and Minh (filled dots, compound interest) every 5 years for 30 years. Lan's dots lie on a line. Minh's dots bend upwards and pull away.
:::

After one year both have 1050. After that Minh is always ahead. For $n \ge 2$, @prop:dbl-bernoulli gives $1.05^{n-1} \ge 1 + 0.05(n - 1)$. Multiply by 1.05: $1.05^n \ge 1 + 0.05n + 0.0025(n - 1) > 1 + 0.05n$. So $M_n > L_n$. The gap grows: after 30 years Minh has 1821.94 more than Lan. This is the race between steps and factors from @sec:gsq-ratio-sign, with real money.

::: example ex:gsq-double (When does the money double?)
How many years does Minh need to double the money? And Lan?

Minh needs $1.05^n \ge 2$, that is, $n \ge \frac{\log 2}{\log 1.05} \approx 14.2$. So Minh has more than 2000 after 15 years. Lan needs $1000 + 50n \ge 2000$, that is, $n \ge 20$.
:::

::: check chk:gsq-uses
1. What is the area of a sheet of A3 paper? What are its sides in whole millimetres?
2. In the scale with equal steps, how many semitones up is the note with about $1.26$ times the frequency? Use $2^{1/3} \approx 1.26$.
3. A town has 50 000 people, and the number grows by 2 % each year. Write the number after $n$ years. Is it an arithmetic or a geometric sequence?
4. In the example of Lan and Minh, how much does each have after 40 years?
:::
