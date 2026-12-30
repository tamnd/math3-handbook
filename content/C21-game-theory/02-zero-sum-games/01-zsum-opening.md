---
title: Hide and seek
---

A robber hides in one of three boxes, and at the same time a guard chooses one box to search. If she searches the box with the robber in it, she finds him with the probability $d_i$, where
$$ d_1 = 1 , \qquad d_2 = \tfrac12 , \qquad d_3 = \tfrac13 . $$
If she searches another box, she finds nothing. The guard is the row player and wants to find the robber; the robber is the column player and wants to stay hidden. The payoff to the guard is the probability of a find, and the robber loses what the guard gains. So the game has the matrix $A = \operatorname{diag}(1, \frac12, \frac13)$: row $i$ is the search of box $i$, and column $j$ is the hiding place $j$.

No pair of pure choices is stable. If the robber always hides in box $3$, the guard searches box $3$; then the robber moves to box $1$, and so on. So each player chooses at random. Suppose that the robber hides in box $j$ with the probability $y_j$. A search of box $i$ then finds him with the probability $d_i y_i$, and the guard searches a box where $d_i y_i$ is largest. So the robber wants to make the largest of the three numbers $d_i y_i$ as small as possible. He does best when the three numbers are equal, since otherwise a shift of a little probability from the boxes with the largest number to a box with a smaller one makes the largest number smaller. So $y_i$ is proportional to $1/d_i$:
$$ y = \left( \tfrac16, \tfrac13, \tfrac12 \right) , \qquad d_1 y_1 = d_2 y_2 = d_3 y_3 = \tfrac16 . $$
With this mixture the robber is found with the probability $\frac16$, whatever the guard does.

Now take the side of the guard. If she searches box $i$ with the probability $x_i$, a robber in box $j$ is found with the probability $x_j d_j$. The same argument gives $x = (\frac16, \frac13, \frac12)$, and then every hiding place gives the find probability $\frac16$. So the guard can guarantee $\frac16$, and the robber can guarantee that the guard gets no more than $\frac16$. Neither player can do better against a careful opponent, and the number
$$ \frac16 = \frac{1}{1/d_1 + 1/d_2 + 1/d_3} $$
is the value of the game. The guard searches the hard box most often, and the robber hides there most often. Neither of them chooses this box always.

This chapter makes the argument general. @sec:zsum-saddle defines the values of a game that a player can guarantee, and @sec:zsum-minimax proves that with mixed strategies they agree in every matrix game. @sec:zsum-solving gives tools to solve small games, and the last sections extend the theorem to infinite sets of strategies and to games that last for many stages.

::: check chk:zsum-opening
1. With $d = (1, \frac12, \frac13)$, the robber hides in box $1$ with the probability $1$. Which box should the guard search, and what does she get?
2. Find the value of hide and seek with two boxes and $d = (1, \frac14)$.
:::
