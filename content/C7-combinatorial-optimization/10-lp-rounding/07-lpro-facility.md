---
title: Where to open
---

A chain has six shops and wants to open stores that supply them. Three places are possible, and it costs 4, 2 and 4 to open them. The table has the distances along the streets of a town. Each shop is supplied from the nearest open place. Which places do we open, so that the opening costs plus all distances are as small as possible?

| | Shop 1 | Shop 2 | Shop 3 | Shop 4 | Shop 5 | Shop 6 | Opening |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Place 1 | 3 | 1 | 5 | 4 | 9 | 6 | 4 |
| Place 2 | 5 | 7 | 5 | 2 | 11 | 4 | 2 |
| Place 3 | 1 | 3 | 5 | 6 | 5 | 6 | 4 |

There are seven nonempty sets of places, so you can try them all. The best one opens the places 2 and 3 and costs $6 + 20 = 26$.

::: definition def:lpro-facility (Facility location) {lean="none: Mathlib has no location problems"}
Given are places $1, \dots, m$ with opening costs $f_i \ge 0$, clients $1, \dots, n$, and distances $d_{ij} \ge 0$, with $m, n \ge 1$. The **facility location problem** asks for a nonempty set $O$ of places with the smallest value of
$$ \sum_{i \in O} f_i + \sum_{j=1}^{n} \min_{i \in O} d_{ij} . $$
The problem is *metric* if for all places $i, i'$ and all clients $j, j'$
$$ d_{ij} \le d_{ij'} + d_{i'j'} + d_{i'j} . $$ {#eq:lpro-detour}
:::

The condition says that a way from $j$ to $i$ is not longer than a detour with three parts: from $j$ to $i'$, back to $j'$, and on to $i$. If places and clients are points of a [[metric-space|metric space]], then it holds by the triangle inequality. Without this condition the problem contains set cover, and no constant ratio is possible unless P = NP (@exr:lpro-nonmetric).

## Clients that pay

The program has a number $z_i$ for "open the place $i$" and a number $x_{ij}$ for "the client $j$ goes to $i$":
$$ \min \sum_i f_i z_i + \sum_{i,j} d_{ij} x_{ij} \quad \text{subject to} \quad \sum_i x_{ij} \ge 1 , \quad x_{ij} \le z_i , \quad x, z \ge 0 . $$ {#eq:lpro-facility-program}
The dual program has a number $\alpha_j$ for each client and a number $\beta_{ij}$ for each pair:
$$ \max \sum_j \alpha_j \quad \text{subject to} \quad \alpha_j - \beta_{ij} \le d_{ij} , \quad \sum_j \beta_{ij} \le f_i , \quad \alpha, \beta \ge 0 . $$ {#eq:lpro-facility-dual}
Read it like this. The client $j$ pays $\alpha_j$ in total. A part of it, $d_{ij}$, is for the way to $i$, and the rest $\beta_{ij}$ is a share of the opening cost of $i$. No place may collect more than it costs.

::: algorithm alg:lpro-facility (Two phases of Jain and Vazirani)
**Input.** Opening costs $f_i \ge 0$ and distances $d_{ij} \ge 0$.

**Output.** A nonempty set $O$ of open places, and a feasible solution $(\alpha, \beta)$ of @eq:lpro-facility-dual.

1. *Phase one.* A clock starts at 0. Each client $j$ is active, and $\alpha_j$ is the time. When the time is larger than $d_{ij}$, the client $j$ pays $\beta_{ij} = \alpha_j - d_{ij}$ to the place $i$.
2. If a place $i$ has collected $f_i$, it is *paid*. All active clients with $d_{ij} \le$ time stop, and $\alpha_j$ stays fixed. If an active client reaches the distance $d_{ij}$ to a place $i$ that is paid already, then it stops too. In both cases $i$ is the *witness* of $j$. Phase one ends when all clients have stopped.
3. *Phase two.* Two paid places are in *conflict* if some client has paid a positive share to both. Go through the paid places in the order in which they were paid. Open a place if it is not in conflict with a place that is open.
4. Each client goes to the nearest open place.
:::

At the same time there can be several events. We handle them one after the other, in any order.

::: example ex:lpro-six-shops (Six shops and three places)
At the time 4 the shop 1 pays 1 to the place 1, and the shop 2 pays 3 to it. This is the full cost 4. At the same moment the place 2 has the full 2 from the shop 4, and the place 3 has $3 + 1$ from the shops 1 and 2. So all three places are paid at the time 4. The shops 1, 2, 4 and 6 have a place at a distance of at most 4, and they stop. The shops 3 and 5 reach a paid place at the time 5. We get $\alpha = (4, 4, 5, 4, 5, 4)$ with the sum 26.

The places 1 and 3 are in conflict, because the shops 1 and 2 paid for both. The program opens the place 1 first, then the place 2, and refuses the place 3. The cost is $6 + 24 = 30$. The dual value 26 proves that no plan is cheaper than 26, and the places 2 and 3 reach it. In phase two the order of the places 1 and 3 was a tie, and the program was not lucky.
:::

Why do we need the second phase? If we open all paid places, then the shop 1 has given 3 to the place 3 and 1 to the place 1, but it has only $\alpha_1 = 4$ and also a way to go. One payment would be used twice. After phase two each client pays for at most one open place.

But now some clients have lost their witness. The shop 5 stopped because of the place 3, and this place is closed. How far is its new way? @fig:lpro-facility shows the detour. The witness 3 was refused because of the place 1, and the shop 1 paid for both. So there is a way from the shop 5 to the place 3, from there to the shop 1, and on to the place 1. It has the length $5 + 1 + 3 = 9$, and $9 \le 3 \alpha_5 = 15$.

::: figure fig:lpro-facility {fig=c7-lpro-facility width=0.98}
(a) The shares at the time 4. The shops 1 and 2 give 1 and 3 to the place 1, and 3 and 1 to the place 3. Both places collect their full cost 4. (b) The detour of the shop 5 after the place 3 is closed. The three thick parts have the lengths 5, 1 and 3, and the dashed way to the place 1 is not longer than 9.
:::

::: theorem thm:lpro-facility-location (Jain and Vazirani) {lean="none: the statement is about an algorithm; checked by the Go tests"}
Let the problem be metric. Then @alg:lpro-facility returns a nonempty set $O$ and a feasible solution $(\alpha, \beta)$ of @eq:lpro-facility-dual with
$$ \sum_{i \in O} f_i + \sum_{j} \min_{i \in O} d_{ij} \le 3 \sum_j \alpha_j \le 3L \le 3 \operatorname{opt} , $$
where $L$ is the value of @eq:lpro-facility-program. Phase one has at most $m + n$ events, and $O(mn(m + n))$ operations on numbers are enough.
:::

::: proof
*Phase one.* As long as a client is active, it pays more and more to all places, and all costs are finite. So some place gets paid, and in the end each client stops. Each event pays a place or stops a client. For one event we go through all $mn$ pairs a constant number of times.

*The dual solution.* Put $\beta_{ij} = \max \{0, \alpha_j - d_{ij}\}$ with the final $\alpha_j$. Then $\alpha_j - \beta_{ij} \le d_{ij}$. Let $t_i$ be the time at which the place $i$ is paid. All clients with $d_{ij} \le t_i$ have stopped at this time. A client with $d_{ij} > t_i$ stops at the time $d_{ij}$ or before, so its share is 0. Hence $i$ collects exactly $f_i$. A place that is never paid collects at most $f_i$. So $(\alpha, \beta)$ is feasible. We have also proved this: if $\beta_{ij} > 0$, then $\alpha_j \le t_i$, where $i$ is paid.

*Clients who pay for an open place.* Two open places have no common payer. So if $\beta_{ij} > 0$ for some $i \in O$, then this $i$ is unique. Let $j$ go to $i$. The way and the share cost $d_{ij} + \beta_{ij} = \alpha_j$. These shares are all that the open places collected, so they cover $\sum_{i \in O} f_i$ completely.

*The other clients.* Let $j$ pay to no open place, and let $i$ be its witness. Then $d_{ij} \le \alpha_j$ and $t_i \le \alpha_j$. If $i \in O$, the way costs at most $\alpha_j$. If $i \notin O$, then $i$ is in conflict with some $i' \in O$, and there is a client $j'$ with positive shares for both. So $d_{ij'} < \alpha_{j'}$ and $d_{i'j'} < \alpha_{j'}$. We have seen that $\alpha_{j'} \le t_i$, and so $\alpha_{j'} \le t_i \le \alpha_j$. The detour @eq:lpro-detour, with the names of the two places exchanged, gives
$$ d_{i'j} \le d_{i'j'} + d_{ij'} + d_{ij} \le \alpha_{j'} + \alpha_{j'} + \alpha_j \le 3 \alpha_j . $$

*The sum.* A client of the first kind causes the cost $\alpha_j$, with its share of the opening, and a client of the second kind at most $3 \alpha_j$. The nearest open place is at least as good. There is a paid place, and the first one in the order is open, so $O$ is not empty. Weak duality gives the rest.
:::

A place with $f_i = 0$ is paid at the time 0 and has no payers. So it is in no conflict, and it is always open. This is right, since it costs nothing. If we sort all distances first, phase one runs in $O(mn \log (mn))$ steps [@jainvazirani2001].

::: check chk:lpro-facility
1. Let the program open the place 3 before the place 1. Which places are open then, and what is the cost?
2. There is one place. What does the algorithm do, and what is the ratio of this run?
3. Which two properties of the set $O$ does the proof use? Does it need the order of payment in phase two?
4. Change the distance of the shop 5 to the place 1 to 100. Why does the theorem no longer apply?
:::
