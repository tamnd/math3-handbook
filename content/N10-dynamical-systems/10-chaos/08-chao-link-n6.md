---
title: Hausdorff dimension
---

## Hausdorff measure and dimension {#sec:chao-hausdorff link=N6}

The box-counting dimension covers a set by pieces of one size. Hausdorff's dimension, from N6, Chapter 13, lets the sizes vary, and it is the one that measure theory uses. For $s \ge 0$ and $\eta > 0$ let
$$ \mathcal{H}^s_\eta(X) = \inf \Bigl\{ \sum_i (\operatorname{diam} U_i)^s : X \subseteq \bigcup_i U_i , \ \operatorname{diam} U_i \le \eta \Bigr\} , $$
over countable covers, and let $\mathcal{H}^s(X) = \lim_{\eta \to 0} \mathcal{H}^s_\eta(X)$, the $s$-dimensional Hausdorff measure. As $s$ grows, $\mathcal{H}^s(X)$ jumps from $\infty$ to $0$ at one value, the Hausdorff dimension $\dim_H X$.

A cover by $N(\varepsilon)$ cubes of side $\varepsilon$ is one of the covers in the infimum, with the diameters $\sqrt d \, \varepsilon$. So $\mathcal{H}^s_\eta(X) \le N(\varepsilon) (\sqrt d\, \varepsilon)^s$, which tends to $0$ when $s > \dim_B X$, and
$$ \dim_H X \le \dim_B X $$
whenever the box-counting dimension exists. The inequality can be strict. A countable set has $\mathcal{H}^s = 0$ for every $s > 0$, so the set $\{ 0, 1, \frac12, \frac13, \ldots \}$ has the Hausdorff dimension $0$ and the box-counting dimension $\frac12$. For the attractor of similarities with disjoint images, such as the Cantor set, the two agree: $\dim_H C = \log 2 / \log 3$. The proof of the lower bound needs a mass distribution on $C$, which N6 supplies.

The horseshoe of Chapter 9 is a product of two Cantor sets, one along the stable and one along the unstable direction. When the horseshoe map is affine on its two strips, each is built from two pieces with a fixed ratio, $r$ along one direction and $q$ along the other. Then both dimensions of the invariant set equal
$$ \frac{\log 2}{\log(1/r)} + \frac{\log 2}{\log(1/q)} , $$
which is less than $2$ when $r, q < \frac12$. For a horseshoe that is not affine, the rates vary from point to point, and the dimension is the root of an equation that averages them, which needs the measures of N6.
