---
title: Solutions
---

## Check yourself

::: answer chk:igs-formula
1. $a = 6$ and $r = \frac13$, so the sum is $\frac{6}{2/3} = 9$.
2. $a = 5$ and $r = -\frac14$, so the sum is $\frac{5}{5/4} = 4$.
3. No. The ratio is $-1.1$ and $|r| > 1$, so by @prop:igs-no-sum there is no sum.
4. $S = \frac32$ and $S - S_n = \frac32 \cdot \frac{1}{3^n} = \frac{1}{2 \cdot 3^{n-1}}$. This is less than $0.001$ when $3^{n-1} > 500$. Since $3^5 = 243$ and $3^6 = 729$, the first $n$ is 7.
:::

::: answer chk:igs-decimals
1. $0.\overline{7} = \frac79$ and $0.\overline{27} = \frac{27}{99} = \frac{3}{11}$.
2. $0.8\overline{3} = \frac{8}{10} + \frac{3/100}{9/10} = \frac{8}{10} + \frac{1}{30} = \frac{25}{30} = \frac56$.
3. $1.2\overline{9} = 1.2 + \frac{9/100}{9/10} = 1.2 + 0.1 = 1.3$.
:::

::: answer chk:igs-pictures
1. The catch-ups are $120$, $12$ and $1.2$ m, and so on, so the distance is $\frac{120}{0.9} = 133\frac13$ m and the time is $13\frac13$ s. Check: $10t = 120 + t$ gives $t = \frac{40}{3}$.
2. $\frac{(4 - 1)^3}{6} = \frac{27}{6} = 4.5$.
3. After two steps the area is $A_0\left(1 + 3 \cdot \frac19 + 12 \cdot \frac{1}{81}\right) = A_0\left(1 + \frac13 + \frac{4}{27}\right) = \frac{40}{27}A_0$.
:::

::: answer chk:igs-bounce
1. $3 + 2 \cdot \frac{1.8}{1 - 0.6} = 3 + 9 = 12$ m.
2. By @prop:igs-dose, after a dose the amounts approach $\frac{50}{0.3} \approx 166.7$ mg, and before a dose they approach $0.7 \cdot 166.7 \approx 116.7$ mg.
:::

::: answer chk:igs-money
1. $\frac{250}{0.04} = 6250$.
2. $P = 5000 \cdot 0.06 = 300$ a year.
3. $k = \frac{1}{0.25} = 4$, and the total is $4 \cdot 40\,000 = 160\,000$.
:::

## Exercises

::: solution exr:igs-sums
(a) $\frac{12}{2/3} = 18$. (b) $\frac{1}{4/3} = \frac34$. (c) $\frac{0.5}{0.9} = \frac59$. (d) The ratio is $-1.5$, so by @prop:igs-no-sum there is no sum.
:::

::: solution exr:igs-find-ratio
$\frac{6}{1 - r} = 10$ gives $r = 0.4$. The terms are $6$, $2.4$, $0.96$.
:::

::: solution exr:igs-decimals
(a) $\frac49$. (b) $\frac{36}{99} = \frac{4}{11}$. (c) $\frac{142857}{999999} = \frac17$, since $7 \cdot 142857 = 999999$. (d) $2 + \frac{1}{10} + \frac{5/100}{9/10} = 2 + \frac{1}{10} + \frac{1}{18} = 2 + \frac{7}{45} = \frac{97}{45}$.
:::

::: solution exr:igs-two-forms
$0.24\overline{9} = 0.24 + \frac{9/1000}{9/10} = 0.24 + 0.01 = 0.25$. Also $3.7 = 3.6\overline{9}$ and $0.006 = 0.005\overline{9}$.
:::

::: solution exr:igs-ball-short
The ball falls 1.8 m, then rises and falls $1.2, 0.8, \dots$ m. The distance is $1.8 + 2 \cdot \frac{1.2}{1/3} = 1.8 + 7.2 = 9$ m.
:::

::: solution exr:igs-perpetuity
$\frac{1200}{0.03} = 40\,000$ and $\frac{1200}{0.06} = 20\,000$. When the rate doubles, the value halves.
:::

::: solution exr:igs-dose
Here $D = 200$ and $f = 0.3$. By @prop:igs-dose, after a dose the amounts approach $\frac{200}{0.7} \approx 285.7$ mg, and before a dose they approach $0.3 \cdot 285.7 \approx 85.7$ mg.
:::

