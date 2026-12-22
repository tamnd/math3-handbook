---
title: A traffic light
---

## Density and flux

We look at a long road from far away and describe the cars by a density. Let $u(x, t)$ be the number of cars per length near the point $x$ at the time $t$, divided by its largest possible value, so $0 \le u \le 1$. The value $u = 0$ is an empty road, and $u = 1$ is a queue, bumper to bumper.

The number of cars that pass a point per time is the flux: density times speed. Drivers go slower when the road is fuller. The simplest rule is that the speed is $1 - u$, in units of the speed on an empty road. Then the flux is
$$ f(u) = u(1 - u) . $$ {#eq:pcs-traffic}
It is $0$ for an empty road and for a queue, and it has its largest value $\frac14$ at $u = \frac12$. This model is due to Lighthill and Whitham [@lighthillwhitham1955] and to Richards [@richards1956].

No car appears or disappears. So the number of cars in an interval $[a, b]$ changes only by the flux through its ends:
$$ \frac{d}{dt} \int_a^b u(x, t) \, dx = f(u(a, t)) - f(u(b, t)) . $$ {#eq:pcs-balance}
If $u$ is of class $C^1$, the left side is $\int_a^b u_t \, dx$ and the right side is $-\int_a^b f(u)_x \, dx$. This holds for every interval, so $u_t + f(u)_x = 0$.

Let $f \in C^1(\mathbb{R})$ and let $g$ be a function on $\mathbb{R}$. The equation
$$ u_t + f(u)_x = 0 \quad (x \in \mathbb{R}, \; t > 0) , \qquad u(x, 0) = g(x) , $$ {#eq:pcs-law}
is a **scalar conservation law** with the flux $f$ and the data $g$. The most famous example is $f(u) = \frac12 u^2$. The equation
$$ u_t + uu_x = 0 $$ {#eq:pcs-burgers}
is **Burgers' equation**. The traffic model is the same equation in other letters: if $v$ solves @eq:pcs-burgers, then $u = \frac12 (1 - v)$ solves @eq:pcs-law with the flux @eq:pcs-traffic, because $u_t + (1 - 2u)u_x = -\frac12 (v_t + vv_x)$. A large $v$ is an empty road.

## Three speeds

Where $u$ is of class $C^1$, the law says $u_t + f'(u)u_x = 0$. By Chapter 2 a value $u$ travels along a line with the speed $f'(u)$, in the traffic model with the speed $1 - 2u$. This is less than the speed $1 - u$ of the cars. For $u > \frac12$ it is negative: in dense traffic, news travels backward.

The end of the queue has a third speed. Let cars arrive with the density $\alpha$, where $0 < \alpha < 1$. They bring $f(\alpha) = \alpha(1 - \alpha)$ cars per time. In the queue the density is $1$, so if the queue grows by the length $\ell$, it takes up $\ell$ cars, of which $\alpha \ell$ were on this piece of road before. So $(1 - \alpha)\ell' = \alpha(1 - \alpha)$ and $\ell' = \alpha$. The end of the queue moves with the speed $-\alpha$. For $\alpha = \frac14$ this is $-\frac14$, as in @fig:pcs-opening. It is neither the speed $1 - 2\alpha = \frac12$ of the values in front of it nor the speed $1 - 2 = -1$ of the values behind it.

Notice what we used: the balance @eq:pcs-balance, not the differential equation. The balance has a meaning for a function with a jump.

## Jumps cannot be avoided

One may hope that a jump comes only from a sudden event such as a red light. This is not so. Let $f \in C^2(\mathbb{R})$ and $g \in C^1(\mathbb{R})$. We apply @thm:pfo-breaking with $a = f'$. The function $F = f' \circ g$ gives the speed of the value that starts at $x$, and if $m = \inf F'$ is negative and finite, then @eq:pcs-law has a $C^1$ solution up to the time $T = -\frac1m$ and none on a longer interval.

::: example ex:pcs-breaking (Smooth data that break)
1. For Burgers' equation $F = g$. The solution ends if $g$ decreases somewhere. For $g(x) = \sin x$ it ends at $T = 1$ (@ex:pfo-breaking-sine).
2. In the traffic model $F = 1 - 2g$ and $F' = -2g'$. The solution ends if $g$ increases somewhere, that is, if some cars drive toward denser traffic. The time is $T = \frac{1}{2 \sup g'}$. If the density rises from $0.2$ to $0.6$ with the largest slope $0.1$, then $T = 5$.
:::

At the time $T$ the values do not blow up. The slope does, and beyond $T$ the lines of Chapter 2 would give three values at one point (@pit:pfo-crossing). The cars solve this problem in their own way: the density jumps, and the number of cars stays correct. So we need a notion of solution that allows jumps, contains the balance, and can be used in proofs.

::: check chk:pcs-opening
1. Cars leave a full queue at a green light. How fast does the signal to start run backward through the queue?
2. The density of the cars is $\frac12 + \frac14 \sin x$ at $t = 0$. When does the smooth solution end?
3. Let $v$ solve @eq:pcs-burgers. Show that $v(x - ct, t) + c$ solves it too, for each number $c$.
:::
