---
title: Changes of variables and the j-invariant
---

One curve has many Weierstrass equations: $y^2 + xy = x^3 - 1$ becomes $y^2 = x^3 - 27x - 46602$ (@exr:glaw-xy-weierstrass). This section finds the substitutions that keep the shape of the equation, and a quantity that they keep.

## Admissible changes

A substitution must keep $O$ and the lines through it. The weights of $x$ and $y$ then fix factors $u^2$ and $u^3$, for some nonzero $u \in K$.

::: definition def:glaw-change (Admissible change of variables)
An **admissible change of variables** over $K$ is a substitution
$$ x = u^2x' + r , \qquad y = u^3y' + su^2x' + t , $$ {#eq:glaw-change}
with $u, r, s, t \in K$ and $u \neq 0$. It is written $[u, r, s, t]$.
:::

Substitute @eq:glaw-change into @eq:glaw-weierstrass and divide by $u^6$. The result is a Weierstrass equation with
$$
\begin{aligned} u a_1' &= a_1 + 2s , \\ u^2 a_2' &= a_2 - sa_1 + 3r - s^2 , \\ u^3 a_3' &= a_3 + ra_1 + 2t , \\ u^4 a_4' &= a_4 - sa_3 + 2ra_2 - (t + rs)a_1 + 3r^2 - 2st , \\ u^6 a_6' &= a_6 + ra_4 + r^2a_2 + r^3 - ta_3 - t^2 - rta_1 . \end{aligned}
$$ {#eq:glaw-change-a}
The admissible changes over $K$ form a group under composition.

An admissible change maps lines to lines and fixes $O$, so it gives an isomorphism of groups $E(K) \to E'(K)$. Two Weierstrass equations related by an admissible change over $K$ are called *isomorphic over* $K$.

::: example ex:glaw-change-37a (A shift on the curve of conductor 37)
On $y^2 + y = x^3 - x$ the change $[1, 0, 0, -\tfrac12]$ gives $a_3' = 0$ and $a_6' = \tfrac14$. So the curve becomes $y'^2 = x^3 - x + \tfrac14$, and $(0, 0)$ becomes $(0, \tfrac12)$.
:::

## The discriminant scales

::: proposition prop:glaw-delta-scale (How the invariants change)
Under the admissible change $[u, r, s, t]$,
$$ u^4c_4' = c_4 , \qquad u^6c_6' = c_6 , \qquad u^{12}\Delta' = \Delta . $$
In particular $\Delta' \neq 0$ exactly when $\Delta \neq 0$.
:::

::: proof
Every admissible change is a composite of a scaling $[u, 0, 0, 0]$, a shift $[1, r, 0, 0]$ and a shear $[1, 0, s, t]$.

For the scaling, $a_i' = u^{-i}a_i$, and $c_4$, $c_6$, $\Delta$ have weights 4, 6 and 12.

The shear keeps $\eta = 2y + a_1x + a_3$, so it keeps the $b_i$. Under the shift the terms in $r$ cancel in $c_4$ and $c_6$, and then $\Delta$ is fixed by @eq:glaw-identities. These are identities with integer coefficients, so they hold in every characteristic (@exr:glaw-delta-scale).
:::

In characteristic not 2 or 3, an admissible change between two short forms has $s = 0$, $t = 0$ and $r = 0$, by @eq:glaw-change-a. So it is a scaling, and
$$ a' = u^{-4}a , \qquad b' = u^{-6}b . $$ {#eq:glaw-short-scaling}

## The j-invariant

The ratio of two quantities of the same weight does not change under a scaling, and $c_4^3$ and $\Delta$ both have weight 12.

::: definition def:glaw-j-invariant (The j-invariant)
Let $E$ be a Weierstrass equation with $\Delta \neq 0$. The **j-invariant of the Weierstrass equation** is
$$ j = \frac{c_4^3}{\Delta} . $$ {#eq:glaw-j}
:::

By @prop:glaw-delta-scale, $j' = (u^{-4}c_4)^3/(u^{-12}\Delta) = j$. So isomorphic curves have the same j-invariant. For the short form,
$$ j = \frac{(-48a)^3}{-16(4a^3 + 27b^2)} = 1728 \, \frac{4a^3}{4a^3 + 27b^2} . $$ {#eq:glaw-j-short}

This is the j-invariant of N5. With $a = -g_2/4$ and $b = -g_3/4$, as in @sec:glaw-formulas, @eq:glaw-j-short becomes $1728 g_2^3/(g_2^3 - 27g_3^2)$, the value $j(\Lambda)$ of @def:ell-j-invariant.

The running curves have $j = 0$, $1728$ and $110592/37$ (@fig:glaw-j-line), and $y^2 + xy = x^3 - 1$ has $j = -1/431$.

::: figure fig:glaw-j-line {fig=t4-glaw-j-line width=0.95}
The j-line. Each elliptic curve over $\mathbb{C}$ gives one point $j$, and isomorphic curves give the same point. The values 0 and 1728 are marked, with the running curves $y^2 = x^3 + 1$ and $y^2 = x^3 - 2$ at 0, $y^2 = x^3 - x$ at 1728, and the curve of conductor 37 at $110592/37$.
:::

::: theorem thm:glaw-j-classifies (The j-invariant classifies curves over an algebraically closed field)
Let $K$ be a field of characteristic not 2 or 3. Two elliptic curves over $K$ that are isomorphic over $K$ have the same j-invariant. If $K$ is algebraically closed, then two elliptic curves over $K$ with the same j-invariant are isomorphic over $K$. Moreover, every $j_0 \in K$ is the j-invariant of an elliptic curve over $K$.
:::

::: proof
The first claim is @prop:glaw-delta-scale. For the second, bring both curves to short forms $y^2 = x^3 + ax + b$ and $y^2 = x^3 + a'x + b'$ by @alg:glaw-short-form. By @eq:glaw-j-short, equal j-invariants give $a^3b'^2 = a'^3b^2$.

If $a = 0$, then $a' = 0$, and the scaling with $u^6 = b/b'$ works by @eq:glaw-short-scaling. The case $b = 0$, where $j = 1728$, is the same with $u^4 = a/a'$. If $ab \neq 0$, then $a'b' \neq 0$, and @exr:glaw-j-classifies finds $u$ with $u^4 = a/a'$ and $u^6 = b/b'$.

For a given $j_0$: the curve $y^2 = x^3 + 1$ has $j = 0$, the curve $y^2 = x^3 - x$ has $j = 1728$, and for $j_0 \neq 0, 1728$ the curve
$$ y^2 + xy = x^3 - \frac{36}{j_0 - 1728}x - \frac{1}{j_0 - 1728} $$
has $j = j_0$, as a computation of $c_4$ and $\Delta$ shows.
:::

Over $\mathbb{Q}$ equal j-invariants are not enough. A *twist* of $E$ is a curve over $K$ that is isomorphic to $E$ over an algebraic closure of $K$ but perhaps not over $K$.

::: example ex:glaw-twists-j-zero (Two curves with j = 0)
The curves $E_1 : y^2 = x^3 + 1$ and $E_2 : y^2 = x^3 - 2$ both have $j = 0$. Over $\bar{\mathbb{Q}}$ the scaling with $u^6 = -\tfrac12$ takes $E_1$ to $E_2$, by @eq:glaw-short-scaling with $b = 1$ and $b' = -2$. Over $\mathbb{Q}$ no admissible change does: it would be a scaling, and $u^6 = -\tfrac12$ has no rational solution, since $u^6 \geq 0$. The groups differ too: $E_1(\mathbb{Q})$ is finite, while $(3, 5)$ has infinite order on $E_2$.
:::

The curves $y^2 = x^3 + k$ all have $j = 0$, and two are isomorphic over $\mathbb{Q}$ exactly when the ratio of the values of $k$ is a sixth power. The congruent number curves $y^2 = x^3 - n^2x$ of Chapter 11 all have $j = 1728$.

## From the long form to the short form

When 2 and 3 are invertible, the substitutions of @sec:glaw-weierstrass make one admissible change. With $u = 1$ it gives $y^2 = x^3 + a_4'x + a_6'$ with $a_4' = -c_4/48$ and $a_6' = -c_6/864$, and $u = 1/6$ gives @eq:glaw-short-from-long.

::: algorithm alg:glaw-short-form (The short form of a Weierstrass equation)
Input: the coefficients $a_1, a_2, a_3, a_4, a_6$ in a field $K$ with $2, 3 \neq 0$.
1. $s \gets -a_1/2$; $r \gets -b_2/12$; $t \gets -(a_3 + ra_1)/2$
2. apply $[1, r, s, t]$ by @eq:glaw-change-a
3. return the curve $y^2 = x^3 + a_4'x + a_6'$ and the change $[1, r, s, t]$
:::

The method `ShortForm` in `examples/T4/ellcurve/invariants.go` returns the new curve and the change. Its tests check that a general change multiplies $\Delta$ by $u^{-12}$ and keeps $j$.

::: check chk:glaw-j-invariant
1. What is the j-invariant of $y^2 = x^3 + 17$?
2. Find an admissible change that takes $y^2 = x^3 + 1$ to $y^2 = x^3 + 64$.
3. Why does $u^6 = -\tfrac12$ have a solution in $\mathbb{C}$ but not in $\mathbb{R}$?
:::
