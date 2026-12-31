---
title: The diagonal of a matrix
---

Let $A$ be a Hermitian $n \times n$ matrix. Its diagonal entries $a_{ii} = e_i^*Ae_i$ are real, and their sum is the trace of $A$, which is the sum of the eigenvalues. So the diagonal and the eigenvalues have the same total. This chapter asks which lists can be the diagonal when the eigenvalues are given.

Start with $n = 2$ and the eigenvalues $1$ and $-1$. Write $A = \begin{pmatrix} a & b \\ \bar b & c \end{pmatrix}$ with $a, c$ real. The trace gives $a + c = 0$, and the determinant gives $ac - |b|^2 = -1$. So $c = -a$ and $a^2 + |b|^2 = 1$, and the diagonal is $(t, -t)$ with $|t| \le 1$. Each such list occurs. For $s = \sqrt{1 - t^2}$ the real matrix
$$ \begin{pmatrix} t & s \\ s & -t \end{pmatrix} $$
has the trace $0$ and the determinant $-t^2 - s^2 = -1$, so its eigenvalues are $1$ and $-1$. The possible diagonals form the segment from $(1, -1)$ to $(-1, 1)$. Its end points are the two orders of the eigenvalues.

Now take $n = 3$ and the eigenvalues $3, 1, 0$. Each diagonal entry is a value $x^*Ax$ at a unit vector $x$, so $0 \le a_{ii} \le 3$ by @lem:wmin-rayleigh. The total is $4$. In the plane $x_1 + x_2 + x_3 = 4$ the conditions $0 \le x_i \le 3$ cut out the hexagon of @fig:majz-hexagon. Its corners are the six orders of $(3, 1, 0)$, and it is the set of the lists majorized by $(3, 1, 0)$. Is each point of the hexagon the diagonal of a Hermitian matrix with these eigenvalues? @fig:shor-hexagon, at the start of the chapter, shows the diagonals of many random matrices $U \operatorname{diag}(3, 1, 0) U^*$ with $U$ unitary. They seem to fill the hexagon.

The picture suggests the answer, and the next two sections prove it. In @sec:shor-schur we prove that the diagonal is always majorized by the eigenvalues. This is Schur's theorem. In @sec:shor-horn we prove the converse: each list that is majorized by the eigenvalues is the diagonal of a real symmetric matrix with these eigenvalues. Together they form the Schur-Horn theorem. For $n = 3$ the bounds $\lambda_3 \le a_{ii} \le \lambda_1$ already give all the conditions of majorization. For $n \ge 4$ they do not, and @sec:shor-schur gives an example.

The rest of the chapter compares two Hermitian matrices. Sections 4.4 and 4.5 use Schur's theorem for averages and for traces of functions. Section 4.6 compares the eigenvalues of $A$ and $B$ with those of $A - B$, and Section 4.7 asks which lists are the eigenvalues of $A + B$.

::: check chk:shor-opening
1. Find a real symmetric $2 \times 2$ matrix with the eigenvalues $5$ and $1$ and the diagonal $(4, 2)$. Is there one with the diagonal $(6, 0)$?
2. Why is the diagonal entry $a_{ii}$ of a Hermitian matrix real?
3. Find the diagonal of $\begin{pmatrix} t & s \\ s & -t \end{pmatrix}$ conjugated by the exchange matrix $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$.
:::
