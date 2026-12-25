---
title: Burnside's theorem
---

A3 stated Burnside's theorem as @thm:solv-burnside and left the proof to this volume. This section gives the proof. One more step turns the class lemma into a test for simplicity: a class whose size is a power of a prime above $1$ rules out a simple group. Then induction and two Sylow facts from A3 finish the proof.

## Classes of prime power size

::: theorem thm:bpq-prime-power-class (Prime power classes) {lean="none: Mathlib does not have Burnside's theorem on groups of order p^a q^b, and its proof rests on Burnside's class lemma, which is left to a later pass"}
Let $p$ be a prime and $k \ge 1$. If a finite group $G$ has a class with $p^k$ elements, then $G$ is not simple.
:::

::: proof
Suppose that $G$ is simple, and let $g$ be in the class $C$ with $|C| = p^k$. Since $|C| > 1$, $g \notin Z(G)$ and $g \ne 1$. So $G$ is not abelian, and the normal subgroup $Z(G)$ is not $G$. Since $G$ is simple, $Z(G) = 1$.

Let $\chi \in \operatorname{Irr}(G)$ with $\chi \ne 1$, and let $\rho$ be a representation with the character $\chi$. Its kernel is a normal subgroup (@prop:ctab-kernel). It is not $G$, since $\chi$ is irreducible and not trivial. So $\ker\chi = 1$, and $\rho$ is one to one.

Now let $p \nmid \chi(1)$ as well. Then $\gcd(|C|, \chi(1)) = 1$, so $\chi(g) = 0$ or $|\chi(g)| = \chi(1)$ by @thm:bpq-class-lemma. In the second case $\rho(g) = cI$ by @prop:chor-basic, part 4. Then $\rho(g)$ commutes with each $\rho(h)$, and since $\rho$ is one to one, $g$ commutes with each $h$. This gives $g \in Z(G) = 1$, which is false. So $\chi(g) = 0$ for each $\chi \ne 1$ with $p \nmid \chi(1)$.

The columns of $1$ and $g$ are orthogonal by @thm:ctab-column-orthogonality, and the trivial character gives the term $1$. So
$$ 0 = \sum_{\chi \in \operatorname{Irr}(G)} \chi(1)\chi(g) = 1 + \sum_{\chi \ne 1,\ p \mid \chi(1)} \chi(1)\chi(g) . $$
Divide by $p$. Then $-1/p$ is a sum of the products $(\chi(1)/p)\,\chi(g)$, where $\chi(1)/p$ is an integer. This is an algebraic integer by @prop:bpq-character-values and @thm:bpq-ring. But $-1/p$ is rational and not an integer, against @prop:bpq-rational.
:::

The group $A_5$ is simple, and its class sizes $15, 20, 12, 12$ are not prime powers, as the theorem requires. The group $A_4$ has the class sizes $1, 3, 4, 4$, and the class of size $3$ together with $1$ forms the normal subgroup $V_4$.

The proof also shows where the normal subgroup comes from. Take $G = S_4$ and $g = (1\ 2)(3\ 4)$, whose class has $3$ elements, so $p = 3$. The characters $\chi \ne 1$ with $3 \nmid \chi(1)$ are $\operatorname{sgn}$ and $\chi_2$. Both take the value $\chi(1)$ at $g$, so $g$ acts as the identity in both representations. So $g$ lies in the kernels: $\ker \operatorname{sgn} = A_4$ and $\ker \chi_2 = V_4$. These are proper normal subgroups other than $1$. The column relation of the proof reads
$$ 1 \cdot 1 + 1 \cdot 1 + 2 \cdot 2 + 3 \cdot (-1) + 3 \cdot (-1) = 0 . $$
Here the two characters of degree $3$ give $-6$, a multiple of $3$, and the other three give $6$. In a simple group, the characters with $3 \nmid \chi(1)$ give only the term $1$ of the trivial character, and $1$ is not a multiple of $3$.

## The theorem

