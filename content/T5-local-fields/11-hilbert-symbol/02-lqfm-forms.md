---
title: Quadratic forms over a field
---

In this section $K$ is a field of characteristic different from $2$, and $V$ is a vector space over $K$ of finite dimension $n$. By @thm:form-polarization a [[quadratic-form-field|quadratic form]] $Q$ on $V$ belongs to exactly one symmetric bilinear form $B$ with $Q(x) = B(x, x)$, and
$$ Q(x + y) = Q(x) + 2B(x, y) + Q(y) . $$ {#eq:lqfm-polar}
The dimension $n$ is the *rank* of $Q$. In this chapter every quadratic form is nondegenerate, that is, $B$ is nondegenerate (@def:form-nondegenerate). So $0$ is the only vector $x$ with $B(x, y) = 0$ for all $y \in V$.

We write $Q \cong Q'$ if the forms are equivalent, that is, if there is a linear isomorphism $\varphi : V \to V'$ with $Q'(\varphi(x)) = Q(x)$. We write $Q \perp Q'$ for the *orthogonal sum*, the form $Q(x) + Q'(x')$ on $V \oplus V'$. For $a_1, \dots, a_n \in K^\times$ let $\langle a_1, \dots, a_n \rangle$ be the form $a_1x_1^2 + \dots + a_nx_n^2$. By @thm:form-orthogonal-basis each form is equivalent to such a *diagonal form*. The *discriminant* $d(Q)$ is the class of the determinant of the matrix of $B$ in the group $K^\times/K^{\times 2}$. By @def:form-congruent it does not depend on the basis. For the diagonal form it is the class of $a_1a_2 \cdots a_n$. We write a class in $K^\times/K^{\times 2}$ and an element of it with the same letter, so $d(Q) = -1$ means that the class of $-1$ is the discriminant.

