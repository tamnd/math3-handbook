---
title: Changing units
---

You now know three pairs of units with the same link: 1 km is 1000 m, 1 kg is 1000 g, and 1 L is 1000 mL. So one rule changes all three. @fig:kgl-ladder shows the pairs, and one more pair, cm and mm, with the number 10.

::: figure fig:kgl-ladder {fig=s4-kgl-ladder width=1}
Four pairs of units. From the large unit to the small unit, multiply: by 1000 for km and m, kg and g, L and mL, and by 10 for cm and mm. From the small unit back to the large unit, divide by the same number.
:::

## Large to small, small to large

A large unit holds many small units. So when you change to the small unit, you get more units, and the number grows. When you change to the large unit, you get fewer units, and the number gets smaller.

::: proposition prop:kgl-thousand (Change with a thousand)
For any whole number $n$: $n$ km is $n \times 1000$ m, $n$ kg is $n \times 1000$ g, and $n$ L is $n \times 1000$ mL. In the other direction, a measure in metres, grams or millilitres that ends in 000 is that number $\div 1000$ kilometres, kilograms or litres.
:::

::: proof (Why it works)
Each kilometre is a group of 1000 m. So $n$ km are $n$ groups of 1000 m, which is $n \times 1000$ m. In Chapter 4 you saw that $\times 1000$ moves each digit three places to the left, so 7 km is 7000 m. In the other direction, 7000 m are 7 groups of 1000 m, because $7 \times 1000 = 7000$. So 7000 m is $7000 \div 1000 = 7$ km. The same groups of 1000 work for grams and for millilitres, as the arrows of @fig:kgl-ladder show.
:::

::: example ex:kgl-change-four (Four changes)
Change each measure. (a) 6 kg to grams. (b) 9000 mL to litres. (c) 40 km to metres. (d) $12\,000$ g to kilograms.

*Answer.* (a) A gram is the small unit, so multiply: $6 \times 1000 = 6000$ g. (b) A litre is the large unit, so divide: $9000 \div 1000 = 9$ L. (c) $40 \times 1000 = 40\,000$ m. (d) $12\,000 \div 1000 = 12$ kg.
:::

## Two units in one measure

Not every distance is a whole number of kilometres. The walk from Ben's home to the lake is 2 km and 350 m. We write it as 2 km 350 m, with two units, as you wrote 1 m 50 cm in S2. How many metres is it? Look at @fig:kgl-mixed.

::: figure fig:kgl-mixed {fig=s4-kgl-mixed width=1}
Two pictures of 2 km 350 m. (a) A bar of 2350 m cut into 1000 m, 1000 m and 350 m. (b) The digits of 2350 in a place value chart: the thousands digit counts the kilometres, and the last three digits count the metres.
:::

The 2 km are $2 \times 1000 = 2000$ m. Add the 350 m: $2000 + 350 = 2350$. So 2 km 350 m is 2350 m. In the chart of @fig:kgl-mixed (b), the 2 sits in the thousands place, and 350 fills the hundreds, tens and ones.

The chart also works in the other direction. To write 4075 g in kilograms and grams, look at the thousands digit. It is 4, so there are 4 kg. The other three digits are 075, so there are 75 g more. So 4075 g is 4 kg 75 g.

::: proposition prop:kgl-split (Split at the thousands)
A measure in metres, grams or millilitres splits into two parts. The digits from the thousands place to the left count the kilometres, kilograms or litres. The last three digits count the metres, grams or millilitres that are left, a number less than 1000.
:::

::: proof (Why it works)
Take $5260$ m. Its thousands digit is 5, so it has 5 thousands, which is $5 \times 1000 = 5000$ m, or 5 km. The last three digits give 260, so 260 m are left, and $5000 + 260 = 5260$. The part that is left is always less than 1000, because three digits make at most 999.
:::

::: example ex:kgl-split (Both directions)
(a) Write 3 L 400 mL in millilitres. (b) Write 6090 m in kilometres and metres. (c) Write 1 kg 5 g in grams.

*Answer.* (a) $3 \times 1000 + 400 = 3400$ mL. (b) The thousands digit is 6 and the last three digits are 090, so 6090 m is 6 km 90 m. (c) $1000 + 5 = 1005$ g.
:::

::: pitfall pit:kgl-three-places (The small unit needs three places)
Ben writes 2 km 35 m as 235 m. But 235 m is less than 1 km. The 2 km are 2000 m, so 2 km 35 m is $2000 + 35 = 2035$ m. In the chart, 35 m must fill three places, 035, so there is a 0 in the hundreds place. Check the answer: a measure with 2 km must have 2 in the thousands place.
:::

## Which is more?

To compare two measures, change them to the same unit first, as in S2. Which is longer, 3 km or 2900 m? The 3 km are 3000 m, and 3000 is more than 2900. So 3 km is longer, by 100 m.

::: example ex:kgl-order (In order)
Put these masses in order from the lightest to the heaviest: 1 kg 50 g, 1500 g, 1 kg, 950 g.

*Answer.* Change all to grams: 1 kg 50 g is 1050 g, 1500 g stays, 1 kg is 1000 g, and 950 g stays. In order: 950 g, 1 kg, 1 kg 50 g, 1500 g.
:::

::: check chk:kgl-change
1. Write 5 km 600 m in metres, and 7300 mL in litres and millilitres.
2. Write 8 kg 8 g in grams.
3. Which is more, 2 L or 1999 mL? By how much?
:::
