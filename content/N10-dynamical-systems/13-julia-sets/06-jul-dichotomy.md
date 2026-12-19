---
title: Connected or dust
---

The Mandelbrot set was first drawn as a map of the parameters, but it is also a catalogue of shapes. Whether $c$ lies in $M$ decides the shape of $K_c$, and there are only two kinds.

::: theorem thm:jul-dichotomy (The dichotomy)
If $c \in M$, then $K_c$ and $J_c$ are connected. If $c \notin M$, then $K_c = J_c$, and it is homeomorphic to the Cantor set.
:::

We state this theorem of Fatou and Julia without a full proof [@carleson1993; @milnor2006]. The idea is this. Let $R$ be the escape radius, and write $W_n = f^{-n}(D_R)$, so that $K_c = \bigcap_n W_n$ with $W_0 \supseteq W_1 \supseteq \cdots$. The preimage under $z \mapsto z^2 + c$ of a region bounded by a single closed curve is again one such region if the region contains the critical value $c$, and two disjoint ones if it does not. If $0 \in K_c$, then $c = f(0)$ lies in every $W_n$. So each $W_{n+1} = f^{-1}(W_n)$ is connected, and a nested intersection of compact connected sets is connected. If $0 \notin K_c$, then some $W_n$ misses $c$, and from that step on each piece splits in two, as for the $c$ of @fig:jul-escape from step $33$ on (@pit:jul-grid). For $c = i$ the orbit of $0$ lands on a repelling cycle (@exr:jul-misiurewicz). Then $K_i$ is connected, and it has no interior, so $K_i = J_i$, the tree of @fig:jul-opening [@carleson1993]. The proof of the second claim needs more than this chapter. In the rest of this section we carry out the second half when $|c|$ is large enough that the pieces shrink at a fixed rate.

::: theorem thm:jul-cantor (Cantor Julia sets)
Let $|c| \ge (3 + \sqrt6)/2 = 2.724745$. Then $K_c = J_c$, and there is a homeomorphism $h \colon \Sigma_2 \to K_c$ with $h \circ \sigma = f_c \circ h$, where $\Sigma_2$ is the sequence space of @def:symb-sequence-space and $\sigma$ the shift (@def:symb-shift). In particular $K_c$ is homeomorphic to the Cantor set.
:::

The same conclusion holds for every $|c| > 2$ [@carleson1993; @milnor2006]. @exr:jul-cantor-extend lowers the bound to $(5 + 2\sqrt5)/4 = 2.368034$ with the same proof, and the whole range needs the ideas behind @thm:jul-dichotomy.

::: proof
Let $r = |c| - \frac12$, so that $r^2 - r \ge |c|$ by the bound on $|c|$, and $r > 1$. Let $D$ be the closed disc $|z| \le r$.

1. Escape. For $|z| > r$, since $-|c| - r \ge -r^2$,
$$ |f(z)| - r \ge |z|^2 - |c| - r \ge |z|^2 - r^2 \ge 2r(|z| - r) . $$
So the distance beyond $r$ grows by the factor $2r > 1$ at each step, and every orbit that leaves $D$ escapes. Hence $K_c \subseteq D$ and $f^{-1}(D) \subseteq D$.
2. Two branches. If $z \in D$, then $u = z - c$ lies in the disc $D'$ of radius $r$ about $-c$, and $|u| \ge |c| - r = \frac12$. Since $r < |c|$, the disc $D'$ misses the ray $\{ tc : t \ge 0 \}$. Write $-c = |c| e^{i\theta}$, and for $u$ off the ray let $g(u) = \sqrt{|u|}\, e^{i\varphi/2}$, where $\varphi$ is the argument of $u$ in $(\theta - \pi, \theta + \pi)$. Then $g$ is continuous with $g(u)^2 = u$, and its values lie in an open half-plane $H$ through $0$. From $(g(u) - g(v))(g(u) + g(v)) = u - v$ and $g(u) + g(v) \ne 0$ we get $g'(v) = 1/(2g(v))$.
3. Two pieces. The preimages of $z \in D$ are $G_0(z) = g(z - c)$ and $G_1(z) = -g(z - c)$. So $f^{-1}(D) = V_0 \cup V_1$ with $V_i = G_i(D)$, and $V_0 \subseteq H$, $V_1 \subseteq -H$ are disjoint. By step 1 both lie in $D$.
4. Contraction. On $D$ we have $|G_i'(z)| = 1/(2\sqrt{|z - c|}) \le \kappa = 1/(2\sqrt{|c| - r}) = 1/\sqrt2$. The derivative of $G_i$, as a map of the plane, is multiplication by $G_i'(z)$, of norm $|G_i'(z)|$. Since $D$ is convex, the mean value inequality (@thm:bder-mean-value) gives $|G_i(z) - G_i(w)| \le \kappa |z - w|$ on $D$.
5. Coding. For a word $w = w_0 \cdots w_{n-1}$ let $V_w = G_{w_0} \circ \cdots \circ G_{w_{n-1}}(D)$, the set of $z \in D$ with $f^j(z) \in V_{w_j}$ for $j < n$. It is compact, not empty, and of diameter at most $2r\kappa^n$. For $s \in \Sigma_2$ the sets $V_{s_0 \cdots s_{n-1}}$ are nested, so by @cor:cpt-nested-compact they meet in exactly one point $h(s)$, and its orbit stays in $D$, so $h(s) \in K_c$.
6. The conjugacy. If $z \in K_c$, then each $f^j(z)$ lies in $K_c \subseteq f^{-1}(D) = V_0 \cup V_1$, in exactly one of the two. Its itinerary $s$ has $h(s) = z$, and no other sequence works, so $h$ is a bijection. If $s$ and $t$ agree in their first $n$ terms, then $|h(s) - h(t)| \le 2r\kappa^n$, so $h$ is continuous. As $\Sigma_2$ is compact, $h$ is a homeomorphism. Since $f \circ G_{s_0}$ is the identity, $f(V_{s_0 \cdots s_n}) = V_{s_1 \cdots s_n}$, which gives $f(h(s)) = h(\sigma(s))$.
7. No interior. By @prop:symb-cantor, $\Sigma_2$ and hence $K_c$ is homeomorphic to the Cantor set. A disc is connected, so it does not lie in $K_c$. So $K_c$ has no interior, and $J_c = K_c$.
:::

