---
title: Substitution in stories
---

Many stories give one quantity in terms of another. Examples are "the length is 4 m less than three times the width", "an adult ticket costs twice a child ticket", "the marbles are shared in the ratio $3 : 5$". Such a sentence gives an equation that is already solved for one unknown. So substitution is often the natural method for a story. In this section we solve stories by substitution, and we prove a rule for sharing in a ratio.

## A field

@fig:sub-field shows a field whose two sides are linked by one sentence.

::: figure fig:sub-field {fig=s14-sub-field width=0.55}
A field with width $x$ m and length $y = 3x - 4$ m. Its perimeter is 64 m. Substitution gives $x = 9$ and $y = 23$.
:::

::: example ex:sub-field (The field)
A field has the shape of a rectangle. Its length is 4 m less than three times its width, and its perimeter is 64 m. Find its width and its length.

Step 1. Let the width be $x$ m and the length $y$ m. The facts give $y = 3x - 4$ and $2x + 2y = 64$. The first equation is solved for $y$.

Step 2. Substitute: $2x + 2(3x - 4) = 64$.

Step 3. Expand: $2x + 6x - 8 = 64$, so $8x = 72$ and $x = 9$.

Step 4. Then $y = 3 \times 9 - 4 = 23$.

Check in the story: $3 \times 9 - 4 = 23$, and $2 \times 9 + 2 \times 23 = 18 + 46 = 64$. The field is 9 m wide and 23 m long.
:::

## Sharing in a ratio

In S9 we shared a quantity in a [[ratio]] with a bar model. To share $s$ in the ratio $a : b$ means to find $x$ and $y$ with $x + y = s$ and $x : y = a : b$. The second condition says that $\frac{x}{y} = \frac{a}{b}$, that is, $bx = ay$. Substitution gives a rule for every such share.

::: proposition prop:sub-ratio (Sharing in a ratio)
Let $a$ and $b$ be positive numbers, and let $s$ be a number. The system $x + y = s$, $bx = ay$ has exactly one solution:
$$x = \frac{as}{a + b}, \qquad y = \frac{bs}{a + b}.$$
:::

::: proof
Since $a \neq 0$, the equation $bx = ay$ gives $y = \frac{bx}{a}$. Substitute into $x + y = s$: $x + \frac{bx}{a} = s$. Multiply both sides by $a$: $ax + bx = as$, that is, $(a + b)x = as$. Since $a + b$ is positive, it is not 0, so $x = \frac{as}{a + b}$ is the only solution. Then
$$y = \frac{b}{a} \times \frac{as}{a + b} = \frac{bs}{a + b}.$$
Each step is reversible, so this pair is the only solution of the system, by @thm:sub-works.
:::

The rule says: divide $s$ into $a + b$ equal parts, and give $a$ parts to $x$ and $b$ parts to $y$. This is the bar model of S9, as @fig:sub-ratio shows.

::: figure fig:sub-ratio {fig=s14-sub-ratio width=0.75}
Sharing 40 in the ratio $3 : 5$. The bar has $3 + 5 = 8$ equal parts, and each part is $40 \div 8 = 5$. So the shares are $3 \times 5 = 15$ and $5 \times 5 = 25$.
:::

::: example ex:sub-ratio (Marbles)
Lan and Bao share 40 marbles in the ratio $3 : 5$. How many does each get?

Step 1. Let Lan get $x$ and Bao get $y$. Then $x + y = 40$ and $5x = 3y$, so $y = \frac{5x}{3}$.

Step 2. Substitute: $x + \frac{5x}{3} = 40$.

Step 3. Multiply by 3: $3x + 5x = 120$, so $8x = 120$ and $x = 15$.

Step 4. Then $y = \frac{5 \times 15}{3} = 25$.

Check: $15 + 25 = 40$, and $15 : 25 = 3 : 5$, since both sides of $5 \times 15 = 3 \times 25$ are 75. This agrees with @prop:sub-ratio: $x = \frac{3 \times 40}{8} = 15$.
:::

::: example ex:sub-tickets (Tickets)
An adult ticket costs twice as much as a child ticket. Three adult tickets and four child tickets cost 60 in all. Find the price of each ticket.

Step 1. Let a child ticket cost $c$ and an adult ticket cost $a$. Then $a = 2c$ and $3a + 4c = 60$.

Step 2. Substitute: $3(2c) + 4c = 60$.

Step 3. So $10c = 60$ and $c = 6$.

Step 4. Then $a = 2 \times 6 = 12$.

Check: $12 = 2 \times 6$ and $36 + 24 = 60$. A child ticket costs 6 and an adult ticket costs 12.
:::

::: example ex:sub-no-share (A non-example: a share that is not whole)
Can 40 marbles be shared in the ratio $3 : 4$? The system $x + y = 40$, $4x = 3y$ has a solution: $x = \frac{120}{7}$ and $y = \frac{160}{7}$, by @prop:sub-ratio. But a marble cannot be cut. So the story has no answer, although the system has one. A solution of the system is an answer to the story only if it makes sense in the story.
:::

::: pitfall pit:sub-answer (Answer the question)
In @ex:sub-field, Bao finds $x = 9$ and stops. But the question asks for the width and the length. Write the answer as a sentence with units: "The field is 9 m wide and 23 m long." Also check the answer in the words of the story, not only in your equations. If you wrote a wrong equation, the pair can pass the check in your equations and still fail the story.
:::

::: check chk:sub-stories
1. Share 36 in the ratio $4 : 5$.
2. A rectangle has a perimeter of 50 cm. Its length is 5 cm more than its width. Find its width and its length.
3. A pen costs three times as much as a pencil. Two pens and five pencils cost 33 in all. Find the price of each.
4. One number is 2 more than three times another number, and their sum is 22. Find the two numbers.
:::
