---
title: One quantity depends on another
---

Many quantities in daily life depend on other quantities. The cost of the bike ride depends on the number of hours. The height of a burning candle depends on the time since you lit it. The area of a square depends on the length of its side. The temperature outside depends on the hour of the day. In each case, when you know the first quantity, you know the second one.

## Input and output

In each example there are two quantities with different jobs. We choose the first one freely: the number of hours, the time, the side. The second one follows from the first by a rule. We give the two quantities names.

::: definition def:fn-input (Input and output) {lean="none: school names for the two quantities of a rule; in Mathlib a function f has an argument x and a value f x"}
A rule takes a number and gives back a number. The number that goes into the rule is the **input**. The number that comes out is the **output**. A rule must give exactly one output for each input that it accepts.
:::

A rule with this property is a [[function-machine>|function]]. S17 gives the full definition, with sets of inputs and outputs of any kind. In this book the inputs and the outputs are numbers, and we use the words "rule" and "function" for the same thing.

For the bike rental, the input is the number of hours and the output is the cost. For the candle, the input is the time and the output is the height. For the square, the input is the side and the output is the area. The output depends on the input. The input does not depend on the output: we choose it.

## Four views of one rule

We can describe one rule in four ways. @fig:fn-three-views shows three of them for the bike rental.

1. In words: "the cost is 4 for each hour, and 6 more at the start".
2. As a formula with letters: $c = 4h + 6$, where $h$ is the number of hours and $c$ is the cost.
3. As a table: a row of inputs, and under each input its output.
4. As a graph: each input and its output make a point $(h, c)$ on the coordinate plane.

::: figure fig:fn-three-views {fig=s14-fn-three-views width=1}
The bike rental in three views. Left: the rule in words. Middle: a table of the hours $h$ and the costs $c$. Right: the graph, with one point $(h, c)$ for each column of the table.
:::

Each view has its strength. The words tell the story. The formula is short and gives the output for any input. The table gives some outputs at once, with no calculation. The graph shows the shape of the rule at a glance: here the points climb from left to right, so a longer ride costs more.

The letters in the formula are [[variable|variables]], as in S11. The letter of the input is often $x$, and the letter of the output is often $y$. In stories we choose letters that remind us of the quantities, such as $h$ for hours and $c$ for cost. The formula $c = 4h + 6$ is an equation with two variables. For each value of $h$ it gives exactly one value of $c$.

::: example ex:fn-four-views (Four views of the candle)
A candle is 20 cm tall when you light it. It burns down 2 cm each hour.

1. Words: "the height is 20 cm, less 2 cm for each hour".
2. Formula: $y = 20 - 2t$, where $t$ is the time in hours and $y$ is the height in centimetres.
3. Table: for $t = 0, 1, 2, 3, 4$ the heights are 20, 18, 16, 14 and 12 cm.
4. Graph: the points $(0, 20)$, $(1, 18)$, $(2, 16)$, $(3, 14)$ and $(4, 12)$. They fall from left to right, because the candle gets shorter.

After 10 hours the height is $20 - 2 \times 10 = 0$. The candle has burned down. So the rule accepts the times from 0 to 10 hours, and no others.
:::

The last line of the example is important. A rule from a story often accepts only some inputs. The bike shop does not rent for $-3$ hours, and a candle does not burn for 12 hours if it is gone after 10.

## One output for each input

The condition "exactly one output for each input" is the heart of a rule. An arrow diagram shows it well. Put the inputs in one oval and the outputs in another, and draw an arrow from each input to its output. @fig:fn-arrows shows two arrow diagrams.

::: figure fig:fn-arrows {fig=s14-fn-arrows width=0.9}
Two arrow diagrams. (a) The rule "square the input": each input has exactly one arrow. The inputs $-2$ and 2 share the output 4. (b) "A number whose square is the input": the input 4 has two arrows, to 2 and to $-2$ (dashed). This is not a rule with one output for each input.
:::

In picture (a), each input starts exactly one arrow, so "square the input" is a rule. Two arrows end at the output 4, because $(-2)^{2} = 4$ and $2^{2} = 4$. That is allowed. The condition is about the inputs: no input may have two outputs. An output may come from many inputs.

In picture (b), we ask for a number whose square is the input. For the input 4, both 2 and $-2$ have the square 4. So the input 4 has two arrows. The description does not tell us which output to take. It is not a rule in our sense.

::: proposition prop:fn-two-outputs (A table with two outputs for one input)
Suppose that a table has two columns with the same input and different outputs. Then no rule with one output for each input gives this table.
:::

::: proof
Suppose that a rule gives the table. The rule gives exactly one output for the input of the two columns. Both columns show the output of the rule for that input, so the two outputs are the same number. But the two outputs are different. This is impossible, so no rule gives the table.
:::

::: example ex:fn-tables (Rule or not?)
1. The table of the bike rental, with the inputs 1, 2, 3, 4 and 5 and the outputs 10, 14, 18, 22 and 26, comes from the rule $c = 4h + 6$.
2. A class lists the month of birth of each student. The input is a student, and the output is a month. Each student has one month of birth, so this is a rule. Many students share a month, and that is allowed.
3. A table of the temperature at noon on five days has the outputs 21, 23, 23, 19 and 22 °C. Two days have the same temperature. That is allowed too.
:::

::: example ex:fn-not-rule (A non-example)
Leo measures the height of the students in his class, in centimetres, and he writes a table with the height as the input and the age as the output. Two students are 152 cm tall. One is 13 years old and the other is 14. So the input 152 has the outputs 13 and 14. By @prop:fn-two-outputs, the age is not a rule of the height. The height does not decide the age.
:::

## A method to check a rule

::: example ex:fn-method-check (Is the table a rule?)
Mai's table has the inputs 2, 5, 2, 7 and 5 and the outputs 9, 18, 9, 24 and 17. Is there a rule with one output for each input that gives this table?

Step 1. Find the inputs that appear more than once. The input 2 appears twice, and the input 5 appears twice.

Step 2. Compare the outputs of each repeated input. For the input 2 the outputs are 9 and 9. They are equal, so there is no problem.

Step 3. For the input 5 the outputs are 18 and 17. They are different.

Step 4. By @prop:fn-two-outputs, no rule gives this table. Mai should check her measurements for the input 5.
:::

If no input repeats, or each repeated input has the same output every time, then the table does not break the condition. There is a rule that gives it: the table itself, read column by column. A table with all its inputs different is always a rule. The question in later sections is whether the rule has a short formula.

::: pitfall pit:fn-same-output (Two inputs with one output are allowed)
Some learners think that a rule may not give the same output for two inputs. They say that "square the input" is not a rule, because $-3$ and 3 both give 9. This is wrong. The condition is one output for each input. Two inputs may share an output, as many students share a month of birth. Check the arrows that start at each input. Do not count the arrows that end at an output.
:::

::: check chk:fn-depends
1. A plumber charges 30 for a visit and 20 for each hour of work. Name the input and the output, and write the rule as a formula.
2. A table has the inputs 1, 2, 3, 1 and the outputs 5, 7, 9, 6. Can a rule give this table? Say why.
3. The five people of a family share one home phone. Is "the home phone number of a person" a rule with one output for each input? Is "the person with this home phone number" such a rule?
4. Write the candle rule $y = 20 - 2t$ in words, and give the outputs for $t = 5$ and $t = 7.5$.
:::
