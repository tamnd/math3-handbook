---
title: Self-similar sets
---

Recall from N3 an iterated function system: contractions $f_1, \dots, f_q$ of a complete metric space (@def:cmap-ifs). By @thm:cmap-hutchinson there is exactly one nonempty compact set $F$ with $F = f_1(F) \cup \dots \cup f_q(F)$, the attractor (@def:cmap-attractor). In this section each $f_i$ is a similarity of $\mathbb{R}^n$ with ratio $r_i \in (0, 1)$. Then $F$ is a union of $q$ copies of itself, scaled by $r_1, \dots, r_q$, and we call it self-similar. The Cantor set comes from $x/3$ and $x/3 + \frac23$. @fig:haus-sierpinski shows the Sierpiński triangle, from three maps of ratio $\frac12$.

::: figure fig:haus-sierpinski {fig=n6-haus-sierpinski width=0.8}
Left: the triangle $T$ with corners $(0, 0)$, $(1, 0)$ and $(\frac12, \frac{\sqrt3}{2})$, and its images under $f_1(x) = x/2$, $f_2(x) = x/2 + (\frac12, 0)$ and $f_3(x) = x/2 + (\frac14, \frac{\sqrt3}{4})$. They meet only at corners. Right: the stage $5$, the $3^5 = 243$ images of $T$ under all compositions of five maps.
:::

Suppose that the copies $f_i(F)$ overlap in sets of $\mathcal{H}^s$-measure $0$ and that $0 < \mathcal{H}^s(F) < \infty$. Then @prop:haus-scaling gives $\mathcal{H}^s(F) = \sum_i r_i^s \mathcal{H}^s(F)$, so $\sum_i r_i^s = 1$. This suggests the next definition (@exr:haus-heuristic).

::: definition def:haus-similarity-dimension (Similarity dimension)
Let $r_1, \dots, r_q \in (0, 1)$ and $\varphi(s) = r_1^s + \dots + r_q^s$. The function $\varphi$ is continuous and strictly decreasing, with $\varphi(0) = q \ge 1$ and $\varphi(s) \to 0$ as $s \to \infty$. The one number $s \ge 0$ with $\varphi(s) = 1$ is the **similarity dimension** of the ratios.
:::

For $q$ equal ratios $r$, the equation $q r^s = 1$ gives $s = \log q/\log(1/r)$: $\log 2/\log 3 \approx 0.6309$ for the Cantor set and $\log 3/\log 2 \approx 1.5850$ for the Sierpiński triangle. For the ratios $\frac12$ and $\frac14$, put $u = 2^{-s}$. Then $u + u^2 = 1$, so $u = (\sqrt5 - 1)/2$ and $s = \log\frac{1 + \sqrt5}{2} / \log 2 \approx 0.6942$. @fig:haus-similarity draws $\varphi$ for these three cases.

::: figure fig:haus-similarity {fig=n6-haus-similarity width=0.8}
The function $\varphi(s) = \sum_i r_i^s$ for the ratios $(\frac13, \frac13)$, $(\frac12, \frac14)$ and $(\frac12, \frac12, \frac12)$. The dots mark the roots of $\varphi(s) = 1$, found by bisection: $0.6309$, $0.6942$ and $1.5850$.
:::

In general the root has no closed form, but bisection finds it, since $\varphi$ decreases.

::: algorithm alg:haus-similarity (Similarity dimension by bisection)
1. given ratios $r_1, \dots, r_q \in (0, 1)$ and a tolerance $\varepsilon > 0$
2. set $lo = 0$ and $hi = 1$
3. while $\varphi(hi) > 1$
4. | set $hi = 2 \, hi$
5. while $hi - lo > \varepsilon$
6. | set $mid = (lo + hi)/2$
7. | if $\varphi(mid) > 1$ set $lo = mid$, else set $hi = mid$
8. return $(lo + hi)/2$
:::

