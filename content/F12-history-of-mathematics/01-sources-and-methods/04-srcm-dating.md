---
title: Dating
---

A source without a date tells you what someone knew, but not when. There are four ways to date a source, and a historian uses each one that the source allows: the text, the place, the script and the form, and the material.

## The text, the place and the form

**The text.** Some sources date themselves. A note of the scribe at the end, a *colophon*, can give a name and a year. Manuscript B of the Elements has such a note on its last leaf. One Stephen the clerk wrote it in the year of the world 6397, which is 888 CE [@heath1908, vol. I, pp. 47-48]. A king's name, an eclipse or a dated letter can also fix a year.

**The place.** A tablet that an excavation finds in a dated layer of a site gets a date from the layer. Many tablets have no such record. Plimpton 322 was dug up illegally in the 1920s, and George Plimpton bought it on the market [@robson2001, pp. 171-172]. Its place, the old city of Larsa, comes from a dealer's price list and from the form of its writing (p. 172).

**The script and the form.** Writing changes with time and place, and so do the habits of a profession. Robson dates Plimpton 322 in this way [@robson2001, p. 172].

1. The signs and the spelling of its headings match those of other tablets from Larsa.
2. Tables on tablets in landscape orientation, with the last heading MU.BI.IM, "its name", appear from 1822 BCE onwards.
3. Hammurabi of Babylon took Larsa in 1762 BCE.

So the tablet is from the sixty years or so before 1762 BCE. Each step is an argument from many other tablets, and a new find can move the date.

**The material.** Bark, parchment, papyrus and wood were once alive, and their carbon carries a clock. The rest of this section is about that clock.

## The radiocarbon clock

A plant takes carbon from the air while it grows, and a small part of that carbon is the radioactive isotope carbon-14. When the bark of a birch is formed, no new radiocarbon enters it, and the radiocarbon in it decays [@chivall2024, p. 2]. A laboratory measures how much is left and turns the measurement into an age.

The model is the exponential decay of @def:hlf-half-life. If the half-life is $h$ years, a fraction $F = 2^{-t/h}$ of the radiocarbon is left after $t$ years. The laboratories fix the details by a convention, which Stuiver and Polach set out in 1977 [@stuiver1977, p. 356]. It takes Libby's half-life of 5568 years, it assumes that the level of radiocarbon in the air was always the same, and it counts the years back from 1950. The measured ratio does not depend on the year of the measurement, because the sample and the modern standard lose their radiocarbon at the same rate (p. 356).

::: definition def:srcm-conventional-age (Conventional radiocarbon age) {lean="none: a convention of laboratories, defined through a measured ratio"}
Let $F$ be the ratio of the radiocarbon activity of a sample to the activity of the modern standard, measured and normalized as the conventions require. The **conventional radiocarbon age** of the sample is the number $t$ of years before 1950 with $F = 2^{-t/5568}$. It is written in years BP, "before present", where the present is 1950.
:::

