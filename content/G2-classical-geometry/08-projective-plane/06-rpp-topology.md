---
title: The topology of the real projective plane
---

The real projective plane $\mathbb{RP}^2$ is a surface, and its shape differs from that of the plane. In this section we describe it by pictures and paths. A course in topology makes the gluing precise with the quotient topology.

## A disc with glued edges

Each line through $0$ in $\mathbb{R}^3$ meets the unit sphere $S^2$ in two opposite points $v$ and $-v$. So a point of $\mathbb{RP}^2$ is a pair of antipodal points of $S^2$, and $\mathbb{RP}^2$ is the sphere with each point glued to its antipode. A path in $\mathbb{RP}^2$ is a path in the sphere, read up to this gluing.

Each pair $\{ v, -v \}$ has a point in the closed upper half $z \ge 0$ of the sphere. It has one point there if $z \ne 0$ and two points on the equator if $z = 0$. Project the closed upper half straight down onto the disc $x^2 + y^2 \le 1$. Then $\mathbb{RP}^2$ is the closed disc in which each boundary point $P$ is glued to the opposite boundary point $P'$, as in @fig:rpp-disc-model.

::: figure fig:rpp-disc-model {fig=g2-rpp-disc-model width=0.5}
$\mathbb{RP}^2$ as a disc with opposite boundary points glued. The shaded band along a diameter has its two ends glued with a half turn, as the arrows show, so it is a Möbius band. The half ellipse, in colour, joins two glued points $P$ and $P'$ and is a closed line of $\mathbb{RP}^2$.
:::

In this picture the line $z = 0$ is the boundary circle, in which opposite points are glued. A line through the centre of the disc is a diameter whose two ends are glued. Each other line is half of an ellipse that touches the boundary at two opposite points. Each line is a closed loop, and two of them cross exactly once.

## A line does not separate

In $\mathbb{R}^2$ a line cuts the plane into two sides. In $\mathbb{RP}^2$ it does not.

::: proposition prop:rpp-line-not-separating (A line does not separate the projective plane)
Let $\ell$ be a line of $\mathbb{RP}^2$. Any two points not on $\ell$ are joined by a path in $\mathbb{RP}^2$ that does not meet $\ell$.
:::

::: proof
The line $\ell$ is a plane through $0$ in $\mathbb{R}^3$. A rotation of $\mathbb{R}^3$ maps it to the plane $z = 0$, and a rotation maps the sphere to itself and antipodal pairs to antipodal pairs. So we may assume that $\ell$ is the line $z = 0$. Its complement is the affine chart of @def:rpp-affine-chart, the points $[x : y : 1]$. Two such points $[x_0 : y_0 : 1]$ and $[x_1 : y_1 : 1]$ are joined by the path
$$t \mapsto [(1 - t)x_0 + tx_1 : (1 - t)y_0 + ty_1 : 1], \qquad 0 \le t \le 1,$$
whose points all have the last coordinate $1$. On the sphere this is a path in the open upper half.
:::

Two lines do separate $\mathbb{RP}^2$. For the lines $z = 0$ and $x = 0$, the complement is the set of points $[x : y : 1]$ with $x \ne 0$, which falls into two half-planes. A path between them in the chart must cross $x = 0$, and a path that leaves the chart meets $z = 0$.

## The Möbius band

Take the band $|y| \le \frac{1}{2}$ in the disc, around the diameter $y = 0$. Its ends are two arcs of the boundary circle, and the gluing $(x, y) \mapsto (-x, -y)$ maps one end onto the other with a half turn. A strip whose ends are glued with a half turn is a Möbius band. August Ferdinand Möbius described this surface with one side in 1865 [@mobius1865].

So each line of $\mathbb{RP}^2$ has a neighbourhood that is a Möbius band. Walk once along the line $y = 0$ with a small arrow pointing to the side $y > 0$. When you come back, the arrow points to the side $y < 0$. So the line has only one side, which explains @prop:rpp-line-not-separating again. A surface that holds a Möbius band is not orientable, so $\mathbb{RP}^2$ is not orientable. The rest of the disc is the two caps $|y| \ge \frac{1}{2}$, and the gluing joins them along their boundary arcs into one disc. So $\mathbb{RP}^2$ is a Möbius band and a disc glued along their boundary circles.

## A conic and its inside

The conic $x^2 + y^2 = z^2$ is the unit circle in the chart $z \ne 0$. It misses the line $z = 0$. Its inside, the points with $x^2 + y^2 < z^2$, is an open disc of the chart. Its outside, the points with $x^2 + y^2 > z^2$, holds the whole line $z = 0$, and it is a Möbius band. So a conic does separate $\mathbb{RP}^2$, but its two sides have different shapes. Chapter 9 shows that all nondegenerate real conics with a point look alike in $\mathbb{RP}^2$, so each of them has a disc inside and a Möbius band outside. The hyperbola and the parabola of the plane are such conics that meet the line at infinity.

::: check chk:rpp-topology
1. In the disc model, which point is glued to the boundary point $(\frac{3}{5}, \frac{4}{5})$?
2. Does the line $y = 0$ separate the complement of the line $z = 0$ in $\mathbb{RP}^2$? Does it separate $\mathbb{RP}^2$?
3. Is the point $[3 : 4 : 1]$ inside or outside the conic $x^2 + y^2 = z^2$? Is $[1 : 0 : 0]$?
:::
