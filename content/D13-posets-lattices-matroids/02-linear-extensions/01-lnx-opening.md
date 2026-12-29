---
title: One question to a judge
---

Three runners $a$, $b$ and $c$ finish a race, and no two of them finish at the same time. You did not see the finish. You know only one fact: $a$ finished before $b$. Nothing is known about $c$. A judge saw the whole race. The judge answers questions of one kind: "did $x$ finish before $y$?" You want the full order of the finish with as few questions as possible.

Three orders of the finish agree with your fact. From first to last they are
$$ c \, a \, b, \qquad a \, c \, b, \qquad a \, b \, c . $$ {#eq:lnx-three-orders}
In each of them, $a$ comes before $b$, and $c$ takes one of the three places. @fig:lnx-judge draws the known fact as a poset, with $a$ below $b$ and $c$ apart, and the three orders as three columns.

Which question should you ask first? The question "did $a$ finish before $b$?" is useless, since you know the answer. The question "did $a$ finish before $c$?" has the answer no in one order, $c \, a \, b$, and the answer yes in two orders. So it splits the three orders 1 to 2. The question "did $b$ finish before $c$?" also splits them 1 to 2: yes in $a \, b \, c$ only.

No question splits the three orders better. An answer leaves a whole number of orders, so one of the two answers leaves at least two of the three. In the worst case you need two questions, and two are sufficient. After the answer "yes" to "$a$ before $c$?", the question "$b$ before $c$?" separates the remaining two orders.

Now take any set of runners and any set of known facts. Each fact says that one runner finished before another, and the facts do not contradict each other. Is there always a question that splits the possible orders at least 1 to 2, unless only one order is left? Then at most two thirds of the orders survive each answer, and the number of questions grows slowly. This is the $1/3$-$2/3$ conjecture. S. S. Kislitsyn stated it in 1968. Two proofs were claimed in December 2026, and neither was refereed on 29 December 2026. @sec:lnx-known gives the details. This chapter proves the conjecture for one important case.

The facts form a poset $P$ on the runners, and the possible orders of the finish are the linear extensions of $P$. @sec:lnx-extensions defines them and proves their first properties. @sec:lnx-counting and @sec:lnx-forests count them, and @sec:lnx-order-polynomial finds their number in a polynomial. @sec:lnx-balance measures how well a question splits them. @sec:lnx-width-two states the conjecture and proves it for posets of width $2$. @sec:lnx-known says what is known for other posets.

All posets in this chapter are finite. We write $n$ for the number of elements of the poset $P$.

::: check chk:lnx-opening

1. Four runners finish a race. You know that $a$ finished before $b$ and that $c$ finished before $d$. List the possible orders of the finish, and find a question that splits them 3 to 3.
2. You know only that $a$ finished before $c$ and that $b$ finished before $c$. How many orders are possible, and which question separates them?
3. With five possible orders, what is the best split that a question can give? Why is it never better than 2 to 3?
:::
