---
title: Who decides?
---

Nine voters choose between two candidates. Each voter flips a fair coin, and the votes are independent. We compare two rules. In the first rule the majority of the nine votes wins. In the second rule the voters sit in three committees of three. Each committee takes the majority of its three votes, and the majority of the three committees wins.

Both rules are fair to the two candidates. If every voter changes the vote, the result changes too. So each candidate wins with probability $\frac{1}{2}$. But the rules do not give a voter the same power.

Fix voter 1, and fix the votes of the other eight. Voter 1 decides the result if the two values of the first vote give two different results. Under the majority this happens when the other eight votes split four to four. That is $\binom{8}{4} = 70$ of the $256$ ways to vote for the other eight, so the probability is $\frac{70}{256} \approx 0.273$.

Under the committees, voter 1 decides when two things happen. The two other members of the first committee split, so voter 1 decides the committee. This has probability $\frac{1}{2}$. The two other committees split, so the first committee decides the result. This has probability $\frac{1}{2}$ too, and it is independent of the first event. So voter 1 decides with probability $\frac{1}{4} = 0.25$. @fig:infl-committees shows one profile of votes.

::: figure fig:infl-committees {fig=d9-infl-committees width=0.8}
Nine votes in three committees. A filled dot is the vote "true" ($-1$) and a hollow dot the vote "false" ($1$). The first two committees and the result are "true". The four voters with a ring decide the result: if one of them changes the vote, the result changes. A program counts the profiles and finds that each voter decides in $128$ of the $512$ profiles.
:::

So the majority gives each voter a little more power, $0.273$ against $0.25$. The sum over the nine voters is $\frac{630}{256} \approx 2.46$ for the majority and $\frac{9}{4} = 2.25$ for the committees. This chapter calls these numbers the influences and the total influence. Three questions come up at once. Which fair rule gives the largest total power to the voters? Can a rule be fair and still give every voter only a small power? How small can the largest power be, if the rule is fair?

The chapter answers the first question for increasing rules: the majority. For the second it proves a lower bound, the inequality of Poincaré, and it builds the tribes function. This rule is nearly fair, and its voters all have power about $\ln n / n$. Chapter 7 shows that $\ln n / n$ is the right order.

::: check chk:infl-opening

1. Under the majority of $5$ voters, in how many of the $16$ profiles of the others does voter 1 decide?
2. Under the committees, does voter 1 decide when the other two members of the first committee vote alike?
3. Why does a rule $f$ with $f(-x) = -f(x)$ give each candidate the probability $\frac{1}{2}$?
:::
