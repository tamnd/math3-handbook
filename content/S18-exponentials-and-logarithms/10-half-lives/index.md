---
title: Half-lives and doubling times
---

A cup of coffee has about 100 mg of caffeine. The body removes caffeine slowly. In many adults one half of it has gone after 5 hours, and one half of the rest after 5 more hours. You drink the cup at 8:00. At 13:00 about 50 mg are left in your body, at 18:00 about 25 mg, and at 23:00 about 12.5 mg (@fig:hlf-opening).

::: figure fig:hlf-opening {fig=s18-hlf-opening width=0.9}
The caffeine of one cup of coffee in the body, with the half-life 5 hours. Every 5 hours the amount falls to one half: 100, 50, 25, 12.5 and 6.25 mg. In the first 5 hours the body removes 50 mg, and from 23:00 to 4:00 it removes only 6.25 mg.
:::

When is only 10 mg left, one tenth of the cup? The graph says: after 15 hours and before 20 hours. But when exactly? And why are the steps of 5 hours equal at the start and at the end, when the body removes 50 mg in the first step and about 6 mg in the fourth? In this chapter we answer both questions. The logarithm finds the time, and the laws of exponents prove that the steps are equal. The answer to the first question is $5 \log_2 10 \approx 16.6$ hours, at about 0:36 the next night.

We measure growth by its doubling time and decay by its half-life. We find a rule that bankers do in their heads, and we see why it works. We find the age of old bones and charcoal from their carbon. Last, we draw data on semi-log paper, where an exponential model becomes a straight line.

::: note {for=teachers}
@sec:hlf-doubling-time and @sec:hlf-half-life are the core of the chapter. Both proofs come from $b^{t + s} = b^t b^s$, and students should see that the start $t$ drops out. @sec:hlf-rule-of-70 proves the rule of 70 with bounds for $\ln(1 + r)$, and it takes $e^x > 1 + x$ from N1 Calculus. Students who skip the proof can still use the rule and its error. @sec:hlf-dating applies the half-life to carbon dating. @sec:hlf-semi-log needs a lesson with semi-log paper or a spreadsheet. The dice of @ex:hlf-dice make a good class experiment: 200 dice and 20 minutes are enough.
:::

## Goals

After this chapter you can:

1. prove that an exponential model doubles, or halves, in the same time from every start, and compute this time with logarithms;
2. write a model in the form $a \cdot 2^{t/T}$ or $a \left(\frac12\right)^{t/H}$, and find $T$ or $H$ from two measurements;
3. use the rule of 70, explain why it works, and give a bound for its error;
4. find the age of a sample from the fraction of its carbon-14;
5. draw data on a semi-log graph, decide if an exponential model fits, and read the model from a line.

## What you need

From Chapter 1 you need growth and decay by a factor, and from Chapter 4 the exponential model $Q(t) = a \cdot b^t$ with its graph. From Chapter 6 you need the number $e$ and continuous compounding. From Chapter 7 you need the logarithm: $\log_b x$ is the exponent $y$ with $b^y = x$, $\log$ is the common logarithm and $\ln$ the natural logarithm. From Chapter 8 you need the laws of logarithms and the change of base (@thm:logl-change).