::: proposition prop:srcm-radiocarbon-age (The radiocarbon age and its error) {lean="none: a formula of calculus with a first-order error"}
Let $\tau = 5568 / \ln 2$, the *mean life*. A sample with the fraction $F$ of the modern activity has the conventional age
$$ t = -\tau \ln F, \qquad \tau = 8033 \text{ years to the nearest year.} $$ {#eq:srcm-age}
If the measured fraction has a random error with mean 0 and standard deviation $\sigma_F$, then to first order the error of $t$ has mean 0 and standard deviation $\tau \sigma_F / F$.
:::

::: proof
Take the natural logarithm of $F = 2^{-t/5568}$. You get $\ln F = -(t/5568) \ln 2$, so $t = -(5568/\ln 2) \ln F = -\tau \ln F$. A computation gives $5568/\ln 2 = 8032.93$, so $\tau = 8033$ to the nearest year.

For the error, let $g(F) = -\tau \ln F$. By @thm:elem-log-derivative, $g'(F) = -\tau/F$. By @prop:linear-approximation, a measured value $F + e$ gives
$$ g(F + e) = g(F) - \frac{\tau}{F} e + e \, \varepsilon(e), \qquad \varepsilon(e) \to 0 \text{ as } e \to 0. $$
To first order we drop the last term. The error of the age is then $-(\tau/F) e$. By @prop:rvr-linear its mean is 0, and by @prop:rvr-var-linear its standard deviation is $(\tau/F) \sigma_F$.
:::

The words "to first order" matter. The error $e$ is small against $F$ in practice, and then the dropped term $e \, \varepsilon(e)$ is small against the term that we keep.

::: example ex:srcm-age-087 (A sample with 87 percent of the activity)
A laboratory measures $F = 0.87$. Then $t = -8032.93 \ln 0.87 = 1118.7$, so the conventional age is 1119 years BP. @fig:srcm-decay reads the same age off the curve. @exr:srcm-age-error finds its error for $\sigma_F = 0.0025$.
:::

::: figure fig:srcm-decay {fig=f12-srcm-decay width=0.8}
The fraction $F = 2^{-t/5568}$ of the modern activity against the conventional age $t$. The dashed lines read off $t = 1119$ years for $F = 0.87$, and the half-life $t = 5568$ years for $F = 1/2$.
:::

::: remark
The half-life that physicists measure today is about 5730 years, and Chivall et al. use this value when they explain the method [@chivall2024, p. 2]. Stuiver and Polach use 5730 for some quantities of geochemistry, but for chronology they recommend the conventional age with 5568 years [@stuiver1977, pp. 359 and 362-363]. With 5730 years in place of 5568, each age would grow by the factor $5730/5568 = 1.029$, and 1119 would become 1152. The convention does no harm, because a conventional age is a fixed function of the measured ratio. Calibration, at the end of this section, maps it to calendar years. The curve of calibration is made of conventional ages too, so it absorbs the error of the half-life together with the changes of the air.
:::

The program in examples/F12/sources computes @eq:srcm-age and its error. Here `LibbyHalfLife` is 5568, `f` is $F$ and `sf` is $\sigma_F$.

```go file=examples/F12/sources/radiocarbon.go region=age
tau := LibbyHalfLife / math.Ln2
t = -tau * math.Log(f)
st = tau * sf / f
```

## Several dates of one object

A laboratory gives each age with its standard deviation, as $1145 \pm 23$. When several samples of one object are dated, two questions follow. What is the best single age, and do the ages agree with one age at all?

Let $t_1, \dots, t_k$ be independent measurements of one quantity $\theta$, with $E(t_i) = \theta$ and standard deviations $\sigma_1, \dots, \sigma_k$. A *linear mean* is a sum $\sum c_i t_i$ with $\sum c_i = 1$. By @thm:rvr-linearity and @prop:rvr-linear, its mean is $\sum c_i \theta = \theta$, for every such choice of the $c_i$. So we compare the linear means by their variance.

::: definition def:srcm-weighted-mean (Inverse-variance weighted mean) {lean="none: a definition of statistics used for one worked example"}
Let $t_1, \dots, t_k$ have standard deviations $\sigma_1, \dots, \sigma_k$. Their *weights* are $w_i = 1/\sigma_i^2$, and $W = \sum w_i$. The **inverse-variance weighted mean** is
$$ \bar{t} = \frac{1}{W} \sum_{i=1}^{k} w_i t_i , $$
and the *statistic of agreement* is
$$ T = \sum_{i=1}^{k} w_i (t_i - \bar{t})^2 . $$ {#eq:srcm-T}
:::

A precise date has a large weight. Two dates with errors 20 and 40 years have weights in the ratio $4 : 1$, so the mean lies four times nearer the precise date, as @fig:srcm-weights shows.

::: figure fig:srcm-weights {fig=f12-srcm-weights width=0.8}
Two dates of one object, $1000 \pm 20$ and $1100 \pm 40$. The bars above the axis have the heights $w_i = 1/\sigma_i^2$. Below the axis are the intervals of one standard deviation, the weighted mean $1020 \pm 17.9$, and the plain mean 1050 as a hollow mark.
:::

::: proposition prop:srcm-weighted-mean (The weighted mean) {lean="none: a finite computation with variances, proved in the text"}
Let $t_1, \dots, t_k$ be independent, with $E(t_i) = \theta$ and standard deviations $\sigma_i > 0$.

1. Among all linear means $\sum c_i t_i$ with $\sum c_i = 1$, the weighted mean $\bar{t}$ has the least variance, and no other linear mean has the same variance.
2. The variance of $\bar{t}$ is $1/W$.
3. $T = \sum w_i t_i^2 - \left( \sum w_i t_i \right)^2 / W$.
:::

::: proof
Let $\sum c_i t_i$ be a linear mean. The terms $c_i t_i$ are independent, so @thm:rvr-independent, applied $k - 1$ times, and @prop:rvr-var-linear give
$$ \operatorname{Var}\Big(\sum c_i t_i\Big) = \sum c_i^2 \sigma_i^2 . $$
Write $c_i = w_i/W + d_i$. Since $\sum c_i = 1$ and $\sum w_i/W = 1$, the numbers $d_i$ have the sum 0. Expand the square and use $w_i \sigma_i^2 = 1$:
$$ \sum c_i^2 \sigma_i^2 = \sum \frac{w_i^2 \sigma_i^2}{W^2} + \frac{2}{W} \sum w_i \sigma_i^2 d_i + \sum d_i^2 \sigma_i^2 = \frac{1}{W} + \frac{2}{W} \sum d_i + \sum d_i^2 \sigma_i^2 . $$
The middle term is 0, so the variance is $1/W + \sum d_i^2 \sigma_i^2$. This is at least $1/W$, with equality exactly when every $d_i$ is 0, that is, when $c_i = w_i/W$ for each $i$. That linear mean is $\bar{t}$, which proves parts 1 and 2.

For part 3, expand the square in @eq:srcm-T and use $\sum w_i t_i = W \bar{t}$:
$$ T = \sum w_i t_i^2 - 2 \bar{t} \sum w_i t_i + \bar{t}^2 W = \sum w_i t_i^2 - W \bar{t}^2 = \sum w_i t_i^2 - \frac{\left( \sum w_i t_i \right)^2}{W} . $$
:::

So a weighted mean is reported as $\bar{t} \pm 1/\sqrt{W}$. The statistic $T$ is small when the dates lie near their mean, measured in units of their own errors.

How large may $T$ be before we doubt that the dates share one value? We state a fact of statistics without proof. Suppose that the $t_i$ are independent and normal, with one mean and the standard deviations $\sigma_i$. Then $T$ has the chi-squared law with $k - 1$ degrees of freedom. The manual of OxCal, the program of the Bakhshali report, gives our formulas for $\bar{t}$, $1/\sqrt{W}$ and $T$, and says that $T$ has this law [@bronkramsey2025]. For the law it refers to a paper of Ward and Wilson [@wardwilson1978], which we did not open. The school volume on statistics of this series treats the chi-squared law; this volume does not prove it.

The test then reads as follows. Let $c$ be the value that a variable with the chi-squared law of $k - 1$ degrees of freedom exceeds with probability 5 percent. If $T > c$, we reject a common value at the 5 percent level. Our program computes these values: 3.84 for one degree of freedom, 7.81 for three and 9.49 for four. The program also computes $\bar{t}$, $W$ and $T$ in one loop and one more.

```go file=examples/F12/sources/radiocarbon.go region=combine
var sw, swt, swtt float64
for i := range t {
    w := 1 / (s[i] * s[i])
    sw += w
    swt += w * t[i]
    swtt += w * t[i] * t[i]
}
mean := swt / sw
var T float64
for i := range t {
    d := t[i] - mean
    T += d * d / (s[i] * s[i])
}
```

Outside this region the program also computes `swtt - swt*swt/sw` and stops with an error if the two forms of $T$ in @prop:srcm-weighted-mean disagree.

## The Bakhshali manuscript

The Bakhshali manuscript is a mathematical text on birch bark, found in 1881 at Bakhshālī, a village near Peshawar in what is now Pakistan [@chivall2024, p. 1]. Its history belongs to @sec:cnin-zero; here we use its dates. The radiocarbon laboratory of Oxford dated five folios and published the ages in years BP [@chivall2024, p. 4].

| Folio | Age (years BP) |
| --- | --- |
| 15 | $1145 \pm 23$ |
| 16 | $1047 \pm 23$ |
| 23 | $1096 \pm 24$ |
| 33 | $1108 \pm 26$ |
| 55 | $1137 \pm 23$ |

The report also tells how the work went [@chivall2024, p. 3]. The first measurements, in 2017, were on folios 16, 17 and 33. Folios 16 and 17 gave unexpected ages, so the laboratory dated folios 23, 55 and 15 and a second sample of folio 16 in 2018. The second sample of folio 16 showed that the first measurement was wrong. The age of folio 17 was an outlier, and the report leaves it out. This volume uses only the five ages of the report.

::: example ex:srcm-bakhshali-five (Five folios)
The weights are $1/23^2$ for folios 15, 16 and 55, $1/24^2$ for folio 23 and $1/26^2$ for folio 33. Our program gives
$$ \bar{t} = 1106.7, \qquad 1/\sqrt{W} = 10.6, \qquad T = 11.45 . $$
With $k = 5$ there are four degrees of freedom, and $11.45 > 9.49$. The five ages fail the test: at the 5 percent level they do not share one value. The quotients $(t_i - \bar{t})/\sigma_i$ show where the trouble lies. They are $1.66$, $-2.60$, $-0.45$, $0.05$ and $1.32$, and folio 16 is the farthest.
:::

The report gives the same verdict. The five ages "fail a chi-squared test (T=11.416; where the 5% threshold is 9.5)". This means "that we can't say that all the folios contain carbon of the same age" [@chivall2024, p. 7]. The small difference between 11.45 and 11.416 probably comes from rounding, and @exr:srcm-bakhshali-t asks you to explain it.

::: example ex:srcm-bakhshali-four (Four folios)
Leave out folio 16. The program gives $\bar{t} = 1122.9$, $1/\sqrt{W} = 12.0$ and $T = 2.88$. With three degrees of freedom, $2.88 < 7.81$, so the four ages pass the test. The report finds $T = 2.9$ against a threshold of 7.8 [@chivall2024, p. 7].
:::

::: figure fig:srcm-bakhshali {fig=f12-srcm-bakhshali width=0.8}
The five radiocarbon ages of the Bakhshali folios, with bars of one standard deviation. The solid line and its band show the weighted mean of all five, and the dashed line shows the mean of the four folios without folio 16. Schematic drawing after the published numbers [@chivall2024, p. 4], not to scale on the axis of folios.
:::

A failed test does not say which folio is wrong, or that any is. The report names three possible causes: the way carbon enters the bark, the difficulty of dating such small samples, and pages written on bark of different ages [@chivall2024, p. 7].

## From radiocarbon years to calendar years

A radiocarbon age is not a calendar year. The convention assumes a constant level of radiocarbon in the air, and the level was not constant. So a laboratory converts each age to calendar years with a *calibration curve* [@reimer2020, p. 726]. The curve comes from material of known age, such as tree rings dated by counting. A calibrated date is a range of years, usually with probability 95.4 percent [@chivall2024, p. 2]. The Bakhshali report uses the curve IntCal20 (p. 3), which is made for samples from the air of the northern hemisphere [@reimer2020, p. 727]. The curve is not a formula but a long table of points with errors [@bronkramsey2025]. This volume does not calibrate; it takes the calibrated ranges from the reports.

For the four folios the report gives the calibrated range 889 to 979 CE, with probability 95.4 percent [@chivall2024, p. 7]. Even this range dates the bark, not the writing. A scribe cannot write on bark that does not yet exist. So the date of the bark is a *terminus post quem*, a date after which the writing was done (p. 7). How long after is a question that radiocarbon cannot answer.

::: check chk:srcm-dating

1. Why does the conventional age not change when a sample is measured in 2020 instead of 1950?
2. A third date of the same object has the error 10 years. Does it change the weighted mean more or less than a date with the error 40 years?
3. Four dates of one object give $T = 9.0$. Do they pass the test at the 5 percent level?
4. What does a radiocarbon date of a birch-bark folio date?
:::
