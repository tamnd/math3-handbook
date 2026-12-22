---
title: "Link: unimodal sequences"
---

If a sequence of numbers from counting is the list of multiplicities of a module, it must rise and then fall. This section applies the idea to the partitions in a box.

## Partitions in a box {#sec:sltw-link-d2-box link=D2}

By D2, @thm:qan-partitions-in-box, the coefficient of $q^s$ in the [[gaussian-binomial|Gaussian binomial coefficient]] $\binom{a + b}{a}_q$ is the number $p(s)$ of partitions of $s$ that fit in the box $a \times b$: at most $a$ parts, each at most $b$. For the $3 \times 3$ box,
$$ \binom{6}{3}_q = 1 + q + 2q^2 + 3q^3 + 3q^4 + 3q^5 + 3q^6 + 2q^7 + q^8 + q^9 , $$ {#eq:sltw-box-three}
with the sum $20 = \binom{6}{3}$ at $q = 1$ (@fig:sltw-gaussian). The coefficients rise to $3$ and then fall.

::: figure fig:sltw-gaussian {fig=a9-sltw-gaussian width=0.95}
The $20$ partitions in the $3 \times 3$ box, in columns by size. The columns have $1, 1, 2, 3, 3, 3, 3, 2, 1, 1$ partitions. A partition of $s$ has the weight $9 - 2s$ in the module $S^3V(3)$.
:::

The symmetry $p(s) = p(ab - s)$ is @prop:qan-symmetry. It comes from the complement of a partition in the box. That $p$ rises up to the middle is harder. It is Sylvester's theorem, @thm:qan-unimodal, which D2 states without proof.

## An action on the partitions {#sec:sltw-link-d2-action link=D2}

Stanley [@stanley1980] and Proctor [@proctor1982] prove the theorem with an action of $\mathfrak{sl}_2$. The main step is to build a module that has the partitions in the box as a basis, with the size as weight.

Take the module $S^aV(b)$, with the action @eq:sltw-symmetric-action. Let $v_0, \dots, v_b$ be the standard basis of $V(b)$. By @thm:wedge-symmetric-basis the products $v_{i_1}v_{i_2} \cdots v_{i_a}$ with $b \ge i_1 \ge i_2 \ge \dots \ge i_a \ge 0$ form a basis of $S^aV(b)$. Such a list of indices is a partition with at most $a$ parts, each at most $b$, where the indices $0$ are left out. So write $v_\pi$ for the product that belongs to the partition $\pi$ in the box. Since $v_i$ has the weight $b - 2i$,
$$ hv_\pi = \sum_{j=1}^{a} (b - 2i_j)\, v_\pi = (ab - 2\lvert \pi \rvert)\, v_\pi . $$ {#eq:sltw-box-weight}

So $h$ is diagonal on this basis, and the multiplicity of the weight $ab - 2s$ is $p(s)$. Now @prop:sltw-symmetric finishes the proof. It says $n_{\lambda + 2} \le n_\lambda$ for $\lambda \ge 0$. With $\lambda = ab - 2s$ this is
$$ p(s - 1) \le p(s) \qquad \text{for } 1 \le s \le ab/2 , $$
and $n_{-\lambda} = n_\lambda$ is $p(ab - s) = p(s)$. So $p$ rises up to the middle and then falls. This proves @thm:qan-unimodal, with $n = a + b$ and $k = a$.

By @lem:sltw-commutation and @eq:sltw-action the operator $f$ acts on a partition by adding one cell in all possible ways:
$$ fv_\pi = \sum_{\pi'} (\text{a positive integer}) \cdot v_{\pi'} , $$
over the partitions $\pi'$ in the box that arise from $\pi$ by one more cell. For example, in the $3 \times 3$ box, $f$ sends $v_2v_0v_0$ to $3v_3v_0v_0 + 2v_2v_1v_0$, and $v_1v_1v_0$ to $4v_2v_1v_0 + v_1v_1v_1$. @exr:sltw-partitions-in-a-box computes the coefficients and draws a stronger conclusion.

::: example ex:sltw-cubic-power (The module for the 3 by 3 box)
For $a = b = 3$ the weights $9, 7, 5, 3, 1$ have the multiplicities $1, 1, 2, 3, 3$. By @eq:sltw-multiplicity, $a_9 = 1$, $a_7 = 0$, $a_5 = 1$, $a_3 = 1$ and $a_1 = 0$. So
$$ S^3V(3) \cong V(9) \oplus V(5) \oplus V(3), \qquad 20 = 10 + 6 + 4 . $$
In terms of @eq:sltw-box-three the three summands are the three strings $1 + q + \dots + q^9$, $q^2 + \dots + q^7$ and $q^3 + \dots + q^6$.
:::

## More than unimodal {#sec:sltw-link-d2-sperner link=D2}

Reflecting a diagram in its diagonal takes the box $a \times b$ to the box $b \times a$. So $S^aV(b)$ and $S^bV(a)$ have the same multiplicities, and by @prop:sltw-complete-reducibility they are isomorphic. This isomorphism is called Hermite reciprocity. For $a = 2$ and $b = 3$ it says $S^2V(3) \cong S^3V(2) \cong V(6) \oplus V(2)$, of dimension $10$.

Stanley used the action for a stronger statement. Order the partitions in the box by inclusion of diagrams. A set of partitions in which no one contains another is called an antichain. All partitions of one size $s$ form an antichain, with $p(s)$ elements.

Stanley's theorem says that no antichain in the box $a \times b$ has more than $p(\lfloor ab/2 \rfloor)$ elements [@stanley1980].

So in the $3 \times 3$ box no antichain has more than $3$ partitions. @exr:sltw-partitions-in-a-box proves it for the box with the operator $f$.

::: check chk:sltw-link-d2
1. List the partitions in the $2 \times 2$ box by size and decompose $S^2V(2)$.
2. Which weight has the empty partition in $S^aV(b)$, and what is the primitive vector?
3. Which summands does $S^2V(b)$ have for $b = 4$?
:::
