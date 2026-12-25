---
title: "Link: complex multiplication"
---

This section is for the readers of T4, the volume on elliptic curves. The later chapters do not depend on it. Its Chapter 10 meets the reduced forms of @sec:qfld-forms again, as points of the upper half plane.

## Ideal classes as elliptic curves {#sec:qfld-link-curves link=T4}

Let $d < 0$ be a fundamental discriminant. An ideal $\mathfrak{a}$ is a lattice in $\mathbb{C}$, and the quotient $\mathbb{C}/\mathfrak{a}$ is a torus. It is the group of complex points of an elliptic curve. Two lattices give isomorphic curves exactly when one is a complex multiple of the other. Suppose that $\mathfrak{b} = \lambda\mathfrak{a}$ with $\lambda \in \mathbb{C}$. Then $\lambda$ is a quotient of two elements of $K$, so $\lambda \in K^\times$. So the isomorphism classes of the curves $\mathbb{C}/\mathfrak{a}$ are the $h(d)$ ideal classes.

These curves have more maps to themselves than others. For $\alpha \in \mathcal{O}_K$ we have $\alpha\mathfrak{a} \subseteq \mathfrak{a}$, so the multiplication by $\alpha$ acts on $\mathbb{C}/\mathfrak{a}$. This is called complex multiplication. A torus $\mathbb{C}/(\mathbb{Z} + \mathbb{Z}\tau)$ has only the multiplications by integers, unless $\tau$ is a root of a quadratic equation with integer coefficients.

In the coordinate $\tau$ of the upper half plane, the class of $[a, b, c]$ is the point $\tau = (-b + \sqrt d)/(2a)$. This is $-\theta'$ for the root $\theta$ of @eq:qfld-root. So the lattice $\mathbb{Z} + \mathbb{Z}\tau$ belongs to the conjugate ideal, whose class is the inverse of the class of $[a, b, c]$. Each class still occurs one time. A reduced form is a point in the region of @fig:qfld-shapes. That region is the fundamental domain of $\mathrm{SL}_2(\mathbb{Z})$ in T4.

## Why class number 1 gives a rational value

T4 studies the function $j(\tau)$, which has the same value at $\tau$ and $\tau_1$ exactly when the lattices $\mathbb{Z} + \mathbb{Z}\tau$ and $\mathbb{Z} + \mathbb{Z}\tau_1$ are multiples of each other. So the discriminant $d$ gives $h(d)$ different numbers $j(\tau)$. The theory shows that they are the roots of one polynomial of degree $h(d)$ with integer coefficients and leading coefficient $1$ [@cox2013, Chapter 3]. If $h(d) = 1$, this polynomial has degree $1$, and $j(\tau)$ is an integer. For $d = -163$ it is $-640320^3$. From this value one gets that
$$ e^{\pi\sqrt{163}} = 262537412640768743.99999999999925\dots $$
is so close to an integer, namely $640320^3 + 744$. The same field explains the forty primes of Euler.

For $h(d) > 1$ the numbers $j(\tau)$ generate an extension of $K$ of degree $h(d)$. For $d = -56$ this extension is behind the polynomial of @eq:qfld-fourteen. In this way T4 and class field theory continue the question of @sec:qfld-opening where congruences stop.
