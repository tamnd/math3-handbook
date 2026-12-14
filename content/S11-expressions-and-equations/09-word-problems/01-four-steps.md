---
title: Four steps for a word problem
---

A sports club orders shirts. Each shirt costs 6 euros, and the delivery costs 15 euros for the whole order. The bill is 117 euros. How many shirts did the club order? @fig:wor-four-steps shows the four steps that turn this story into an answer.

::: figure fig:wor-four-steps {fig=s11-wor-four-steps width=0.95}
The four steps for the shirts: (a) name the unknown, (b) write the equation, (c) solve it, (d) check the answer and say it in words. The dashed loop shows that the check goes back to the story, not to the equation.
:::

## The four steps

Here are the four steps for the shirts. Cover each step, do it yourself, and then compare.

::: example ex:wor-shirts (Shirts for a club)
Step 1. Name the unknown, with its unit. Let $n$ be the number of shirts. Then $n$ is a whole number, because it counts shirts.

Step 2. Write the equation. The shirts cost $6n$ euros, and the delivery adds 15 euros. The bill is 117 euros. So the equation is $6n + 15 = 117$.

Step 3. Solve the equation, as in Chapter 6.

$$
\begin{aligned} 6n + 15 &= 117 && \text{the equation} \\ 6n &= 102 && \text{take away } 15 \\ n &= 17 && \text{divide by } 6 \end{aligned}
$$

Step 4. Answer in words and check against the story. The club ordered 17 shirts. Check: 17 shirts cost $17 \cdot 6 = 102$ euros, and with the delivery the bill is $102 + 15 = 117$ euros. This is the bill of the story.
:::

In Step 2 we wrote the bill in two ways. One way is the computed bill, $6n + 15$. The other way is the bill that the story gives, 117. The equation says that the two ways give the same number of euros. An equation that does this for a story has a name.

::: definition def:wor-model (Model) {lean="none: a word of school language for an equation that stands for a story, not a statement"}
A **model** of a story is an equation that stands for the story. Each letter in it is a number from the story, with a unit, and the two sides say the same amount in two ways. We also say a **mathematical model**.
:::

So $6n + 15 = 117$ is a model of the story of the shirts. The model forgets the colours of the shirts and the name of the club. It keeps the numbers that the question needs. When we solve the model, we find the number $n$, and then we go back to the story to say what the number means.

::: example ex:wor-cinema (Tickets for a group)
A cinema ticket costs 9 euros for an adult and 6 euros for a child. A group of 2 adults and some children pays 54 euros. How many children are in the group?

Step 1. Let $c$ be the number of children.

Step 2. The adults pay $2 \cdot 9 = 18$ euros and the children pay $6c$ euros, so $18 + 6c = 54$.

Step 3. Take away 18: $6c = 36$. Divide by 6: $c = 6$.

Step 4. There are 6 children in the group. Check: $18 + 6 \cdot 6 = 18 + 36 = 54$ euros.
:::

The equation $6 + 15n = 117$ is not a model of the story of the shirts. It is an equation, and it has the solution $n = 7.4$. But it says that each shirt costs 15 euros and the delivery costs 6 euros. That is a different story. Before you solve, read your equation back as a story and compare it with the problem.

## Two common errors

::: pitfall pit:wor-name (Name the unknown as a number)
Do not write "$x$ = Ana" or "$t$ = time". Ana is a person, and a letter stands for a number. Write "$x$ is Ana's share in euros" or "$t$ is the time in hours". The unit tells you how to read the answer. If $t$ is a time in hours, then $t = 0.5$ is half an hour. If you did not name the unit, you cannot tell if it is half an hour or half a minute.
:::

Sometimes the equation has a solution, but the story does not accept it. A trip for 230 people uses buses with 50 seats each. How many buses are needed? Let $b$ be the number of buses. If every seat is full, then $50b = 230$ and $b = 4.6$. But there is no such thing as 4.6 buses. @fig:wor-buses shows the answer.

::: figure fig:wor-buses {fig=s11-wor-buses width=0.8}
230 people in buses of 50 seats. Four full buses carry 200 people, and the last 30 people need a fifth bus. That bus has 20 empty seats.
:::

::: pitfall pit:wor-story (A solution of the equation that does not fit the story)
A solution of the model is not always an answer to the question. If the unknown counts buses, people or shirts, it must be a whole number. If it is a length or an age, it cannot be negative. For the trip, $b = 4.6$ tells us that 4 buses are too few, so the answer is 5 buses. In a club with 3 members there are 5 more girls than boys. With $g$ girls the model is $g + (g - 5) = 3$, so $g = 4$ and there are $-1$ boys. No club fits this story, so the story has no answer.
:::

::: check chk:wor-four-steps
1. A bag costs 7 euros and a pen costs 2 euros. You buy one bag and some pens for 19 euros. Name the unknown, write the equation, solve it, and answer in words.
2. Which equation is a model of "I think of a number, take away 4, multiply by 3, and get 15"? (a) $3n - 4 = 15$; (b) $3(n - 4) = 15$. Find the number.
3. 100 pupils go on a trip in boats that carry 8 pupils each. How many boats do they need?
:::
