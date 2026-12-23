---
title: Finite fields and unit forms
---

We begin with the easiest fields after $\mathbb{R}$ and $\mathbb{C}$. Let $k$ be a finite field with $q$ elements, and let $q$ be odd. The squares form a subgroup of index $2$ in $k^\times$. So $k^\times/k^{\times 2}$ has two classes.

::: proposition prop:lqfm-finite (Quadratic forms over a finite field)
Let $k$ be a finite field with an odd number $q$ of elements.

1. Every nondegenerate form of rank at least $2$ is universal.
2. Every nondegenerate form of rank at least $3$ is isotropic.
3. A nondegenerate form $Q$ of rank $n \geq 1$ is equivalent to $\langle 1, \dots, 1, d \rangle$ with $d = d(Q)$. Two forms are equivalent if and only if they have the same rank and the same discriminant.
:::

::: proof
1. It is enough to look at $\langle a, b \rangle$. Let $c \in k^\times$. The expressions $ax^2$ and $c - by^2$ take $\frac{q + 1}2$ values each. Together these are $q + 1 > q$ values, so there are $x$ and $y$ with $ax^2 = c - by^2$.

2. Let $Q = \langle a, b, c, \dots \rangle$. By part 1 $\langle a, b \rangle$ represents $-c$. So $\langle a, b, c \rangle$ is isotropic by @cor:lqfm-represents.

3. If $n \geq 2$, then $Q$ represents $1$, and $Q \cong \langle 1 \rangle \perp Q'$ with $d(Q') = d(Q)$ by @eq:lqfm-split. We go on with $Q'$ until the rank is $1$. The rest is $\langle d \rangle$. Equivalent forms have the same rank and the same discriminant.
:::

So for each rank $n \geq 1$ there are two classes. The rank and the discriminant are a complete answer over $k$. For a local field this will not be enough, but it is enough for the forms that come from $k$.

## Unit forms

