---
title: Arcs and ovals
---

A conic of the real projective plane meets each line in at most two points. Over a finite field the same is true, and a conic of $\mathbf{P}^2(\mathbb{F}_q)$ has $q + 1$ points. The property "no three points on a line" speaks only of points and lines. So it makes sense in each projective plane, and it gives the first objects of finite geometry that are not lines or subplanes. In this section $\Pi$ is a projective plane of order $n \ge 2$.

## Arcs

::: definition def:fnpl-arc (Arcs, ovals and hyperovals) {lean="none: this library has not stated it yet"}
Let $\Pi$ be a projective plane of order $n$. A set $K$ of points of $\Pi$ such that no three points of $K$ are on a line is an **arc in a projective plane** $\Pi$. We also say an arc of $\Pi$, and a $k$-arc if $K$ has $k$ points. A line is a *secant*, a *tangent* or a *passant* of $K$ if it meets $K$ in two points, in one point or in no point. An $(n + 1)$-arc is an **oval in a projective plane** of order $n$, or an oval. An $(n + 2)$-arc is a **hyperoval**.
:::

A line meets an arc in at most two points, so each line is a secant, a tangent or a passant. Three points that are not on a line are a $3$-arc. A frame of $\mathbf{P}^2(F)$, four points with no three on a line (@def:pmap-frame), is a $4$-arc.

::: proposition prop:fnpl-arc-bound (How large an arc can be) {lean="none: this library has not stated it yet"}
Let $K$ be a $k$-arc in a projective plane of order $n \ge 2$.

1. Then $k \le n + 2$.
2. If $k = n + 2$, then each line is a secant or a passant of $K$, and $n$ is even.
3. If $K$ is an oval, then each point of $K$ is on exactly one tangent. So an oval has exactly $n + 1$ tangents.
:::

::: proof
*Part 1.* If $K$ is empty, there is nothing to prove. Let $P \in K$. Each of the other $k - 1$ points of $K$ is on exactly one line through $P$. A line through $P$ contains at most one more point of $K$, since $K$ is an arc. There are $n + 1$ lines through $P$, so $k - 1 \le n + 1$.

*Part 2.* Let $k = n + 2$ and $P \in K$. Now the $n + 1$ points of $K \setminus \{P\}$ are on the $n + 1$ lines through $P$, at most one on each line. So each line through $P$ contains exactly one more point of $K$, and no line through $P$ is a tangent. This holds for each $P \in K$, so $K$ has no tangent. Each line is a secant or a passant. The plane has $n^2 + n + 1 > n + 2$ points, so there is a point $Q \notin K$. Each point of $K$ is on exactly one line through $Q$, and each line through $Q$ that meets $K$ is a secant. So the lines through $Q$ divide $K$ into pairs, and $n + 2$ is even. Then $n$ is even.

*Part 3.* Let $k = n + 1$ and $P \in K$. The $n$ points of $K \setminus \{P\}$ are on $n$ different lines through $P$. So exactly one of the $n + 1$ lines through $P$ meets $K$ only in $P$. This line is the only tangent through $P$. A tangent contains only one point of $K$, so different points of $K$ have different tangents. This gives $n + 1$ tangents.
:::

So a hyperoval can exist only for even $n$. For odd $n$ an oval is an arc of the largest possible size.

## The nucleus

The tangents of an oval behave in two different ways for odd and for even $n$. The next theorem describes both ways.

::: theorem thm:fnpl-nucleus (The nucleus of an oval) {lean="none: this library has not stated it yet"}
Let $O$ be an oval in a projective plane of order $n \ge 2$.

1. Let $n$ be even. Then the $n + 1$ tangents of $O$ pass through one point $N$, the **nucleus of an oval** $O$. The set $O \cup \{N\}$ is a hyperoval, and it is the only hyperoval that contains $O$.
2. Let $n$ be odd. Then each point that is not on $O$ is on no tangent or on exactly two tangents.
:::

