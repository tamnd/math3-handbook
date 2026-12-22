---
title: Pictures of modules
---

Let $\mathfrak{g} = \mathfrak{sl}_3$. A weight is a linear function on $H$, and $\dim H = 2$. So we can draw the weights of a module as points of a plane. The three functions $\varepsilon_1, \varepsilon_2, \varepsilon_3$ have the sum $0$ on $H$. We draw them at equal lengths with angles of $120$ degrees, as in @ex:rtsp-hexagon.

## Two triangles

On $\mathbb{C}^3$ the vector $e_i$ has the weight $\varepsilon_i$, since $he_i = h_ie_i$ for $h = \operatorname{diag}(h_1, h_2, h_3)$. The weights are the corners of a triangle, on the left in @fig:hwm-opening.

The dual module has the action $(xf)(v) = -f(xv)$ (@prop:lalg-new-modules). Let $e_1^*, e_2^*, e_3^*$ be the dual basis. Then $he_i^* = -h_ie_i^*$, and the weights are $-\varepsilon_1, -\varepsilon_2, -\varepsilon_3$. They are the corners of the opposite triangle. Isomorphic modules have the same weights, so the two modules are not isomorphic.

A root vector moves the points. If $v$ has the weight $\mu$, then $E_{ij}v$ is $0$ or has the weight $\mu + \varepsilon_i - \varepsilon_j$. So a picture is not an arbitrary set of points. The steps between its points are roots.

## A hexagon with a center

The adjoint module has the six roots as weights, with multiplicity $1$. The seventh weight is $0$, and its weight space is $H$, of dimension $2$ (@fig:hwm-adjoint-sl3). The multiplicities have the sum $6 + 2 = 8 = \dim \mathfrak{sl}_3$.

::: figure fig:hwm-adjoint-sl3 {fig=a9-hwm-adjoint-sl3 width=0.8}
The weights of the adjoint module of $\mathfrak{sl}_3$. Each corner of the hexagon has multiplicity $1$, and the center has multiplicity $2$. The arrows subtract the simple roots $\alpha_1$ and $\alpha_2$, first from the highest weight $\alpha_1 + \alpha_2$.
:::

## Six points on a triangle

The [[symmetric-power|symmetric square]] $S^2\mathbb{C}^3$ has the basis of the six products $e_ie_j$ with $i \leq j$ (@thm:wedge-symmetric-basis). An element $x$ acts by $x(vw) = (xv)w + v(xw)$. So $e_ie_j$ has the weight $\varepsilon_i + \varepsilon_j$. These are the three points $2\varepsilon_i$ and the three points
$$ \varepsilon_1 + \varepsilon_2 = -\varepsilon_3, \qquad \varepsilon_1 + \varepsilon_3 = -\varepsilon_2, \qquad \varepsilon_2 + \varepsilon_3 = -\varepsilon_1 . $$
The first three are the corners of a triangle that is twice as large as the one of $\mathbb{C}^3$. The others are the midpoints of its sides (@fig:hwm-sym2). All six multiplicities are $1$.

::: figure fig:hwm-sym2 {fig=a9-hwm-sym2 width=0.7}
The six weights of $S^2\mathbb{C}^3$, each with its basis vector. They are the corners and the midpoints of the sides of a triangle. The three midpoints are also the weights of the dual of $\mathbb{C}^3$.
:::

The midpoints of this picture are the picture of $(\mathbb{C}^3)^*$. This does not make $(\mathbb{C}^3)^*$ a submodule. For example $E_{12}(e_1e_2) = e_1^2$, so the span of the three middle vectors is not a submodule.

## One corner in each picture

In each picture look for a weight vector that $E_{12}$, $E_{23}$ and $E_{13}$ kill.

| module | dimension | vector | weight |
|---|---|---|---|
| $\mathbb{C}^3$ | $3$ | $e_1$ | $\varepsilon_1$ |
| $(\mathbb{C}^3)^*$ | $3$ | $e_3^*$ | $-\varepsilon_3$ |
| adjoint | $8$ | $E_{13}$ | $\varepsilon_1 - \varepsilon_3$ |
| $S^2\mathbb{C}^3$ | $6$ | $e_1^2$ | $2\varepsilon_1$ |

For the second row, $(E_{ij}e_3^*)(v) = -e_3^*(E_{ij}v)$, and $E_{ij}v$ has a third coordinate only for $i = 3$. In each module this vector is unique up to a factor. All the other weights come from its weight by subtracting $\alpha_1 = \varepsilon_1 - \varepsilon_2$ and $\alpha_2 = \varepsilon_2 - \varepsilon_3$ some number of times. For $\mathbb{C}^3$ they are $\varepsilon_1$, $\varepsilon_1 - \alpha_1$ and $\varepsilon_1 - \alpha_1 - \alpha_2$.

A direct sum puts two pictures on top of each other, so we ask about irreducible modules. By Weyl's theorem (@thm:ssla-weyl) they are the building blocks of all modules of finite dimension. The table suggests two questions.

- What fixes a picture? Does the weight in the last column determine the irreducible module, with all its weights and multiplicities?
- Which pictures occur? Which $\lambda \in H^*$ can stand in the last column?

For $\mathfrak{sl}_2$ Chapter 2 gave the answers. The weight in the last column is an integer $m \geq 0$, each $m$ occurs, and $m$ determines the module $V(m)$. For the general case we need more room. If we allow modules of infinite dimension, then every $\lambda \in H^*$ occurs.

::: check chk:hwm-opening
1. Find the weights of the tensor product $\mathbb{C}^3 \otimes (\mathbb{C}^3)^*$ with their multiplicities. Compare them with the adjoint module.
2. Find the weights of $S^3\mathbb{C}^3$ and draw them. Which vector do $E_{12}$, $E_{23}$ and $E_{13}$ kill?
3. Show that every vector of $S^2\mathbb{C}^3$ that $E_{12}$ and $E_{23}$ kill is a multiple of $e_1^2$.
:::
