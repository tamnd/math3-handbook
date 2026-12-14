---
title: Unknowns on both pans
---

Let us solve Mia's puzzle with the balance of @fig:bot-opening. Call the number of marbles in one bag $x$. The left pan holds $3x + 4$ marbles and the right pan holds $x + 10$ marbles. The pans are level, so the equation is

$$
3x + 4 = x + 10.
$$

The unknown is on both sides. We cannot undo the operations one by one, because the right side also changes when $x$ changes. But a level balance stays level when we take the same thing from both pans. So we take one bag from each pan, as in @fig:bot-take-x.

::: figure fig:bot-take-x {fig=s11-bot-take-x width=1.0}
Take one bag from each pan. In (a) the crossed bags go. In (b) the left pan holds $2x + 4$, the right pan holds $10$, and the balance is still level.
:::

Now the bags are on the left pan only. The equation $2x + 4 = 10$ is an equation of Chapter 6. Take 4 marbles from each pan, as in @fig:bot-take-units.

::: figure fig:bot-take-units {fig=s11-bot-take-units width=1.0}
Take 4 marbles from each pan. In (a) the crossed squares go. In (b) two bags balance 6 marbles, so $2x = 6$.
:::

Two bags balance 6 marbles, so one bag balances half of them. Halve both pans, as in @fig:bot-halve.

::: figure fig:bot-halve {fig=s11-bot-halve width=1.0}
Keep half of each pan. One bag balances 3 marbles, so $x = 3$.
:::

So each bag holds 3 marbles. We check the answer with the first balance. With $x = 3$ the left pan holds $3 \cdot 3 + 4 = 13$ marbles, and the right pan holds $3 + 10 = 13$. The pans are level. With another number the balance tilts. @fig:bot-check shows the pans for $x = 2$ and for $x = 3$.

::: figure fig:bot-check {fig=s11-bot-check width=1.0}
Each bag is shown as its marbles. In (a) a bag holds 2 marbles: the pans hold 10 and 12, and the balance tilts. In (b) a bag holds 3 marbles: both pans hold 13, and the balance is level.
:::

## The balance method

We write each move of the balance as a line of symbols. The name of the move is on the right.

$$
\begin{aligned} 3x + 4 &= x + 10 && \text{the first equation} \\ 2x + 4 &= 10 && \text{take } x \text{ from both sides} \\ 2x &= 6 && \text{take 4 from both sides} \\ x &= 3 && \text{divide both sides by 2} \end{aligned}
$$

Each move is a move of Chapter 5, done on both sides. A move on both sides changes the equation into an [[equivalent-equations|equivalent equation]], with the same [[solution-set|solution set]]. So the last line gives the solution of the first line.

The first move is new. In Chapter 5 we added or took away a number. Here we take away the [[term]] $x$, whose value we do not know. This is also safe. For each number $x$, both sides lose the same amount, so a true equation stays true and a false one stays false.

::: algorithm alg:bot-balance (The balance method)
To solve an equation with the unknown on both sides:

1. Find the side with fewer unknowns. Take that many unknowns from both sides.
2. Take the units next to the unknowns from both sides, or add them to both sides.
3. Divide both sides by the number of unknowns that is left.
4. Check: substitute the answer in each side of the first equation.
:::

We take the smaller number of unknowns. Then the unknowns that are left are on one side, and there are more than zero of them.

::: example ex:bot-five-two (Five bags against two)
Solve $5x + 1 = 2x + 7$.

Step 1. The right side has fewer unknowns. Take $2x$ from both sides: $3x + 1 = 7$.

Step 2. Take 1 from both sides: $3x = 6$.

Step 3. Divide both sides by 3: $x = 2$.

Step 4. Check: $5 \cdot 2 + 1 = 11$ and $2 \cdot 2 + 7 = 11$. Both sides are 11, so $x = 2$ is the solution.
:::

The unknowns can also end on the right side. That is no problem: the equation $6 = 2x$ says the same thing as $2x = 6$.

::: example ex:bot-right-side (The unknowns end on the right)
Solve $x + 9 = 4x$.

Step 1. The left side has fewer unknowns. Take $x$ from both sides: $9 = 3x$.

Step 2. There are no units next to $3x$, so there is nothing to take.

Step 3. Divide both sides by 3: $3 = x$, which is $x = 3$.

Step 4. Check: $3 + 9 = 12$ and $4 \cdot 3 = 12$.
:::

A non-example shows where the balance does not help. In $x + 5 = x + 2$, take $x$ from both sides. You get $5 = 2$, which is false. No number makes it true, so the first equation has no solution. Chapter 12 is about such equations.

::: pitfall pit:bot-one-pan (A move on one pan only)
A learner writes $3x + 4 = x + 10$ and then $2x + 4 = x + 10$. The $x$ came off the left pan only, so the balance tilts. The new equation has the solution $6$, and $6$ is not a solution of the first one. Say each move aloud with the words "from both sides".
:::

::: check chk:bot-pans
1. Solve $4x + 2 = x + 11$ with the balance method.
2. Solve $2x + 10 = 7x$.
3. Ali writes $6x + 1 = 2x + 9$ and then $4x + 1 = 9$. Which move did Ali make?
4. Is $x = 5$ a solution of $3x - 1 = 2x + 4$? Check by substitution.
:::
