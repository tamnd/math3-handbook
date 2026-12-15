---
title: Carbon dating
---

A piece of charcoal from an old fireplace, a bone or a wooden tool: how old is it? If it came from a living thing, the half-life of carbon-14 can tell us. This method changed archaeology after 1949, and it is a direct use of @thm:hlf-half-life.

## The clock in living things

Most carbon atoms are carbon-12, which is stable. High in the air, rays from space make a small number of carbon-14 atoms, which are radioactive. Plants take in carbon from the air, animals eat the plants, and so every living thing has about the same fraction of carbon-14 as the air: about one atom in a million million. When the plant or animal dies, it takes in no new carbon. From then on its carbon-14 decays, with the half-life of about 5730 years [@godwin1962], and the carbon-12 stays (@fig:hlf-carbon-cycle).

::: figure fig:hlf-carbon-cycle {fig=s18-hlf-carbon-cycle width=0.95}
Rays from space make carbon-14 in the air. Plants take it in, and animals eat the plants, so the fraction of carbon-14 in living things is the same as in the air. After death the intake stops, and the carbon-14 decays with the half-life 5730 years.
:::

A laboratory measures the fraction $f$ of carbon-14 that is still in the sample, compared with living matter. With $H = 5730$ years, the fraction after $t$ years is $f = \left(\frac12\right)^{t/5730}$ by @thm:hlf-half-life. We solve for $t$.

::: proposition prop:hlf-age (The age from the fraction)
Let a sample keep the fraction $f$ of its carbon-14, with $0 < f \le 1$. Then its age in years is
$$ t = 5730 \cdot \log_2 \frac1f = 5730 \cdot \frac{\log \frac1f}{\log 2}. $$
:::

::: proof
From $f = \left(\frac12\right)^{t/5730}$, take reciprocals: $\frac1f = 2^{t/5730}$. By the definition of the logarithm, $\frac{t}{5730} = \log_2 \frac1f$. Multiply by 5730, and change the base with @thm:logl-change.
:::

::: example ex:hlf-charcoal (Charcoal from a fireplace)
Charcoal from a fireplace in a cave has 30 % of the carbon-14 of living wood. How old is it?

Here $\frac1f = \frac{1}{0.3}$, and $t = 5730 \cdot \frac{\log 3.333}{\log 2} \approx 5730 \cdot 1.737 \approx 9950$ years. Check: $9950$ years is $1.737$ half-lives, and $\left(\frac12\right)^{1.737} \approx 0.30$. The fire burned about 10 000 years ago.
:::

@fig:hlf-carbon-curve shows the graph of $f$ against the age. A laboratory reads the graph from the height to the time, as in the example.

::: figure fig:hlf-carbon-curve {fig=s18-hlf-carbon-curve width=0.85}
The fraction of carbon-14 that remains after $t$ years. The halving steps are at 5730, 11 460, 17 190 and 22 920 years. The dashed lines read the age of the charcoal of @ex:hlf-charcoal: the height 0.30 belongs to the age 9950 years.
:::

## How exact is the age?

No measurement is exact. Suppose that the laboratory finds the fraction $f$ with an error of 1 %. How large is the error in the age? The answer does not depend on the age.

::: proposition prop:hlf-error (A fixed error in percent)
If the measured fraction is $f(1 + e)$ instead of $f$, with $e > -1$, then the age that @prop:hlf-age gives is smaller by $5730 \log_2(1 + e)$ years.
:::

::: proof
By the law of the quotient for logarithms, $\log_2 \frac{1}{f(1 + e)} = \log_2 \frac1f - \log_2(1 + e)$. Multiply by 5730.
:::

For $e = 0.01$, the error is $5730 \cdot \frac{\log 1.01}{\log 2} \approx 82$ years. A sample of 2000 years and a sample of 20 000 years have the same error of about 82 years. But an old sample has little carbon-14, and it is harder to measure its fraction to 1 %.

::: pitfall pit:hlf-dinosaurs (Carbon dating has a limit)
"Carbon dating shows that a dinosaur bone is 66 million years old." This is false. After 50 000 years, the fraction is $\left(\frac12\right)^{50\,000/5730} \approx 0.0024$, less than one quarter of a percent. After 66 million years, $\left(\frac12\right)^{11\,500}$ is so small that not one atom of carbon-14 is left. Carbon dating works up to about 50 000 years.
:::

For older things, scientists use atoms with longer half-lives. Uranium-238 has the half-life 4470 million years, and potassium-40 has 1250 million years. With them, geologists find the age of rocks, and they found that the Earth is about 4500 million years old. @fig:hlf-isotopes shows half-lives on a scale of powers of 10.

::: figure fig:hlf-isotopes {fig=s18-hlf-isotopes width=1}
Half-lives of some radioactive atoms, on a scale where each step is a factor 10 of time in seconds. They go from polonium-214 (164 millionths of a second) to uranium-238 (4470 million years).
:::

::: remark rem:hlf-calibration (The air was not always the same)
The method supposes that the air always had the same fraction of carbon-14. This is not exactly true. Scientists measured the carbon-14 in the rings of old trees, whose ages they know by counting the rings. With these measurements they correct the ages, with tables called calibration curves.
:::

::: check chk:hlf-dating
1. A bone has 25 % of the carbon-14 of living bone. How old is it? Do it without a calculator.
2. A wooden tool has 80 % of the carbon-14 of living wood. How old is it?
3. What fraction of carbon-14 is left after 1000 years?
4. Two laboratories measure the fraction for the same sample: 0.60 and 0.62. How far apart are the two ages?
:::
