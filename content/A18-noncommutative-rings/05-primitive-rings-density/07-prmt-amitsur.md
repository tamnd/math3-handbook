---
title: When the radical is nil
---

Over a field $k$ that is large compared with the dimension of an algebra, every element of the radical is nilpotent. The same counting argument shows that the endomorphisms of a simple module are scalars.

A $k$-algebra is a ring $R$ that contains the field $k$ in its center. Then $R$ is a vector space over $k$, and $\dim_k R$ is a cardinal number (A2, @thm:fld-dimension-invariant). The radical of a ring need not be nil: $J(\mathbb{Z}_{(p)}) = p\mathbb{Z}_{(p)}$ contains $p$, which is not nilpotent (@ex:prsr-local).

::: theorem thm:prmt-amitsur-nil (Amitsur's theorem on the radical) {lean="none: Mathlib has Ring.jacobson but no comparison of the dimension of an algebra with the cardinality of its field"}
Let $k$ be a field and $R$ a $k$-algebra with $\dim_k R < \lvert k \rvert$. Then every element of $J(R)$ is algebraic over $k$, and $J(R)$ is a nil ideal [@amitsur1956].
:::

If $k$ is finite, then the hypothesis says that $R$ has finite dimension over $k$. Then $R$ is left Artinian, since its left ideals are subspaces, and A6, @thm:jrad-artinian-nilpotent, gives more: $J(R)^s = 0$ for some $s$. So the theorem is new only for infinite fields. For example, every algebra of countable dimension over $\mathbb{R}$ or $\mathbb{C}$ has a nil radical.

::: proof
Let $a \in J(R)$ with $a \neq 0$. For $\lambda \in k$ the element $1 - \lambda a$ is a unit, by A6, @thm:jrad-characterizations, condition 4 with $r = \lambda$. Let
$$ u_\lambda = (1 - \lambda a)^{-1} \qquad (\lambda \in k) . $$
These elements are distinct: $u_\lambda = u_\mu$ gives $1 - \lambda a = 1 - \mu a$, so $(\lambda - \mu) a = 0$ and $\lambda = \mu$. If they were linearly independent over $k$, they would be part of a basis of $R$ (A2, @thm:fld-basis-exists), and $\dim_k R \geq \lvert k \rvert$. So they are dependent. There are distinct $\lambda_1, \dots, \lambda_m \in k$ and nonzero $c_1, \dots, c_m \in k$, with $m \geq 1$, such that
$$ \sum_{i=1}^{m} c_i u_{\lambda_i} = 0 . $$
All the elements $1 - \lambda_j a$ are polynomials in $a$, so they commute with each other and with the $u_{\lambda_i}$. We multiply by $\prod_j (1 - \lambda_j a)$ and get $p(a) = 0$ for
$$ p(t) = \sum_{i=1}^{m} c_i \prod_{j \neq i} (1 - \lambda_j t) \in k[t] . $$ {#eq:prmt-resolvent-poly}
We show that $p \neq 0$. If $m = 1$, then $p = c_1$. If $m \geq 2$, at most one $\lambda_i$ is $0$, since they are distinct, so some $\lambda_i \neq 0$. At $t = 1/\lambda_i$ every term with an index other than $i$ has the factor $1 - \lambda_i t = 0$, so
$$ p(1/\lambda_i) = c_i \prod_{j \neq i} \Bigl( 1 - \frac{\lambda_j}{\lambda_i} \Bigr) \neq 0 . $$
So $a$ is algebraic over $k$.

Now let $q \neq 0$ be any polynomial with $q(a) = 0$. Write $q(t) = t^s (c + t g(t))$ with $c \neq 0$ and $g \in k[t]$. Then $a^s (c + a g(a)) = 0$, and
$$ c + a g(a) = c \bigl( 1 - r a \bigr) , \qquad r = -c^{-1} g(a) , $$
is a unit by condition 4 of @thm:jrad-characterizations. So $a^s = 0$. Every element of $J(R)$ is nilpotent.
:::

@fig:prmt-resolvents draws the elements $u_\lambda$ for an element with $a^3 = 0$.

::: example ex:prmt-resolvents (A relation among resolvents)
Let $a$ be an element of an algebra over $\mathbb{Q}$ with $a^3 = 0$ and $a^2 \neq 0$. Then $u_\lambda = 1 + \lambda a + \lambda^2 a^2$, since $(1 - \lambda a)(1 + \lambda a + \lambda^2 a^2) = 1 - \lambda^3 a^3 = 1$. Four of them are dependent, as they lie in the span of $1, a, a^2$:
$$ u_{-1} - 3 u_0 + 3 u_1 - u_2 = 0 , $$
since $1 - 3 + 3 - 1 = 0$, $-1 + 0 + 3 - 2 = 0$ and $1 + 0 + 3 - 4 = 0$. Here $\lambda_2 = 0$ occurs. The polynomial @eq:prmt-resolvent-poly for $\lambda = (-1, 0, 1, 2)$ and $c = (1, -3, 3, -1)$ is $p(t) = -6t^3$, by hand and by our program, and $p(a) = -6a^3 = 0$.
:::

::: figure fig:prmt-resolvents {fig=a18-prmt-resolvents width=0.8}
For $k = \mathbb{Q}$ and $a^3 = 0$, the element $u_\lambda = 1 + \lambda a + \lambda^2 a^2$ has the coordinates $(\lambda, \lambda^2)$ in the plane spanned by $a$ and $a^2$ through $1$. The figure draws the axis of $a^2$ at half scale. The points $u_{-1}, u_0, u_1, u_2$ lie on a parabola, and the weights $1, -3, 3, -1$ give the relation of @ex:prmt-resolvents.
:::

The bound $\dim_k R < \lvert k \rvert$ cannot be weakened to $\dim_k R \leq \lvert k \rvert$. Let $R$ be the ring of fractions $f/g$ of polynomials in $\mathbb{Q}[t]$ with $g(0) \neq 0$. For $r = f/g \in R$ the element $1 - rt$ has the value $1$ at $0$, so its inverse lies in $R$. By @thm:jrad-characterizations, $t \in J(R)$, and $t$ is not nilpotent. The set $R$ is countable, and $R$ contains $\mathbb{Q}[t]$, so $\dim_{\mathbb{Q}} R$ is countable and infinite, equal to $\lvert \mathbb{Q} \rvert$.

The same argument, with $\varphi - \lambda$ in place of $1 - \lambda a$, gives a lemma of Schur's kind for large algebras.

::: proposition prop:prmt-schur-dixmier (Endomorphisms are scalars) {lean="none: Mathlib has Module.End.instDivisionRing for simple modules but no comparison of dimension with the cardinality of the field"}
Let $k$ be an algebraically closed field, $R$ a $k$-algebra with $\dim_k R < \lvert k \rvert$, and $V$ a simple left $R$-module. Then $\operatorname{End}_R(V) = k$: every $R$-linear map $V \to V$ is the product by a scalar.
:::

::: proof
Let $E = \operatorname{End}_R(V)$. The products by $\lambda \in k$ lie in $E$, since $\lambda$ is central in $R$. We compare dimensions over $k$. Fix $v \neq 0$. The map $R \to V$, $r \mapsto rv$, is $k$-linear and onto, since $V$ is simple, so $\dim_k V \leq \dim_k R$. The map $E \to V$, $\varphi \mapsto \varphi(v)$, is $k$-linear and injective: if $\varphi(v) = 0$, then $\varphi(V) = \varphi(Rv) = R \varphi(v) = 0$. So
$$ \dim_k E \leq \dim_k V \leq \dim_k R < \lvert k \rvert . $$
Let $\varphi \in E$, and suppose that $\varphi \notin k$. Then $\varphi - \lambda \neq 0$ for all $\lambda \in k$, and $\varphi - \lambda$ is a unit of the division ring $E$ (@thm:ssm-schur). The elements $(\varphi - \lambda)^{-1}$ are distinct, and there are more of them than $\dim_k E$. As in the proof of @thm:prmt-amitsur-nil, a relation $\sum_i c_i (\varphi - \lambda_i)^{-1} = 0$ with distinct $\lambda_i$, nonzero $c_i$ and $m \geq 1$ gives $p(\varphi) = 0$ for
$$ p(t) = \sum_{i=1}^{m} c_i \prod_{j \neq i} (t - \lambda_j) . $$
Here $p(\lambda_i) = c_i \prod_{j \neq i} (\lambda_i - \lambda_j) \neq 0$, so $p \neq 0$. As $k$ is algebraically closed, $p = c \prod_l (t - \mu_l)$ with $c \neq 0$. If $p$ is constant, then $p(\varphi) = c \neq 0$, which is false. Otherwise $\prod_l (\varphi - \mu_l) = 0$ in the division ring $E$, so $\varphi = \mu_l$ for some $l$. Both cases contradict $\varphi \notin k$.
:::

For the Weyl algebra $A_1(\mathbb{C})$ the monomials $x^i \partial^j$ form a countable basis (@prop:weya-basis), and $\mathbb{C}$ is uncountable. So every simple $A_1(\mathbb{C})$-module has $\operatorname{End} = \mathbb{C}$. The hypothesis on the dimension is needed. The field $R = \overline{\mathbb{Q}}(t)$ has countable dimension over the countable field $\overline{\mathbb{Q}}$, and the simple module $V = R$ has $\operatorname{End}_R(V) = R \neq \overline{\mathbb{Q}}$.

::: check chk:prmt-amitsur

1. In the proof of @thm:prmt-amitsur-nil, why must $p$ be shown to be nonzero, and where does $\lambda_i = 0$ cause trouble?
2. Let $R = \mathbb{C}[t]/(t^2)$. Find $J(R)$ and $u_\lambda = (1 - \lambda t)^{-1}$, and give a relation among $u_0, u_1, u_2$.
3. Why does @prop:prmt-schur-dixmier fail for $k = \mathbb{R}$ and $R = V = \mathbb{C}$?
:::
