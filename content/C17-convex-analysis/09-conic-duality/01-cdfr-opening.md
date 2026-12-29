---
title: A semidefinite program with two values
---

Minimize $x_1$ subject to
$$ M(x) = \begin{bmatrix} 0 & x_1 & 0 \\ x_1 & x_2 & 0 \\ 0 & 0 & x_1 + 1 \end{bmatrix} \succeq 0 . $$ {#eq:cdfr-opening}
A positive semidefinite matrix with a zero on the diagonal has a zero row there. Indeed, if $X_{ii} = 0$, the $2 \times 2$ principal minor $X_{ii} X_{jj} - X_{ij}^2 \ge 0$ gives $X_{ij} = 0$ for each $j$. Here $M_{11} = 0$, so $x_1 = 0$. Then $M(x) = \operatorname{diag}(0, x_2, 1)$, which is positive semidefinite if and only if $x_2 \ge 0$. So the minimum is $0$, and it is attained at each point $(0, x_2)$ with $x_2 \ge 0$.

We write this program in the form of @eq:cprg-pair, with $E = \mathbb{S}^3$, $K = K^* = \mathbb{S}^3_+$ and $F = \mathbb{R}^2$. Take
$$ C = E_{33} , \quad A_1 = -(E_{12} + E_{21} + E_{33}) , \quad A_2 = -E_{22} , \quad b = (-1, 0) . $$
Then $C - y_1 A_1 - y_2 A_2 = M(y)$, and minimizing $y_1$ is maximizing $\langle b, y \rangle = -y_1$. So @eq:cdfr-opening is the program (D), and $d = 0$. The program (P) is
$$ p = \inf \{ X_{33} : 2 X_{12} + X_{33} = 1 , \ X_{22} = 0 , \ X \succeq 0 \} . $$
The constraint $X_{22} = 0$ makes the second row of $X$ zero, so $X_{12} = 0$ and $X_{33} = 1$. So each feasible $X$ has the value $1$, and $p = 1$ is attained at $X = E_{33}$. In the form of the opening, the minimum of $x_1$ is $0$, and its dual, $\max \{ -X_{33} : 2 X_{12} + X_{33} = 1 , \ X_{22} = 0 , \ X \succeq 0 \}$, has the value $-1$.

Both programs have solutions, and the values differ by $1$. Weak duality (@prop:cprg-weak-duality) says $\langle C, X \rangle - \langle b, y \rangle = \langle M(y), X \rangle \ge 0$. For $X = E_{33}$ and $y = 0$ this is $\langle \operatorname{diag}(0, 0, 1), E_{33} \rangle = 1$, and no pair of feasible points does better. A [[linear-program|linear program]] never does this. If both sides have feasible points, both have solutions with equal values (@thm:lpsx-duality).

Where does the gap come from? Neither side has a feasible point in the interior of the cone. Each feasible $M(y)$ has the entry $0$ at $(1, 1)$, and each feasible $X$ has the entry $0$ at $(2, 2)$. So all feasible $X$ lie in the set
$$ \mathcal{F} = \{ X \succeq 0 : X e_2 = 0 \} , $$
which is a face of $\mathbb{S}^3_+$. If we replace $\mathbb{S}^3_+$ by $\mathcal{F}$ in (P), nothing changes. But the dual cone of $\mathcal{F}$ is larger than $\mathbb{S}^3_+$: it is the set of $S$ whose $2 \times 2$ submatrix in the rows and columns $1$ and $3$ is positive semidefinite. In this new dual, the constraint on $M(y)$ asks only that $\operatorname{diag}(0, 1 + y_1) \succeq 0$, that is, $y_1 \ge -1$. So the new dual value is $\sup (-y_1) = 1 = p$. The small change of the cone that removes the gap is this replacement of $\mathbb{S}^3_+$ by a face. @sec:cdfr-reduction makes it a method.

@sec:cdfr-duality proves the duality theorem when one side has a strict point. @sec:cdfr-infeasible sorts the programs without feasible points, and @sec:cdfr-closed links the gap to the closedness of the image of a cone. @sec:cdfr-faces studies faces, @sec:cdfr-reduction reduces the cone to the smallest face, and @sec:cdfr-ramana puts all steps into one semidefinite program. @sec:cdfr-errors shows that the numbers in a semidefinite system can be huge, and that the errors can decrease slowly.

::: check chk:cdfr-opening
1. Check that $C - y_1 A_1 - y_2 A_2 = M(y)$.
2. For $y = (0, 5)$ and $X = E_{33}$, compute $\langle M(y), X \rangle$, and compare it with $\langle C, X \rangle - \langle b, y \rangle$.
3. Show that $E_{11} + E_{33}$ and $E_{11} + E_{13} + E_{31} + E_{33}$ are feasible for (P), and that each lies in $\mathcal{F}$.
:::
