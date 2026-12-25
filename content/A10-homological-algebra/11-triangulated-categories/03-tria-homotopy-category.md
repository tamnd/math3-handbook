---
title: The homotopy category is triangulated
---

## The theorem

Let $\mathcal{A}$ be an additive category. In $\mathsf{K}(\mathcal{A})$ we call a triangle distinguished if it is isomorphic, in $\mathsf{K}(\mathcal{A})$, to a cone triangle
$$ A \xrightarrow{\ f\ } B \xrightarrow{\ \iota\ } \operatorname{cone}(f) \xrightarrow{\ \pi\ } A[1] $$
as in @eq:lexh-triangle.

::: theorem thm:tria-homotopy-category (The homotopy category)
With the shift of complexes and these distinguished triangles, $\mathsf{K}(\mathcal{A})$ is a triangulated category. The same holds for $\mathsf{K}^+(\mathcal{A})$, $\mathsf{K}^-(\mathcal{A})$ and $\mathsf{K}^b(\mathcal{A})$.
:::

::: proof
*TR1.* The class is closed under isomorphism, and each morphism has a cone triangle. By @ex:lexh-cones, $\operatorname{cone}(1_A)$ is contractible, so the cone triangle of $1_A$ is isomorphic to $A \xrightarrow{1} A \to 0 \to A[1]$.

*TR2.* If $(u, v, w)$ is isomorphic to a cone triangle, then $(v, w, -u[1])$ is isomorphic to its rotation, which is distinguished by @thm:lexh-rotation. Conversely, let $(v, w, -u[1])$ be distinguished. We turn it twice more, and $(-u[1], -v[1], -w[1])$ is distinguished. So there is an isomorphism $(a, b, c)$ from this triangle to a cone triangle $(g, \iota, \pi)$. Then $(a, b, -c)$ is an isomorphism from $(u[1], v[1], w[1])$ to $(-g, \iota, \pi)$. Shift it by $-1$. Since $\operatorname{cone}(g)[-1] = \operatorname{cone}(-g[-1])$, with the same $\iota$ and $\pi$, the triangle $(u, v, w)$ is isomorphic to the cone triangle of $-g[-1]$.