::: theorem thm:bpq-burnside (Burnside's $p^a q^b$ theorem) {lean="none: Mathlib does not have Burnside's theorem on groups of order p^a q^b, and its proof rests on Burnside's class lemma, which is left to a later pass"}
Let $p$ and $q$ be primes and $a, b \ge 0$. Each group of order $p^aq^b$ is solvable.
:::

This is **Burnside's $p^a q^b$ theorem**, the milestone of the chapter.

::: proof
We use induction on $|G|$. A group of order $1$ is solvable. Let $|G| = p^aq^b > 1$, and let the theorem hold for all smaller orders of this form. If $G$ is abelian, it is solvable. So let $G$ be not abelian. It suffices to find a normal subgroup $N$ with $1 \ne N \ne G$. Then $N$ and $G/N$ have orders $p^{a'}q^{b'}$ below $|G|$, so they are solvable by induction. Then $G$ is solvable by A3, @thm:solv-closure, part 3.

If $a = 0$ or $b = 0$, then $G$ is a $p$-group or a $q$-group. Its center is not $1$ by A3, @prop:act-p-group-center. The center is not $G$, since $G$ is not abelian. So $N = Z(G)$ works.

Let $a, b \ge 1$. By A3, @thm:syl-first, $G$ has a subgroup $Q$ of order $q^b$. Its center is not $1$, so choose $g \in Z(Q)$ with $g \ne 1$. Each element of $Q$ commutes with $g$, so $Q \le C_G(g)$. Let $C$ be the class of $g$. By A3, @prop:act-class-size, $|C| = [G : C_G(g)]$, and this divides $[G : Q] = p^a$.

If $|C| = 1$, then $g \in Z(G)$. So $Z(G) \ne 1$, and $N = Z(G)$ works as before. If $|C| = p^k$ with $k \ge 1$, then $G$ is not simple by @thm:bpq-prime-power-class. Since $G \ne 1$, this gives a normal subgroup $N$ with $1 \ne N \ne G$.
:::

We run the proof on two groups. For $A_4$ of order $2^2 \cdot 3$, take $q = 3$ and $Q = \langle (1\ 2\ 3) \rangle$, and $g = (1\ 2\ 3)$. Then $C_G(g) = Q$ and $|C| = 12/3 = 4 = 2^2$. So $A_4$ is not simple, and indeed $V_4$ is normal. For $S_4$ of order $2^3 \cdot 3$, take $q = 2$ and a Sylow $2$-subgroup $Q \cong D_4$. Its center is generated by a product of two transpositions, whose class in $S_4$ has $3$ elements. So the step uses $p = 3$, as in the example after @thm:bpq-prime-power-class.

@fig:bpq-proof shows how the results of the chapter feed into the proof. The theorem that degrees divide the order is a side branch: the class lemma does not use it, but it uses the central characters from the same section. Only the group theory on the right comes from A3.

::: figure fig:bpq-proof {fig=a8-bpq-proof width=0.95}
The results of the chapter that lead to Burnside's theorem. An arrow points from a result to a result that uses it. To keep the picture clear, most later uses of @thm:bpq-ring and @prop:bpq-rational are not drawn. The boxes on the left are about algebraic integers, the boxes in the middle are about characters, and the boxes on the right are the facts from A3 on centers and Sylow subgroups.
:::

With A3, @lem:solv-simple, the theorem says that a simple group that is not abelian has an order with at least three prime factors. This is the statement of @fig:bpq-orders. The order $60 = 2^2 \cdot 3 \cdot 5$ of $A_5$ has three, and @thm:alt-a5-simple of A3 shows that three are enough.

::: check chk:bpq-milestone
1. Which of the orders $72$, $100$, $120$, $200$ and $360$ does @thm:bpq-burnside cover?
2. The group $S_4$ has the class sizes $1, 6, 3, 8, 6$. Which classes have a prime power size above $1$? Which normal subgroup does each of them generate?
3. In the proof of @thm:bpq-burnside, why is $g$ taken in the center of $Q$, and not as any element of order $q$?
:::
