---
title: A vote with errors
---

Nine voters choose between two candidates, and each vote is a sign, $1$ or $-1$. A machine reads the votes, and it reads each vote wrongly with probability $\frac{1}{10}$, independently of the other votes. Then a rule $f$ computes the winner from the nine signs that the machine reads. How often is the winner from the read votes not the winner from the true votes?

The answer depends on the rule. Take the votes uniform and independent, as in Chapter 2. The program in `examples/D9/noise` computes the probability for three rules, with the methods of @sec:nstb-operator.

| Rule | Probability that the winner changes | Decimal |
| --- | --- | --- |
| the dictator $x_1$ | $\frac{1}{10}$ | $0.1$ |
| the majority $\mathrm{Maj}_9$ | $\frac{112579111}{640000000}$ | $0.17590$ |
| the parity $\chi_{[9]}$ | $\frac{1690981}{3906250}$ | $0.43289$ |

For the dictator the winner changes exactly when the machine reads the first vote wrongly. For the parity it changes when the machine reads an odd number of the nine votes wrongly. By the binomial theorem this probability is $\frac{1}{2}(1 - 0.8^9)$, almost $\frac{1}{2}$, so the read votes tell you almost nothing about the true winner. The majority is in between. It is fair to the two candidates and to the nine voters, and it changes the winner in less than $18$ percent of the elections. @fig:nstb-flip shows one election in which a single wrong vote changes the winner.

::: figure fig:nstb-flip {fig=d9-nstb-flip width=0.8}
Nine votes and the votes that the machine reads. A filled dot is the vote $-1$ ("true") and a hollow dot the vote $1$ ("false"). The machine reads the fourth vote wrongly. Five true votes are $-1$, but only four read votes are $-1$, so the majority of the read votes has the other winner.
:::

The second row of @fig:nstb-flip is a copy of the first row with noise. This chapter studies such pairs of inputs. The mean of $f(x) f(y)$ over a true input $x$ and its noisy copy $y$ is the noise stability of $f$. Its Fourier formula is $\sum_S \rho^{|S|} \hat{f}(S)^2$, where $\rho = 1 - 2 \cdot \frac{1}{10} = 0.8$ is the correlation of a true bit and its copy. So the weight at a high level is lost first under noise: the weight of a parity of $9$ bits enters this sum with the factor $0.8^9 \approx 0.13$.

The same formula helps with a circle that Condorcet described in 1785. Three candidates meet in pairs, and the majority decides each pair. Then the three results can make a circle, with $a$ above $b$, $b$ above $c$ and $c$ above $a$. The probability of a circle follows from the noise stability at the correlation $-\frac{1}{3}$. From this formula, Arrow's theorem follows in a few lines: among the rules that respect unanimous votes, only a dictator never gives a circle.

The chapter goes as follows. @sec:nstb-operator defines the noise operator $T_\rho$ and gives its Fourier formula. @sec:nstb-majority proves that the noise stability of the majority tends to $\frac{2}{\pi} \arcsin \rho$. @sec:nstb-condorcet to @sec:nstb-robust treat elections with three candidates and Arrow's theorem. @sec:nstb-peres and @sec:nstb-sequences ask which functions stay stable under noise, and which lose all their information.

::: check chk:nstb-opening

1. With the dictator, the machine reads each vote wrongly with probability $\frac{1}{4}$. How often does the winner change?
2. Show that the parity of $3$ votes changes its winner with probability $\frac{1}{2}(1 - 0.8^3)$ when each error has the probability $\frac{1}{10}$.
3. Why does a rule that is a constant never change its winner?
:::