::: solution exr:igs-nested
The areas $1, \frac12, \frac14, \dots$ add to 2. The sides are $1, \frac{1}{\sqrt2}, \frac12, \dots$, so the perimeters add to $\frac{4}{1 - 1/\sqrt2} = \frac{4\sqrt2}{\sqrt2 - 1} = 4\sqrt2\left(\sqrt2 + 1\right) = 8 + 4\sqrt2 \approx 13.66$.
:::

::: solution exr:igs-odd-even
Both series have the ratio $r^2$, and $r^2 < 1$. So the sums are $\frac{1}{1 - r^2}$ and $\frac{r}{1 - r^2}$. They add to $\frac{1 + r}{(1 - r)(1 + r)} = \frac{1}{1 - r}$.
:::

::: solution exr:igs-which-x
The ratio is $2x$. By @thm:igs-sum and @prop:igs-no-sum there is a sum exactly when $|2x| < 1$, that is $-\frac12 < x < \frac12$, and it is $\frac{1}{1 - 2x}$. The sum 3 gives $1 - 2x = \frac13$, so $x = \frac13$, which lies in the range.
:::

::: solution exr:igs-achilles
The first catch-up is 75 m and takes $\frac{75}{8}$ s. In that time the brother walks $\frac{75}{16}$ m, so each catch-up is $\frac{1}{16}$ of the one before. The distance is $\frac{75}{15/16} = 80$ m, and the time is $\frac{80}{8} = 10$ s. Check: @ex:igs-race gives $\frac{75}{8 - 0.5} = 10$ s.
:::

::: solution exr:igs-ball-time
The heights after the fall are $0.8, 0.512, \dots$ m, so the distance is $1.25 + 2 \cdot \frac{0.8}{0.36} \approx 5.69$ m. The first fall takes $t_0 = \sqrt{2.5/9.8} \approx 0.505$ s, and the times shrink by $q = \sqrt{0.64} = 0.8$. The total time is $t_0\left(1 + \frac{1.6}{0.2}\right) = 9t_0 \approx 4.55$ s.
:::

::: solution exr:igs-growing
The payment at the end of period $k$ is $P(1 + g)^{k-1}$, with the present value $\frac{P}{1 + i}\left(\frac{1 + g}{1 + i}\right)^{k-1}$. The ratio $\frac{1 + g}{1 + i}$ lies between 0 and 1, so by @thm:igs-sum the sum is $\frac{P/(1 + i)}{1 - \frac{1 + g}{1 + i}} = \frac{P}{i - g}$. For the example, $\frac{3}{0.05} = 60$.
:::

::: solution exr:igs-later
At the end of year 9 the payments are a perpetuity worth $\frac{1000}{0.05} = 20\,000$. Nine years earlier this is worth $20\,000 \cdot 1.05^{-9} \approx 12\,892$.
:::

::: solution exr:igs-rounds
The total is $\frac{50\,000}{0.4} = 125\,000$. After $n$ rounds the spending is $125\,000\left(1 - 0.6^n\right)$, so we need $0.6^n \le 0.01$. Since $0.6^9 \approx 0.0101$ and $0.6^{10} \approx 0.0060$, it takes 10 rounds.
:::

::: solution exr:igs-holes
Step 1 cuts out $\frac14$. Step $k$ cuts a quarter out of each of $3^{k-1}$ triangles of area $\frac{1}{4^{k-1}}$, so it cuts out $\frac{3^{k-1}}{4^k}$. The total is $\frac{1/4}{1 - 3/4} = 1$. After $n$ steps the area left is $\left(\frac34\right)^n$, which gets smaller than every positive number, so no area is left.
:::

::: solution exr:igs-dice
Sara wins at her $k$-th roll if the first $2(k - 1)$ rolls are not 6 and her roll is a 6. This has the chance $\left(\frac56\right)^{2(k-1)}\frac16$. The sum is $\frac{1/6}{1 - 25/36} = \frac{6}{11}$.
:::

::: hint exr:igs-weighted
By @exr:gsm-weighted-sum the partial sums are $\frac{1 - (n + 1)r^n + nr^{n+1}}{(1 - r)^2}$. If $r = 0$, the series is $1 + 0 + 0 + \dots = 1$. If $r \ne 0$, write $\frac{1}{|r|} = 1 + h$ with $h > 0$. For $n \ge 2$ the binomial expansion gives $(1 + h)^n \ge \frac{n(n - 1)}{2}h^2$, so $n|r|^n \le \frac{2}{(n - 1)h^2}$.
:::

::: hint exr:igs-not-fraction
The decimal does not end, since it has an endless number of 1s. Suppose that from some place on, each digit is equal to the digit $k$ places later. Take a 1 after that place that is followed by more than $k$ zeros. Then use @prop:rep-repeat.
:::
