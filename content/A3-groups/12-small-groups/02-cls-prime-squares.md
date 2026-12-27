---
title: Orders p and p squared
---

There is one group of order 1, the trivial group $\{e\}$. For order 2 there is only one possible table: the element $a \neq e$ must satisfy $a^2 = e$, since $a^2 = a$ would give $a = e$. For order 4 there are two tables. If some element has order 4, the group is cyclic. If not, every element $g$ satisfies $g^2 = e$, and such a group is abelian (@exr:grp-exponent-two). Its table is the table of $\mathbb{Z}/2 \times \mathbb{Z}/2$, the rotations of a box by half turns about its three axes. This section does the same for every prime $p$ and every square $p^2$.

## Prime orders

::: proposition prop:cls-prime (Groups of prime order)
Let $p$ be a prime. Every group of order $p$ is isomorphic to $\mathbb{Z}/p$. Its order profile is $1{:}1 \ p{:}(p-1)$.
:::

::: proof
Let $|G| = p$. By @cor:cos-prime-order, $G$ is cyclic. Let $g$ generate $G$. The map $\mathbb{Z}/p \to G$, $k \mapsto g^k$, is well defined since $g^p = e$, it is a homomorphism by the laws of exponents, and it is onto. Both sets have $p$ elements, so it is a bijection. Every element except $e$ has order $p$, by Lagrange's theorem.
:::

::: lean prop:cls-prime
:::

So the orders 2, 3, 5, 7, 11 and 13 give one group each. A group of prime order has no subgroups except $\{e\}$ and itself, since the order of a subgroup divides $p$.

## Orders p squared

::: proposition prop:cls-p-squared (Groups of order p squared) {lean="none: Lean proves only that a group of order p squared is abelian, and that it is cyclic or every element has g^p = e. The two isomorphism types, the fact that the group is exactly one of them, and the order profiles are not proved"}
Let $p$ be a prime. Every group of order $p^2$ is isomorphic to exactly one of $\mathbb{Z}/p^2$ and $\mathbb{Z}/p \times \mathbb{Z}/p$. Their order profiles are
$$ \mathbb{Z}/p^2 : \ 1{:}1 \ \ p{:}(p - 1) \ \ p^2{:}(p^2 - p), \qquad \mathbb{Z}/p \times \mathbb{Z}/p : \ 1{:}1 \ \ p{:}(p^2 - 1). $$ {#eq:cls-p-squared-profiles}
:::

::: proof
Let $|G| = p^2$. By @cor:act-order-p-squared, $G$ is abelian. By @prop:fab-count-p-power there are $p(2) = 2$ abelian groups of order $p^2$, one for each of the partitions $2$ and $1 + 1$, namely $\mathbb{Z}/p^2$ and $\mathbb{Z}/p \times \mathbb{Z}/p$. The profile of $\mathbb{Z}/p^2$ comes from @prop:cos-phi-sum: there are $\varphi(p) = p - 1$ elements of order $p$ and $\varphi(p^2) = p^2 - p$ of order $p^2$. In $\mathbb{Z}/p \times \mathbb{Z}/p$ every element $x$ satisfies $px = 0$, so every element except $0$ has order $p$. The two profiles differ, since only the first has elements of order $p^2$.
:::

For $p = 2$ the two groups of order 4 are $\mathbb{Z}/4$, with profile $1{:}1 \ 2{:}1 \ 4{:}2$, and $\mathbb{Z}/2 \times \mathbb{Z}/2$, with profile $1{:}1 \ 2{:}3$. The second is often called the Klein four-group $V_4$. You meet it in many forms:

- the symmetries of a rectangle that is not a square: the identity, the half turn, and the two reflections in the axes;
- the rotations of a box with three different side lengths by a half turn about one of its three axes;
- the group $U(8) = \{1, 3, 5, 7\}$, in which $3^2 = 5^2 = 7^2 = 1$;
- the subgroup $\{e, (1\ 2)(3\ 4), (1\ 3)(2\ 4), (1\ 4)(2\ 3)\}$ of $A_4$.

The group $U(5) = \{1, 2, 3, 4\}$ is the other one: $2^2 = 4$, so $2$ has order 4, and $U(5) \cong \mathbb{Z}/4$.

For $p = 3$ the two groups of order 9 are $\mathbb{Z}/9$, with profile $1{:}1 \ 3{:}2 \ 9{:}6$, and $\mathbb{Z}/3 \times \mathbb{Z}/3$, with profile $1{:}1 \ 3{:}8$. The second is the group of the translations of a $3 \times 3$ grid in which you leave at one edge and come back at the opposite edge.

The proof used the class equation, through @cor:act-order-p-squared, to show that $G$ is abelian. For $p = 2$ the argument at the start of this section gives the result without it. For $p = 3$ there is a second argument by elements. A group of order 9 with no element of order 9 has eight elements of order 3, in four subgroups of order 3, and @exr:cls-order-nine shows that it is abelian.

::: check chk:cls-prime-squares
1. Find the order profile of $\mathbb{Z}/25$ and of $\mathbb{Z}/5 \times \mathbb{Z}/5$.
2. Is $U(10)$ isomorphic to $\mathbb{Z}/4$ or to $\mathbb{Z}/2 \times \mathbb{Z}/2$? And $U(12)$?
3. How many subgroups of order $p$ does $\mathbb{Z}/p \times \mathbb{Z}/p$ have?
:::
