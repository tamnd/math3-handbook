---
title: Counting the answers
---

Kim asks the 25 pupils of her class: "What is your favourite fruit: apple, banana, mango or orange?". She writes the answers in the order that she gets them: mango, apple, mango, banana, orange, apple, and so on. A list of 25 words is hard to read. To see what the class likes, Kim must count how often each fruit comes up. She makes a tally chart, as in S2, with one stroke for each answer, in groups of five. Then she writes each count as a number, in @fig:ask-tally.

::: figure fig:ask-tally {fig=s13-ask-tally width=0.85}
The favourite fruits of 25 pupils. Left: a tally chart, with a fifth stroke across each group of four. Right: the frequency table of the same data, with the total in the last row.
:::

## Frequency

::: definition def:ask-frequency (Frequency and frequency table) {lean="none: the school names for the number of data values equal to a given value and for the table of these numbers"}
The **frequency** of a value is the number of data values that are equal to it. A **frequency table** lists the possible values in one column and their frequencies in the next column.
:::

In Kim's data, the frequency of mango is 9 and the frequency of orange is 4. A value that nobody chose has the frequency 0. A frequency table works for numerical data too, when the data have only a few different values. For example, the numbers of brothers and sisters of a class are 0, 1, 2, 3 and sometimes 4.

The total of a frequency table is a check that we never skip.

::: proposition prop:ask-total (The frequencies add up to the number of data values)
Suppose each data value is equal to exactly one of the values of a frequency table. Then the frequencies of the table add up to the number of data values.
:::

::: proof
The frequency of a value counts the data values that are equal to it. Each data value is equal to exactly one value of the table, so it is counted in exactly one frequency. So when we add all the frequencies, we count each data value once, and the sum is the number of data values.
:::

If the total of a table is not the number of data values, some data value was counted twice or not at all. In Kim's table, $7 + 5 + 9 + 4 = 25$, the number of pupils, so the count passes the check.

## Parts of the whole

The frequency tells us how many. Often we want to know what part of the group gave an answer. Mango has the frequency 9 out of 25 pupils, so the fraction of the class that likes mango best is $\tfrac{9}{25}$. As a [[percent]] this is $\tfrac{36}{100}$, or 36%. This is a [[part-to-whole-ratio]] of S9: the part is 9 and the whole is 25.

::: proposition prop:ask-fractions (The parts make one whole)
Suppose each of $n$ data values is equal to exactly one value of a frequency table. Then the fractions $\tfrac{f}{n}$, one for each frequency $f$ of the table, add up to 1, and the percents add up to 100%.
:::

::: proof
All the fractions have the same denominator $n$, so their sum is the sum of the frequencies divided by $n$. By @prop:ask-total the sum of the frequencies is $n$. So the sum of the fractions is $\tfrac{n}{n} = 1$. Each percent is 100 times its fraction, so the percents add up to $100 \times 1 = 100$.
:::

::: example ex:ask-percents (The fruits as percents)
Write each frequency of Kim's table as a percent of the class.

Step 1. The whole is 25 pupils. To turn a fraction with the denominator 25 into a fraction with the denominator 100, multiply the top and the bottom by 4.

Step 2. Apple: $\tfrac{7}{25} = \tfrac{28}{100} = 28\%$. Banana: $\tfrac{5}{25} = \tfrac{20}{100} = 20\%$. Mango: $\tfrac{9}{25} = 36\%$. Orange: $\tfrac{4}{25} = 16\%$.

Step 3. Check with @prop:ask-fractions: $28 + 20 + 36 + 16 = 100$.
:::

When the whole does not divide 100, the percents are not whole numbers. We round them, and then the rounded percents can add up to 99% or 101%. This small error comes from the rounding, not from the count. The fractions themselves always add up to exactly 1.

::: example ex:ask-rounding (A non-example: rounded percents)
In a class of 30 pupils, 10 like football best, 10 like basketball and 10 like swimming. Each sport has the fraction $\tfrac{10}{30} = \tfrac{1}{3}$, which is about 33.3%. Rounded to whole percents, the table shows 33%, 33% and 33%, with the sum 99%. The table is not wrong. The rounding lost $\tfrac{1}{3}$ of a percent on each line.
:::

::: pitfall pit:ask-overlap (One pupil in two rows)
Leo asks: "Which sports do you play?". Some pupils play football and swimming, so they count in two rows. His frequencies add up to 34 for a class of 28 pupils. This does not break @prop:ask-total, because the proposition needs each data value in exactly one row. But Leo cannot say that $\tfrac{12}{34}$ of the class plays football. Each sport is a separate question: 12 of the 28 pupils play football, and that is $\tfrac{12}{28} = \tfrac{3}{7}$ of the class.
:::

::: check chk:ask-frequency
1. The answers of 12 pupils to "How many pets do you have?" are 0, 2, 1, 0, 1, 1, 3, 0, 1, 2, 1, 0. Make a frequency table.
2. What fraction of the 12 pupils in question 1 has no pet? Write it as a percent.
3. A frequency table of 40 answers has the frequencies 12, 9 and 15. What is the frequency of the fourth and last value?
4. Three fractions of a table are $\tfrac{1}{4}$, $\tfrac{1}{3}$ and $\tfrac{1}{6}$. There is one more value. What is its fraction?
:::
