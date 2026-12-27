---
title: Five people, two groups
---

## Signs and products

Give the five people of @fig:sdpr-opening the numbers 1 to 5 around the table. Let $x_i = 1$ if the person $i$ goes to the first room, and $x_i = -1$ for the second room. A product of two signs tells if they are equal. So the number
$$ \frac{1 - x_i x_j}{2} = \begin{cases} 1 & \text{if } i \text{ and } j \text{ are in different rooms,} \\ 0 & \text{if they are in the same room} \end{cases} $$
counts one separated pair. For the five neighbors we want the largest value of
$$ \frac{1 - x_1 x_2}{2} + \frac{1 - x_2 x_3}{2} + \frac{1 - x_3 x_4}{2} + \frac{1 - x_4 x_5}{2} + \frac{1 - x_5 x_1}{2} . $$ {#eq:sdpr-five}
On a walk around the table the room changes an even number of times, because the walk ends where it began. So the value is at most 4, and the signs $1, -1, 1, -1, 1$ reach it.

In a graph with the vertex set $V$ and weights $w_{ij} \ge 0$ on the edges, a set $U \subseteq V$ gives the *cut* $\delta(U)$, the set of the edges with exactly one end in $U$. Its weight is the sum of the weights of these edges. We write $\operatorname{opt}$ for the largest weight of a cut. To find a largest cut is [[np-hard]] [@karp1972], also if all weights are 1 [@garey1979]. So we look for a good cut and for a proof that it is good.

A coin is a first method. Send each vertex to one of the two sides with a fair coin. Then each edge is separated with the probability $\frac12$, so the expected weight of the cut is
$$ \frac12 \sum_{ij} w_{ij} \ge \frac12 \operatorname{opt} . $$ {#eq:sdpr-coin}
The coin does not look at the graph, and it compares its cut with the total weight. For a better ratio we need a better upper bound than the total weight.

## A linear program that sees nothing

Chapter 10 would begin with a linear program. Let $p_i$ be 1 for the first room and 0 for the second room, and let $z_{ij}$ be 1 for a separated pair. A pair can only be separated if one of the two is in the first room, and one of the two is in the second room. This gives the program
$$ \max \sum_{ij} w_{ij} z_{ij} \quad \text{subject to} \quad z_{ij} \le p_i + p_j , \quad z_{ij} \le 2 - p_i - p_j , \quad 0 \le p_i, z_{ij} \le 1 . $$ {#eq:sdpr-linear}
Put $p_i = \frac12$ for each vertex. Then both upper bounds are 1, and all $z_{ij} = 1$ are allowed. So for *every* graph the value is the total weight. For the five people it is 5. The program sees no problem, and its solution $\frac12, \dots, \frac12$ gives no hint how to split.

One can add inequalities for triangles, and @exr:sdpr-triangles does this. In this chapter we change the numbers themselves.

## Unit vectors in the place of signs

A sign is a vector of length 1 on a line. Let us allow more space: each person $i$ gets a unit vector $v_i$ in the plane, and the product $x_i x_j$ becomes the inner product $v_i \cdot v_j$. The signs are the special case in which all vectors are $(1, 0)$ or $(-1, 0)$. So the best value over vectors is at least the best value over signs. In the words of Chapter 1, this is a relaxation.

The term $\frac12 (1 - v_i \cdot v_j)$ is large if the two vectors point in nearly opposite directions. Five vectors cannot do this for all five pairs, but they can share the loss. Turn by 144 degrees from each person to the next one. After five steps we have turned by $720 = 2 \cdot 360$ degrees, so the last person fits to the first one. Each of the five terms has the same value,
$$ \frac{1 - \cos 144^\circ}{2} = 0.904508\ldots , \qquad \text{and the sum is} \qquad 5 \cdot 0.904508\ldots = 4.522542\ldots . $$
Section 11.4 proves that no unit vectors do better, also not in more dimensions. So the program over vectors has the value 4.5225 for the five people. This is a real bound, smaller than 5. Since the number of separated pairs is an integer, the bound proves that at most four pairs can be separated.

## Back to two rooms

How do we get rooms from the arrows? Draw a line through the center in a random direction, where all directions have the same chance. The people whose arrows are on one side go to the first room, the others go to the second room.

Two arrows with an angle of 144 degrees are separated by the line with the probability $\frac{144}{180} = \frac45$. In the mean the line separates $5 \cdot \frac45 = 4$ pairs. No split has more than four, so each line that misses the five arrows must separate exactly four pairs. For the five people the random line is perfect.

In general it is not perfect. But compare the two numbers: the mean of the random cut is 4 and the bound is 4.5225. The quotient is $0.8844\ldots$ This quotient is never below 0.878, for no graph and for no weights $w \ge 0$. The next two sections prove this.

::: check chk:sdpr-opening
1. Three people dislike each other. Which arrows would you give them? Find the value of the program over vectors for your arrows, the expected number of separated pairs for a random line, and the largest cut.
2. Six people sit around a table, and each one dislikes both neighbors. Which arrows are best? What does a random line do?
3. Show that the value 4 of @eq:sdpr-five is not possible with exactly three people in one room if these three are neighbors.
:::