Two facts about subspaces are used all the time. Let $W \subseteq V$ be a subspace on which $B$ is nondegenerate, and let $W^\perp$ be the space of all $x$ with $B(x, w) = 0$ for all $w \in W$. Then $W \cap W^\perp = 0$ and $\dim W + \dim W^\perp = n$ (@exr:form-perp-dim). So $V = W \oplus W^\perp$, and $Q$ is the orthogonal sum of its restrictions to $W$ and $W^\perp$, which are both nondegenerate. In particular, if $Q(v) = a \neq 0$, then
$$ Q \cong \langle a \rangle \perp Q' , \qquad d(Q') = a\,d(Q) . $$ {#eq:lqfm-split}
Here $Q'$ is the restriction of $Q$ to the space $v^\perp$.

## Forms with a zero

::: definition def:lqfm-isotropic (Isotropic, universal, hyperbolic)
Let $Q$ be a nondegenerate quadratic form on $V$.

1. A *zero* of $Q$ is a vector $x \neq 0$ with $Q(x) = 0$. An **isotropic form** is a form with a zero. A form with no zero is *anisotropic*.
2. $Q$ *represents* $a \in K^\times$ if $Q(x) = a$ for some $x \in V$. A **universal form** is a form that represents every element of $K^\times$.
3. Let $H$ be the form $xy$ on $K^2$. A **hyperbolic form** is a form that is equivalent to an orthogonal sum $H^m = H \perp \dots \perp H$ of $m \geq 0$ copies of $H$.
:::

::: lean def:lqfm-isotropic
:::

The form $H$ has the matrix with $0$ on the diagonal and $\frac12$ in the other two places. So $d(H) = -\frac14 = -1$. From $xy = \bigl(\frac{x + y}2\bigr)^2 - \bigl(\frac{x - y}2\bigr)^2$ we see that $H \cong \langle 1, -1 \rangle$.

::: proposition prop:lqfm-isotropic (One zero gives a hyperbolic part) {lean="none: Mathlib has isotropic and anisotropic forms, but not the splitting of a hyperbolic plane"}
Let $Q$ be a nondegenerate quadratic form over a field $K$ of characteristic not $2$.

1. If $Q$ is isotropic, then $Q \cong H \perp Q'$ for a form $Q'$ of rank $n - 2$, and $Q$ is universal.
2. A form of rank $2$ is isotropic if and only if its discriminant is $-1$. All isotropic forms of rank $2$ are equivalent to $H$.
:::

::: proof
1. Let $Q(e) = 0$ with $e \neq 0$. Since $B$ is nondegenerate, there is a $w$ with $B(e, w) \neq 0$, and we can multiply $w$ by a number so that $B(e, w) = \frac12$. Put $f = w - Q(w)e$. Then $B(e, f) = \frac12$ and $Q(f) = Q(w) - 2Q(w)B(e, w) = 0$. So $Q(xe + yf) = 2xyB(e, f) = xy$. The vectors $e$ and $f$ are independent, since $B(e, e) = 0$ and $B(e, f) \neq 0$. On the space $W$ that they span $Q$ is the form $H$, which is nondegenerate. So $V = W \oplus W^\perp$. The form $H$ takes the value $a$ at $(a, 1)$, so $Q$ is universal.

2. If $Q$ has rank $2$ and is isotropic, then $Q \cong H$ by part 1, and $d(Q) = -1$. Now let $Q = \langle a, b \rangle$ with $ab = -c^2$. Then $Q(c, a) = ac^2 + ba^2 = a(c^2 + ab) = 0$.
:::

@fig:lqfm-hyperbolic shows $H$ over $\mathbb{R}$. The two zero lines are there over each field, and over each field they are the only zeros.

::: figure fig:lqfm-hyperbolic {fig=t5-lqfm-hyperbolic width=0.62}
The values of the form $H = xy$ at the points $(x, y)$ with whole coordinates from $-3$ to $3$. The form is $0$ on two lines and nowhere else. The curves are $xy = 2$ and $xy = -2$. Each value $a \neq 0$ is taken, for example at $(a, 1)$.
:::

::: corollary cor:lqfm-represents (Values are zeros in one more variable) {lean="none: the proof needs the splitting of a hyperbolic plane, which Mathlib does not have"}
Let $Q$ be nondegenerate and $a \in K^\times$. Then $Q$ represents $a$ if and only if $Q \perp \langle -a \rangle$ is isotropic.
:::

::: proof
If $Q(x) = a$, then $(x, 1)$ is a zero of $Q(x) - ay^2$. Let $(x, y)$ be a zero of this form. If $y \neq 0$, then $Q(y^{-1}x) = a$. If $y = 0$, then $x$ is a zero of $Q$, and $Q$ is universal by @prop:lqfm-isotropic.
:::

::: pitfall pit:lqfm-universal (Universal does not mean isotropic)
The form $x^2 + y^2$ over $\mathbb{F}_3$ takes the values $1 = 1 + 0$ and $2 = 1 + 1$. So it is universal, but it has no zero. Its discriminant is $1$, and $-1$ is not a square in $\mathbb{F}_3$. A second trap is the sign: the condition for a zero in rank $2$ is $d = -1$, and not $d = 1$.
:::

## Cancellation

Can we remove the same part from two equivalent forms? For whole numbers this fails (@exr:lqfm-cancellation-integers). Over a field Witt proved in 1937 that it is allowed [@witt1937]. In A2 it is an exercise (@exr:form-witt-cancellation), and we prove it here.

::: theorem thm:lqfm-cancellation (Witt's cancellation theorem) {lean="none: Mathlib has no Witt cancellation theorem"}
Let $K$ be a field of characteristic not $2$, and let $Q$, $Q_1$, $Q_2$ be nondegenerate quadratic forms over $K$. If $Q_1 \perp Q \cong Q_2 \perp Q$, then $Q_1 \cong Q_2$.
:::

This is **Witt's cancellation theorem**.

::: proof
*Plan.* We cancel one variable at a time. For this we need an isomorphism of $V$ that keeps the form and maps a given vector to another one of the same value. A reflection does this.

*Step 1: one variable is enough.* Let $Q \cong \langle a_1, \dots, a_r \rangle$. If we can cancel forms of rank $1$, then we cancel $\langle a_r \rangle$, then $\langle a_{r - 1} \rangle$, and so on. So let $Q = \langle a \rangle$. Then there are a form $F$ on a space $V$ and vectors $v, w \in V$ with $F(v) = F(w) = a \neq 0$, such that $F$ is equivalent to $Q_1$ on $v^\perp$ and to $Q_2$ on $w^\perp$. If $\sigma : V \to V$ is linear with $F(\sigma(x)) = F(x)$ and $\sigma(v) = w$, then $\sigma$ maps $v^\perp$ onto $w^\perp$, and $Q_1 \cong Q_2$.

*Step 2: reflections.* Let $B$ be the bilinear form of $F$. For $u \in V$ with $F(u) \neq 0$ let
$$ s_u(x) = x - \frac{2B(x, u)}{F(u)}u . $$ {#eq:lqfm-reflection}
Then $F(s_u(x)) = F(x) - \frac{4B(x, u)^2}{F(u)} + \frac{4B(x, u)^2}{F(u)} = F(x)$. So $s_u$ keeps the form.

*Step 3: the vector $u$.* By @eq:lqfm-polar $F(v + w) + F(v - w) = 2F(v) + 2F(w) = 4a \neq 0$. So one of the two numbers is not $0$.

If $F(v - w) \neq 0$, take $u = v - w$. We have $F(u) = 2a - 2B(v, w) = 2B(v, u)$. So $s_u(v) = v - u = w$, and $\sigma = s_u$ has the property.

If $F(v + w) \neq 0$, take $u = v + w$. Now $F(u) = 2a + 2B(v, w) = 2B(v, u)$. So $s_u(v) = v - u = -w$, and $\sigma = -s_u$ has the property.
:::

::: theorem thm:lqfm-decomposition (Witt decomposition) {lean="none: Mathlib has no Witt decomposition"}
Let $Q$ be a nondegenerate quadratic form over a field $K$ of characteristic not $2$. Then
$$ Q \cong H^m \perp Q_0 $$ {#eq:lqfm-decomposition}
with a number $m \geq 0$ and an anisotropic form $Q_0$, which may have rank $0$. The number $m$ and the class of $Q_0$ are determined by $Q$. The number $m$ is the largest dimension of a subspace of $V$ on which $Q$ is $0$.
:::

The number $m = m(Q)$ is the **Witt index** of $Q$, and $Q_0$ is the *anisotropic part*.

::: proof
*Existence.* If $Q$ is anisotropic, take $m = 0$. If not, then $Q \cong H \perp Q'$ by @prop:lqfm-isotropic, and we go on with $Q'$. The rank becomes smaller, so this stops.

*Uniqueness.* Let $H^m \perp Q_0 \cong H^{m'} \perp Q_0'$ with $m \leq m'$. We cancel $H^m$ and get $Q_0 \cong H^{m' - m} \perp Q_0'$. If $m' > m$, then the right side has a zero and the left side has none. So $m' = m$ and $Q_0 \cong Q_0'$.

*Subspaces.* In $H^m$ the vectors with $y_1 = \dots = y_m = 0$ form a subspace of dimension $m$ on which $Q$ is $0$. Now let $W$ be a subspace of dimension $r \geq 1$ on which $Q$ is $0$. We show that $m \geq r$. Let $e_1, \dots, e_r$ be a basis of $W$. The $r$ linear forms $B(e_i, \cdot)$ on $V$ are independent, because $B$ is nondegenerate. So there is a $w$ with $B(e_1, w) = \frac12$ and $B(e_i, w) = 0$ for $i > 1$. Put $f = w - Q(w)e_1$. As in @prop:lqfm-isotropic $e_1$ and $f$ span a space with the form $H$. By @eq:lqfm-polar $B$ is $0$ on $W$, so $e_2, \dots, e_r$ are orthogonal to $e_1$ and to $f$. After $r$ such steps $Q \cong H^r \perp Q'$. By the existence part for $Q'$ and by uniqueness, $m \geq r$.
:::

@fig:lqfm-decomposition shows such a decomposition.

::: figure fig:lqfm-decomposition {fig=t5-lqfm-decomposition width=0.95}
A form with Witt index $3$. Each of the three planes has a basis $e_i, f_i$ of zeros with $B(e_i, f_i) = \frac12$. The vectors $e_1, e_2, e_3$ span a subspace on which the form is $0$. In the last box is the anisotropic part $Q_0$.
:::

::: example ex:lqfm-four-squares-index (Four squares over three fields)
Let $Q = \langle 1, 1, 1, 1 \rangle$, as a form over three fields.

Over $\mathbb{R}$ it is anisotropic, so $m = 0$. Over $\mathbb{Q}_5$ there is an $i$ with $i^2 = -1$. So $\langle 1, 1 \rangle$ has discriminant $1 = -1$ and is equivalent to $H$. Hence $Q \cong H^2$ and $m = 2$.

Over $\mathbb{Q}_3$ the number $-1$ is not a square, and $\langle 1, 1 \rangle$ is anisotropic. But $1 + 1 = 2$, and $2 = -c^2$ for some $c \in \mathbb{Z}_3$, because $-2 \equiv 1 \pmod 3$. So $\langle 1, 1 \rangle$ represents $-1$. By @eq:lqfm-split $\langle 1, 1 \rangle \cong \langle -1, -1 \rangle$, and $Q \cong \langle 1, 1, -1, -1 \rangle \cong H^2$. So again $m = 2$, although $Q$ is a sum of two anisotropic planes.
:::

So we know all forms over $K$ if we know the anisotropic ones. Over $\mathbb{R}$ there are two for each rank $n \geq 1$, the sum of $n$ squares and its negative. Over $\mathbb{Q}_p$ there are finitely many, all of rank at most $4$ (@sec:lqfm-classification).

## A chain between diagonal forms

One form has many diagonal forms. How are they connected? In rank $2$ there is a simple rule. If $c = ax^2 + by^2 \neq 0$, then by @eq:lqfm-split
$$ \langle a, b \rangle \cong \langle c, abc \rangle . $$ {#eq:lqfm-two-entries}
In higher rank this rule, used again and again, is enough.

::: lemma lem:lqfm-chain (The chain lemma) {lean="none: the proof is long and is left to a later pass"}
Let $\langle a_1, \dots, a_n \rangle \cong \langle b_1, \dots, b_n \rangle$ over a field of characteristic not $2$. Then there is a chain of diagonal forms that starts with the first and ends with the second, in which each step replaces at most two entries $c_i, c_j$ by $c_i', c_j'$ with $\langle c_i, c_j \rangle \cong \langle c_i', c_j' \rangle$. In a step with one entry $c_i$ is multiplied by a square.
:::

::: proof
We use induction on $n$. For $n = 1$ we have $b_1 = a_1c^2$, and one step is enough. Let $n \geq 2$.

*Bring $b_1$ to the first place.* The number $b_1$ is represented by the first form. Look at all diagonal forms $\langle c_1, \dots, c_n \rangle$ that we can reach by a chain from $\langle a_1, \dots, a_n \rangle$. Each of them represents $b_1$. Choose one of them, and a sum $b_1 = c_{i_1}x_1^2 + \dots + c_{i_r}x_r^2$ with different indices, such that $r$ is as small as possible. To exchange two entries is a step, so we may take $i_j = j$. Suppose $r \geq 2$. Then $c = c_1x_1^2 + c_2x_2^2$ is not $0$. Otherwise we could leave out these two terms, or $b_1 = 0$ for $r = 2$. By @eq:lqfm-two-entries we can replace $c_1, c_2$ by $c, c_1c_2c$. Now $b_1 = c \cdot 1^2 + c_3x_3^2 + \dots + c_rx_r^2$ has only $r - 1$ terms. This contradicts the choice of $r$. So $r = 1$ and $b_1 = c_1x_1^2$. One more step replaces $c_1$ by $b_1$.

*Go on with the rest.* Now we have $\langle b_1, c_2, \dots, c_n \rangle \cong \langle b_1, b_2, \dots, b_n \rangle$. By @thm:lqfm-cancellation $\langle c_2, \dots, c_n \rangle \cong \langle b_2, \dots, b_n \rangle$. The induction hypothesis gives a chain for these forms, and it does not touch $b_1$.
:::

::: example ex:lqfm-chain (A chain over $\mathbb{Q}$)
@fig:lqfm-chain starts with three squares. Since $1 + 1 = 2$, the first step is $\langle 1, 1 \rangle \cong \langle 2, 2 \rangle$. Then $2 + 1 = 3$ gives $\langle 2, 1 \rangle \cong \langle 3, 6 \rangle$, and $2 + 3 = 5$ gives $\langle 2, 3 \rangle \cong \langle 5, 30 \rangle$. At the end $30 + 6 = 36$ is a square, so $\langle 30, 6 \rangle \cong \langle 1, 180 \rangle \cong \langle 1, 5 \rangle$. We have found that $\langle 1, 1, 1 \rangle \cong \langle 5, 1, 5 \rangle$. This we can also see at once, since $1 + 4 = 5$ gives $\langle 1, 1 \rangle \cong \langle 5, 5 \rangle$.
:::

::: figure fig:lqfm-chain {fig=t5-lqfm-chain width=0.95}
A chain of equivalent diagonal forms over $\mathbb{Q}$. The marked entries are the two that the step before has changed. Under the arrow is the sum that gives the first new entry, up to a square factor. The product of the entries changes by a square only.
:::

Suppose that an expression in the entries $a_1, \dots, a_n$ does not change in a step of such a chain. Then it depends only on the class of the form. In @sec:lqfm-hasse we use this for a product of symbols.

::: check chk:lqfm-forms
1. Find the Witt index of $\langle 1, 1, -1 \rangle$ and of $\langle 1, 2, 3 \rangle$ over $\mathbb{R}$ and over $\mathbb{Q}_5$.
2. Let $Q$ have rank $n$ and Witt index $m$. Show that $2m \leq n$, and that $d(Q) = (-1)^m d(Q_0)$.
3. Is $\langle 2, 3 \rangle \cong \langle 5, 30 \rangle$ over $\mathbb{Q}$? Is $\langle 2, 3 \rangle \cong \langle 1, 6 \rangle$ over $\mathbb{Q}$?
:::
