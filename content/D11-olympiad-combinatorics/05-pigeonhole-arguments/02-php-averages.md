---
title: Averages
---

The pigeonhole principle has a form without boxes: among real numbers, some number is at least the average, and some number is at most the average (@prop:pig-average). D1 used it for the numbers 1 to 10 around a circle, where some three neighbours have a sum of at least 17 (@ex:pig-circle). The method has two steps. First write the quantity that you want large as one of several numbers. Then compute the total of those numbers, often by counting it in two ways.

## A path on a board

::: example ex:php-board (Neighbours on a chessboard)
The numbers $1, 2, \dots, 64$ are written on the squares of a chessboard, one number on each square. Then two squares with a common side hold numbers that differ by at least 5.
:::

The numbers that we average are the differences along a path. Let the square of 1 be in row $r$ and column $c$, and the square of 64 in row $r'$ and column $c'$. Walk from the square of 1 along row $r$ to column $c'$, and then along column $c'$ to the square of 64. Each step goes to a neighbouring square, and there are at most $7 + 7 = 14$ steps. Let the numbers on the path be $x_0 = 1, x_1, \dots, x_k = 64$, with $k \le 14$. The differences add up to
$$ (x_1 - x_0) + (x_2 - x_1) + \dots + (x_k - x_{k-1}) = x_k - x_0 = 63 . $$
So some difference is at least the average $63/k \ge 63/14 = 4.5$. A difference of integers that is at least 4.5 is at least 5, and its two squares are neighbours. @fig:php-board shows one board.

::: figure fig:php-board {fig=d11-php-board}
The numbers 1 to 64 in a random order on a chessboard. The shaded path goes from 1 along its row and then down the column of 64, in 6 steps. Its differences add up to 63, so one of them is at least $63/6$. The arrow marks the largest, from 12 to 57.
:::

The path is short because it uses the row and the column of the two squares. A longer path would give a weaker bound. On an $n \times n$ board the same argument gives a difference of at least $(n^2 - 1)/(2n - 2) = (n + 1)/2$. Writing the numbers row by row gives a largest difference of exactly $n$, between a number and the number below it. So for $n = 8$ the truth lies between 5 and 8. @exr:php-board-n proves that it is 8, with a cleverer choice of the moment at which to look.

## Sums around a circle

Averages give one good place. Sometimes we need a place that is good in many ways at once. The next lemma finds a start on a circle from which every partial sum is positive.

::: lemma lem:php-cycle (The cycle lemma)
Let $a_0, a_1, \dots, a_{n-1}$ be integers around a circle, with sum 1. Then there is exactly one start $s$ such that the $n$ partial sums
$$ a_s, \quad a_s + a_{s+1}, \quad \dots, \quad a_s + a_{s+1} + \dots + a_{s+n-1} $$
are all positive. Here the indices are taken modulo $n$.
:::

::: proof
Let $P_0 = 0$ and $P_k = a_0 + \dots + a_{k-1}$ for $k \ge 1$, where $a_{k+n} = a_k$. Then $P_{k+n} = P_k + 1$ for every $k$. The partial sums from the start $s$ are $P_{s+m} - P_s$ for $m = 1, \dots, n$. So $s$ is a good start when $P_{s+m} > P_s$ for $m = 1, \dots, n$.

Let $L$ be the least of $P_0, \dots, P_{n-1}$, and let $s$ be the last index in $0, \dots, n-1$ with $P_s = L$. For $s + m \le n - 1$ we have $P_{s+m} \ge L$, and $P_{s+m} \ne L$ because $s$ is the last index with the value $L$. For $s + m \ge n$ we have $P_{s+m} = P_{s+m-n} + 1 \ge L + 1$. So $P_{s+m} > P_s$ in both cases, and $s$ is a good start.

Let $t$ in $0, \dots, n-1$ be any good start. For $t < j \le n - 1$ we have $P_j > P_t$. For $0 \le j < t$ we have $P_j + 1 = P_{j+n} > P_t$, and since these are integers, $P_j \ge P_t$. So $P_t$ is the least value $L$, and no later index has the value $L$. That is, $t = s$.
:::

::: lean lem:php-cycle
:::

@fig:php-circle shows the proof. The walk of the partial sums reaches its lowest value twice. From the second of the two, every later point of the walk lies above the low line, and after a full turn the walk ends one step higher than it began.

