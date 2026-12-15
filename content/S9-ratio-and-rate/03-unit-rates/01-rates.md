---
title: Rates
---

Mai fills a tank in the garden from a tap. After 3 minutes the tank holds 12 litres of water. @fig:urt-tap shows the tank at the end of each minute. In each minute the water rises by the same amount, 4 litres.

::: figure fig:urt-tap {fig=s9-urt-tap width=1}
A tap fills a tank. After 0, 1, 2 and 3 minutes the tank holds 0, 4, 8 and 12 litres. Each minute adds the same 4 litres.
:::

The water and the time are in a ratio: 12 litres for every 3 minutes. But this ratio is not like the ratios of Chapter 1. There you could write two lengths in one unit, such as $50 : 200$ in centimetres. Here one quantity is a capacity in litres and the other is a time in minutes. No unit can measure both. So you must keep both units in the words: 12 litres in 3 minutes.

## What a rate is

::: definition def:urt-rate (Rate) {lean="none: school language for a ratio of two quantities of different kinds; the hidden layer states the facts about the numbers"}
A **rate** is a ratio of two quantities of different kinds, each with its own unit. We write a rate with both units, as in "12 litres per 3 minutes".
:::

The word "per" means "for each" or "in each". So "4 litres per minute" means "4 litres in each minute". A slash is short for "per": 4 L/min is 4 litres per minute, and 60 km/h is 60 kilometres per hour. When the second number of a rate is 1, we leave it out: we say "4 litres per minute", not "4 litres per 1 minute".

::: example ex:urt-rates (Rates in daily life)
- A car goes 150 km in 2 hours. The rate is 150 km per 2 hours. Chapter 4 calls a rate of distance to time a speed.
- A shop sells 3 kg of apples for 12. The rate is a price of 12 per 3 kg.
- Leo types 180 words in 4 minutes. The rate is 180 words per 4 minutes.
- A car uses 6 litres of fuel for every 100 km. The rate is 6 L per 100 km.
- A heart beats 18 times in 15 seconds. The rate is 18 beats per 15 seconds.
:::

Each rate in the list compares two quantities of different kinds: a distance and a time, a price and a mass, a count of words and a time. A ratio of two lengths, such as a stick of 50 cm to a rope of 2 m, is not a rate: both quantities are lengths, and you can write them in one unit.

::: example ex:urt-not-rate (Two numbers that are not a rate)
Mai is 12 years old and 150 cm tall. Is "150 cm per 12 years" a rate? The two quantities are of different kinds. But they do not grow together in groups. Mai did not grow $150 \div 12 = 12.5$ cm in each year of her life: she grew much more in her first year than in her twelfth. A rate is useful only when the quantities grow together, in groups that repeat. So this pair of numbers is not a useful rate.
:::

## Steady rates

The tap of @fig:urt-tap fills the tank at a steady rate. This means that in equal times it gives equal amounts of water: 4 litres in each minute, 2 litres in each half minute, and so on. Most rates of this book are steady, or we treat them as steady. A car does not go at exactly one speed for 2 hours, and the price of apples does not change with each apple. But a steady rate is a good model of many stories, and it makes the arithmetic possible.

For a steady rate you can cut the second quantity into equal parts, and the first quantity is cut into the same number of equal parts.

::: proposition prop:urt-steady (Cutting a steady rate)
A steady rate is $a$ units of the first quantity per $b$ units of the second. Cut the $b$ units into $n$ equal parts. Then each part goes with $a \div n$ units of the first quantity.
:::

::: proof
The $n$ parts of the second quantity are equal. The rate is steady, so equal parts of the second quantity go with equal amounts of the first quantity. These $n$ equal amounts together make the whole $a$ units. So each one is $a$ cut into $n$ equal parts, which is $a \div n$ units.
:::

For the tap, the 3 minutes are 3 equal parts of 1 minute. So each minute goes with $12 \div 3 = 4$ litres. This is what @fig:urt-tap shows. The proposition is the reason why the next section can go from 12 litres in 3 minutes to 4 litres in 1 minute.

## Writing a rate

To write a rate from a story, name the two quantities, find their units, and keep the order of the story.

::: example ex:urt-write-rate (A printer)
A printer prints 90 pages in 3 minutes. Write the rate, and the number of pages in 1 minute.

Step 1. Name the quantities and their units. The first quantity is the number of pages. The second is the time, in minutes.

Step 2. Write the rate in the order of the story: 90 pages per 3 minutes.

Step 3. Cut the time into 1-minute parts. The 3 minutes are 3 equal parts, so by @prop:urt-steady each minute goes with $90 \div 3 = 30$ pages.

Step 4. Answer with the units. The printer prints 30 pages per minute, or 30 pages/min.
:::

Sometimes a time is given in two units, such as 1 hour 30 minutes. Before you write a rate, write the time in one unit.

::: pitfall pit:urt-hours-minutes (1 hour 30 minutes is not 1.3 hours)
A train goes 120 km in 1 hour 30 minutes. Leo writes the time as 1.3 hours. This is wrong, because an hour has 60 minutes, not 100. 30 minutes are $\tfrac{30}{60} = \tfrac{1}{2}$ hour, so the time is 1.5 hours, or 90 minutes. The rate is 120 km per 1.5 hours, or 120 km per 90 minutes. Before you write a time as a decimal, change the minutes to a fraction of an hour.
:::

::: check chk:urt-rates
1. Which of these are rates? (a) 3 cups of flour for every 2 eggs. (b) A stick of 40 cm and a rope of 3 m. (c) 25 litres of water in 5 minutes.
2. A pump moves 600 litres in 4 minutes at a steady rate. How many litres does it move in 1 minute?
3. Write 2 hours 15 minutes in hours, as a decimal.
4. A shop sells 5 kg of potatoes for 20. Write this rate with the word "per".
:::
