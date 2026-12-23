---
title: A line on a torus
---

Let $T^2 = \mathbb{R}^2/\mathbb{Z}^2$. This is a Lie group under addition, and G4 met its lines (@prop:sie-dense-line). For a real number $a$ let
$$ L_a = \{ (t, at) \bmod \mathbb{Z}^2 : t \in \mathbb{R} \} . $$ {#eq:gsub-line}
It is the image of the homomorphism $t \mapsto (t, at)$ from $\mathbb{R}$ to $T^2$, so it is a subgroup. We ask when $L_a$ comes back to its start $(0, 0)$.

**Slope $2/3$.** The point $(t, 2t/3)$ is in $\mathbb{Z}^2$ exactly if $t$ is a multiple of $3$. So $L_{2/3}$ is the image of a circle. The line goes $3$ times around in the first direction and $2$ times in the second, and then it closes. On the plane this is the segment from $(0, 0)$ to $(3, 2)$, so its length is $\sqrt{9 + 4} = \sqrt{13} \approx 3.606$.

**Slope $\sqrt 2$.** Now $(t, \sqrt 2 \, t)$ is in $\mathbb{Z}^2$ only for $t = 0$, since $\sqrt 2$ is not rational. The line never closes. At the times $t = n$ it meets the circle $\{0\} \times \mathbb{R}/\mathbb{Z}$, the left side of the square, at the height $n\sqrt 2$ modulo $1$. We write this height as a number between $-1/2$ and $1/2$:

| $n$ | $1$ | $2$ | $5$ | $12$ | $29$ | $70$ |
| --- | --- | --- | --- | --- | --- | --- |
| height | $0.4142$ | $-0.1716$ | $0.0711$ | $-0.0294$ | $0.0122$ | $-0.0051$ |

::: example ex:gsub-closures (The closures of the two lines)
The line $L_{2/3}$ is the image of a compact circle, so it is closed.

The closure of $L_{\sqrt 2}$ is all of $T^2$. The closure $\bar L$ of a subgroup is a subgroup, because the product and the inverse are continuous. The heights $n\sqrt 2$ modulo $1$ are all different, and infinitely many different points on a circle come arbitrarily close to each other. Take two at a distance less than $\varepsilon$. Their difference is $(0, s) \in L_{\sqrt 2}$ with $0 < |s| < \varepsilon$. The multiples of $(0, s)$ come closer than $\varepsilon$ to each point of $\{0\} \times \mathbb{R}/\mathbb{Z}$. So $\bar L$ contains this circle. It contains $(t, \sqrt 2 \, t)$ for each $t$ too, and so the sum of the two, which is $T^2$.
:::

Now form the quotients. The group $T^2/L_{2/3}$ is a circle: the map $(u, v) \mapsto 3v - 2u$ from $T^2$ to $\mathbb{R}/\mathbb{Z}$ is onto and has the kernel $L_{2/3}$. But $T^2/L_{\sqrt 2}$ with the quotient topology is useless as a space. An open set of $T^2$ that is a union of cosets of $L_{\sqrt 2}$ is empty or everything, because each coset is dense. So the quotient has infinitely many points and only two open sets.

This chapter answers two questions about a subgroup $H$ of a Lie group $G$.

1. When is $H$ itself a Lie group, with the smooth structure that it has as a subset of $G$?
2. When is the set $G/H$ of the cosets a manifold on which $G$ acts smoothly?

The answer to both is: exactly when $H$ is closed. The algebra $\mathfrak{g}$ does not see the difference. The lines $L_{2/3}$ and $L_{\sqrt 2}$ belong to the subalgebras $\mathbb{R}(1, 2/3)$ and $\mathbb{R}(1, \sqrt 2)$ of $\mathbb{R}^2$, and an automorphism of the Lie algebra $\mathbb{R}^2$ takes one to the other.

::: check chk:gsub-opening
1. How often does the line of slope $3/5$ go around the torus in each direction before it closes?
2. Which $n \le 12$ gives the return of $L_{\sqrt 2}$ closest to the start?
3. Is the subgroup $\{ (t, 0) : t \in \mathbb{Q} \}$ of $T^2$ closed? What is its closure?
:::
