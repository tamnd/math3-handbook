---
title: Oka's theorem
---

The rings of germs are Noetherian. The next theorem is the version of this fact for neighborhoods.

::: theorem thm:ochr-oka (Oka's coherence theorem) {lean="none: rests on def:ochr-coherent"}
Let $X$ be a complex manifold, and let $f_1, \dots, f_q \in \mathcal{O}(X)^p$ be vectors of holomorphic functions. Then the sheaf of relations $\mathcal{R}(f_1, \dots, f_q) \subseteq \mathcal{O}_X^q$ is of finite type. In particular the sheaves $\mathcal{O}_X$ and $\mathcal{O}_X^p$ are coherent.
:::

This is **Oka's coherence theorem**. The case $p = 1$, for functions, is the statement that $\mathcal{O}_X$ is coherent. The proof needs the case of vectors, even if we want only the case of functions.

We start with two functions of two variables, in the way in which the proof treats all cases.

::: example ex:ochr-oka (Relations of two polynomials in w)
Let $W_1 = w^2 - z^2$ and $W_2 = w^2 - zw$ on $\mathbb{C}^2$. Both are Weierstrass polynomials in $w$ of degree $k = 2$. One relation is always there, the trivial relation

$$ T = (W_2, -W_1) = (w^2 - zw, \; z^2 - w^2) . $$ {#eq:ochr-example-trivial}

*Relations of degree less than 2.* Let $a_1 = \alpha + \beta w$ and $a_2 = \gamma + \varepsilon w$, where $\alpha, \beta, \gamma, \varepsilon$ are functions of $z$. In $a_1W_1 + a_2W_2 = 0$ we compare the coefficients of $w^3, w^2, w, 1$:

$$ \beta + \varepsilon = 0 , \quad \alpha + \gamma - z\varepsilon = 0 , \quad -z^2\beta - z\gamma = 0 , \quad -z^2\alpha = 0 . $$ {#eq:ochr-example-system}

This is a system of $2k = 4$ linear equations with coefficients in the functions of *one* variable. The last equation gives $\alpha = 0$. Then $\varepsilon = -\beta$ and $\gamma = -z\beta$, and the third equation holds. So the solutions are the multiples of

$$ B = (w, \; -z - w) . $$ {#eq:ochr-example-small}

*All relations.* The proof below shows that $T$ and $B$ generate the relations at each point. Here even $T = (w - z) \cdot B$, since $W_1 = (w - z)(w + z)$ and $W_2 = (w - z)w$. So $B$ is enough.
:::

The plan of the proof has four steps.

1. We use induction on $n$. A relation between vectors is found one row at a time, so the case $p = 1$ gives the case of all $p$ for the same $n$.
2. For $p = 1$ we make the functions Weierstrass polynomials $W_1, \dots, W_q$ in $z_n$ on one polydisc.
3. At a point $c$ of the polydisc, division shows that each relation is a combination of trivial relations and of a relation whose components are polynomials in $z_n$ of small degree.
4. The relations of small degree are the solutions of a system of linear equations over the functions of $n - 1$ variables. This is the theorem for vectors and $n - 1$.

::: proof
The statement is local, so let $X$ be an open neighborhood of $0$ in $\mathbb{C}^n$. We look for finitely many relations near $0$ that generate $\mathcal{R}(f_1, \dots, f_q)$ on a neighborhood of $0$. Let $C(n, p)$ be this statement for all $q$ and all $f_1, \dots, f_q$. For $n = 0$ the space is a point and $\mathcal{O} = \mathbb{C}$. The relations are a subspace of $\mathbb{C}^q$, and it has a finite basis. Now let $n \ge 1$, and let $C(n - 1, p)$ hold for all $p$.

*Step 1. The rows.* Let $p \ge 2$, and let $C(n, 1)$ and $C(n, p - 1)$ hold. We write $f_i = (f'_i, h_i)$, where $h_i$ is the last component and $f'_i$ has $p - 1$ components. By $C(n, 1)$ there are relations $g_1, \dots, g_s$ of $h_1, \dots, h_q$ that generate $\mathcal{R}(h_1, \dots, h_q)$ near $0$. Let $g_l = (g_{l1}, \dots, g_{lq})$. A relation $a$ of the $f_i$ at a point $x$ is a relation of the $h_i$, so $a = \sum_l b_lg_l$ with germs $b_l$. Conversely such a sum is a relation of the $f_i$ exactly if

$$ 0 = \sum_i \sum_l b_l g_{li} f'_i = \sum_l b_l F_l , \qquad F_l = \sum_i g_{li}f'_i \in \mathcal{O}^{p - 1} . $$ {#eq:ochr-rows}

By $C(n, p - 1)$ finitely many vectors $b^{(1)}, \dots, b^{(t)}$ generate $\mathcal{R}(F_1, \dots, F_s)$ near $0$. Then the relations $\sum_l b^{(j)}_l g_l$ with $j = 1, \dots, t$ generate $\mathcal{R}(f_1, \dots, f_q)$ near $0$. So it remains to prove $C(n, 1)$.

*Step 2. The polydisc.* Let $f_1, \dots, f_q$ be functions near $0$. If the germ of $f_i$ at $0$ is $0$, then $f_i = 0$ near $0$. Then $e_i$ is a relation, and the other components of a relation are a relation of the other functions. So we can leave out such functions, and we assume that no $f_i$ has the germ $0$ at $0$. If none is left, there is nothing to prove.

A linear change of coordinates carries relations to relations. So by @lem:wprp-regular we can assume that all $f_i$ are regular in $z_n$. By @lem:wprp-good there is a polydisc $P = P' \times D$ that is good for all $f_i$, with $P' \subseteq \mathbb{C}^{n - 1}$. By @thm:wprp-preparation $f_i = u_iW_i$ on $P$, where $u_i$ has no zeros and $W_i$ is a Weierstrass polynomial with coefficients in $\mathcal{O}(P')$. The map $(a_i) \mapsto (u_ia_i)$ is an isomorphism from the relations of the $f_i$ to the relations of the $W_i$ on $P$. So we can assume $f_i = W_i$. Let $W_q$ have the largest degree, and let $k$ be this degree. The *trivial relations* are

$$ T_i = W_qe_i - W_ie_q \qquad (i = 1, \dots, q - 1) . $$ {#eq:ochr-trivial}

*Step 3. Division at a point.* Let $c = (c', c_n) \in P$, and let $a = (a_1, \dots, a_q)$ be a relation of the $W_i$ at $c$. We write $R = \mathcal{O}_{n - 1, c'}$. Let $k'$ be the order of the zero of $W_q(c', \cdot)$ at $c_n$, with $k' = 0$ if there is no zero. By @thm:wprp-preparation at the point $c$ we have

$$ W_q = W'W'' , $$ {#eq:ochr-split}

where $W'$ is a Weierstrass polynomial of degree $k'$ in $z_n - c_n$ over $R$, and $W''$ is a unit of $\mathcal{O}_{n, c}$. By @cor:wprp-polynomial-quotient $W''$ is a polynomial in $z_n$ over $R$. Since $W_q$ and $W'$ are monic, $W''$ is monic of degree $k - k'$.

For $i < q$ we divide by $W'$ (@thm:wprp-division): $a_i = q_iW' + r_i$, where $r_i \in R[z_n]$ has a degree less than $k'$. Since $W''$ is a unit at $c$, we can form

$$ b = a - \sum_{i < q} \frac{q_i}{W''} \, T_i . $$ {#eq:ochr-reduced}

This is a relation too. Its component with the number $i < q$ is $a_i - q_iW_q/W'' = a_i - q_iW' = r_i$. So $b = (r_1, \dots, r_{q - 1}, b_q)$, and

$$ b_qW'' \cdot W' = b_qW_q = -\sum_{i < q} r_iW_i . $$ {#eq:ochr-last}

The right side is a polynomial in $z_n$ of degree at most $(k' - 1) + k$, and $0$ for $k' = 0$. By @cor:wprp-polynomial-quotient the quotient $b_qW''$ by $W'$ is a polynomial in $R[z_n]$, and its degree is at most $k - 1$. For $i < q$ the degree of $W''r_i$ is at most $(k - k') + (k' - 1) = k - 1$. Hence all components of the relation $W''b$ are polynomials in $z_n$ over $R$ of degree at most $k - 1$. Since $W''$ is a unit,

$$ a = \sum_{i < q} \frac{q_i}{W''} \, T_i + \frac{1}{W''} \cdot W''b . $$ {#eq:ochr-decomposition}

@fig:ochr-degree shows the degrees.

*Step 4. Relations of small degree.* Let $W_i = \sum_{l = 0}^{k} w_{il}z_n^l$ with $w_{il} \in \mathcal{O}(P')$. A vector with the components $\sum_{j = 0}^{k - 1} x_{ij}z_n^j$ and $x_{ij} \in R$ is a relation of the $W_i$ exactly if

$$ \sum_{i = 1}^{q} \; \sum_{j + l = m} w_{il}x_{ij} = 0 \qquad \text{for } m = 0, 1, \dots, 2k - 1 . $$ {#eq:ochr-linear}

So $(x_{ij})$ is a relation between $kq$ vectors in $\mathcal{O}(P')^{2k}$. The coefficients $w_{il}$ do not depend on $c$. By $C(n - 1, 2k)$ finitely many relations generate all of them at each point $c'$ of an open neighborhood $Q'$ of $0$ in $P'$. They give relations $B_1, \dots, B_t$ of the $W_i$ on $Q' \times D$, with components in $\mathcal{O}(Q')[z_n]$. At each $c \in Q' \times D$ the relation $W''b$ is a combination of $B_1, \dots, B_t$. By @eq:ochr-decomposition the relations $T_1, \dots, T_{q - 1}, B_1, \dots, B_t$ generate $\mathcal{R}(W_1, \dots, W_q)$ on $Q' \times D$. This is $C(n, 1)$, and the induction is complete.

*Coherence.* The sheaf $\mathcal{O}_X^p$ is generated by $e_1, \dots, e_p$. Finitely many sections of it over an open set $U$ are vectors in $\mathcal{O}(U)^p$. We apply the result to the manifold $U$.
:::

::: figure fig:ochr-degree {fig=n15-ochr-degree width=1.0 panels=2}
Step 3 for $k = 5$ and $k' = 2$. Left: the zeros of $W_q(c', \cdot)$ in the disc $D$. Two of them are at $c_n$ and belong to $W'$, the other three belong to $W''$. Right: the bounds for the degrees in $z_n$.
:::

The number of the generators and the neighborhood $Q'$ come from the functions $W_i$ on the whole polydisc $P$. The splitting $W_q = W'W''$ depends on the point $c$, and so do the quotients $q_i$. The generators do not depend on $c$. This is why one list serves for all points.

In @ex:ochr-oka take $c = (1, 1)$. The trivial relation has $W_q = W_2 = w(w - z)$. Near $c$ the factor $W' = w - z$ is the Weierstrass polynomial, and $W'' = w$ is a unit. So $k' = 1$ and $k - k' = 1$.

::: check chk:ochr-oka
1. In @ex:ochr-oka take the point $c = (1, 0)$. Find $W'$ and $W''$ for $W_q = W_2$. Which relation $W''b$ belongs to $a = B$?
2. Where does Step 3 use that $W_q$ has the largest degree?
:::
