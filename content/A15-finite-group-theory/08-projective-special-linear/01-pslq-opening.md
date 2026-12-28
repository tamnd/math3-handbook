---
title: One number, two groups
---

Take a $3 \times 3$ matrix with entries in the field $\mathbb{F}_2 = \{0, 1\}$, and ask for a determinant other than 0. The first column can be each of the 7 nonzero vectors. The second one must avoid 0 and the first one, which leaves 6 vectors. The third one must avoid the four combinations of the first two, which leaves 4. So the group $\mathrm{GL}_3(2)$ has $7 \cdot 6 \cdot 4 = 168$ elements.

Now take the $2 \times 2$ matrices with determinant 1 over the field $\mathbb{F}_7$. There are $(49 - 1)(49 - 7)/6 = 336$ of them. A matrix $M$ acts on the projective line $\{0, 1, \dots, 6, \infty\}$ by the fractional linear map of @eq:prim-fractional, and $M$ and $-M$ give the same map. So these maps form a group of $336/2 = 168$ elements. We call it $\mathrm{PSL}_2(7)$.

The first group permutes 7 points and the second one 8 points, see @fig:pslq-opening. The seven points are the nonzero vectors of $\mathbb{F}_2^3$, and the lines of the Fano plane are the sets $\{u, v, u + v\}$. So a permutation $g$ of the points that maps lines to lines satisfies $g(u + v) = g(u) + g(v)$. With $g(0) = 0$ it is linear, and it belongs to $\mathrm{GL}_3(2)$.

The matrices of the two groups have different sizes, over fields with different characteristics. Is the common order an accident? As a first test we can compare the orders of the elements.

::: example ex:pslq-gl3 (The orders of the elements in the first group)
Let $V = \mathbb{F}_2^3$ and $1 \ne g \in \mathrm{GL}_3(2)$. We count the elements of order 2, 4 and 3, in this order.

*Order 2.* Then $(g - 1)^2 = g^2 - 1 = 0$, so the image of $g - 1$ lies in its kernel. As $\dim V = 3$, the image has dimension 1. So $g(v) = v + f(v)a$ with a vector $a \ne 0$ and a linear form $f \ne 0$ such that $f(a) = 0$. There are 7 forms $f$, and each kernel has 3 nonzero vectors $a$. This gives 21 elements.

*Order 4.* If the order of $g$ is a power of 2, then some power of $N = g - 1$ is 0. As $\dim V = 3$, this means $N^3 = 0$, and $g^4 = 1 + N^4 = 1$. The order is 4 exactly when $N^2 = g^2 - 1 \ne 0$. If $N^2v \ne 0$, then $v, Nv, N^2v$ is a basis of $V$, and this basis determines $N$. Conversely each of the 168 bases comes from such an $N$. The vectors $v$ with $N^2v \ne 0$ are the four vectors outside a plane, so each $N$ belongs to four bases. This gives $168/4 = 42$ elements.

*Order 3.* Since $x^3 - 1 = (x - 1)(x^2 + x + 1)$, the space $V$ is the direct sum of $L = \ker(g - 1)$ and $E = \ker(g^2 + g + 1)$. The group $\langle g \rangle$ moves the nonzero vectors of $E$ in orbits of three, so $3$ divides $\lvert E \rvert - 1$. As $g \ne 1$, we have $E \ne 0$, and so $\dim E = 2$. There are $7 \cdot 4 = 28$ pairs of a line $L$ and a plane $E$ with $L \not\subset E$. On $E$ there are two elements of order 3, because $\mathrm{GL}_2(2) \cong S_3$. This gives 56 elements. An element that commutes with $g$ preserves $L$ and $E$, and it commutes with $g$ on $E$. So it is a power of $g$. Hence no element has an order larger than 3 that is a multiple of 3.

*The rest.* We have $168 - 1 - 21 - 42 - 56 = 48$. Let $g$ be one of these 48 elements. Its order is not a power of 2 and not divisible by 3, so some power $h$ of $g$ has order 7. It permutes the 7 nonzero vectors in one cycle. The permutations that commute with a 7-cycle are its powers, so $g$ has order 7.

| order | 1 | 2 | 3 | 4 | 7 |
| --- | --- | --- | --- | --- | --- |
| elements | 1 | 21 | 56 | 42 | 48 |
:::

In @ex:pslq-partition-seven we count the elements of $\mathrm{PSL}_2(7)$ in a different way, and we get the same five numbers. In fact the two groups are isomorphic. We prove more: each simple group of order 168 is isomorphic to $\mathrm{PSL}_2(7)$, and $\mathrm{GL}_3(2)$ is simple (@thm:pslq-168). The proof does not start from an isomorphism. It takes an unknown simple group of order 168 and finds the projective line over $\mathbb{F}_7$ inside it.

Both groups belong to one family with two parameters, the groups $\mathrm{PSL}_n(q)$ of $n \times n$ matrices with determinant 1 over the field with $q$ elements, up to scalar factors. All of them are simple, with two small exceptions. The proof needs a good supply of elements that are easy to compute with. These elements are the transvections. We have already met them: the 21 elements $v \mapsto v + f(v)a$ of order 2 above.

::: check chk:pslq-opening
1. Count the $2 \times 2$ matrices over $\mathbb{F}_5$ with determinant 1. How many maps of the projective line over $\mathbb{F}_5$ do they give?
2. Let $g \in \mathrm{GL}_3(2)$ have order 7. How many of the 48 elements of order 7 are powers of $g$? How many Sylow 7-subgroups does the group have?
3. Which nonzero vectors does the element $v \mapsto v + f(v)a$ of order 2 fix?
:::
