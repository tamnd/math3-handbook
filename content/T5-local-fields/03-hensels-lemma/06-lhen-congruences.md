---
title: Congruences and solutions
---

In this section $K$ is a [[local-field|local field]] with uniformizer $\pi$ and with $q$ elements in the residue field $k$. We compare the zeros of polynomials in $\mathcal{O}$ with their zeros modulo the powers $\pi^m$. For $\mathbb{Z}_p$ this is the relation between $p$-adic solutions and congruences.

::: definition def:lhen-primitive (Primitive zeros)
A point $a = (a_1, \dots, a_n) \in \mathcal{O}^n$ is primitive if $\max \lvert a_i \rvert = 1$, that is, if some $a_i$ is a unit. Let $f \in \mathcal{O}[x_1, \dots, x_n]$ be a form, that is, a homogeneous polynomial of degree at least $1$. A **primitive zero of a form** is a primitive point $a$ with $f(a) = 0$. A primitive zero modulo $\pi^m$ is a primitive point with $f(a) \equiv 0 \pmod{\pi^m}$.
:::

::: lean def:lhen-primitive
:::

Every nonzero zero of a form in $K^n$ becomes primitive after division by a coordinate with the largest absolute value.

::: proposition prop:lhen-compactness (Congruences decide) {lean="none: the proof is long and is left to a later pass"}
Let $K$ be a local field, and let $f_1, f_2, \dots$ be finitely or infinitely many polynomials in $\mathcal{O}[x_1, \dots, x_n]$.

1. They have a common zero in $\mathcal{O}^n$ exactly when for each $m \geq 1$ they have a common zero modulo $\pi^m$.
2. If all of them are forms, they have a common zero other than $0$ in $K^n$ exactly when for each $m \geq 1$ they have a common primitive zero modulo $\pi^m$.
:::

::: proof
One direction holds in both parts by reduction. For the other let $Z_m$ be the set of all $a \in \mathcal{O}^n$ with $f_i(a) \equiv 0 \pmod{\pi^m}$ for all $i$. For each $i$ the condition depends only on $a$ modulo $\pi^m$, so $Z_m$ is a union of some of the finitely many classes modulo $\pi^m$. These classes are closed, so $Z_m$ is closed. We have $Z_1 \supseteq Z_2 \supseteq \cdots$, and by hypothesis no $Z_m$ is empty. The space $\mathcal{O}^n$ is compact by @thm:lcmp-locally-compact and @thm:tcpt-finite-product. So the intersection of all $Z_m$ is not empty, and its points are common zeros.

For part 2 replace $\mathcal{O}^n$ by the set of primitive points. It is the complement of the open set $\mathfrak{m}^n$, so it is closed and compact. The argument gives a primitive common zero.
:::

The proposition does not say how large $m$ must be. In the other direction, one solution modulo $\pi$ is enough if it is smooth.

::: proposition prop:lhen-smooth (Smooth zeros lift) {lean="none: the proof needs Hensel's lemma in several unknowns, which Mathlib does not have"}
Let $K$ be a local field and $f \in \mathcal{O}[x_1, \dots, x_n]$. Call a zero $a$ of $f$ modulo $\pi^m$ smooth if $\partial f/\partial x_j(a) \not\equiv 0 \pmod \pi$ for some $j$.

1. Every smooth zero modulo $\pi$ is the reduction of a zero in $\mathcal{O}^n$.
2. Over each smooth zero modulo $\pi^m$ there are exactly $q^{n - 1}$ zeros modulo $\pi^{m + 1}$, and they are smooth. So if $N$ is the number of smooth zeros modulo $\pi$, there are $N q^{(n - 1)(m - 1)}$ smooth zeros modulo $\pi^m$.
:::

