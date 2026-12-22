---
title: When do we have all the integers?
---

Chapter 1 proves that the ring $\mathcal{O}_K$ of a number field $K$ of degree $n$ has a basis over $\mathbb{Z}$ with $n$ elements (@thm:nfld-integral-basis). The proof does not say how to find one. In practice we begin with $n$ integers of $K$ that we can see, such as $1, \theta, \theta^2$ in $\mathbb{Q}(\theta)$, and ask if they give everything. This section answers the question for two fields by hand, with the traces as the only tool.

## A search with 2700 cases

Let $\theta = \sqrt[3]{10}$ and $K = \mathbb{Q}(\theta)$. The minimal polynomial of $\theta$ is $x^3 - 10$, so $\operatorname{Tr}(1) = 3$ and $\operatorname{Tr}(\theta) = \operatorname{Tr}(\theta^2) = 0$. Let $z = r + s\theta + t\theta^2$ be an integer of $K$, with $r, s, t$ in $\mathbb{Q}$. The products $z$, $z\theta$ and $z\theta^2$ are integers of $K$, so their traces are in $\mathbb{Z}$ (A7, @lem:intx-trace-integral). Since $\theta^3 = 10$ and $\theta^4 = 10\theta$, these traces are
$$ \operatorname{Tr}(z) = 3r , \qquad \operatorname{Tr}(z\theta) = 30t , \qquad \operatorname{Tr}(z\theta^2) = 30s . $$ {#eq:nrmd-three-traces}
So $r$ is a multiple of $\tfrac13$, and $s$ and $t$ are multiples of $\tfrac1{30}$. We may change $r$, $s$ and $t$ by integers, since $1$, $\theta$ and $\theta^2$ are integers of $K$. That leaves $3 \cdot 30 \cdot 30 = 2700$ numbers $z$ to test.

The number 2700 is the size of a determinant. The matrix of the traces of the products of $1, \theta, \theta^2$ is
$$ \begin{pmatrix} 3 & 0 & 0 \\ 0 & 0 & 30 \\ 0 & 30 & 0 \end{pmatrix} , \qquad \text{with determinant } -2700 = -3 \cdot 30^2 . $$ {#eq:nrmd-opening-matrix}
One of the 2700 numbers is $b = (1 + \theta + \theta^2)/3$. Chapter 1 shows that $b$ is a root of $x^3 - x^2 - 3x - 3$. So $b$ is an integer of $K$, and it is not in $\mathbb{Z}[\theta]$.

## The field of the cube root of 2

For $\theta = \sqrt[3]{2}$ the same steps give the conditions $3r \in \mathbb{Z}$, $6s \in \mathbb{Z}$ and $6t \in \mathbb{Z}$. The matrix of traces has the determinant $-108$, so there are 108 numbers to test. The test of each number needs its characteristic polynomial. A program does this at once and finds only the number $0$. So here $\mathcal{O}_K = \mathbb{Z}[\theta]$, and $1, \theta, \theta^2$ is an integral basis.

::: example ex:nrmd-two-cubes (Two fields with one method)
The table shows what the two searches have in common, and where they differ.

| $K$ | candidates | integers of $K$ among them | $\mathcal{O}_K$ |
| --- | --- | --- | --- |
| $\mathbb{Q}(\sqrt[3]{2})$ | $108 = 2^2 \cdot 3^3$ | $0$ | $\mathbb{Z}[\theta]$ |
| $\mathbb{Q}(\sqrt[3]{10})$ | $2700 = 2^2 \cdot 3^3 \cdot 5^2$ | $0$, $b$ and $2b$, up to $\mathbb{Z}[\theta]$ | $\mathbb{Z} + \mathbb{Z}\theta + \mathbb{Z}b$ |

In the second field there are three integers up to $\mathbb{Z}[\theta]$, and $2700 = 3^2 \cdot 300$. We shall see that 300 is the count that the basis $1, \theta, b$ gives.
:::

## What the search does not tell

Three points are still open. First, the search is long: for a field of degree 6 it can have millions of cases. Second, it uses the traces of a chosen basis, and we want a number that belongs to $K$. Third, a search tells that there is no other integer, but it does not show a reason.

The square $3^2$ in $2700 = 3^2 \cdot 300$ is the way to all three. In @fig:nrmd-opening the box of $1, \theta, \theta^2$ has three times the volume of the box of $1, \theta, b$. The determinant of traces is the square of this volume up to a constant factor, so it changes by the factor $9$. A list of integers that misses a part of $\mathcal{O}_K$ has a box that is too large by a whole factor $m > 1$. Then $m^2$ divides its determinant. For $-108$ and $-2700$ the only primes to examine are $2$, $3$ and $5$, and for a determinant without a square factor there is nothing to examine.

::: check chk:nrmd-opening
1. Let $K = \mathbb{Q}(\sqrt 5)$. How many numbers $r + s\sqrt 5$, up to $\mathbb{Z}[\sqrt 5]$, pass the trace test with the basis $1, \sqrt 5$? Which of them are integers of $K$?
2. Explain why $2b$ and $1 + \theta + \theta^2 - b$ are the same number, for $\theta = \sqrt[3]{10}$.
3. A list of four integers of a field of degree 4 has a determinant of traces equal to $-283$, which is a prime up to sign. What does the last paragraph suggest?
:::
