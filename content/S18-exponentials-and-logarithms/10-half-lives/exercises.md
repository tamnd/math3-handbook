---
title: Exercises
---

::: exercise exr:hlf-compute {level=1}
Find the doubling time or the half-life of each model, with $t$ in hours.
1. $Q(t) = 4 \cdot 1.2^t$
2. $Q(t) = 1.07^t$
3. $Q(t) = 2 \cdot 3^t$
4. $Q(t) = 900 \cdot 0.95^t$
5. $Q(t) = 100 \cdot 0.5^{t/3}$
6. $Q(t) = 20\,e^{-0.1t}$
:::

::: exercise exr:hlf-table {level=1}
A sample of 640 g of a radioactive substance has the half-life 3 days. Make a table of the mass after 0, 3, 6, 9, 12 and 15 days. After how many days is less than 1 g left?
:::

::: exercise exr:hlf-forms {level=1}
Write $Q(t) = 5 \cdot 1.26^t$ in the form $a \cdot 2^{t/T}$, and $R(t) = 80 \cdot 0.8^t$ in the form $a \left(\frac12\right)^{t/H}$.
:::

::: exercise exr:hlf-mental {level=1}
Use the rule of 70 to estimate the doubling time at 1 %, 3.5 %, 7 % and 35 % a year. Compute the exact values, and say where the rule is good.
:::

::: exercise exr:hlf-carbon-quick {level=1}
Without a calculator, find the age of samples that keep $\frac12$, $\frac18$ and $\frac{1}{16}$ of their carbon-14. What fraction is left after 11 460 years?
:::

::: exercise exr:hlf-caffeine {level=1}
Use the opening of the chapter, with the half-life 5 hours for caffeine.
1. When is 1 mg of the first cup left?
2. You drink a second cup of 100 mg at 13:00. How much caffeine is in your body at 23:00?
:::

::: exercise exr:hlf-radon {level=1}
Radon-222 has the half-life 3.82 days. What percent of it decays in one day?
:::

::: exercise exr:hlf-two-doses {level=2}
A patient has 120 mg of a medicine in the blood 1 hour after a dose, and 45 mg after 4 hours. Suppose that the decay is exponential. Find the half-life and the size of the dose at the time 0.
:::

::: exercise exr:hlf-factor-k {level=2}
Let $T$ be the doubling time of a model. Prove that the time to grow by the factor $k > 1$ is $T \log_2 k$. Find the time to triple at 6 % a year.
:::

::: exercise exr:hlf-transistors {level=2}
The first microprocessor, in 1971, had about 2300 transistors. A large chip of 2021 had about 57 000 million. Suppose that the growth was exponential. Find the doubling time.
:::

::: exercise exr:hlf-any-interval {level=2}
A patient takes a dose $D$ of a medicine every $\tau$ hours. In $\tau$ hours the amount falls to the fraction $q = \left(\frac12\right)^{\tau/H}$, where $H$ is the half-life. Prove that directly after the $n$th dose the amount is $D\,(1 + q + \cdots + q^{n-1}) = D \, \frac{1 - q^n}{1 - q}$, and that it stays below $\frac{D}{1 - q}$. Find this level for $D = 100$ mg, $H = 6$ hours and $\tau = 8$ hours.
:::

::: exercise exr:hlf-continuous {level=2}
A population grows as $P(t) = P_0 \, e^{0.02t}$, with $t$ in years. Find its doubling time exactly, and compare it with the rule of 70 for 2 %.
:::

::: exercise exr:hlf-cloth {level=2}
A piece of cloth keeps 92 % of the carbon-14 of new linen. Find its age. If the measurement has an error of 1 % in either direction, between which ages is the true age?
:::

::: exercise exr:hlf-fit {level=2}
A culture has 1200, 1900, 3100, 4800, 7900 and 12 500 cells at the hours 0 to 5. Draw the points $(t, \log N)$. Draw a trend line, find a model $N(t) = a \cdot b^t$ and the doubling time.
:::

::: exercise exr:hlf-half-from-slope {level=2}
On a semi-log graph, the line of a decaying quantity passes through the values 800 at $t = 2$ and 50 at $t = 14$. Find the half-life without a formula, by counting halvings. Then find the model.
:::

::: exercise exr:hlf-seventy-two {level=3}
Prove that the doubling time $T$ at $p$ % differs from $\frac{72}{p}$ by less than $\ln 2$ when $p \ge 4$. For which $p$ does the estimate $\frac{69.3}{p} + 0.35$ lie between the bounds of @thm:hlf-seventy-bounds?
:::

::: exercise exr:hlf-uranium {level=3}
Natural uranium today has 0.72 atoms of uranium-235 for each 100 atoms of uranium-238. Their half-lives are 704 million years and 4470 million years. When was the ratio 3 atoms for each 100? (At that time, natural nuclear reactors worked in the rocks of Oklo, in Gabon.)
:::

::: exercise exr:hlf-not-converse {level=3}
Cells divide all at the same moment, once an hour, at the whole hours. So the number is $Q(t) = 2^n$ for $n \le t < n + 1$, with $n$ a whole number. Show that $Q(t + 1) = 2\,Q(t)$ for every real $t$, but that $Q$ is not an exponential model. Which part of @thm:hlf-doubling is not true in reverse?
:::

## Talk about it

1. A friend says: "The half-life is 8 days, so after 16 days the sample is safe." What is wrong, and what would you ask before you agree that a sample is safe?
2. Why do bankers prefer the rule of 72, while physicists use $\ln 2 \approx 0.693$?
3. Carbon dating needs the fraction of carbon-14 in the air of the past. How do the rings of trees help, and what happens to the method for samples from after 1950, when tests of nuclear weapons put carbon-14 into the air?
4. Project: repeat the dice experiment of @ex:hlf-dice with coins (take away the heads) or with sweets that have a letter on one side. Draw your counts on semi-log paper, fit a line, and compare the half-life with the theory.
