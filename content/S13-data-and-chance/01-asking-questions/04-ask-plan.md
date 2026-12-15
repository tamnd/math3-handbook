---
title: Planning a survey
---

Mai goes back to the head teacher with her bar graph. The head teacher reads it and asks more questions. "Your class has 30 pupils. Class B has 20 pupils, and 10 of them walk. Your class has 12 walkers. So do more pupils walk in your class?" Mai sees that the answer depends on what "more" means. To answer such questions, Mai needs a plan before she collects any data.

## Four steps

::: definition def:ask-survey (Survey) {lean="none: the school name for collecting data by asking the same questions to the members of a group"}
A **survey** collects data by asking the same questions to each member of a group, or to some of the members. The answers are the data values.
:::

A survey is one way to collect data. We can also measure, such as the heights of the pupils, or watch and count, such as the cars that pass the school in ten minutes. Each data investigation follows four steps, in @fig:ask-steps.

::: figure fig:ask-steps {fig=s13-ask-steps width=0.75}
The four steps of a data investigation. The answer to a question often raises a new question, and the steps start again.
:::

1. Ask a statistical question, and name the group and the data value.
2. Collect the data, by a survey, by measuring or by counting.
3. Show the data, in a table and a graph.
4. Answer the question in words, with the numbers that support the answer.

This chapter is about the first two steps. Chapter 2 shows data in graphs, and Chapters 3 to 5 describe them with numbers.

## Good answer options

In a survey we often give the answer options, so that the answers are easy to count. Good options have two properties. They do not overlap, so that no answer fits two options. And they cover all cases, so that every answer fits one option. Then each answer is in exactly one option, and @prop:ask-total holds: the frequencies add up to the number of people.

::: example ex:ask-options (Options for the minutes to school)
Sam asks: "How many minutes do you need to get to school?", with the options "less than 10", "10 to 19", "20 to 29" and "30 or more". Each whole number of minutes fits exactly one option. The options do not overlap, and the last option catches every long time.
:::

::: example ex:ask-bad-options (A non-example: options that overlap)
Ben gives the options "0 to 10 minutes", "10 to 20 minutes" and "20 to 30 minutes". A pupil who needs 10 minutes fits two options, and a pupil who needs 35 minutes fits none. So some pupils tick two boxes and some tick none, and the total of Ben's table is not the number of pupils.
:::

The words of a question matter too. "Don't you agree that the school day is too long?" pushes people toward "yes". A fair question does not suggest an answer: "Is the school day too long, too short, or about right?". A question must also have one meaning. "Do you exercise often?" means different things to different people. "How many hours did you exercise last week?" has one meaning.

## Comparing groups of different sizes

Now back to Mai and the head teacher. In @fig:ask-two-classes, the counts in (a) say that more pupils walk in class A. The percents in (b) say that a larger part of class B walks. Both are true. The counts answer "how many", and the percents answer "what part". When two groups have different sizes, the question "where is walking more common?" needs the parts.

::: figure fig:ask-two-classes {fig=s13-ask-two-classes width=0.95}
Two classes of different sizes. (a) The counts: 12 of the 30 pupils of class A walk, and 10 of the 20 pupils of class B. (b) The percents: 40% of class A and 50% of class B walk.
:::

To compare two parts, we can write both as percents, or we can use a rule with whole numbers only.

::: proposition prop:ask-compare (Comparing two parts)
Let $a$ of the $m$ members of one group and $b$ of the $n$ members of another group give an answer, with $m$ and $n$ greater than 0. Then $\tfrac{a}{m} < \tfrac{b}{n}$ exactly when $a \times n < b \times m$.
:::

::: proof
Write the two fractions with the common denominator $m \times n$: $\tfrac{a}{m} = \tfrac{a \times n}{m \times n}$ and $\tfrac{b}{n} = \tfrac{b \times m}{m \times n}$. Two fractions with the same positive denominator compare as their numerators. So $\tfrac{a}{m} < \tfrac{b}{n}$ exactly when $a \times n < b \times m$.
:::

For the two classes, $a = 12$, $m = 30$, $b = 10$ and $n = 20$. Then $a \times n = 240$ and $b \times m = 300$. Since $240 < 300$, the part of class A that walks is smaller.

::: example ex:ask-compare (Two clubs)
In the chess club, 9 of the 24 members are girls. In the music club, 13 of the 32 members are girls. Which club has the larger part of girls?

Step 1. Name the numbers: $a = 9$, $m = 24$, $b = 13$, $n = 32$.

Step 2. Multiply across: $a \times n = 9 \times 32 = 288$ and $b \times m = 13 \times 24 = 312$.

Step 3. Since $288 < 312$, @prop:ask-compare gives $\tfrac{9}{24} < \tfrac{13}{32}$. The music club has the larger part of girls.

Step 4. Check with percents: $\tfrac{9}{24} = 37.5\%$ and $\tfrac{13}{32}$ is about 40.6%.
:::

::: pitfall pit:ask-counts (Counts of groups of different sizes)
Kim reads: "Town A had 300 road accidents last year, and town B had 150. So the roads of town A are more dangerous." But town A has four times as many people and cars as town B. With four times the traffic, the same roads would give about 600 accidents. Before comparing counts, ask: "Out of how many?".
:::

::: check chk:ask-plan
1. Name the four steps of a data investigation.
2. What is wrong with the options "1 or 2 pets", "2 or 3 pets" and "more than 3 pets"? Write better options.
3. Rewrite the question "Don't you think that the canteen food is bad?" as a fair question.
4. In class C, 7 of the 25 pupils wear glasses. In class D, 8 of the 30 pupils wear glasses. Which class has the larger part with glasses?
:::
