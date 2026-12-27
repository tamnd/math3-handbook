---
title: Two maps of a torus
---

On $T^2 = \mathbb{R}^2/\mathbb{Z}^2$ let $\omega = dx \wedge dy$. Here $x$ has the role of $q$ and $y$ the role of $p$. We compare two maps that keep $\omega$.

## A translation

Let $\tau(x, y) = (x + \frac13, y)$. The derivative of $\tau$ is the identity, so $\tau^*\omega = \omega$. No point is fixed, since $\frac13$ is not an integer. The map is the end of the path $\tau_t(x, y) = (x + \frac t3, y)$, $0 \le t \le 1$, and each $\tau_t$ keeps the area. So $\tau$ can be reached from the identity without a tear and without a change of area.

## The flow of a function

Let $H = \varepsilon(\cos 2\pi x + \cos 2\pi y)$ with $\varepsilon > 0$. Hamilton's equations are
$$ x' = \frac{\partial H}{\partial y} = -2\pi\varepsilon\sin 2\pi y , \qquad y' = -\frac{\partial H}{\partial x} = 2\pi\varepsilon\sin 2\pi x . $$ {#eq:hflw-torus-flow}
Let $\varphi$ be the flow after the time $1$. It keeps the area by @thm:dfm-hamiltonian-flow. The field is $0$ at the four points whose coordinates are $0$ or $\frac12$, so $\varphi$ fixes these points.

We claim that $\varphi$ has no other fixed point if $\varepsilon < 1/\pi^2$. Suppose that $z(t)$ is a solution that is not constant and has $z(1) = z(0)$ on the torus. The length of the field is at most $2\sqrt2\,\pi\varepsilon < 1$. So the lifted curve in $\mathbb{R}^2$ moves by less than $1$ in the time $1$, and it closes up too. Let $v = z'$, and let $m > 0$ be the maximum of $|v|$. The derivative of the field has the norm $4\pi^2\varepsilon$ or less, so $|v'| \le 4\pi^2\varepsilon\,m$. The mean of $v$ over the period $1$ is $z(1) - z(0) = 0$. Hence for each $t$
$$ |v(t)| = \Bigl| \int_{t - 1/2}^{t + 1/2} (v(t) - v(s))\,ds \Bigr| \le 4\pi^2\varepsilon\,m \int_{t - 1/2}^{t + 1/2} |t - s|\,ds = \pi^2\varepsilon\,m . $$ {#eq:hflw-short-orbit}
At the maximum this gives $1 \le \pi^2\varepsilon$, which is false. So $\varphi$ has exactly four fixed points. Two of them are the maximum $(0, 0)$ and the minimum $(\frac12, \frac12)$ of $H$. The other two are saddles.

## Is there a local difference?

Take a small disc and one of the two maps. By @cor:hflw-ball-isotopy at the end of this chapter, some Hamiltonian flow on the plane has the same effect on the disc. So the translation looks like the flow of a function near each point. In the plane this holds for the whole translation. The function $H = \frac13y$ has the constant field $\frac13\partial_x$, and its flow at the time $1$ is $(x, y) \mapsto (x + \frac13, y)$.

On the torus $\frac13y$ is not a function, because it changes by $\frac13$ around the loop $x = 0$. This shows that the *field* $\frac13\partial_x$ belongs to no function. It does not yet show that the *map* $\tau$ is not the end of a Hamiltonian flow. Another path from the identity to $\tau$ could be better. It could be the flow of a function $H_t$ that changes with the time and moves the points in a complicated way. We have to exclude all such paths at once.

The number of fixed points gives a hint but no proof. Our bound on $\varepsilon$ is needed in the argument, and a large function might move all points. In fact it cannot. Each Hamiltonian flow on $T^2$ has a fixed point at the time $1$, and Chapter 12 proves this with another method. Here we find an answer that needs less. We count the area that crosses a loop.

::: check chk:hflw-opening
1. Which of the four fixed points of $\varphi$ is the maximum of $H$, and in which direction do the points near it turn?
2. Write the translation of $\mathbb{R}^2$ by $(a, b)$ as the flow of a function at the time $1$.
3. How much area crosses the loop $x = 0$ from left to right during the path $\tau_t$? How much crosses the loop $y = 0$?
:::
