---
title: Round to the nearest whole number
---

Ben's old scale shows only whole kilograms. For Lan's pumpkin of 2.3 kg, it shows 2 kg. The pumpkin is between 2 kg and 3 kg, and it is nearer to 2 kg. In S2, Chapter 7, you rounded whole numbers to the nearest ten. Now we round decimals to the nearest whole number.

## Which whole number is nearer?

Look at @fig:rnd-nearest-whole. The line goes from 3 to 4 in tenths. The number 3.4 is 4 tenths from 3 and 6 tenths from 4. It is nearer to 3, so 3.4 rounds to 3. The number 3.7 is 7 tenths from 3 and 3 tenths from 4. It is nearer to 4, so 3.7 rounds to 4.

::: figure fig:rnd-nearest-whole {fig=s6-rnd-nearest-whole width=1}
A number line from 3 to 4 in tenths. The dashed line marks 3.5, the middle. An arrow goes from 3.4 back to 3, and an arrow goes from 3.7 on to 4.
:::

The dashed line marks the middle, 3.5. It is 5 tenths from 3 and 5 tenths from 4. Both whole numbers are equally near. As in S2, Chapter 7, people agree on a rule: a number in the middle rounds up. So 3.5 rounds to 4.

When we round, we write the sign $\approx$. We write $3.4 \approx 3$, and we read it as "3.4 is approximately equal to 3", or "3.4 is about 3". Two numbers are **approximately equal** when they are near to each other. The sign $=$ says that two numbers are the same. The sign $\approx$ says that they are near, but maybe not the same.

::: proposition prop:rnd-whole (Round to the nearest whole number)
To round a decimal to the nearest whole number, look at its tenths digit. If the tenths digit is 0, 1, 2, 3 or 4, round down: keep the whole number part. If the tenths digit is 5, 6, 7, 8 or 9, round up: add 1 to the whole number part.
:::

::: proof (Why it works)
Take 3.4 and 3.48. The whole number part of each is 3, so each number is between 3 and 4. The tenths digit is 4, so each number is less than 3.5: 3.48 is 348 hundredths, and 3.5 is 350 hundredths. A number less than 3.5 is nearer to 3 than to 4. Now take 3.7 and 3.52. The tenths digit is 5 or more, so each number is 3.5 or more. A number more than 3.5 is nearer to 4, and the number 3.5 rounds up by the rule. So only the tenths digit decides, and the digits after it do not matter.
:::

::: example ex:rnd-whole-list (Round some decimals)
Round to the nearest whole number. 6.8 has 8 tenths, so $6.8 \approx 7$. 12.49 has 4 tenths, so $12.49 \approx 12$. 0.5 has 5 tenths, so $0.5 \approx 1$. 9.6 has 6 tenths, so it rounds up to $9 + 1 = 10$. 4.05 has 0 tenths, so $4.05 \approx 4$.
:::

::: example ex:rnd-measure (Round a length)
Kim measures her pencil. It is 14.7 cm long. Her friend asks how long it is. Kim says "about 15 cm", because 14.7 has 7 tenths: $14.7 \approx 15$.
:::

::: pitfall pit:rnd-in-steps (Round in one step)
Kim rounds 2.47 to the nearest whole number. First she rounds it to 2.5, and then she rounds 2.5 to 3. But 2.47 is less than 2.5, so it is nearer to 2 than to 3. Look at the tenths digit of the number itself: it is 4. So $2.47 \approx 2$. Do not round in steps.
:::

::: check chk:rnd-whole
1. Round to the nearest whole number: 5.6, 5.06, 19.5 and 0.38.
2. Which numbers with one decimal place round to 8?
3. Lan says that $3.49 \approx 4$, because the 9 rounds up. Is she right? Explain.
:::