```go file=examples/N6/hausdorff/hausdorff.go region=bisect
lo, hi := 0.0, 1.0
for phi(hi) > 1 {
    hi *= 2
}
for hi-lo > tol {
    mid := (lo + hi) / 2
    if phi(mid) > 1 {
        lo = mid
    } else {
        hi = mid
    }
}
return (lo + hi) / 2
```

Here `phi` is $\varphi$. The Go tests check the roots for the sets of this chapter against their closed forms, to $10^{-12}$.

## The mass distribution principle

Upper bounds for $\mathcal{H}^s$ come from one good cover. A lower bound must hold for every cover, and a measure gives it by the **mass distribution principle**.

::: theorem thm:haus-mass-distribution (Mass distribution principle)
Let $E$ be a Borel set in a metric space $X$, and let $\mu$ be a measure on the Borel sets of $X$ with $\mu(E) > 0$. Let $s \ge 0$, $b > 0$ and $\varepsilon > 0$, and suppose that $\mu(U) \le b \, (\operatorname{diam} U)^s$ for every closed set $U$ with $\operatorname{diam} U \le \varepsilon$. Then $\mathcal{H}^s(E) \ge \mu(E)/b$, so $\dim_H E \ge s$.
:::

::: proof
Let $\delta \le \varepsilon$, and let $\{U_j\}$ be a δ-cover of $E$ by closed sets. Then $\mu(E) \le \sum_j \mu(U_j) \le b \sum_j (\operatorname{diam} U_j)^s$. By @thm:haus-properties (3), $\mathcal{H}^s_\delta(E) \ge \mu(E)/b$. Let $\delta \to 0$.
:::

For the Cantor set, the measure is the Cantor measure $\mu_c$ of Chapter 3, with $\mu_c(C) = 1$ (@prop:omeas-cantor-measure). The Cantor function rises by $2^{-k}$ on each interval of $C_k$, so each has the mass $2^{-k}$. @fig:haus-mass shows that a short interval never holds much of this mass.

::: figure fig:haus-mass {fig=n6-haus-mass width=0.95}
Left: the Cantor function $c$, an interval $U = [0.6, 0.8]$ and its mass $\mu_c(U) = c(0.8) - c(0.6) = \frac34 - \frac12 = \frac14$. Right: the largest mass $\mu_c([x, x + h])$ of an interval of length $h$, on logarithmic axes. The dots lie below the line $h^{\,s}$, and the larger dots, at $h = 3^{-k}$, lie on it. The proof of @prop:haus-cantor uses the weaker bound $2 h^{\,s}$ (dashed).
:::

::: proposition prop:haus-cantor
Let $s = \log 2/\log 3$. Then $\frac12 \le \mathcal{H}^s(C) \le 1$, so $\dim_H C = \log 2/\log 3$.
:::

::: proof
The cover by $C_k$ gives $\mathcal{H}^s_{3^{-k}}(C) \le 2^k 3^{-ks} = 1$, so $\mathcal{H}^s(C) \le 1$. For the lower bound, let $U$ be closed with $0 < \operatorname{diam} U < 1$. Take $k \ge 0$ with $3^{-k-1} \le \operatorname{diam} U < 3^{-k}$. The gaps between the intervals of $C_k$ have length at least $3^{-k}$, so $U$ meets at most one interval of $C_k$, as in @fig:haus-cantor-covers. Since $\mu_c$ gives $\mathbb{R} \setminus C_k$ the measure $0$,
$$ \mu_c(U) \le 2^{-k} = 3^{-ks} = 2 \, (3^{-k-1})^s \le 2 \, (\operatorname{diam} U)^s . $$
A point has $\mu_c$-measure $0$. So @thm:haus-mass-distribution with $b = 2$ and $\varepsilon = \frac12$ gives $\mathcal{H}^s(C) \ge \frac12$.
:::

