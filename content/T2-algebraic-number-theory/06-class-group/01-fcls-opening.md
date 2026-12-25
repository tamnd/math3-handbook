---
title: One table
---

In $\mathbb{Z}[\sqrt{-5}]$ the number $6$ has the two factorizations $2 \cdot 3 = (1 + \sqrt{-5})(1 - \sqrt{-5})$ into irreducible elements. Chapter 3 explained them with ideals. The four factors split into the prime ideals $\mathfrak{p}_2$, $\mathfrak{p}_3$ and $\mathfrak{p}_3'$, and the two factorizations group these primes in two ways. The class group $\operatorname{Cl}(K)$ measures how many such regroupings a ring allows. It has the order $1$ exactly when $\mathcal{O}_K$ is a principal ideal domain, and this is the case exactly when $\mathcal{O}_K$ has unique factorization (A7, @prop:dede-class-trivial). For $\mathbb{Z}[\sqrt{-5}]$ the order is $2$ (@prop:dede-class-z-sqrt-5).

So the question of this chapter is: how large is $\operatorname{Cl}(K)$? Is it even finite? Chapter 3 answered this for the imaginary quadratic fields. There every class contains an ideal of norm at most $\sqrt{\lvert d_K\rvert/3}$ (@prop:idfn-class-bound), and only finitely many ideals have a bounded norm (@prop:idfn-finite). The proof used a shortest vector of a lattice in the plane, and it does not extend to $\mathbb{Q}(\sqrt 2)$ or to $\mathbb{Q}(\sqrt[3]{7})$.

## The numbers

The table below lists the order of $\operatorname{Cl}(K)$ for the quadratic fields $K = \mathbb{Q}(\sqrt{-d})$ and $K = \mathbb{Q}(\sqrt d)$ with squarefree $d$ from $2$ to $47$. The columns $-d$ give the orders for $\mathbb{Q}(\sqrt{-d})$, and the columns $+d$ give them for $\mathbb{Q}(\sqrt d)$. @sec:fcls-finite calls this order the class number $h_K$.

| $d$ | $-d$ | $+d$ | $d$ | $-d$ | $+d$ | $d$ | $-d$ | $+d$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $2$ | $1$ | $1$ | $17$ | $4$ | $1$ | $34$ | $4$ | $2$ |
| $3$ | $1$ | $1$ | $19$ | $1$ | $1$ | $35$ | $2$ | $2$ |
| $5$ | $2$ | $1$ | $21$ | $4$ | $1$ | $37$ | $2$ | $1$ |
| $6$ | $2$ | $1$ | $22$ | $2$ | $1$ | $38$ | $6$ | $1$ |
| $7$ | $1$ | $1$ | $23$ | $3$ | $1$ | $39$ | $4$ | $2$ |
| $10$ | $2$ | $2$ | $26$ | $6$ | $2$ | $41$ | $8$ | $1$ |
| $11$ | $1$ | $1$ | $29$ | $6$ | $1$ | $42$ | $4$ | $2$ |
| $13$ | $2$ | $1$ | $30$ | $4$ | $2$ | $43$ | $1$ | $1$ |
| $14$ | $4$ | $1$ | $31$ | $3$ | $1$ | $46$ | $4$ | $1$ |
| $15$ | $2$ | $2$ | $33$ | $4$ | $1$ | $47$ | $5$ | $1$ |

The eye finds little order here. On the imaginary side the values jump: $1$ at $d = 43$, $8$ at $d = 41$, and $5$ at $d = 47$. Even values are frequent, and odd values other than $1$ are rare. On the real side almost every value is $1$ or $2$. @fig:fcls-opening shows the same for $\lvert d \rvert \leq 200$. Among the $122$ imaginary fields there, $9$ have the class number $1$, and the largest class number is $20$, at $d = -194$. Among the $121$ real fields, $68$ have the class number $1$, and only $d = 79$, $142$ and the five values $82$, $130$, $145$, $170$, $195$ give $3$ or $4$.

For a real field we use the class group of Chapter 3, with all principal ideals in one class. Chapter 8 also has a narrow class group, where a principal ideal must have a generator of positive norm. Its order can be twice as large.

## What we prove

The table raises questions of two kinds. Questions of the first kind have answers in this chapter.

1. Is the class group of every number field finite? Yes (@thm:fcls-finite).
2. How do we compute it, and how do we know that the answer is right? @sec:fcls-by-hand does it by hand, and @sec:fcls-machine with a matrix.
3. What can we do with the finiteness? @sec:fcls-equations solves equations with it, and @sec:fcls-s-integers makes all ideals principal.

Questions of the second kind are about the distribution of the numbers. Which imaginary fields have class number $1$? Are there infinitely many real fields with class number $1$? How often does $3$ divide $h_K$? The first one has a complete answer, which is not easy. The second one is open. For the third one there is a conjecture, which @exr:fcls-cohen-lenstra tests.

::: remark rem:fcls-nine-fields (Class number one)
The imaginary quadratic fields with class number $1$ are the nine fields $\mathbb{Q}(\sqrt{-d})$ with $d = 1, 2, 3, 7, 11, 19, 43, 67, 163$ (@thm:qfld-class-number-one). The proof that there are no others came more than a century after Gauss, and Chapter 8 tells its story.
:::

Every number in the table was computed twice: with ideals by the program of @sec:fcls-machine, and with the reduced forms of Chapter 8. The two computations agree for all $243$ fields with $\lvert d \rvert \leq 200$.

::: check chk:fcls-opening
1. Read from the table the fields $\mathbb{Q}(\sqrt{-d})$ with $2 \leq d \leq 47$ in which every ideal is principal.
2. In $\mathbb{Z}[\sqrt{-6}]$, write $6$ as a product of irreducible elements in two ways.
3. The table gives $6$ for $\mathbb{Q}(\sqrt{-26})$. Which solution of $y^2 + 26 = x^3$ does this number explain (@sec:idfn-equations)?
:::
