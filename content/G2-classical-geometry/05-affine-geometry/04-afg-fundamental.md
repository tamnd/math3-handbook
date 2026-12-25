---
title: The fundamental theorem
---

An affine bijection maps lines onto lines. Over $\mathbb{R}$, in dimension at least $2$, the converse holds.

::: theorem thm:afg-fundamental (Fundamental theorem of affine geometry) {lean="none: the proof is long and is left to a later pass"}
Let $n \ge 2$, and let $f \colon \mathbb{R}^n \to \mathbb{R}^n$ be a bijection that maps each line onto a line. Then $f$ is affine.
:::

This is the **fundamental theorem of affine geometry**. The proof has five steps.

## Step 1: subspaces and parallels

The inverse $f^{-1}$ also maps lines onto lines: if $P'$, $Q'$ lie on a line $m$ and $P$, $Q$ are their preimages, then $f(PQ) = m$.

Next, let $S \subseteq \mathbb{R}^n$ be a nonempty set that contains the line through each two of its points. Then $S$ is an affine subspace. Fix $P \in S$ and let $W = \{ Q - P : Q \in S \}$. If $w \in W$, the point $P + tw$ is on the line through $P$ and $P + w$, so $tw \in W$. If $u, w \in W$, the points $P + 2u$ and $P + 2w$ are in $S$, and so is their midpoint $P + u + w$. So $W$ is a subspace and $S = P + W$.

If $S$ is an affine subspace, the set $f(S)$ contains the line through $f(X)$ and $f(Y)$ for $X, Y \in S$, since this line is the image of the line $XY$. So $f(S)$ is an affine subspace. Take a chain $S_0 \subset S_1 \subset \dots \subset S_k = S$ of affine subspaces with $\dim S_i = i$. The images form a chain of distinct affine subspaces, and $f(S_0)$ is a point, so $\dim f(S) \ge k$. The same holds for $f^{-1}$, so $\dim f(S) = \dim S$. In particular $f$ maps planes onto planes.

Two distinct lines are parallel exactly when they lie in one plane and do not meet, by @cor:afg-lines-planes. The map $f$ keeps both properties, so it maps parallel lines onto parallel lines.

## Step 2: the map is additive

Let $g = \tau \circ f$, where $\tau$ is the translation by $-f(0)$. Then $g$ maps lines onto lines and $g(0) = 0$, and it is enough to show that $g$ is linear. We show first that $g(u + v) = g(u) + g(v)$.

Let $u$ and $v$ be linearly independent. Then $0$, $u$, $u + v$, $v$ are the corners of a parallelogram: $u + v$ is the point where the line through $u$ parallel to the line $0v$ meets the line through $v$ parallel to the line $0u$. The points $0$, $g(u)$, $g(v)$ are not on one line, since $g^{-1}$ maps lines to lines. As $g$ keeps lines and parallels, $g(u + v)$ is the point where the line through $g(u)$ parallel to $0\,g(v)$ meets the line through $g(v)$ parallel to $0\,g(u)$. This point is $g(u) + g(v)$.

Now let $u$ and $v$ be dependent. If $u = 0$ or $v = 0$, there is nothing to prove. Otherwise choose $w$ off the line $\mathbb{R} u$, which exists since $n \ge 2$. The pairs $u$, $v + w$ and $v$, $w$ are independent, so
$$ g(u + v + w) = g(u) + g(v + w) = g(u) + g(v) + g(w) . $$
The pair $u + v$, $w$ is independent too, unless $u + v = 0$, so $g(u + v + w) = g(u + v) + g(w)$. This also holds when $u + v = 0$, since $g(0) = 0$. A comparison gives $g(u + v) = g(u) + g(v)$.

## Step 3: one function of the scalars

Let $v \ne 0$. The map $g$ sends the line $\mathbb{R} v$ through $0$ onto the line through $0$ and $g(v)$, so $g(tv) = \varphi_v(t) \, g(v)$ for a bijection $\varphi_v \colon \mathbb{R} \to \mathbb{R}$ with $\varphi_v(0) = 0$ and $\varphi_v(1) = 1$.