::: figure fig:haus-cantor-covers {fig=n6-haus-cantor-covers width=0.95}
The stages $C_0, \dots, C_4$: $C_k$ has $2^k$ intervals of length $3^{-k}$, and $2^k (3^{-k})^s = 1$. The strip $U = [0.62, 0.69]$ has $3^{-3} \le \operatorname{diam} U < 3^{-2}$, so it meets only one interval of $C_2$, here $[\frac69, \frac79]$.
:::

In fact $\mathcal{H}^s(C) = 1$, which @exr:haus-hausdorff proves.

## The open set condition

The heuristic above needs copies that do not overlap much. The similarities $f_1, \dots, f_q$ satisfy the **open set condition** if there is a nonempty bounded open set $V$ with $f_i(V) \subseteq V$ for each $i$ and $f_i(V) \cap f_j(V) = \varnothing$ for $i \ne j$. For the Cantor set take $V = (0, 1)$, and for the Sierpiński triangle the open triangle inside $T$. @fig:haus-koch shows the Koch curve, from four maps of ratio $\frac13$, with a triangle $V$.

::: figure fig:haus-koch {fig=n6-haus-koch width=0.95}
The stages $0$, $1$, $2$ and $4$ of the Koch curve, the attractor of $f_1(z) = z/3$, $f_2(z) = e^{i\pi/3} z/3 + \frac13$, $f_3(z) = e^{-i\pi/3} z/3 + \frac12 + \frac{\sqrt3}{6} i$ and $f_4(z) = z/3 + \frac23$ in complex notation. Stage $k$ has $4^k$ segments and length $(4/3)^k$. The open triangle $V$ with corners $0$, $1$ and $\frac12 + \frac{\sqrt3}{6} i$ is shaded, and in stage $1$ so are its four images. They lie in $V$ and do not overlap.
:::

::: theorem thm:haus-self-similar (Dimension of self-similar sets)
Let $f_1, \dots, f_q$ be similarities of $\mathbb{R}^n$ with ratios $r_i \in (0, 1)$, let $F$ be their attractor, and let $s$ be the similarity dimension of the ratios.

1. $\mathcal{H}^s(F) \le (\operatorname{diam} F)^s < \infty$, so $\dim_H F \le s$.
2. If the open set condition holds, then $\mathcal{H}^s(F) > 0$, so $\dim_H F = s$.
:::

::: proof
(1) For a word $w = i_1 \dots i_k$ let $f_w = f_{i_1} \circ \dots \circ f_{i_k}$, a similarity of ratio $r_w = r_{i_1} \cdots r_{i_k}$. Using $F = \bigcup_i f_i(F)$ $k$ times, $F$ is the union of the sets $f_w(F)$ over the $q^k$ words of length $k$. Each has diameter $r_w \operatorname{diam} F \le \delta_k = (\max_i r_i)^k \operatorname{diam} F$, and $\sum_w r_w^s = (\sum_i r_i^s)^k = 1$. So $\mathcal{H}^s_{\delta_k}(F) \le \sum_w (r_w \operatorname{diam} F)^s = (\operatorname{diam} F)^s$. Let $k \to \infty$.

(2) We state this part without proof. Moran proved it for sets built from similar pieces [@moran1946], and Hutchinson for attractors with the open set condition [@hutchinson1981]. The proof applies @thm:haus-mass-distribution to the natural measure on $F$, which gives each $f_w(F)$ the mass $r_w^s$ [@falconer2014, Chapter 9].
:::

So the Sierpiński triangle has dimension $\log 3/\log 2 \approx 1.5850$ and the Koch curve $\log 4/\log 3 \approx 1.2619$. Without the open set condition, part (2) can fail (@exr:haus-hutchinson).

::: check chk:haus-self-similar
1. Find the similarity dimension of five maps of ratio $\frac13$.
2. In the proof of @prop:haus-cantor, which $k$ belongs to $U = [0.62, 0.69]$, and what bound does it give for $\mu_c(U)$?
3. Why does the open set condition hold for $x/2$ and $x/2 + \frac12$ on $\mathbb{R}$, and what is the attractor?
:::