::: proof
Let $Q$ be a point that is not on $O$, and let $t(Q)$ be the number of tangents through $Q$. Each point of $O$ is on exactly one line through $Q$. A secant through $Q$ contains two points of $O$, a tangent one point, and a passant none. If $s$ secants pass through $Q$, then
$$ n + 1 = 2 s + t(Q) . $$ {#eq:fnpl-tangent-parity}
So $t(Q)$ and $n + 1$ have the same parity.

*Part 1.* Let $n$ be even. Then $t(Q)$ is odd by @eq:fnpl-tangent-parity, so $t(Q) \ge 1$ for each point $Q \notin O$.

First let $Q \notin O$ be on a secant $m$. The line $m$ meets $O$ in two points $A$ and $B$, and it has $n - 1$ more points, all not on $O$. Each of the $n + 1$ tangents meets $m$ in one point. The tangents at $A$ and at $B$ meet $m$ in $A$ and in $B$. The other $n - 1$ tangents meet $m$ in points that are not on $O$. Each of the $n - 1$ points of $m \setminus \{A, B\}$ is on at least one tangent. So each of these points is on exactly one tangent. In particular $t(Q) = 1$.

Next let $Q \notin O$ be on no secant. Then each line through $Q$ is a tangent or a passant, and @eq:fnpl-tangent-parity with $s = 0$ gives $t(Q) = n + 1$. So $Q$ is on all tangents.

Let $x$ be the number of points that are on all $n + 1$ tangents. By the two steps, the other $n^2 - x$ points that are not on $O$ are on exactly one tangent. (There are $n^2 + n + 1 - (n + 1) = n^2$ points not on $O$.) Now count the pairs $(Q, \ell)$ with $\ell$ a tangent and $Q \in \ell$, $Q \notin O$. Each of the $n + 1$ tangents has $n$ points that are not on $O$. So
$$ n (n + 1) = (n^2 - x) \cdot 1 + x (n + 1) = n^2 + x n . $$
This gives $x = 1$. Let $N$ be the point on all tangents.

The point $N$ is on no secant, since $t(N) = n + 1$ leaves $s = 0$ in @eq:fnpl-tangent-parity. A line through $N$ is a tangent, so it meets $O \cup \{N\}$ in two points. A line that does not pass through $N$ meets $O \cup \{N\}$ in at most two points, since $O$ is an arc. So $O \cup \{N\}$ is an $(n + 2)$-arc, a hyperoval.

Let $H$ be a hyperoval that contains $O$. It has one more point $X$. By @prop:fnpl-arc-bound, part 2, each line through $X$ meets $H$ in exactly two points. So each of the $n + 1$ lines through $X$ contains exactly one point of $O$, and it is a tangent of $O$. Then $X$ is on all tangents, so $X = N$.

*Part 2.* Let $n$ be odd. Then $t(Q)$ is even for each $Q \notin O$ by @eq:fnpl-tangent-parity. Let $\ell$ be a tangent, with $\ell \cap O = \{P\}$. The other $n$ tangents do not pass through $P$, since $P$ is on one tangent only. So they meet $\ell$ in points of $\ell \setminus \{P\}$, and there are $n$ such points. Each $Q \in \ell \setminus \{P\}$ has $t(Q)$ even and $t(Q) \ge 1$, since $\ell$ passes through $Q$. So $t(Q) \ge 2$, and $Q$ is on at least one tangent other than $\ell$. The $n$ other tangents give exactly one such tangent to each of the $n$ points. So $t(Q) = 2$ for each point $Q \notin O$ on a tangent. A point $Q \notin O$ on no tangent has $t(Q) = 0$.
:::

@fig:fnpl-nucleus shows both cases. For odd $n$ the theorem divides the $n^2$ points outside $O$ into two kinds. Two different tangents meet in one point, and that point is on no third tangent. So the points on two tangents are in bijection with the pairs of tangents, and there are $\binom{n + 1}{2} = n(n + 1)/2$ of them. The other $n^2 - n(n + 1)/2 = n(n - 1)/2$ points are on no tangent. For a real ellipse these are the points outside and the points inside, and the finite plane copies this picture.

::: figure fig:fnpl-nucleus {fig=g25-fnpl-nucleus width=0.9}
The tangents of an oval. In (a), $n$ is even: all tangents pass through the nucleus $N$. In (b), $n$ is odd: a point $Q$ outside the oval is on two tangents, and a point $R$ inside the oval is on none. Picture (a) is a diagram, since in the real plane a point cannot be on more than two tangents of an ellipse.
:::

## Conics over a finite field

Now let $\Pi = \mathbf{P}^2(\mathbb{F}_q)$, with homogeneous coordinates $[x : y : z]$. Let
$$ C_0 = \{ [x : y : z] : y^2 = x z \} . $$
If $x = 0$, then $y = 0$, and the point is $[0 : 0 : 1]$. If $x \ne 0$, we take $x = 1$, and then $z = y^2$. So
$$ C_0 = \{ [1 : t : t^2] : t \in \mathbb{F}_q \} \cup \{ [0 : 0 : 1] \} , $$ {#eq:fnpl-conic-points}
and $C_0$ has $q + 1$ points.

A *conic* of $\mathbf{P}^2(\mathbb{F}_q)$ is in this chapter the image of $C_0$ under a projective transformation (@def:pmap-projective-transformation). For odd $q$ this is the same as a projective conic in the sense of @def:pmap-projective-conic, by @thm:pmap-conic-normal-form. The definition there uses a symmetric matrix and needs $1 + 1 \ne 0$. The definition here works for each $q$, also for $q = 2^e$.

::: proposition prop:fnpl-conic-oval (A conic is an oval) {lean="none: this library has not stated it yet"}
Each conic of $\mathbf{P}^2(\mathbb{F}_q)$ is an oval. The tangents of $C_0$ are the line $x = 0$, at the point $[0 : 0 : 1]$, and the lines
$$ t^2 x - 2 t y + z = 0 $$ {#eq:fnpl-conic-tangent}
at the points $[1 : t : t^2]$. If $q$ is even, the nucleus of $C_0$ is $[0 : 1 : 0]$.
:::

::: proof
Let $\ell$ be the line $a x + b y + c z = 0$, with $(a, b, c) \ne (0, 0, 0)$. By @eq:fnpl-conic-points the point $[1 : t : t^2]$ is on $\ell$ if and only if $f(t) = c t^2 + b t + a = 0$, and $[0 : 0 : 1]$ is on $\ell$ if and only if $c = 0$.

If $c \ne 0$, then $f$ has degree $2$ and at most two roots, and $[0 : 0 : 1] \notin \ell$. So $\ell$ meets $C_0$ in at most two points. It is a tangent if and only if $f$ has exactly one root $t$. A polynomial $c s^2 + b s + a$ of degree $2$ over a field with exactly one root $t$ in the field is $c (s - t)^2$, since the other root is again in the field. This gives $b = -2 c t$ and $a = c t^2$, and the line @eq:fnpl-conic-tangent.

If $c = 0$, then $[0 : 0 : 1] \in \ell$, and $f(t) = b t + a$. For $b \ne 0$ it has one root, and $\ell$ is a secant. For $b = 0$ we have $a \ne 0$, $f$ has no root, and $\ell$ is the line $x = 0$, which meets $C_0$ only in $[0 : 0 : 1]$.

So $C_0$ is a $(q + 1)$-arc, an oval. A projective transformation maps lines onto lines and is a bijection, so it maps an oval onto an oval. So each conic is an oval.

Let $q$ be even. Then $2 t = 0$, and @eq:fnpl-conic-tangent is $t^2 x + z = 0$. It passes through $[0 : 1 : 0]$, and so does $x = 0$. So $[0 : 1 : 0]$ is on all tangents, and it is the nucleus by @thm:fnpl-nucleus.
:::

For odd $q$ the point $[0 : 1 : 0]$ is on the tangents $z = 0$ (for $t = 0$) and $x = 0$, and on no other tangent, since $-2 t \ne 0$ for $t \ne 0$. This agrees with @thm:fnpl-nucleus, part 2.

::: example ex:fnpl-conic-five (The conic over $\mathbb{F}_5$)
Over $\mathbb{F}_5$ the squares of $0, 1, 2, 3, 4$ are $0, 1, 4, 4, 1$. So $C_0$ consists of the six points
$$ [0 : 0 : 1], \ [1 : 0 : 0], \ [1 : 1 : 1], \ [1 : 2 : 4], \ [1 : 3 : 4], \ [1 : 4 : 1] . $$
By @eq:fnpl-conic-tangent the tangents are $x = 0$ and
$$ z = 0, \quad x + 3 y + z = 0, \quad 4 x + y + z = 0, \quad 4 x + 4 y + z = 0, \quad x + 2 y + z = 0 $$
for $t = 0, 1, 2, 3, 4$. The point $[0 : 1 : 0]$ is on exactly two of them, $x = 0$ and $z = 0$. The point $[1 : 0 : 2]$ is not on $C_0$, since $0 \ne 1 \cdot 2$. Put it into the six equations. This gives $1$, $2$, $3$, $1$, $1$ and $3$, never $0$. So $[1 : 0 : 2]$ is on no tangent. The count after @thm:fnpl-nucleus gives $15$ points on two tangents and $10$ points on none, and the program confirms both numbers.
:::

::: example ex:fnpl-conic-four (The conic over $\mathbb{F}_4$ and its nucleus)
Let $\mathbb{F}_4 = \{0, 1, \alpha, \alpha + 1\}$ with $\alpha^2 = \alpha + 1$. Then $(\alpha + 1)^2 = \alpha^2 + 1 = \alpha$. So $C_0$ consists of the five points
$$ [0 : 0 : 1], \ [1 : 0 : 0], \ [1 : 1 : 1], \ [1 : \alpha : \alpha + 1], \ [1 : \alpha + 1 : \alpha] . $$
The tangents are $x = 0$ and $t^2 x + z = 0$, that is
$$ x = 0, \quad z = 0, \quad x + z = 0, \quad (\alpha + 1) x + z = 0, \quad \alpha x + z = 0 . $$
All five contain $[0 : 1 : 0]$. So $C_0 \cup \{[0 : 1 : 0]\}$ is a hyperoval with six points. The program finds $168$ hyperovals in $\mathbf{P}^2(\mathbb{F}_4)$, and each oval of this plane is a conic.
:::

The numbers in the last sentence are no accident. In @sec:fnpl-segre we prove that for odd $q$ each oval of $\mathbf{P}^2(\mathbb{F}_q)$ is a conic, and we see what happens for even $q$.

::: check chk:fnpl-ovals
1. An oval in a plane of order $n$ has how many secants, tangents and passants?
2. A hyperoval in a plane of order $8$ has how many secants and passants?
3. In $\mathbf{P}^2(\mathbb{F}_7)$, which tangents of $C_0$ pass through $[0 : 1 : 0]$?
:::
