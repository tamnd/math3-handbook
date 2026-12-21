---
title: Engel's theorem
---

A single nilpotent operator $x$ on $V \ne 0$ kills a nonzero vector. If $x^m = 0$ with $m$ least, pick $u$ with $x^{m-1} u \ne 0$, and then $v = x^{m-1} u$ has $xv = 0$. Two nilpotent operators need not kill a common vector: $E_{12}$ and $E_{21}$ in $\mathfrak{gl}_2$ kill only $e_1$ and only $e_2$. But their bracket $E_{11} - E_{22}$ is not nilpotent, so they do not lie in a Lie algebra of nilpotent operators. When they do, a common vector exists, over every field.

::: theorem thm:nsol-engel-common (A common vector killed by nilpotent operators)
Let $V \ne 0$ be a vector space of finite dimension over a field $k$, and let $L$ be a subalgebra of $\mathfrak{gl}(V)$ whose elements are all nilpotent operators. Then there is a vector $v \ne 0$ in $V$ with $xv = 0$ for every $x \in L$.
:::

The proof goes by induction on $\dim L$. Its main step finds an ideal of codimension $1$ in $L$, as a maximal subalgebra (@fig:nsol-engel-induction).

::: proof
If $\dim L \le 1$, then $L = 0$ or $L = k x$ with $x$ nilpotent, and the remark above gives $v$. Let $\dim L \ge 2$, and let the theorem hold for all smaller dimensions and all spaces $V$.

Step 1. Choose a subalgebra $K \ne L$ of the largest dimension; $K = 0$ is a candidate, so $K$ exists. For $a \in K$, the map $\operatorname{ad} a$ sends $K$ into $K$, so it acts on the quotient space $L/K$ by $\overline{\operatorname{ad} a}(y + K) = [a, y] + K$. By @lem:nsol-ad-of-nilpotent, $\operatorname{ad} a$ is nilpotent on $L$, so $\overline{\operatorname{ad} a}$ is nilpotent on $L/K$. The maps $\overline{\operatorname{ad} a}$ form a subalgebra of $\mathfrak{gl}(L/K)$, the image of $K$ under a homomorphism, of dimension at most $\dim K < \dim L$. Since $L/K \ne 0$, the induction gives $y \in L$ with $y \notin K$ and $[a, y] \in K$ for all $a \in K$.

Step 2. The span $K + k y$ is a subalgebra, since $[a + sy, b + ty] = [a, b] + t[a, y] - s[b, y] \in K$. It is larger than $K$, so it is $L$ by the choice of $K$. Thus $L = K + k y$, and $K$ is an ideal of $L$ of codimension $1$, since $[y, K] \subseteq K$.

Step 3. By the induction for $K$, the space $W = \{w \in V : aw = 0 \text{ for all } a \in K\}$ is not $0$. For $w \in W$ and $a \in K$,

$$
a(yw) = y(aw) + [a, y]w = 0 + 0 = 0,
$$

since $[a, y] \in K$. So $y$ maps $W$ into $W$. On $W$ the operator $y$ is nilpotent, so by the remark above it kills some $v \ne 0$ in $W$. Then $v$ is killed by $K$ and by $y$, so by $K + k y = L$.
:::

::: figure fig:nsol-engel-induction {fig=a9-nsol-engel-induction width=0.9}
The three steps of the proof. Left: inside $L$, a maximal subalgebra $K$ and an element $y$ outside $K$ with $[K, y] \subseteq K$. Right: inside $V$, the space $W$ killed by $K$, which $y$ maps into itself, and the vector $v$ of $W$ killed by $y$.
:::

::: example ex:nsol-engel-n3 (The proof run on $\mathfrak{n}_3$)
Take $L = \mathfrak{n}_3$ acting on $V = k^3$. The span $K$ of $E_{23}$ and $E_{13}$ is a subalgebra of dimension $2$, so it is maximal. It is an ideal, since $[E_{12}, E_{23}] = E_{13}$ and $[E_{12}, E_{13}] = 0$. A vector $w = (w_1, w_2, w_3)$ has $E_{23} w = w_3 e_2$ and $E_{13} w = w_3 e_1$. So $W$ is the plane $w_3 = 0$, spanned by $e_1$ and $e_2$. The element $y = E_{12}$ maps $W$ into $W$, by $e_1 \mapsto 0$ and $e_2 \mapsto e_1$. Its kernel in $W$ is $k e_1$. So $v = e_1$ is killed by all of $\mathfrak{n}_3$. With the other ideal $K = k E_{12} + k E_{13}$, the space $W$ is already the line $k e_1$.
:::

Applied again and again, the theorem gives a basis in which every element of $L$ is strictly upper triangular.

::: corollary cor:nsol-strict-triangular (A flag moved down by nilpotent operators)
Let $V$ have dimension $n \ge 1$ and let $L \subseteq \mathfrak{gl}(V)$ be as in @thm:nsol-engel-common. Then there is a flag $0 = V_0 \subset V_1 \subset \dots \subset V_n = V$ (A2, @def:inv-flag) with $x V_i \subseteq V_{i-1}$ for every $x \in L$ and every $i \ge 1$. In a basis $v_1, \dots, v_n$ with $V_i = \operatorname{span}(v_1, \dots, v_i)$, every element of $L$ has a strictly upper triangular matrix. In particular $L$ is a nilpotent Lie algebra.
:::

