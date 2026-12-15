---
title: Acids and the pH
---

Lemon juice tastes sour because it holds many hydrogen ions, the particles $\mathrm{H}^+$ that make a liquid acid. Chemists count them in moles per litre (mol/L). We write $[\mathrm{H}^+]$ for this concentration. In lemon juice, $[\mathrm{H}^+]$ is about $0.005$ mol/L. In pure water at 25 °C it is $10^{-7}$ mol/L, and in household bleach it is about $3 \cdot 10^{-13}$ mol/L. These values cover more than 10 orders of magnitude, and most of them are small numbers with many zeros. A logarithm turns them into numbers from 0 to 14.

## The definition

::: definition def:lsc-ph (pH)
Let $[\mathrm{H}^+]$ be the concentration of hydrogen ions of a solution, in mol/L. The **pH** of the solution is
$$ \mathrm{pH} = -\log [\mathrm{H}^+]. $$
:::

The minus sign makes the usual values positive. By @prop:logd-cancel, the definition is the same as
$$ [\mathrm{H}^+] = 10^{-\mathrm{pH}}. $$
So pure water has $\mathrm{pH} = -\log 10^{-7} = 7$, and lemon juice has $\mathrm{pH} = -\log 0.005 \approx 2.3$. A solution with $\mathrm{pH} < 7$ is acid, and a solution with $\mathrm{pH} > 7$ is basic. @fig:lsc-ph-scale shows rounded values for some liquids.

::: figure fig:lsc-ph-scale {fig=s18-lsc-ph-scale width=1}
The pH scale with rounded values. Under every second mark, the concentration $[\mathrm{H}^+] = 10^{-\mathrm{pH}}$ in mol/L. Acids are to the left of 7 and bases to the right.
:::

::: proposition prop:lsc-ph-step (One step is a factor 10)
If the pH of a solution falls by $d$, then $[\mathrm{H}^+]$ is multiplied by $10^d$. In particular, a solution of pH 3 has 10 times as many hydrogen ions per litre as a solution of pH 4, and 100 times as many as a solution of pH 5.
:::

::: proof
Let the pH change from $p$ to $p - d$. The concentration changes from $10^{-p}$ to $10^{-(p - d)} = 10^{-p} \cdot 10^{d}$, by the laws of exponents (@thm:rexp-laws).
:::

::: example ex:lsc-blood (Blood and coffee)
Blood has a pH of about 7.4, and the body keeps it between 7.35 and 7.45. Coffee has a pH of about 5. Find $[\mathrm{H}^+]$ for each, and compare.

For blood, $[\mathrm{H}^+] = 10^{-7.4} \approx 4.0 \cdot 10^{-8}$ mol/L. For coffee, $[\mathrm{H}^+] = 10^{-5}$ mol/L. The ratio is $10^{7.4 - 5} = 10^{2.4} \approx 250$. A cup of coffee has about 250 times the concentration of hydrogen ions of blood, although the two pH values differ only by 2.4.
:::

::: example ex:lsc-ocean (The acid ocean)
The surface of the oceans had a pH of about 8.2 in the 18th century and has about 8.1 today, because the water takes up carbon dioxide from the air. By what factor did $[\mathrm{H}^+]$ grow?

By @prop:lsc-ph-step, the factor is $10^{0.1} \approx 1.26$. The concentration of hydrogen ions grew by about 26 %, although the pH changed by only 0.1. A small change on a logarithmic scale can be a large change of the quantity.
:::

## Water and the pOH

Water also holds hydroxide ions $\mathrm{OH}^-$, and at 25 °C the two concentrations satisfy
$$ [\mathrm{H}^+] \cdot [\mathrm{OH}^-] = 10^{-14}. $$
Chemists define $\mathrm{pOH} = -\log [\mathrm{OH}^-]$ in the same way. The law of the product gives $\log[\mathrm{H}^+] + \log[\mathrm{OH}^-] = \log 10^{-14} = -14$, so
$$ \mathrm{pH} + \mathrm{pOH} = 14. $$
In pure water the two concentrations are equal, both $10^{-7}$, so $\mathrm{pH} = 7$. In bleach, with $\mathrm{pH} = 12.5$, the pOH is 1.5.

## Diluting an acid

Hydrochloric acid of 0.1 mol/L gives about 0.1 mol/L of hydrogen ions, so its pH is 1. Add water until the volume is 10 times as large. The concentration falls by the factor 10, and the pH rises by 1, to 2. Each dilution by 10 adds 1 to the pH.

Can we make the acid basic by diluting it many times? No. The water itself gives $10^{-7}$ mol/L of hydrogen ions. When the acid gives much less than that, the water decides the pH, and it stays below 7. With the ions of the water, a careful computation gives
$$ [\mathrm{H}^+] = \frac{c}{2} + \sqrt{\frac{c^2}{4} + 10^{-14}} $$
for an acid of concentration $c$ mol/L. @fig:lsc-ph-dilute shows the result: the pH rises in steps of 1 up to about 6, and then it bends towards 7.

::: figure fig:lsc-ph-dilute {fig=s18-lsc-ph-dilute width=0.85}
The pH of hydrochloric acid of 0.1 mol/L after $k$ dilutions by the factor 10. The dotted line is $1 + k$. The points follow it up to $k = 5$ and then stay under the dashed line $\mathrm{pH} = 7$.
:::

::: pitfall pit:lsc-ph-mean
A student mixes 1 litre of a liquid of pH 2 with 1 litre of a liquid of pH 4, both acids, and says that the mixture has pH 3. But the ions add, not the pH values. The 2 litres hold $0.01 + 0.0001 = 0.0101$ mol of hydrogen ions, so $[\mathrm{H}^+] \approx 0.00505$ mol/L and $\mathrm{pH} \approx 2.3$. The stronger acid decides almost everything, as the louder source did in @sec:lsc-decibels.
:::

::: check chk:lsc-ph
1. Find the pH for $[\mathrm{H}^+] = 10^{-4}$ and for $[\mathrm{H}^+] = 3 \cdot 10^{-9}$ mol/L.
2. Find $[\mathrm{H}^+]$ for a pH of 6.5.
3. Vinegar has pH 2.4 and milk has pH 6.6. Compare their concentrations of hydrogen ions.
4. A cleaner has pOH 3. What is its pH? Is it acid or basic?
:::
