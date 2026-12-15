---
title: Rules in the world
---

Many prices follow a rule with two steps. A taxi in Lan's town costs 3 pounds to start, and 2 pounds for each kilometre. @fig:iro-taxi shows the fares.

::: figure fig:iro-taxi {fig=s8-iro-taxi width=1}
The fares of the taxi: 3 pounds to start and 2 pounds for each kilometre. The input is the number of kilometres, and the output is the fare in pounds.
:::

The rule is "$\times 2$, then $+ 3$", or $2k + 3$ with $k$ the number of kilometres. A ride of 4 km costs $2 \times 4 + 3 = 11$ pounds. A ride of 10 km costs 23 pounds.

::: example ex:iro-taxi-back (How far did she go?)
Kim paid 19 pounds for a taxi ride. Run the rule backwards: $19 - 3 = 16$, and $16 \div 2 = 8$. She went 8 km.
:::

::: example ex:iro-cook (Cooking time)
A recipe says: cook a chicken for 40 minutes for each kilogram, and then 20 minutes more. The rule is "$\times 40$, then $+ 20$". A chicken of 2 kg cooks for $80 + 20 = 100$ minutes.
:::

::: pitfall pit:iro-start (Forget the start price)
Ben says: "1 km costs 2 pounds, so 5 km cost 10 pounds." He forgot the 3 pounds to start. A ride of 5 km costs $10 + 3 = 13$ pounds.
:::

## Game: Guess my rule

You need paper and a pencil, and two players or two teams.

1. The rule maker writes a secret rule with one or two steps, such as "$\times 3$, then $- 1$", and hides it.
2. The guesser says an input. The rule maker writes the input and its output in a table, as in @fig:iro-game.
3. The guesser can ask for more inputs. When she is ready, she says a rule.
4. To test it, the rule maker gives a new input, and the guesser must say its output. If she is right, she wins the round. The fewer inputs she asked for, the better.
5. Change places, and play again.

::: figure fig:iro-game {fig=s8-iro-game width=1}
A round of "Guess my rule". Kim asked for the inputs 1, 2 and 5. What is the rule? What is the output for 10?
:::

::: check chk:iro-world
1. In the game of @fig:iro-game, what is the rule? What is the output for 10?
2. A gym costs 10 pounds to join and 5 pounds for each visit. Write the rule, and find the cost of 6 visits.
3. A ride in Lan's taxi cost 27 pounds. How far was it?
:::
