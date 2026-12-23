---
title: Limits
---

## A moving point is a morphism

Let $k$ be a field. A point that moves on the affine line is a function of the time $t$, for example $t \mapsto t^2$ or $t \mapsto 1/t$. We care only about times near $0$. So we take functions that are quotients of polynomials, and we allow a pole at $0$. These are the elements of the field $K = k(t)$. The functions without a pole at $0$ form the ring $R = k[t]_{(t)}$. It is a [[discrete-valuation-ring|discrete valuation ring]] with the fraction field $K$.

A moving point with the coordinate $\varphi \in K$ is the homomorphism $k[x] \to K$, $x \mapsto \varphi$. In the language of schemes it is a morphism $a : \operatorname{Spec} K \to \mathbb{A}^1_k$. The scheme $\operatorname{Spec} R$ has two points. The generic point carries $\operatorname{Spec} K$, and the closed point is the time $t = 0$. So $\operatorname{Spec} R$ is $\operatorname{Spec} K$ together with the time $0$.

This gives an exact form of the question. Let $X$ be a $k$-scheme and $a : \operatorname{Spec} K \to X$ a $k$-morphism. Is there a $k$-morphism $c : \operatorname{Spec} R \to X$ whose composite with $\operatorname{Spec} K \to \operatorname{Spec} R$ is $a$? If there is one, then we call the image of the closed point a *limit* of $a$. No distance occurs in this definition. The only information about "near $0$" is the ring $R$, that is, the knowledge which functions have a pole.

## Two, none and one

::: example ex:vlc-three-schemes (One motion in four schemes)
Let $a$ be the point with the coordinate $t$.

1. *The affine line.* A morphism $\operatorname{Spec} R \to \mathbb{A}^1_k$ is an element of $R$. Since $t \in R$, there is one extension $c$, and its value at $t = 0$ is the origin. The point with the coordinate $1/t$ has no limit in $\mathbb{A}^1_k$, because $1/t \notin R$.
2. *The line without the origin.* It is $\operatorname{Spec} k[x, x^{-1}]$. A morphism from $\operatorname{Spec} R$ is a unit of $R$. The element $t$ is not a unit, so $a$ has no limit.
3. *The line with two origins.* It has two pieces $U_1$ and $U_2$, both isomorphic to the affine line (@ex:schm-two-origins). A morphism $c$ from the spectrum of a local ring has its image in one affine piece (@eq:schm-local-in-affine). In each piece there is one extension of $a$, by part 1. In $U_1$ the limit is the first origin $o_1$, and in $U_2$ it is the second origin $o_2$. So $a$ has two limits.
4. *The projective line.* By @thm:schm-local-points a morphism $\operatorname{Spec} R \to \mathbb{P}^1$ is a pair $(b_0, b_1)$ of elements of $R$, one of them a unit, up to units of $R$. The motions $(1 : t)$ and $(1 : 1/t)$ are both given by such pairs, since $(1 : 1/t) = (t : 1)$. At $t = 0$ we read off the limits $(1 : 0)$ and $(0 : 1)$.
:::

In part 4 the limit is unique. Let $(b_0, b_1)$ and $(\lambda b_0, \lambda b_1)$ be two such pairs of one point, with $\lambda \in K^\times$. The first pair has a unit $b_i$, so $\lambda = \lambda b_i/b_i$ lies in $R$. By symmetry $1/\lambda$ lies in $R$. So $\lambda$ is a unit of $R$, and the two pairs have one value at $t = 0$.

::: pitfall pit:vlc-limit-topology
A limit in this sense is not a limit in the Zariski topology. In the Zariski topology of $\mathbb{A}^1_{\mathbb{C}}$ the sequence $1, 2, 3, \dots$ converges to every point. The word limit here belongs to a morphism from $\operatorname{Spec} K$ and a ring $R$, and not to a sequence of points.
:::

## The same question for numbers

Replace $k[t]_{(t)}$ by $\mathbb{Z}_{(p)}$ for a prime number $p$. This is the ring of the fractions without $p$ in the denominator. Its fraction field is $\mathbb{Q}$, and its residue field is $\mathbb{F}_p$. A rational point $\operatorname{Spec}\mathbb{Q} \to \mathbb{A}^1_{\mathbb{Z}}$ is a rational number. "The value at the time $0$" is now its remainder modulo $p$.

The number $3/5$ has a remainder modulo $2$, $3$ and $7$, and none modulo $5$. On the projective line it is the point $(5 : 3)$. Modulo $5$ this is $(0 : 1)$, the point at infinity. You saw this path over all primes in the first figure of Chapter 3 (@fig:schm-opening). At the end of @sec:schm-projective-points the path of a point of $\mathbb{P}^n$ ran over the whole of $\operatorname{Spec}\mathbb{Z}$. This is the property that we study now.

## Two questions

For a morphism $X \to S$ and a ring such as $R$ there are two questions.

- Does a moving point have *at most one* limit? The answer is no when points of $X$ are doubled. This leads to separated morphisms (@sec:vlc-separated to @sec:vlc-valuative-separated).
- Does a moving point have *at least one* limit? The answer is no when points of $X$ are missing. This leads to proper morphisms (@sec:vlc-proper to @sec:vlc-curves).

Discrete valuation rings are not enough for all schemes. In general we need the rings $R$ with a fraction field $K$ such that for each $\varphi \in K^\times$ one of $\varphi$ and $1/\varphi$ lies in $R$. These are the [[valuation-ring|valuation rings]] (@def:dede-valuation-ring). For them each $\varphi$ has a value at the closed point, or $1/\varphi$ has the value $0$ there.

::: check chk:vlc-opening
1. Which of the motions $t^2 + 1$, $(t + 1)/t$ and $t/(t + t^2)$ on $\mathbb{A}^1_k$ have a limit? Find it.
2. Let $X$ be the plane without the origin. Has the motion $(t, t^2)$ a limit in $X$? And the motion $(t, 1 + t)$?
3. Glue two copies of $\mathbb{A}^1_k$ along $\mathbb{A}^1_k \setminus \{0\}$ by $u = 1/t$. Which scheme do you get? Why has the motion $t$ one limit there, although the line with two origins has the same pieces?
4. For which primes $p$ has $7/12$ a limit in $\mathbb{A}^1_{\mathbb{Z}}$? Find the limit for $p = 5$.
:::
