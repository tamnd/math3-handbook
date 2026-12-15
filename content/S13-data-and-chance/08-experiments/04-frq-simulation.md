---
title: Simulation
---

Leo scores a penalty with the probability 0.7. How often does he score all three penalties of a game? He cannot shoot thousands of penalties to find out. But a die, a spinner or a list of random digits can do the experiment for him, much faster.

## Experiments with digits and dice

::: definition def:frq-simulation (Simulation) {lean="none: the school name for a model experiment with dice or random digits that has the same probabilities as the real experiment"}
A **simulation** of an experiment is a second experiment, with dice, coins, spinners or random digits, that has the same probabilities as the first. We run many trials of the simulation and use their relative frequencies as experimental probabilities of the first experiment.
:::

Random digits are digits from 0 to 9, each equally likely, chosen independently of each other. A computer or a calculator can make them, and so can a spinner with 10 equal parts.

::: proposition prop:frq-digits (Digits for a probability)
Pick $k$ of the ten digits. Then one random digit is one of them with the probability $\tfrac{k}{10}$. In the same way, $k$ of the hundred pairs of digits from 00 to 99 come up with the probability $\tfrac{k}{100}$.
:::

::: proof
One random digit has the ten equally likely outcomes 0, 1, ..., 9. The event "one of the $k$ chosen digits" contains $k$ of them, so its probability is $\tfrac{k}{10}$, by the definition of @sec:prb-ratio. A pair of random digits has the hundred equally likely outcomes 00, 01, ..., 99, and the same argument gives $\tfrac{k}{100}$.
:::

So the digits 0 to 6, seven of the ten digits, give a goal with the probability 0.7. @fig:frq-sim shows 20 trials of Leo's three penalties.

::: figure fig:frq-sim {fig=s13-frq-sim width=0.95}
Twenty blocks of three random digits, one block for each game of three penalties. The digits 0 to 6 stand for a goal, and 7 to 9 for a miss. The seven shaded blocks have three goals.
:::

::: example ex:frq-penalties (Three goals in a row)
Estimate the probability that Leo scores all three penalties.

Step 1. Choose a model: one random digit for each penalty, with 0 to 6 for a goal and 7 to 9 for a miss. By @prop:frq-digits, a goal has the probability 0.7.

Step 2. Choose a trial: a block of three digits is one game.

Step 3. Run the trials. @fig:frq-sim has 20 blocks. A block shows three goals when it has no 7, 8 or 9. These are 420, 135, 062, 644, 032, 535 and 363: seven blocks.

Step 4. The experimental probability is $\tfrac{7}{20} = 0.35$. Chapter 9 counts the outcomes and finds the exact value 0.343.
:::

A die gives six equally likely outcomes, so it can simulate probabilities in sixths. The next example also shows that a simulation can answer questions about how long we wait.

::: example ex:frq-cards (Collecting three cards)
Each box of cereal holds one of three cards, A, B and C, each equally likely. How many boxes does Mai need to buy to collect all three cards?

Step 1. Model: roll a die for each box. The faces 1 and 2 give card A, 3 and 4 give card B, and 5 and 6 give card C.

Step 2. Trial: roll until all three cards appear, and count the rolls.

Step 3. Mai runs five trials. The rolls 1, 4, 2, 6 take 4 boxes, and the rolls 3, 3, 5, 4, 1 take 5 boxes. Then 6, 2, 3 take 3 boxes, 2, 1, 2, 5, 6, 4 take 6 boxes, and 4, 5, 3, 3, 1 take 5 boxes.

Step 4. The mean of the five results is $\tfrac{4 + 5 + 3 + 6 + 5}{5} = \tfrac{23}{5} = 4.6$ boxes. With more trials the mean settles down; a later volume shows that it settles near 5.5 boxes.
:::

::: example ex:frq-coin-model (A non-example: a coin for the penalties)
Mai wants to simulate Leo's penalties with a coin: a head is a goal and a tail is a miss. This is not a simulation of Leo's penalties, because a head has the probability 0.5 and a goal 0.7. The model must have the same probabilities as the real experiment.
:::

::: pitfall pit:frq-few-trials (Twenty trials are a start, not an answer)
Twenty blocks gave 0.35, close to 0.343. Another 20 blocks could give 0.2 or 0.5. A simulation is cheap, so run many trials, or pool the trials of the whole class, as in @sec:frq-estimate.
:::

::: check chk:frq-simulation
1. Which digits can simulate an event with the probability 0.4?
2. How can a die simulate a spinner with the probability $\tfrac{1}{3}$ for red?
3. How can pairs of digits simulate an event with the probability 0.35?
4. In @fig:frq-sim, in how many blocks did Leo miss all three penalties? What is the experimental probability of this event?
:::