*TR3.* It suffices to treat two cone triangles, of $f\colon A \to B$ and $f'\colon A' \to B'$. Let $bf - f'a = ds + sd$ with $s^i\colon A^i \to B'^{i-1}$. Put
$$ c(x, y) = (ax,\ by + sx) . $$ {#eq:tria-fill}
Then $cd(x, y) - dc(x, y) = (0,\ bfx - sdx - f'ax - dsx) = 0$, so $c$ is a morphism of complexes. Also $c\iota = \iota' b$ and $\pi' c = a[1]\pi$.

*TR4.* We have used only TR1 to TR3 for @prop:tria-five. By its proof, the three triangles in @eq:tria-three are isomorphic to cone triangles, with the identity on the first two objects. So let $u\colon X \to Y$ and $v\colon Y \to Z$ be morphisms of complexes, with $P = \operatorname{cone}(u)$, $R = \operatorname{cone}(vu)$ and $Q = \operatorname{cone}(v)$. Put
$$ f(x, y) = (x,\ vy), \qquad g(x, z) = (ux,\ z) . $$ {#eq:tria-octahedron-maps}
Both commute with the differentials. The four equations of @eq:tria-octahedron hold for morphisms of complexes. The third map is $h = i[1]q\colon Q \to P[1]$, with $h(y, z) = (0, y)$.

We compare $(f, g, h)$ with the cone triangle $(f, \iota, \pi)$ of $f$. The complex $\operatorname{cone}(f)$ has the elements $(x', y', x, z)$, where $(x', y')$ comes from $P[1]$ and $(x, z)$ from $R$. Its differential is
$$ d(x', y', x, z) = \bigl(dx',\ -ux' - dy',\ x' - dx,\ vy' + vux + dz\bigr) . $$
Put
$$ \psi(x', y', x, z) = (y' + ux,\ z), \qquad \sigma(y, z) = (0, y, 0, z) . $$ {#eq:tria-octahedron-inverse}
Then $\psi$ and $\sigma$ are morphisms of complexes between $\operatorname{cone}(f)$ and $Q$. For $\psi$, both $\psi d$ and $d\psi$ give $(-dy' - udx,\ vy' + vux + dz)$. For $\sigma$, both $\sigma d$ and $d\sigma$ give $(0, -dy, 0, vy + dz)$. We have $\psi\sigma = 1$. With $H(x', y', x, z) = (x, 0, 0, 0)$ we get
$$ \begin{aligned} (dH + Hd)(x', y', x, z) &= (dx,\ -ux,\ x,\ 0) + (x' - dx,\ 0,\ 0,\ 0) \\ &= (x', -ux, x, 0) = (1 - \sigma\psi)(x', y', x, z) . \end{aligned} $$
So $\psi$ is a homotopy equivalence. Finally $\psi\iota = g$ and $\pi\sigma = h$. So $(1, 1, \psi)$ is an isomorphism from the cone triangle of $f$ to $(f, g, h)$ in $\mathsf{K}(\mathcal{A})$.

A cone of bounded complexes is bounded on the same side, so the proof holds for the three subcategories.
:::

::: lean thm:tria-homotopy-category
:::

The octahedron holds for complexes with strict equations. Only the last step needs a homotopy.

## Two examples

::: example ex:tria-octahedron (Multiplication by 2 and by 3)
Let $u = 2$ and $v = 3$ on $\mathbb{Z}$ in degree $0$. The third objects are the complexes $P_n = (\mathbb{Z} \xrightarrow{n} \mathbb{Z})$ in the degrees $-1$ and $0$, for $n = 2$, $3$ and $6$. By @eq:tria-octahedron-maps, with the component in degree $-1$ first,
$$ P_2 \xrightarrow{\ f = (1, 3)\ } P_6 \xrightarrow{\ g = (2, 1)\ } P_3 \xrightarrow{\ h\ } P_2[1] . $$
On $H^0$ this is $0 \to \mathbb{Z}/2 \xrightarrow{3} \mathbb{Z}/6 \to \mathbb{Z}/3 \to 0$. The map $h$ is $1$ from $P_3^{-1} = \mathbb{Z}$ to $P_2^0 = \mathbb{Z}$. A homotopy from $0$ to $h$ is a pair of integers with $h = 3s^0 - 2s^{-1}$, and $s^0 = s^{-1} = 1$ works. So $h = 0$ in $\mathsf{K}(\mathsf{Ab})$, and $P_6 \cong P_2 \oplus P_3$ by @prop:tria-mono-splits. This is $\mathbb{Z}/6 \cong \mathbb{Z}/2 \oplus \mathbb{Z}/3$.

For $u = v = 2$ the condition is $1 = 2s^0 - 2s^{-1}$, which has no solution. So $h \neq 0$, and $P_4$ is not $P_2 \oplus P_2$.
:::

::: example ex:tria-vector-spaces (Vector spaces, with the identity as shift)
Let $k$ be a field, let $\mathcal{T} = \mathsf{Vect}_k$, and let $X[1] = X$. Call $X \xrightarrow{u} Y \xrightarrow{v} Z \xrightarrow{w} X$ distinguished if it is exact at $Y$, at $Z$ and at $X$. This is a triangulated category.

To see it, take *periodic complexes*: spaces $C$ with one map $d\colon C \to C$ and $d^2 = 0$. The shift is $(C, -d)$, and the homotopies are $ds + sd$. No sign in the proof above depends on a degree, so the periodic complexes also give a triangulated category. Each $C$ is the sum of $H(C) = \ker d/\operatorname{im} d$ and a contractible complex. So $H$ is an equivalence to $\mathsf{Vect}_k$, and the shift becomes the identity. The cone of $u\colon X \to Y$ has the cohomology $\ker u \oplus \operatorname{coker} u$. The exact triangles on $u$ are the ones that are isomorphic to $X \to Y \to \operatorname{coker} u \oplus \ker u \to X$.
:::

The second example has no complexes in its objects. A triangulated category is a category with extra structure, and the structure does not remember where it comes from. The category of @exr:tria-no-model comes from no complexes at all.

## The three cones

::: algorithm alg:tria-octahedron (The fourth triangle)
Input: bounded complexes $X$, $Y$, $Z$ of vector spaces over $\mathbb{F}_p$, with the matrices of $u$ and $v$. Output: the triangle $(f, g, h)$, and the morphisms that compare it with the cone triangle of $f$.

1. Make $P$, $R$ and $Q$ with @alg:lexh-cone.
2. Write $f$, $g$ and $h$ in block matrices, from @eq:tria-octahedron-maps.
3. Make $\operatorname{cone}(f)$, and write $\psi$, $\sigma$ and $H$ in block matrices.
:::

```go file=examples/A10/tria/octahedron.go region=octahedron
    o.F = func(i int) Matrix { // (x, y) -> (x, vy)
        return blocks([]int{X(i + 1), Z(i)}, []int{X(i + 1), Y(i)},
            one(X(i+1)), nil,
            nil, v(i))
    }
    o.G = func(i int) Matrix { // (x, z) -> (ux, z)
        return blocks([]int{Y(i + 1), Z(i)}, []int{X(i + 1), Z(i)},
            u(i+1), nil,
            nil, one(Z(i)))
    }
    o.H = func(i int) Matrix { // (y, z) -> (0, y)
        return blocks([]int{X(i + 2), Y(i + 1)}, []int{Y(i + 1), Z(i)},
            nil, nil,
            one(Y(i+1)), nil)
    }
    o.C = lexh.Cone(o.P, o.R, o.F)
    o.Psi = func(i int) Matrix { // (x', y', x, z) -> (y' + ux, z)
        return blocks([]int{Y(i + 1), Z(i)}, []int{X(i + 2), Y(i + 1), X(i + 1), Z(i)},
            nil, one(Y(i+1)), u(i+1), nil,
            nil, nil, nil, one(Z(i)))
    }
```

The test takes $500$ random pairs $(u, v)$. It checks that all maps are morphisms of complexes, the equations @eq:tria-octahedron, and $1 - \sigma\psi = dH + Hd$.

::: check chk:tria-homotopy-category
1. In TR3 let $bf = f'a$ as morphisms of complexes. Which $c$ does the proof give for $s = 0$, and how do the other choices of $s$ change it?
2. Find $f$, $g$ and $h$ for $u = 1$ and an arbitrary $v$.
3. For which $m$ and $n$ in place of $2$ and $3$ is $h = 0$ in @ex:tria-octahedron?
:::
