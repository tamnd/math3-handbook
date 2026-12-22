---
title: Two equations in space
---

## How many equations does a curve need?

One nonconstant polynomial in $x, y, z$ has a surface as its zero set. A curve needs more. The $z$-axis is the zero set of $x$ and $y$, so two equations are enough for a line. Are two equations always enough for a curve, and do two equations always give a curve?

The second question has the answer no, for a reason that we can see.

::: example ex:vdim-plane-line (A plane that survives two equations)
Let $X = V(xz, yz) \subseteq \mathbb{A}^3$. By @ex:avar-plane-line its components are the plane $z = 0$ and the line $x = y = 0$. The polynomials $xz$ and $yz$ have the common factor $z$, and this factor gives the plane. The other factors $x$ and $y$ have no common factor, and they give the line.

Now cut in two steps. The surface $V(xz)$ consists of the planes $x = 0$ and $z = 0$. On the plane $x = 0$ the function $yz$ is not $0$, and it cuts this plane in the two lines $y = 0$ and $z = 0$. On the plane $z = 0$ the function $yz$ is $0$ everywhere, so it cuts nothing away.
:::

The example shows the rule that we will prove. An equation on an *irreducible* variety has two possibilities. Either it holds on the whole variety, or each component of its zero set has dimension one less. In the second case the zero set can also be empty. On a reducible variety each component decides for itself. So dimensions must be counted on components.

This also bounds the number of equations from below. Suppose that a curve in $\mathbb{A}^3$ is the zero set of $m$ polynomials. Each step lowers the dimension of a component by at most one, so $m \ge 2$. The next question is whether $m = 2$ is enough.

## A curve with three quadrics

Chapter 2 studied the twisted cubic in $\mathbb{P}^3$ (@def:pvar-twisted-cubic), the set of the points $[s^3 : s^2t : st^2 : t^3]$. In the coordinates $x, y, z, w$ it is the common zero set of three quadrics (@prop:pvar-twisted-cubic):
$$ xz - y^2 , \qquad xw - yz , \qquad yw - z^2 . $$ {#eq:vdim-three-quadrics}
Any two of them have a common line that is not on the curve (@prop:pvar-two-quadrics). So if we take the equations from this list, we need all three.

But nobody forces us to take quadrics from this list. In @sec:vdim-computing we replace two of the quadrics by one cubic, and then two equations define the curve. So "how many equations does the curve need" and "how many polynomials generate its ideal" are two questions, with the answers $2$ and $3$.

## What should a dimension do?

Before we define the dimension of a variety, let us collect what we want from it.

- A point has dimension $0$, and $\mathbb{A}^n$ and $\mathbb{P}^n$ have dimension $n$.
- For a linear subspace it is the dimension of linear algebra.
- A nonempty open part of an irreducible variety has the same dimension as the whole variety.
- The dimension of a product is the sum of the dimensions.
- A map with finite fibres does not raise the dimension.

The first wish excludes the number of points: over an infinite field a line and a plane have equally many points. The last wish shows that sets are not enough. A bijection between a line and a plane exists as a map of sets, but it is not a morphism. A dimension must use the functions or the topology of the variety. We begin with the topology.

::: check chk:vdim-opening
1. Find the components of $V(xz, yz, z^2 - z) \subseteq \mathbb{A}^3$. Which dimensions do you expect?
2. Find two polynomials in $k[x, y, z]$ whose common zero set is empty, and two without a common factor whose common zero set contains three different lines.
3. Which points of the line $x = y = 0$ in $\mathbb{P}^3$ lie on the twisted cubic, and which of the three quadrics vanish on this line?
:::
