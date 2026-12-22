---
title: Which images can occur
---

## A map of the plane

Let $k$ be a field and $f : \mathbb{A}^2_k \to \mathbb{A}^2_k$ the morphism $(x, y) \mapsto (x, xy)$. It belongs to the homomorphism $k[u, v] \to k[x, y]$ with $u \mapsto x$ and $v \mapsto xy$. In @exr:fpr-chart-of-blowup you find the fibre over each point $P$ of the target, closed or not. Let $a$ and $b$ be the values of $u$ and $v$ in $\kappa(P)$. The fibre is $\operatorname{Spec}\kappa(P)[x, y]/(x - a, xy - b)$.

- For $a \ne 0$ the fibre is one point, with $y = b/a$.
- For $a = 0$ and $b \ne 0$ the fibre is empty.
- For $a = b = 0$ the fibre is the line $\operatorname{Spec} k[y]$.

So the image is
$$ f(\mathbb{A}^2_k) = D(u) \cup V(u, v) . $$ {#eq:mph-opening-image}

::: example ex:mph-opening (An image that is neither open nor closed)
The set @eq:mph-opening-image contains the open set $D(u)$, which is dense. It is not the whole plane, so it is not closed. Is it open? The complement contains the point $(u)$, the generic point of the line $V(u)$: there $a = 0$, and $b$ is the coordinate of the line. The closure of this point is $V(u)$, and it contains the origin. The origin is in the image. So the complement is not closed, and the image is not open.

It is also not the intersection of an open set $U$ and a closed set $Z$. Such a $Z$ contains the dense set $D(u)$. So $Z$ is the plane, and the image would be $U$. But it is the union of two such intersections, $D(u)$ and $V(u, v)$.
:::

A set of the form $U \cap Z$, with $U$ open and $Z$ closed, is called *locally closed*. So here the image is a union of two locally closed sets.

We can count the image over a finite field. The points of $f(\mathbb{A}^2_k)$ with values in $\mathbb{F}_p$, for $k = \mathbb{F}_p$, are the pairs $(a, b)$ with $a \ne 0$ and the pair $(0, 0)$. This gives $(p - 1)p + 1 = p^2 - p + 1$ pairs. A program that applies $f$ to all $p^2$ pairs finds the same.

| $p$ | $2$ | $3$ | $5$ | $7$ | $11$ | $13$ |
| --- | --- | --- | --- | --- | --- | --- |
| pairs in the image | $3$ | $7$ | $21$ | $43$ | $111$ | $157$ |

## What a real picture hides

@fig:mph-opening shows points with real coordinates. For the map $f$ this gives the right answer. For the map $g : \mathbb{A}^1_{\mathbb{R}} \to \mathbb{A}^1_{\mathbb{R}}$, $t \mapsto t^2$, it does not. The real numbers that are squares form a half-line. A subset of $\mathbb{R}$ that is described by polynomial equations and their negations is finite or has a finite complement, and a half-line is neither. But $g$ is surjective as a map of schemes. The fibre over $-1$ is $\operatorname{Spec}\mathbb{R}[t]/(t^2 + 1) = \operatorname{Spec}\mathbb{C}$, one point.

::: pitfall pit:mph-rational-image (The image of the points and the points of the image)
Let $f : X \to Y$ be a morphism of schemes over a field $k$. A point $y$ is in $f(X)$ when the fibre $X_y$ is not empty. It comes from a $k$-valued point only when $X_y$ has one. In this chapter the word image means $f(X)$, the set of all $y$ with $X_y \ne \varnothing$.
:::

## Images over the integers

The same question makes sense over $\mathbb{Z}$. We look at three morphisms to $\operatorname{Spec}\mathbb{Z}$.

1. The ring $\mathbb{Z}[x]/(2x - 1)$ is $\mathbb{Z}[1/2]$. The fibre over an odd prime $p$ is one point, and so is the fibre over $(0)$. The fibre over $2$ is the spectrum of $\mathbb{F}_2[x]/(-1) = 0$, so it is empty. The image is the open set $D(2)$. It is not closed, since it contains the generic point.
2. The ring $\mathbb{Z}/6$ gives two points, over $2$ and $3$. The image is closed.
3. The ring $\mathbb{Q}$ gives one point, over $(0)$. The image is $\{(0)\}$. An open set of $\operatorname{Spec}\mathbb{Z}$ that is not empty contains all but finitely many primes. So a locally closed set that contains $(0)$ is infinite, and the image is not a finite union of locally closed sets.

What is the difference between $\mathbb{Z}[1/2]$ and $\mathbb{Q}$? For $\mathbb{Z}[1/2]$ one new element is enough. For $\mathbb{Q}$ no finite number of new elements is enough: finitely many fractions have only finitely many primes in their denominators. This is the condition of @sec:mph-finite-type, and there we prove that it is the only one that we need.

::: check chk:mph-opening
1. Find the image of $(x, y) \mapsto (x, x^2y)$ and of $(x, y) \mapsto (xy, xy^2)$, as in @eq:mph-opening-image.
2. Let $k = \mathbb{F}_p$ with $p$ odd. How many pairs of $\mathbb{F}_p^2$ are images of pairs under $(x, y) \mapsto (x, y^2)$? What is the image of this morphism of schemes?
3. Find the image of $\operatorname{Spec}\mathbb{Z}[x]/(6x^2 - 2x) \to \operatorname{Spec}\mathbb{Z}$.
4. Is the image of $\operatorname{Spec}\mathbb{Z}_{(2)} \to \operatorname{Spec}\mathbb{Z}$ a finite union of locally closed sets?
:::
