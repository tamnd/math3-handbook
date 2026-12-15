---
title: Systems from stories
---

A farm has chickens and rabbits. Together they have 12 heads and 34 legs. How many animals of each kind are there? Each chicken has one head and two legs, and each rabbit has one head and four legs. Two facts about two unknowns give a system. In this section we turn stories into systems, we make the equations simpler before we solve them, and we check the answer in the story.

## Simpler equations

The legs give the equation $2x + 4y = 34$. All its numbers are even, so we would like to divide it by 2. The next proposition says that this does not change the solutions.

::: proposition prop:tcs-multiply (Multiplying an equation)
Let $k$ be a number with $k \neq 0$. Multiply both sides of one equation of a system by $k$. The new system has the same solutions as the old one.
:::

::: proof
Let the equation be $px + qy = r$, so that the new equation is $kpx + kqy = kr$. The other equation does not change. Suppose that a pair $(x, y)$ makes $px + qy = r$ true. Then $k(px + qy) = kr$, that is, $kpx + kqy = kr$. Conversely, suppose that $kpx + kqy = kr$. Divide both sides by $k$, which we may do since $k \neq 0$. This gives $px + qy = r$. So a pair is a solution of one equation exactly when it is a solution of the other, and the two systems have the same solutions.
:::

The proposition is the rule of S11 for equivalent equations, used in a system. Its graph shows the same: the equations $px + qy = r$ and $kpx + kqy = kr$ have the same line. With $k = 0$ the rule fails, since every equation becomes $0 = 0$.

## From a story to a system

To solve a story with two unknowns, follow four steps.

1. Name the two unknowns, with their units.
2. Write one equation for each fact of the story.
3. Make the equations simpler, and solve the system with a table, a graph or @prop:tcs-steps.
4. Check the answer in the story, not only in the equations.

::: example ex:tcs-chickens (Chickens and rabbits)
A farm has chickens and rabbits, with 12 heads and 34 legs in all. Find the number of animals of each kind.

Step 1. Let $x$ be the number of chickens and $y$ the number of rabbits.

Step 2. The heads give $x + y = 12$. The legs give $2x + 4y = 34$.

Step 3. Divide the second equation by 2, as @prop:tcs-multiply allows: $x + 2y = 17$. Then use @prop:tcs-steps with $a = 1$, $b = 2$, $c = 17$ and $s = 12$: $x = \frac{17 - 2 \times 12}{1 - 2} = \frac{-7}{-1} = 7$, and $y = 12 - 7 = 5$. @fig:tcs-chickens shows the two lines and their meeting point.

Step 4. Check in the story: 7 chickens and 5 rabbits have $7 + 5 = 12$ heads and $7 \times 2 + 5 \times 4 = 14 + 20 = 34$ legs. The farm has 7 chickens and 5 rabbits.
:::

::: figure fig:tcs-chickens {fig=s14-tcs-chickens width=0.55}
The heads give the line $x + y = 12$, and the legs give the line $x + 2y = 17$. They meet at $(7, 5)$: 7 chickens and 5 rabbits.
:::

Step 4 asks for more than the equations. In a story, the unknowns often must be whole numbers, or must not be negative. A system can have a solution that the story does not allow.

::: example ex:tcs-impossible (A non-example: a story with no answer)
A farm has chickens and rabbits, with 10 heads and 25 legs. The system is $x + y = 10$, $2x + 4y = 25$. By @prop:tcs-steps, $x = \frac{25 - 40}{2 - 4} = \tfrac{15}{2}$ and $y = \tfrac{5}{2}$. The system has a solution, but the story has none: there is no half of a chicken. Each animal has an even number of legs, so 25 legs are impossible.
:::

A story needs two different facts. Suppose a rectangle has the perimeter 30 m, and half of its perimeter is 15 m. With the width $x$ m and the length $y$ m, the facts give $2x + 2y = 30$ and $x + y = 15$. By @prop:tcs-multiply these two equations have the same solutions, so the second fact says nothing new. The system has infinitely many solutions, and the story does not fix the rectangle.

::: pitfall pit:tcs-units (Two units in one story)
A trip of 35 km takes 2 hours: $x$ hours on foot at 5 km per hour, and $y$ hours by bus at 30 km per hour. Bao writes $x + y = 120$ for the time in minutes and $5x + 30y = 35$ with hours. His two equations use different units for the same unknowns, so the system is wrong. In hours, $x + y = 2$, and @prop:tcs-steps gives $x = \frac{35 - 60}{5 - 30} = 1$ and $y = 1$. Choose one unit for each unknown, and keep it in every equation.
:::

::: check chk:tcs-stories
1. Two numbers have the sum 25, and one of them is 4 times the other. Write a system and find the numbers.
2. A farm has chickens and cows, with 5 heads and 16 legs. How many animals of each kind are there?
3. Make the equation $3x + 6y = 21$ simpler with @prop:tcs-multiply. Is $(1, 3)$ a solution of both forms?
4. A shop sells pens at 3 each and notebooks at 5 each. Hoa buys 8 items for 30. How many pens and how many notebooks does she buy?
:::