::: figure fig:php-circle {fig=d11-php-circle}
Left: the integers $2, -3, 1, 3, -4, 2, -1, 1$ around a circle, read clockwise from the top, with sum 1. Right: their partial sums $P_0, \dots, P_8$. The least value $-1$ is taken at places 2 and 5. The start after the last least partial sum, place 5, is the only start from which all eight partial sums are positive.
:::

The lemma is an extremal choice, as in Chapter 4, and the pigeonhole principle hides in its count. The $n$ starts give $n$ walks, and only one of them stays positive. The lemma counts paths and trees, and @exr:php-cycle-count uses it to count the sequences of $+1$ and $-1$ whose partial sums stay positive. The same proof, with sums of real numbers, solves the next puzzle.

::: example ex:php-gas (The gas stations)
Gas stations stand around a circular road. Together they hold exactly enough gas for one full turn of a car. Then a car with an empty tank can start at one of the stations, fill up at each station that it passes, and drive a full turn. Let $a_i$ be the gas at station $i$ minus the gas needed to reach station $i + 1$. The $a_i$ add up to 0, and the car starting at $s$ never runs out when all partial sums from $s$ are at least 0. The start after the last least partial sum works, by the proof of @lem:php-cycle with $\ge$ for $>$.
:::

## A table of girls and boys

The next problem was the third problem of the olympiad of 2001. Its proof averages twice, over the rows and over the columns of a table.

::: proposition prop:php-common-problem (IMO 2001, Problem 3)
Twenty-one girls and twenty-one boys took part in a contest. Each contestant solved at most six problems. For each girl and each boy, at least one problem was solved by both of them. Then some problem was solved by at least three girls and at least three boys [@imo2001].
:::

Make a table with a row for each girl and a column for each boy, as in @fig:php-grid. In the cell of girl $g$ and boy $b$, write one problem that both of them solved. Call a problem boy-heavy if at least three boys solved it, and boy-light if at most two boys solved it. Each problem is one or the other.

::: proof
Suppose that no problem was solved by three girls and three boys. Then each boy-heavy problem was solved by at most two girls.

Look at the row of a girl $g$. She solved at most six problems. A boy-light problem appears in at most two cells of her row, since each cell of the row with this problem belongs to a boy who solved it. If all her problems were boy-light, they would fill at most $6 \cdot 2 = 12$ cells of her row, but the row has 21 cells. So she solved at least one boy-heavy problem, at most five boy-light problems, and the boy-light problems fill at most 10 cells of her row. The other 11 cells, at least, hold boy-heavy problems. Over the 21 rows, at least $21 \cdot 11 = 231$ cells hold boy-heavy problems.

Now do the same for the column of a boy $b$. Call a problem girl-heavy if at least three girls solved it. By the same count, at least 11 cells of the column hold girl-heavy problems. A girl-heavy problem was solved by at most two boys, so it is boy-light. Over the 21 columns, at least 231 cells hold boy-light problems.

A cell holds one problem, which is not both boy-heavy and boy-light. So the table has at least $231 + 231 = 462$ cells. But it has $21 \cdot 21 = 441$. This contradiction proves the claim.
:::

::: figure fig:php-grid {fig=d11-php-grid}
The table of 21 girls and 21 boys in the proof of @prop:php-common-problem. A shaded cell holds a problem solved by at least three boys. Each row needs at least 11 shaded cells, and then on average a column has only 10 white cells. Each column needs at least 11 cells with problems solved by three girls, and these must be white.
:::

The figure shows the count. The count of the rows shows that more than half of the table is shaded, and the count of the columns shows that more than half is white. The number 21 is large enough, with nothing to spare: with at most $5 \cdot 2 = 10$ cells for the light problems of a row, at least $21 - 10 = 11$ cells remain, and $11 > 21/2$.

The proof did not average directly. It found, in each row, a lower bound by a small pigeonhole step: six problems that each cover two boys cover only twelve boys. Then it added the bounds over the rows. This shape, a local count added up, returns in the double counting of Chapter 6.

::: check chk:php-averages
1. Place the numbers $1, \dots, 9$ on a $3 \times 3$ board with the largest difference of neighbours as small as you can. What does the path argument give for this board?
2. For the integers $1, -2, 1, 1$ around a circle, find the partial sums and the good start of @lem:php-cycle.
3. In the proof of @prop:php-common-problem, where did it use that each contestant solved at most six problems, and where that there are 21 boys?
:::