::: proof
1. Choose $j$ with a derivative that is not $0$ modulo $\pi$, and keep the other coordinates of a lift of $a$ fixed. Then $f$ is a polynomial in $x_j$ with a simple root modulo $\pi$, and @prop:lhen-newton lifts it.
2. Let $a \in \mathcal{O}^n$ represent the zero modulo $\pi^m$. The points over it are $a + \pi^mh$ with $h$ in $\mathcal{O}^n$ modulo $\pi$. Since $2m \geq m + 1$,
$$ f(a + \pi^mh) \equiv f(a) + \pi^m\sum_j \frac{\partial f}{\partial x_j}(a)\,h_j \pmod{\pi^{m + 1}} . $$ {#eq:lhen-smooth}
Write $f(a) = \pi^mr$. The condition is the linear equation $\sum_j \partial f/\partial x_j(a)\,h_j \equiv -r \pmod \pi$ over $k$. One of its coefficients is not $0$, so it has $q^{n - 1}$ solutions. The derivatives modulo $\pi$ do not change, so the new zeros are smooth.
:::

For $m = 1$ the smooth zeros are the smooth points of the scheme $\bar f = 0$ over $k$ in the sense of geometry. The map from the zeros modulo $\pi^{m + 1}$ to those modulo $\pi^m$ looks the same everywhere over them.

::: example ex:lhen-cubic-curve (A cubic curve modulo 5, 25 and 125)
Let $f(x, y) = y^2 - x^3 - x - 1$ over $\mathbb{Z}_5$. Modulo $5$ it has the $8$ zeros
$$ (0, \pm1) , \quad (2, \pm1) , \quad (3, \pm1) , \quad (4, \pm2) . $$
At all of them $\partial f/\partial y = 2y \neq 0$, so all are smooth. By @prop:lhen-smooth there are $40$ zeros modulo $25$ and $200$ modulo $125$. Over $(0, 1)$ the zeros modulo $25$ are $(0, 1)$, $(5, 16)$, $(10, 6)$, $(15, 21)$, $(20, 11)$. The equation for $(5s, 1 + 5t)$ is $2t \equiv s \pmod 5$, a line in the square of all $25$ lifts (@fig:lhen-smooth).
:::

::: figure fig:lhen-smooth {fig=t5-lhen-smooth width=0.95}
Left: the $8$ zeros of $y^2 = x^3 + x + 1$ modulo $5$. Right: the $25$ points modulo $25$ that lie over $(0, 1)$. The five filled ones are zeros modulo $25$, and they form a line.
:::

::: example ex:lhen-node (A singular point)
The equations $y^2 = x^3 + x^2$ and $y^2 = x^3 + x^2 + 5$ agree modulo $5$. They have $4$ zeros there, the three smooth ones $(3, \pm1)$ and $(4, 0)$ and the singular one $(0, 0)$. Over $(0, 0)$ the first equation has all $25$ lifts as zeros modulo $25$, and $225$ zeros modulo $125$. The second has none over $(0, 0)$, since for $x = 5s$ and $y = 5t$ the two sides differ by $5$ modulo $25$ (@fig:lhen-node). Over a singular zero the number of lifts depends on the next digits of the coefficients. A zero modulo $\pi$ gives no conclusion there.
:::

::: figure fig:lhen-node {fig=t5-lhen-node width=0.95}
The $25$ points modulo $25$ over the singular zero $(0, 0)$ modulo $5$, for two equations with the same reduction. For $y^2 = x^3 + x^2$ all are zeros modulo $25$. For $y^2 = x^3 + x^2 + 5$ no point is a zero. The rule of @prop:lhen-smooth would give five.
:::

How do we find out if a given equation has a zero in $\mathcal{O}^n$? For one equation $f = 0$, we search modulo $\pi, \pi^2, \dots$. If some $m$ has no zero, there is none in $\mathcal{O}^n$. If we find $a$ and $j$ with $\lvert f(a) \rvert < \lvert \partial f/\partial x_j(a) \rvert^2$, there is one. One of the two happens if $f$ has no zero in $\mathcal{O}^n$ or a zero with a derivative other than $0$. Chapter 12 does this for quadratic forms, where a few digits are enough.

::: pitfall pit:lhen-primitive-needed (Zeros of a form modulo a power)
For a form of degree $d$ every point of $\pi^r\mathcal{O}^n$ is a zero modulo $\pi^{dr}$. So a form of degree $d \geq 2$ has nonzero zeros modulo $\pi^m$ for every $m \geq 2$: take $r = m - 1$. The form $x^2 + y^2$ over $\mathbb{Z}_3$ has the zero $(3, 3)$ modulo $9$, but no primitive one, and in $\mathbb{Q}_3^2$ it has only the zero $(0, 0)$. The word primitive in @prop:lhen-compactness is necessary.
:::

::: check chk:lhen-congruences
1. How many zeros does $x^2 + y^2 - 1$ have modulo $3$, $9$ and $27$?
2. Show that $x^2 - 2y^2$ has no primitive zero modulo $4$. What follows for the equation $x^2 = 2y^2$ in $\mathbb{Q}_2$?
3. The equation $x^2 = 17$ has $4$ solutions modulo $16$. Why does @prop:lhen-smooth not apply?
:::