The proof is the one for the logistic map beyond $4$ in @thm:symb-logistic, in complex form. There the two pieces were intervals and the contraction came from $|f'| > 1$. Here they are the two parts of $f^{-1}(D)$, and the contraction comes from $|G_i'| = 1/(2|G_i|)$, small because $V_0$ and $V_1$ are far from $0$. For real $c \le -(3 + \sqrt6)/2$ the Cantor set lies on the line. Let $\beta = \frac12 + \sqrt{\frac14 - c}$, so $\beta^2 = \beta - c$. The bound on $|c|$ is the same as $\beta \le r$, so the interval $I = [-\beta, \beta]$ lies in $D$. For $x \in I$ we get $0 < x - c \le \beta^2$, so $G_0(x) = \sqrt{x - c}$ and $G_1(x) = -\sqrt{x - c}$ lie in $I$. Hence for each $s \in \Sigma_2$ the sets $V_{s_0 \cdots s_{n-1}} \cap I$ are compact, nested and not empty, and their common point $h(s)$ lies in $I$. So $K_c \subseteq I$. By @eq:jul-logistic-parameter, $c < -2$ corresponds to $\mu > 4$, and $K_c$ is the Cantor set $\Lambda$ of @thm:symb-logistic in other coordinates. The same holds for every real $c < -2$ [@milnor2006].

@fig:jul-cantor shows the first three levels of the construction for $c = -1.5 + 2i$, with $|c| = 2.5$. This $c$ is in the range of @exr:jul-cantor-extend, where $r = 2.2$ and $\kappa = 0.9129$.

::: figure fig:jul-cantor {fig=n10-jul-cantor panels=1 width=0.8}
$K_c$ for $c = -1.5 + 2i$. The circle bounds $D_r$ with $r = 2.2$. Inside it lie the two pieces $V_0$ and $V_1$ of $f^{-1}(D_r)$, the $4$ pieces of $f^{-2}(D_r)$ and the $8$ of $f^{-3}(D_r)$, darker by level. Dots: $300$ points of $K_c$ by inverse iteration.
:::

The fourth set of @fig:jul-opening, for $c = -0.8 + 0.4i$, lies at the other end of the range. Here $|c| = 0.8944$, far below the bounds of the proof above, so only @thm:jul-dichotomy tells us that $K_c$ is a Cantor set. The orbit of $0$ first leaves $D_2$ at step $7$. So $c = f(0)$ lies in $W_5$ but not in $W_6$, and $W_7$ is the first of the regions to fall into two pieces. For the $c$ of @fig:jul-escape the first split comes only at step $33$, and the pieces then lie too close to separate on a grid.

## What is known about M

The dichotomy turns $M$ into the set of $c$ with $J_c$ connected. Mandelbrot drew it in 1980, by computer, as a set of $\lambda$ for the map $z \mapsto \lambda z(1 - z)$ [@mandelbrot1980]. Brooks and Matelski had drawn it in 1978, in a study of groups of Möbius maps, published in 1981 [@brooks1981]. The printouts of the time showed specks that seemed apart from the main body. Douady and Hubbard proved that $M$ is connected, so the islands are joined to the body by threads too thin to draw [@douady1982; @douady1984]. Shishikura proved that $\partial M$ has Hausdorff dimension $2$, as large as a subset of the plane allows [@shishikura1998]. Whether $M$ is locally connected is still open. A positive answer would describe $M$ completely by the combinatorics of its parts.

::: check chk:jul-dichotomy
1. Is $K_c$ connected for $c = i$? For $c = 3i$?
2. In the proof, why is $V_0 \cap V_1$ empty?
3. Which point of $K_c$ corresponds to the constant sequence $(0, 0, \ldots)$?
:::
