---
title: The angles of a rotation
---

Let $R(\theta) = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}$. For angles $\theta_1, \dots, \theta_n$ let $R(\theta_1, \dots, \theta_n)$ be the matrix with the blocks $R(\theta_1), \dots, R(\theta_n)$ along the diagonal. For an odd size it has one more block, the number $1$, at the end. So $R(\theta_1, \dots, \theta_n)$ is in $SO(2n)$ or in $SO(2n + 1)$. The context tells which.

::: proposition prop:mtor-angles (The angles of a rotation) {lean="none: the proof is long and is left to a later pass"}
1. Let $m = 2n$ or $m = 2n + 1$. For each $Q \in SO(m)$ there are $P \in SO(m)$ and angles with $P^{-1}QP = R(\theta_1, \dots, \theta_n)$.
2. Let $m = 2n + 1$. Then $R(\theta_1, \dots, \theta_n)$ and $R(\theta'_1, \dots, \theta'_n)$ are conjugate in $SO(m)$ exactly if the angles agree, up to their order, their signs and multiples of $2\pi$.
:::

::: proof
*Part 1.* An orthogonal matrix is normal. By @cor:spec-real-normal-form there is an orthonormal basis in which $Q$ has blocks of order $1$ and $2$. The blocks of order $1$ are $\pm 1$, and the blocks of order $2$ are orthogonal with two eigenvalues that are not real, so they are of the form $R(\theta)$. As $\det Q = 1$, the number of the entries $-1$ is even. Two of them form a block $R(\pi)$. Two entries $1$ form a block $R(0)$. If $m$ is odd, one entry $1$ is left, and we put it at the end. The basis vectors are the columns of an orthogonal matrix $P$. If $\det P = -1$, change the sign of the first column. This replaces $\theta_1$ by $-\theta_1$. For $m = 1$ there is nothing to prove.

*Part 2.* The eigenvalues of $R(\theta_1, \dots, \theta_n)$ are $1$ and the pairs $e^{\pm i\theta_1}, \dots, e^{\pm i\theta_n}$. Conjugate matrices have the same eigenvalues with the same multiplicities. If we take away one eigenvalue $1$, the rest determines the pairs, and the pairs determine the angles up to order and sign. Conversely, the matrix that exchanges two of the coordinate planes permutes four basis vectors by two exchanges, so its determinant is $1$. Let $D$ be diagonal with an entry $-1$ in the second place of one plane, another $-1$ in the last place, and $1$ elsewhere. Then $\det D = 1$, and conjugation by $D$ changes the sign of one angle.
:::

::: example ex:mtor-shift (The cyclic shift)
Let $Q\mathbf{e}_j = \mathbf{e}_{j+1}$ with the indices $0, \dots, 4$ modulo $5$. So $(Qv)_j = v_{j-1}$. For $k = 1, 2$ let $c_k$ and $s_k$ be the vectors with the coordinates $\cos(2\pi jk/5)$ and $\sin(2\pi jk/5)$. The addition theorems give, with $\varphi = 72^\circ \cdot k$,
$$ Qc_k = \cos\varphi \; c_k + \sin\varphi \; s_k , \qquad Qs_k = -\sin\varphi \; c_k + \cos\varphi \; s_k . $$ {#eq:mtor-shift}
The vectors $c_1, s_1, c_2, s_2$ and $(1, 1, 1, 1, 1)$ are orthogonal. So $Q$ is conjugate to $R(72^\circ, 144^\circ)$. The square $Q^2$ has the angles $144^\circ$ and $288^\circ$, which is $-72^\circ$ modulo $360^\circ$. By @prop:mtor-angles $Q$ and $Q^2$ are conjugate. Indeed, the permutation $j \mapsto 2j$ of the coordinates takes one shift to the other.
:::

For $\mathbb{R}^5$ the changes of the pair $(\theta_1, \theta_2)$ form a group: two orders and four choices of signs, so eight changes. They are the symmetries of the square $|\theta_1| \le \pi$, $|\theta_2| \le \pi$. This is the first Weyl group of the chapter. A conjugacy class of $SO(5)$ is a point of the triangle $\pi \ge \theta_1 \ge \theta_2 \ge 0$.

::: pitfall pit:mtor-even (Even dimension)
Part 2 is false for even $m$. In $\mathbb{R}^4$ let $A = R(90^\circ, 90^\circ)$ and $B = R(90^\circ, -90^\circ)$. For $D = \operatorname{diag}(1, 1, 1, -1)$ we have $DAD^{-1} = B$. Suppose that also $gAg^{-1} = B$ with $g \in SO(4)$. Then $D^{-1}g$ commutes with $A$. As $A^2 = -I$, the map $D^{-1}g$ is complex linear for the complex structure $A$ on $\mathbb{R}^4$. So its real determinant is the square of the absolute value of the complex one, and it is positive. But $\det(D^{-1}g) = -1$. In even dimension there is no last vector that can take the second sign, so signs change in pairs.
:::

This used eigenvalues of matrices. The rest of the chapter finds the same objects in each compact connected group $G$. They are a torus $T$ that meets each conjugacy class, a finite group $W$ that acts on $T$, and the set $T/W$ of the classes.

::: check chk:mtor-opening
1. A rotation of $\mathbb{R}^3$ turns by $\theta$ about the axis $u$. Another one turns by $-\theta$ about the same axis. Are they conjugate in $SO(3)$?
2. Which angles has the map $-I$ on $\mathbb{R}^4$?
3. Which changes of the two angles does conjugation in $SO(4)$ allow, and how many are they?
:::