Let $K$ be a local field with an odd number $q$ of elements in the residue field $k$. Then $2$ is a unit in $\mathcal{O}_K$. A *unit form* of rank $n$ is a quadratic form
$$ Q(x) = \sum_{i, j} s_{ij}x_ix_j , \qquad s_{ij} = s_{ji} \in \mathcal{O}_K , \qquad \det(s_{ij}) \in U_K . $$ {#eq:lqfm-unit-form}
Books call such a form *unimodular*. We say that two unit forms $Q$ and $Q'$ are equivalent *over* $\mathcal{O}_K$ if $Q'(x) = Q(Px)$ with a matrix $P$ that has entries in $\mathcal{O}_K$ and a unit as determinant. Then $\det(s_{ij}') = \det(P)^2\det(s_{ij})$. So the class of the determinant in $U_K/U_K^2$ is an invariant. We call it $d(Q)$ again. If we reduce the coefficients modulo $\pi$, we get a nondegenerate form $\bar Q$ over $k$.

::: proposition prop:lqfm-unimodular (Unit forms)
Let $K$ be a local field whose residue field has an odd number of elements, and let $Q$ be a unit form of rank $n \geq 1$.

1. $Q$ is equivalent over $\mathcal{O}_K$ to $\langle 1, \dots, 1, d \rangle$ with a unit $d$ in the class $d(Q)$. Two unit forms are equivalent over $\mathcal{O}_K$ if and only if they have the same rank and the same discriminant. For each rank there are two classes.
2. If $n \geq 2$, then for each $c \in U_K$ there is an $x \in \mathcal{O}_K^n$ with $Q(x) = c$.
3. If $n \geq 3$, then $Q$ is isotropic. If $n = 2$, then $Q$ is isotropic if and only if $-d(Q)$ is the square of a unit.
4. $Q$ is isotropic over $K$ if and only if $\bar Q$ is isotropic over $k$.
:::

::: proof
*Step 1: a diagonal form.* We look for a vector $v$ of a basis of $\mathcal{O}_K^n$ with $Q(v) \in U_K$. If some $s_{ii}$ is a unit, take the basis vector $v = e_i$. If not, then some $s_{ij}$ with $i \neq j$ is a unit, since the determinant is a unit. Then $Q(e_i + e_j) = s_{ii} + 2s_{ij} + s_{jj}$ is a unit, because $2$ is one. The vector $v = e_i + e_j$ can replace $e_i$ in the basis.

Let $v, w_2, \dots, w_n$ be the new basis. Replace $w_i$ by $w_i - \frac{B(w_i, v)}{Q(v)}v$. The coefficients are in $\mathcal{O}_K$, so this is again a basis of $\mathcal{O}_K^n$, and the last $n - 1$ vectors are orthogonal to $v$. So $Q$ is equivalent over $\mathcal{O}_K$ to $\langle a_1 \rangle \perp Q'$ with $a_1 = Q(v)$, and $Q'$ is a unit form. By induction $Q$ is equivalent to $\langle a_1, \dots, a_n \rangle$ with units $a_i$.

*Step 2: values.* Let $n \geq 2$ and $c \in U_K$. By @prop:lqfm-finite there are $x, y \in \mathcal{O}_K$ with $a_1x^2 + a_2y^2 \equiv c \pmod \pi$. One of them is a unit, because $c$ is one. So one of the derivatives $2a_1x$ and $2a_2y$ is a unit. We keep the other variable, and by @prop:lhen-newton we can change this one to get a solution of $a_1x^2 + a_2y^2 = c$ in $\mathcal{O}_K$. This is part 2.

*Step 3: the normal form.* Let $n \geq 2$. By step 2 there is a $v = (x, y, 0, \dots, 0)$ with $Q(v) = 1$, and $x$ or $y$ is a unit. So $v$ belongs to a basis of $\mathcal{O}_K^n$. As in step 1 we get $\langle 1 \rangle \perp Q'$ with a unit form $Q'$ of rank $n - 1$. By induction this gives $\langle 1, \dots, 1, d \rangle$, where $d$ is determined modulo $U_K^2$. By Hensel's lemma a unit is a square if and only if its class in $k$ is a square. So $U_K/U_K^2$ has two elements, and part 1 is proved.

*Step 4: zeros.* If $n \geq 3$, then $\langle a_1, a_2 \rangle$ takes the value $-a_3$ by step 2. This gives a zero. For $n = 2$ use @prop:lqfm-isotropic. If the unit $-d$ is the square of an element of $K$, then this element is a unit. This proves part 3.

Part 4 is clear for $n = 1$, where no zero exists, and for $n \geq 3$, where a zero exists on both sides. For $n = 2$ both sides say that the class of $-d$ in $k$ is a square.
:::

A diagonal form over $K$ has entries $\pi^mu$ with units $u$, and the squares in $\pi^m$ can be removed. So each form over $K$ is made of two unit forms.

::: corollary cor:lqfm-two-parts (Two unit forms decide)
Let $K$ be a local field whose residue field has an odd number of elements. Every nondegenerate form over $K$ is equivalent to $Q_0 \perp \pi Q_1$ with diagonal unit forms $Q_0$ and $Q_1$. It is isotropic if and only if $\bar Q_0$ or $\bar Q_1$ is isotropic over $k$. So every form of rank at least $5$ is isotropic.
:::

::: proof
Put the entries of a diagonal form that have even valuation into $Q_0$ and the others into $\pi Q_1$. If $\bar Q_0$ or $\bar Q_1$ is isotropic, then $Q_0$ or $Q_1$ is isotropic by part 4 of @prop:lqfm-unimodular, and so is the sum.

Now let $\bar Q_0$ and $\bar Q_1$ be anisotropic, and suppose that $Q_0(x) + \pi Q_1(y) = 0$ with a primitive vector $(x, y)$. Modulo $\pi$ we get $\bar Q_0(\bar x) = 0$, so $\pi$ divides $x$. Then $\pi^2$ divides $Q_0(x)$, so $\pi$ divides $Q_1(y)$, and $\pi$ divides $y$ too. This is a contradiction.

If the rank is at least $5$, then $Q_0$ or $Q_1$ has rank at least $3$, and @prop:lqfm-finite gives a zero.
:::

This corollary is a fast test by hand. It needs only squares in the residue field.

::: example ex:lqfm-three-squares (Three squares)
The form $x^2 + y^2 + z^2$ is a unit form over $\mathbb{Z}_p$ for each odd $p$. So it has a zero in $\mathbb{Q}_p$. Here are three of them.

- $p = 3$: we have $1 + 1 + 1 \equiv 0 \pmod 3$. The number $-2 \equiv 1$ is a square in $\mathbb{Z}_3$, and the zero is $(1, 1, \sqrt{-2})$.
- $p = 5$: the zero is $(1, \sqrt{-1}, 0)$, with $\sqrt{-1} \equiv 2$.
- $p = 7$: we have $1 + 4 + 9 = 14 \equiv 0$, and $-5 \equiv 9 \pmod 7$ is a square. The zero is $(1, 2, \sqrt{-5})$.

For $p = 2$ there is no zero, by the argument with residues modulo $4$ in @sec:lqfm-opening.
:::

::: example ex:lqfm-two-parts (A test in one line)
Is $Q = \langle 2, 5, 14, 21 \rangle$ isotropic over $\mathbb{Q}_7$? Here $Q_0 = \langle 2, 5 \rangle$ and $Q_1 = \langle 2, 3 \rangle$. The squares modulo $7$ are $1, 2, 4$. We have $-d(Q_0) = -10 \equiv 4$, which is a square. So $Q_0$ has a zero, and $Q$ has one too.

For $Q' = \langle 1, 1, 7, 7 \rangle$ both parts have $-d = -1 \equiv 6$, and this is not a square modulo $7$. So $Q'$ is anisotropic.
:::

::: pitfall pit:lqfm-two (The prime $2$ is different)
Over $\mathbb{Z}_2$ almost every step of this section fails. The form $x^2 + y^2 + z^2$ has rank $3$ and discriminant $1$, and it has no zero in $\mathbb{Q}_2$. The form $2xy$ has the matrix with the rows $(0, 1)$ and $(1, 0)$ of determinant $-1$, but all its values are even. So over $\mathbb{Z}_2$ it is not equivalent to a diagonal form with unit entries. And a unit is a square only if it is $1$ modulo $8$, so its class in $\mathbb{F}_2$ says nothing. The Hilbert symbol will treat all residue characteristics at once.
:::

::: check chk:lqfm-unimodular
1. Is $\langle 1, 2 \rangle$ isotropic over $\mathbb{F}_3$, $\mathbb{F}_5$, $\mathbb{F}_7$ and $\mathbb{F}_{11}$?
2. Which of the forms $\langle 1, 1, 5 \rangle$, $\langle 1, 2, 5 \rangle$ and $\langle 1, 2, 5, 5 \rangle$ are isotropic over $\mathbb{Q}_5$?
3. Find all $c \in \mathbb{Q}_7^\times$ that are represented by $\langle 1, 1 \rangle$.
:::