Let $v$ and $w$ be independent and $t \ne 0$. The line through $tv$ and $tw$ is parallel to the line through $v$ and $w$, or equal to it when $t = 1$. So $g(tv) - g(tw) = \varphi_v(t) g(v) - \varphi_w(t) g(w)$ is a multiple of $g(v) - g(w)$. The vectors $g(v)$ and $g(w)$ are independent, so $\varphi_v(t) = \varphi_w(t)$. If $v$ and $w$ are dependent, compare both with a third vector independent of them. So all $\varphi_v$ are one function $\varphi$.

By Step 2, $\varphi(s + t) g(v) = g(sv + tv) = \bigl(\varphi(s) + \varphi(t)\bigr) g(v)$. For $t \ne 0$, $g(stv) = \varphi(s) g(tv) = \varphi(s) \varphi(t) g(v)$, and also $g(stv) = \varphi(st) g(v)$. So $\varphi$ is a bijection with
$$ \varphi(s + t) = \varphi(s) + \varphi(t) , \qquad \varphi(st) = \varphi(s) \varphi(t) , $$
that is, an [[automorphism]] of the field $\mathbb{R}$.

## Step 4: the field automorphisms of the real numbers

::: lemma lem:afg-real-automorphism (Automorphisms of the reals)
The only automorphism of the field $\mathbb{R}$ is the identity.
:::

::: proof
Let $\varphi$ be an automorphism. Then $\varphi(1) = 1$, and additivity gives $\varphi(k) = k$ for each integer $k$ and $\varphi(p/q) = p/q$ for each rational number. If $s \ge 0$, then $s = r^2$ for a real $r$, and $\varphi(s) = \varphi(r)^2 \ge 0$. So $s \le t$ implies $\varphi(s) \le \varphi(t)$. For a real $x$ and rationals $a < x < b$ this gives $a \le \varphi(x) \le b$. As $a$ and $b$ can be close to $x$, $\varphi(x) = x$.
:::

::: lean lem:afg-real-automorphism
:::

## Step 5: the end of the proof

By Steps 3 and 4, $g(tv) = t g(v)$ for all $t$ and $v$, and by Step 2, $g$ is additive. So $g$ is linear, and $f$ is affine. This proves @thm:afg-fundamental.

## Where the theorem fails

For $n = 1$ each bijection maps the only line onto itself, and $x \mapsto x^3$ is not affine. Over $\mathbb{C}$ the map $(z_1, z_2) \mapsto (\bar z_1, \bar z_2)$ maps lines onto lines, since $\overline{P + t v} = \bar P + \bar t \bar v$, but it is not $\mathbb{C}$-linear. Here Step 4 fails: conjugation is a field automorphism of $\mathbb{C}$ other than the identity.

Let $F$ be a field with at least three elements and $n \ge 2$. The same plan proves that a bijection of $F^n$ that maps lines onto lines has the form $x \mapsto M \varphi(x) + t$ [@berger1987, Chapter 2]. Here $\varphi$ is an automorphism of $F$, applied to each coordinate. Such a map is [semiaffine]{.idx}. For the field $\mathbb{F}_2$ the theorem fails: each line has two points, so each bijection maps lines onto lines. The $24$ bijections of $\mathbb{F}_2^2$ are all affine, but only $8 \cdot 168 = 1344$ of the $8! = 40320$ bijections of $\mathbb{F}_2^3$ are affine. @exr:afg-f2-bijections finds where the proof breaks.

::: check chk:afg-fundamental
1. Does the map $(x, y) \mapsto (x^3, y)$ of $\mathbb{R}^2$ map lines onto lines?
2. In Step 1, why does $f(S_0) \subset f(S_1) \subset \dots$ give $\dim f(S) \ge k$?
3. Name a bijection of $\mathbb{R}^2$ that maps each line through $0$ onto a line through $0$, but is not affine.
:::
