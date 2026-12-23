---
title: Four groups to keep
---

The same groups return in each chapter of this book: $\mathbb{Z}^n$, the integer Heisenberg group, the lamplighter group and $\mathrm{BS}(1, 2)$. For each of them we want a normal form, that is, one name for each element, and an estimate of the word length. For $\mathbb{Z}^n$ with the standard basis this is quick: the element $v$ has the length $|v_1| + \dots + |v_n|$. The other three need an idea each.

## The Heisenberg group

::: definition def:wmet-heisenberg (Heisenberg group)
The **integer Heisenberg group** $H$ is the group of the matrices
$$ (p, q, r) = \begin{pmatrix} 1 & p & r \\ 0 & 1 & q \\ 0 & 0 & 1 \end{pmatrix} , \quad p, q, r \in \mathbb{Z} . $$
We write $x = (1, 0, 0)$, $y = (0, 1, 0)$ and $z = (0, 0, 1)$.
:::

The product is $(p, q, r)(p', q', r') = (p + p', q + q', r + r' + pq')$. So $z$ commutes with all elements, $xy = (1, 1, 1)$, $yx = (1, 1, 0)$ and $[x, y] = z$. From $y^q x^p = (p, q, 0)$ we get the normal form $z^r y^q x^p$, and $x$ and $y$ generate $H$. The centre is $\langle z \rangle$, and the quotient by it is $\mathbb{Z}^2$. Right multiplication by $x^{\pm 1}$ changes only $p$, by $\pm 1$. Right multiplication by $y^{\pm 1}$ changes $q$ by $\pm 1$ and the corner $r$ by $\pm p$. So the corner grows with speed $p$, like an area (@fig:wmet-heisenberg).

::: figure fig:wmet-heisenberg {fig=g17-wmet-heisenberg width=0.95}
The ball of radius $4$ about $1$ in the Heisenberg group with the generators $x$ and $y$: $135$ elements, drawn at the points $(p, q, r)$ in space. An edge goes from $g$ to $gx$ or $gy$. The edges for $x$ are level, and the edges for $y$ climb with the slope $p$. The heavy path reads $xyx^{-1}y^{-1}$ from $1$ and ends at $z$.
:::

::: proposition prop:wmet-heisenberg-centre (Lengths in the centre)
For the generators $x$ and $y$ of $H$ we have $|z^{n^2}| \le 4n$ for $n \ge 1$, and
$$ 2 \sqrt{k} \le |z^k| \le 4 \sqrt{k} + 4 \quad \text{for } k \ge 1 . $$ {#eq:wmet-heisenberg-centre}
:::

::: proof
Let a word have $i$ letters $x^{\pm 1}$ and $j$ letters $y^{\pm 1}$. While we read it, $|p| \le i$, and each of the $j$ letters $y^{\pm 1}$ changes the corner by $|p|$. So the corner of the product is at most $ij \le \frac14 (i + j)^2$ in absolute value. For $z^k$ this gives $k \le \frac14 |z^k|^2$.

For the upper bound let $n = \lceil \sqrt{k} \rceil$ and $k = nm + r$ with $0 \le r < n$. If $r = 0$, take the word $x^n y^m x^{-n} y^{-m}$. The corner changes only while $p = n$, so it ends at $nm = k$. If $r > 0$, take
$$ x^n \, y^m \, x^{-(n-r)} \, y \, x^{-r} \, y^{-(m+1)} . $$
One letter $y$ is read at $p = r$, so the corner ends at $nm + r = k$, and $p$ and $q$ end at $0$. The word has the length $2n + 2m + 2$, or $2n + 2m$ if $r = 0$. Since $n \le \sqrt{k} + 1$ and $m \le k/n \le \sqrt{k}$, this is at most $4\sqrt{k} + 4$. For $k = n^2$ it is $4n$.
:::

So $|z^{100}| \le 40$, although $z^{100}$ needs $100$ steps inside $\langle z \rangle$. The subgroup $\langle z \rangle$ is much longer inside than outside. We give this effect a name.

::: definition def:wmet-distortion (Distortion)
Let $H$ be a subgroup of $G$, with finite sets $T$ and $S$ of generators for $H$ and $G$. The **distortion of a subgroup** $H$ is the function
$$ \Delta(n) = \max \{ |h|_T : h \in H , \ |h|_S \le n \} . $$
The subgroup is *undistorted* if $\Delta(n) \le Cn$ for a constant $C$ and all $n$, and otherwise it is *distorted*.
:::

By @prop:wmet-change-generators other finite sets of generators change $\Delta(n)$ only to a function between $\frac1C \Delta(n/C)$ and $C \Delta(Cn)$. By @eq:wmet-heisenberg-centre the centre of the Heisenberg group has $\Delta(n) \le \frac14 n^2$, and $\Delta(4n) \ge n^2$. So its distortion is quadratic.

## The lamplighter group

Imagine a street with one lamp at each integer, and a man who walks on it. A state of the street is a pair $(A, p)$: the finite set $A \subseteq \mathbb{Z}$ of the lit lamps and the place $p \in \mathbb{Z}$ of the man. The man can switch the lamp where he stands, or take one step.

::: definition def:wmet-lamplighter (Lamplighter group)
The **lamplighter group** $L$ is the set of these pairs with the product
$$ (A, p)(B, q) = \left( A \mathbin{\triangle} (B + p), \ p + q \right) , $$
where $\triangle$ is the symmetric difference. Its generators are $a = (\{0\}, 0)$ and $t = (\varnothing, 1)$.
:::

Right multiplication by $a$ switches the lamp at $p$, and right multiplication by $t$ moves the man from $p$ to $p + 1$. The product is associative, since both sides of the law for $(A, p)(B, q)(C, s)$ have the first entry $A \mathbin{\triangle} (B + p) \mathbin{\triangle} (C + p + q)$. A3 would call $L$ the semidirect product of $\bigoplus_{\mathbb{Z}} \mathbb{Z}/2$ and $\mathbb{Z}$. The element $t^i a t^{-i} = (\{i\}, 0)$ switches one lamp, and these elements commute and have order $2$. The relators $a^2$ and $[t^iat^{-i}, t^jat^{-j}]$ give a presentation of $L$.

::: proposition prop:wmet-lamplighter-length (Length in the lamplighter group)
Let $g = (A, p)$, and let $l \le 0$ and $r \ge 0$ be the least and the greatest element of $A \cup \{ 0, p \}$. Then
$$ |g| = |A| + (r - l) + \min \left( |l| + r - p , \ r + p - l \right) . $$ {#eq:wmet-lamplighter-length}
:::

::: proof
A word in $a$ and $t$ for $g$ describes a walk of the man from $0$ to $p$, and on the way he switches lamps. Each lamp in $A$ is switched at least once, so there are at least $|A|$ letters $a^{\pm 1}$, and the walk visits each point of $A$. So it visits $l$ and $r$. If it visits $l$ first, it has at least $|l| + (r - l) + (r - p)$ steps, and if it visits $r$ first, at least $r + (r - l) + (p - l)$ steps. This proves that $|g|$ is at least the right side. For the other direction take the shorter of these two walks, $0 \to l \to r \to p$ or $0 \to r \to l \to p$. It passes each point of $A$, and the man switches each lamp in $A$ at his first visit.
:::

::: figure fig:wmet-lamplighter {fig=g17-wmet-lamplighter width=0.95}
The element $(\{ -2, 3 \}, 1)$ of the lamplighter group: the lamps at $-2$ and $3$ are lit, and the man ends at $1$. The walk that goes left first has $9$ steps, and the walk that goes right first has $11$. With the two switches the length is $11$.
:::

For the element of @fig:wmet-lamplighter, $l = -2$, $r = 3$ and $p = 1$, so $|g| = 2 + 5 + \min(4, 6) = 11$.

## A group that doubles

::: definition def:wmet-bs (Baumslag-Solitar groups)
For integers $m, n \ne 0$ the **Baumslag-Solitar group** $\mathrm{BS}(m, n)$ is
$$ \mathrm{BS}(m, n) = \langle a, t \mid t a^m t^{-1} = a^n \rangle . $$
:::

Baumslag and Solitar studied these groups in 1962 [@baumslagsolitar1962]. Here we take $\mathrm{BS}(1, 2)$, with the relation $tat^{-1} = a^2$. Conjugation by $t$ doubles the exponent of $a$. So $t^nat^{-n} = a^{2^n}$, and this element has length at most $2n + 1$.

::: proposition prop:wmet-bs-normal (Normal form in BS(1, 2))
Sending $a$ to $u \mapsto u + 1$ and $t$ to $u \mapsto 2u$ gives an isomorphism from $\mathrm{BS}(1, 2)$ to the group of the maps $u \mapsto 2^k u + d$ of $\mathbb{R}$ with $k \in \mathbb{Z}$ and $d \in \mathbb{Z}[\frac12]$. The element with the map $u \mapsto 2^k u + d$ is $t^{-i} a^m t^{i+k}$ for each $i \ge \max(0, -k)$ with $m = 2^i d \in \mathbb{Z}$.
:::

::: proof
The two maps satisfy the relation: $2(\frac{u}{2} + 1) = u + 2$. So by @thm:pres-dyck they give a homomorphism $\varphi$. The relation gives $ta = a^2t$ and $at^{-1} = t^{-1}a^2$, and the same for $a^{-1}$. With these rules we can move each $t^{-1}$ in a word to the left and each $t$ to the right. So each element is $t^{-i}a^mt^j$ with $i, j \ge 0$. Its map is $u \mapsto 2^{j-i}u + 2^{-i}m$. If this is the identity, then $m = 0$ and $i = j$, so the element is $1$, and $\varphi$ is injective. For given $k$ and $d$, each $i$ as in the statement gives this map, so $\varphi$ is onto.
:::

In particular $a$ has infinite order, and $\langle a \rangle$ is distorted: $\Delta(2n + 1) \ge 2^n$. The proposition also gives a picture. Put the element with the map $u \mapsto 2^ku + d$ at the height $k$ above the point $d$ of a line. An edge $a$ goes $2^k$ to the right, and an edge $t$ goes up by $1$ and keeps $d$. The relator bounds a brick with one edge $a$ on top and two at the bottom. The elements with $d \in 2^k\mathbb{Z}$ form a sheet of bricks (@fig:wmet-bs). In the whole Cayley complex two sheets go up from each horizontal line, one through each second vertex, so the complex is a tree of such sheets.

::: figure fig:wmet-bs {fig=g17-wmet-bs width=0.95}
A part of one sheet of the Cayley graph of $\mathrm{BS}(1, 2)$. Edges go from $g$ to $ga$, to the right, and from $g$ to $gt$, up. The element $u \mapsto 2^ku + d$ is at the height $k$ above $d$. The heavy path reads $t^4 a t^{-4}$ and goes from $1$ to $a^{16}$ in $9$ steps. Along the bottom line the way has $16$ steps.
:::

::: check chk:wmet-gallery
1. Compute $x^2 y x^{-2} y^{-1}$ in the Heisenberg group.
2. Find the length of the element $(\{ 1, 4 \}, 0)$ of the lamplighter group.
3. Which map belongs to $t^{-1}at$ in $\mathrm{BS}(1, 2)$?
4. Is $\langle t \rangle$ distorted in $\mathrm{BS}(1, 2)$?
:::
