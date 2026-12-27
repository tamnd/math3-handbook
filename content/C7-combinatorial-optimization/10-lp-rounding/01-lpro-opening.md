---
title: Two thirds of a fire station
---

A station at a site is near to some districts, and this table is all that matters in @fig:lpro-opening.

| Site | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Districts | a, b, c | a, d | b, d | c, d | e, f | f, g | e, g |

Find a plan with few stations before you read on. The sites 1, 2, 5 and 6 are one. Can three stations be enough?

## Parts of stations

Give each site $i$ a number $x_i$, with $x_i = 1$ for a station and $x_i = 0$ for none. The district a needs $x_1 + x_2 \ge 1$, the district d needs $x_2 + x_3 + x_4 \ge 1$, and so on. We want the smallest sum. Now allow all real numbers $x_i \ge 0$. This is the linear program
$$ \min \sum_{i=1}^{7} x_i \quad \text{subject to} \quad \sum_{i \text{ near } p} x_i \ge 1 \ \text{ for each district } p, \qquad x \ge 0 . $$ {#eq:lpro-stations}
Each real plan is a feasible vector, and its number of stations is the value of this vector. So @eq:lpro-stations is a relaxation of our problem (@def:gopt-relaxation), and its value $L$ is at most the smallest number of stations. The program returns
$$ x = \bigl( \tfrac23, \tfrac13, \tfrac13, \tfrac13, \tfrac12, \tfrac12, \tfrac12 \bigr), \qquad L = \tfrac53 + \tfrac32 = \tfrac{19}{6} . $$
Check two districts. For a we have $\frac23 + \frac13 = 1$, and for d we have $\frac13 + \frac13 + \frac13 = 1$. The number of stations in a real plan is an integer, and it is at least $\frac{19}{6} > 3$. So three stations are not enough, and our plan with four is a best one.

## A proof without the program

Must we trust the computer that $\frac{19}{6}$ is the minimum? No. Let each district offer an amount of money for a station near it. The districts a, b, c offer $\frac13$ each, d offers $\frac23$, and e, f, g offer $\frac12$ each. Now look at each site. The districts near site 1 offer $\frac13 + \frac13 + \frac13 = 1$. The districts near site 2 offer $\frac13 + \frac23 = 1$, and near site 5 they offer $\frac12 + \frac12 = 1$. In the same way each site gets offers of exactly 1. In a real plan each district is near some station. If we add the offers over all stations, each offer is counted at least once. So
$$ \text{number of stations} \ \ge \ \tfrac13 + \tfrac13 + \tfrac13 + \tfrac23 + \tfrac12 + \tfrac12 + \tfrac12 = \tfrac{19}{6} . $$
The offers are a feasible solution $y$ of the dual program: maximize the sum of the $y_p$, such that no site gets more than 1. By @prop:pldy-duality every feasible $y$ gives a lower bound, and the best $y$ gives the value $L$. This is important for the chapter. *We do not need the best dual solution.* Any feasible one proves something.

## From parts to a plan

How do we get a real plan from $x$? The first idea is the usual rounding: build a station if $x_i \ge \frac12$. This gives the sites 1, 5, 6 and 7, and now the district d has no station near it. Its three sites have only $\frac13$ each.

The number of terms tells us where to put the border. Each district is near at most three sites. The three numbers have at least the sum 1, so one of them is at least $\frac13$. If we build at each site with $x_i \ge \frac13$, then each district gets a station. And each station is paid by its part: $1 \le 3 x_i$. So this plan has at most $3L$ stations. Here it builds at all seven sites, and $3L = 9.5$.

Seven stations are a bad plan when four are enough. But look at what we have proved. The argument used no property of this town, except that no district has more than three sites. For each such town, with thousands of districts, the plan has at most three times as many stations as the best one. We know this without knowing the best one.

## The pattern

All proofs of this chapter compare three numbers. Let $L$ be the value of the program, $\operatorname{opt}$ the cost of a best solution, and $F$ the solution that our algorithm returns. If we can show that $c(F) \le \rho L$, then
$$ L \le \operatorname{opt} \le c(F) \le \rho L \le \rho \cdot \operatorname{opt} . $$ {#eq:lpro-pattern}
So the algorithm has the ratio $\rho$ in the sense of @def:gopt-ratio. The inequality $c(F) \le \rho L$ says more than this ratio. It bounds the cost by a number that we can compute. In one run the quotient $c(F)/L$ is often much smaller than $\rho$, and then we know that this run went well. A dual solution with the value $D \le L$ in the place of $L$ does the same service.

The pattern also has a limit. We have $\operatorname{opt} \le c(F)$, so the quotient $\operatorname{opt} / L$ of an instance is a lower bound for every $\rho$ that we can prove in this way. For our town it is $4 : \frac{19}{6} = \frac{24}{19} \approx 1.26$. If there are instances of a problem with $\operatorname{opt}/L$ near to 2, then no proof against $L$ gives a ratio below 2. One needs another program or another idea.

For a problem with a maximum all signs turn around. There $L$ is an upper bound, and we want $c(F) \ge \rho L$ with a number $\rho \le 1$.

The rest of the chapter is a list of ways to find $F$. We round up (Section 10.2), we choose greedily and find $y$ afterwards (Section 10.3), and we use $x$ as probabilities (Section 10.4). Then we let $y$ grow and buy what is paid (Sections 10.5 to 10.7). In the end we use the shape of a corner of the program (Section 10.8).

::: check chk:lpro-opening
1. Verify the districts b and g for $x$, and the sites 4 and 7 for the offers.
2. For the program, the four districts a, b, c, d together need $\frac53$ of a station. How many real stations do they need? What do the other three need in the program and in reality?
3. The site 1 closes. What do the districts a, b, c force now, and what is the value of the new program?
4. A plan costs 12, and a feasible dual solution has the value 10. What do you know about the cost of a best plan?
:::