::: proof
Induction on $n$. The theorem gives $v_1 \ne 0$ killed by $L$, and we put $V_1 = k v_1$. If $n = 1$ we are done. Otherwise each $x \in L$ induces $\bar{x}$ on $V/V_1$, and $\bar{x}$ is nilpotent. The maps $\bar{x}$ form a subalgebra of $\mathfrak{gl}(V/V_1)$, the image of $L$ under a homomorphism. By induction there is a flag $\bar{V}_1 \subset \dots \subset \bar{V}_{n-1}$ of $V/V_1$ with $\bar{x} \bar{V}_i \subseteq \bar{V}_{i-1}$. Let $V_{i+1}$ be the preimage of $\bar{V}_i$ in $V$. Then $\dim V_{i+1} = i + 1$ and $x V_{i+1} \subseteq V_i$. In the basis the $i$-th column of $x$ has entries only in the rows $1, \dots, i - 1$. Last, put $V_j = 0$ for $j < 0$. Each $x \in L^0$ maps $V_j$ into $V_{j-1}$. If each element of $L^{i-1}$ maps $V_j$ into $V_{j-i}$, then for $x \in L$ and $y \in L^{i-1}$ both $xy$ and $yx$ map $V_j$ into $V_{j-i-1}$. So each element of $L^i$ maps $V_j$ into $V_{j-i-1}$, and $L^{n-1} = 0$.
:::

@fig:nsol-flag shows the flag for $n = 3$.

::: figure fig:nsol-flag {fig=a9-nsol-flag width=0.85}
The flag $0 = V_0 \subset V_1 \subset V_2 \subset V_3 = V$ of @cor:nsol-strict-triangular for $\dim V = 3$, drawn as four nested boxes. Each element of $L$ moves every step $V_i$ into the step $V_{i-1}$ below it, shown by the three arrows.
:::

Now we pass from Lie algebras of matrices to an abstract $L$, through the adjoint maps. The next result is **Engel's theorem**.

::: theorem thm:nsol-engel (Engel's theorem)
Let $L$ be a Lie algebra of finite dimension over a field $k$. Then $L$ is nilpotent exactly when every element of $L$ is ad-nilpotent.
:::

::: proof
If $L^n = 0$, then $(\operatorname{ad} x)^n y \in L^n = 0$ for all $x$ and $y$, as in @sec:nsol-nilpotent. For the converse we use induction on $\dim L$. If $L = 0$ there is nothing to prove. Let $L \ne 0$ and let every $\operatorname{ad} x$ be nilpotent. The maps $\operatorname{ad} x$ form a subalgebra $\operatorname{ad} L$ of $\mathfrak{gl}(L)$, the image of the homomorphism $\operatorname{ad}$ of Chapter 1, and its elements are nilpotent. By @thm:nsol-engel-common with $V = L$, there is $z \ne 0$ in $L$ with $[x, z] = 0$ for all $x$. So $Z(L) \ne 0$, and $L/Z(L)$ has smaller dimension. For $x \in L$, the map $\operatorname{ad}(x + Z(L))$ on $L/Z(L)$ is induced by $\operatorname{ad} x$, so it is nilpotent. By induction $L/Z(L)$ is nilpotent, and by @prop:nsol-center, part 2, so is $L$.
:::

For example, every element of $\mathfrak{n}_n$ is a nilpotent matrix, so it is ad-nilpotent by @lem:nsol-ad-of-nilpotent, and Engel's theorem gives a second proof that $\mathfrak{n}_n$ is nilpotent. In $\mathfrak{b}_2$ the element $E_{11}$ is not ad-nilpotent, and Engel's theorem agrees with @ex:nsol-nilpotent-examples that $\mathfrak{b}_2$ is not nilpotent.

::: pitfall
Two different statements are easy to confuse. A nilpotent Lie algebra of matrices need not consist of nilpotent matrices: the diagonal matrices form an abelian, so nilpotent, Lie algebra, and $I$ is not nilpotent. What Engel's theorem asks is that each $\operatorname{ad} x$ is nilpotent. It also asks this of every element, not of a basis. @sec:nsol-limits shows that $\mathfrak{sl}_2$ has a basis of nilpotent matrices, and $\mathfrak{sl}_2$ is not nilpotent.
:::

::: check chk:nsol-engel
1. In @ex:nsol-engel-n3, is the span of $E_{12}$ and $E_{23}$ a subalgebra of $\mathfrak{n}_3$?
2. Let $L \subseteq \mathfrak{gl}_2$ be a Lie algebra of nilpotent matrices. Show that $\dim L \le 1$.
3. The Heisenberg algebra $\mathfrak{n}_3$ is nilpotent. Is every $\operatorname{ad} x$ with $x \in \mathfrak{n}_3$ nilpotent with $(\operatorname{ad} x)^2 = 0$?
:::
