---
title: The affine fundamental theorem
---

Let $V$ be a vector space over $D$. As an [[affine-space|affine space]], its points are the vectors, and its lines are the sets $x + yD$ with $y \ne 0$. A line has $|D|$ points. If $|D| = 2$, then each pair of points is a line, so each bijection of $V$ maps lines onto lines. For $|D| \ge 3$ the algebra comes back.

::: theorem thm:fprj-affine (The affine fundamental theorem) {lean="none: Mathlib has affine maps and AffineSubspace, but not this converse; the tie waits for Math3/G25/Ch04ProjectiveFundamentalTheorem.lean"}
Let $V$ be a vector space over $D$ and $V'$ a vector space over $D'$, with $\dim V \ge 2$ and $|D| \ge 3$. The dimensions may be infinite. Let $\varphi \colon V \to V'$ be a bijection that maps each line onto a line. Then $|D'| = |D|$, and there are an isomorphism $\sigma \colon D \to D'$, a bijective $\sigma$-semilinear map $f \colon V \to V'$ and a vector $b \in V'$ with $\varphi(x) = f(x) + b$ for all $x$.
:::

The proof extends $\varphi$ to $\mathbf{P}(V \oplus D)$, with a point at infinity for each class of parallel lines, and uses @thm:fprj-fundamental there.

::: proof
*Lines back.* A line $L'$ of $V'$ through $\varphi(p) \ne \varphi(q)$ is the image of the line through $p$ and $q$. So $\varphi^{-1}$ maps lines onto lines as well, and $|D| = |D'|$, since $\varphi$ maps a line bijectively onto a line.

*Flats.* Call a nonempty set $S \subseteq V$ a flat if it contains the line through each two of its distinct points. We show that $S = s + U$ for a point $s$ and a subspace $U$. Translate $S$ so that $0 \in S$. If $x \in S$ and $x \ne 0$, then the line $xD$ through $0$ and $x$ lies in $S$. Let $x, y \in S$ be independent. Choose $t \in D$ with $t \ne 0, 1$, which needs $|D| \ge 3$. Then $x(1 - t)^{-1}$ and $yt^{-1}$ are distinct points of $S$, and the line through them contains $x(1 - t)^{-1}(1 - t) + yt^{-1}t = x + y$. If $x, y$ are dependent and $x \ne 0$, then $x + y \in xD \subseteq S$. So $S$ is a subspace.

*Planes and parallels.* By the first step, $\varphi$ and $\varphi^{-1}$ map flats to flats, so $\varphi$ maps the smallest flat that contains a set $X$ to the smallest flat that contains $\varphi(X)$. For a line $L$ and a point $p \notin L$ this flat is a plane $s + U$ with $\dim U = 2$. So $\varphi$ maps planes onto planes. Two lines $x + yD$ and $x' + y'D$ are parallel if $y'D = yD$. Two distinct lines are parallel if and only if they lie in a plane $s + U$ and do not meet. Distinct parallel lines $x + yD$ and $x' + yD$ lie in the plane $x + yD + (x' - x)D$ and do not meet. Conversely, if $y, y' \in U$ are independent, then they span $U$, and $x' - x = y\alpha - y'\beta$ gives a common point $x + y\alpha = x' + y'\beta$. So $\varphi$ maps parallel lines to parallel lines.

*The projective completion.* We may replace $\varphi$ by $x \mapsto \varphi(x) - \varphi(0)$, so $\varphi(0) = 0$. Then $\varphi$ maps each line $yD$ through $0$ onto the line $\varphi(y)D'$. The space $\mathbf{P}(V \oplus D)$ has the points $[(x, 1)]$ for $x \in V$ and the points $[(y, 0)]$ for $y \ne 0$. Let $\Phi[(x, 1)] = [(\varphi(x), 1)]$ and $\Phi[(y, 0)] = [(\varphi(y), 0)]$. This is a well defined bijection onto $\mathbf{P}(V' \oplus D')$, since $\varphi(y\alpha) \in \varphi(y)D'$. If a line of $\mathbf{P}(V \oplus D)$ has a point $[(x, 1)]$, then it is the set of points $[(x + ys, 1)]$ with $s \in D$, together with $[(y, 0)]$. Its image consists of the line $\varphi(x + yD)$ and the point $[(\varphi(y), 0)]$. The line $\varphi(yD)$ is parallel to $\varphi(x + yD)$, so the image is again a line. Otherwise it is the set of all $[(u, 0)]$ with $u \in U \setminus 0$ for a subspace $U$ of dimension $2$. Then $\varphi(U)$ is a plane through $0$, so a subspace of dimension $2$, and the image is a line again.

*The end.* Now $\dim(V \oplus D) \ge 3$. By @thm:fprj-fundamental, $\Phi = \mathbf{P}(F)$ for a bijective $\sigma$-semilinear $F$. Since $\Phi[(0, 1)] = [(0, 1)]$, we have $F(0, 1) = (0, c)$ with $c \ne 0$. By @ex:fprj-scalar we may replace $F$ by $v \mapsto F(v)c^{-1}$, so $F(0, 1) = (0, 1)$. The points $[(y, 0)]$ go to points of the same kind, so $F(y, 0) = (f(y), 0)$ for a bijective semilinear $f \colon V \to V'$. Then $F(x, 1) = (f(x), 1)$, and $[(\varphi(x), 1)] = [(f(x), 1)]$ gives $\varphi(x) = f(x)$.
:::

Over $\mathbb{R}$ the only automorphism is the identity, so this gives @thm:afg-fundamental: a bijection of $\mathbb{R}^n$, $n \ge 2$, that maps lines onto lines is an affine map. The program counts the bijections that map lines onto lines. For $\mathbb{F}_3^2$ it finds $432 = 9 \cdot 48$, and for $\mathbb{F}_4^2$ it finds $5760 = 16 \cdot 180 \cdot 2$, where $180 = |\mathrm{GL}_2(\mathbb{F}_4)|$ and the factor $2$ comes from the Frobenius automorphism.

::: check chk:fprj-affine
1. List the points of the line of $\mathbb{F}_3^2$ through $(0, 0)$ and $(1, 2)$.
2. In the proof, which property of $\varphi$ lets the point $[(y, 0)]$ go to a point at infinity of the image line?
3. Let $\varphi$ be a bijection of $\mathbb{R}^2$ that maps lines onto lines and fixes $0$, $e_1$ and $e_2$. What is $\varphi$?
:::
