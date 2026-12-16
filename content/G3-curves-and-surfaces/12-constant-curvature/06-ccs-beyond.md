---
title: Beyond Hilbert's theorem
---

Hilbert's theorem leaves two questions. What if the curvature is negative but not constant, and what if the surface is less smooth? This section states the answers of Efimov and of Nash and Kuiper, and names a recent result on the data that fix a compact surface.

## Efimov's theorem

The catenoid and the helicoid are complete, since they are closed subsets of $\mathbb{R}^3$, and they have $K < 0$ at each point. On the catenoid $\big( \cosh v\cos u, \ \cosh v\sin u, \ v \big)$ the curvature is $K = -1/\cosh^4 v$, which tends to $0$ far from the waist. Efimov proved in 1964 that this is necessary [@efimov1964].

::: theorem thm:ccs-efimov (Efimov)
There is no complete regular surface in $\mathbb{R}^3$ with $K \le -\delta$ at each point, for a constant $\delta > 0$.
:::

The proof is long, and it does not use the sine-Gordon equation, which needs constant curvature. It works for surfaces of class $C^2$. So a complete surface with negative curvature must have $\inf K = 0$ or must fail to be a regular surface somewhere.

## Isometric embeddings

The hyperbolic plane exists as an abstract surface, and Hilbert's theorem says that it does not exist as a regular surface in space. The question behind both theorems is when an abstract surface fits into space.

Let $S$ be an abstract surface. An **isometric embedding of a surface** $S$ in $\mathbb{R}^3$ is a map $\mathbf{f} \colon S \to \mathbb{R}^3$ of class $C^1$ that is one to one and a homeomorphism onto its image, and whose differential keeps the first fundamental form. So $\langle d\mathbf{f}_q\mathbf{a}, d\mathbf{f}_q\mathbf{b} \rangle = \langle \mathbf{a}, \mathbf{b} \rangle_q$ for all tangent vectors $\mathbf{a}$ and $\mathbf{b}$ at each point $q$. Then $\mathbf{f}$ keeps the lengths of all curves. A map is [short]{.idx} when it does not make any curve longer. The theorems of Hilbert and Efimov concern maps of class $C^2$, which have a second fundamental form and a Gauss curvature. For maps of class $C^1$ the answer is different.

::: theorem thm:ccs-nash-kuiper (Nash and Kuiper)
Let $S$ be a compact abstract surface, and let $\mathbf{f}_0 \colon S \to \mathbb{R}^3$ be a smooth short embedding. Then for each $\varepsilon > 0$ there is an isometric embedding $\mathbf{f} \colon S \to \mathbb{R}^3$ of class $C^1$ with $\lVert \mathbf{f} - \mathbf{f}_0 \rVert < \varepsilon$ at each point.
:::

Nash proved this in 1954 with two more dimensions of space [@nash1954], and Kuiper brought it down to $\mathbb{R}^3$ in 1955 [@kuiper1955]. Each surface can be made short by a homothety with a small factor. So the unit sphere has $C^1$ isometric embeddings into a ball of radius $0.01$, and the flat torus, the square $[0, 1]^2$ with opposite sides glued and $E = G = 1$, $F = 0$, has a $C^1$ isometric embedding into space. It has no $C^2$ isometric embedding, since by @thm:gcv-compact-elliptic each compact surface of class $C^2$ in space has a point with $K > 0$. The same method gives $C^1$ maps of the hyperbolic plane into space that keep its first fundamental form.

The method adds length in small waves, called corrugations. In one dimension it works as in @fig:ccs-beyond. A circle of radius $r < 1$ is short for the circle of length $2\pi$. Add $N$ waves in the normal direction, with the amplitude chosen so that the length becomes $2\pi$. As $N$ grows the waves become smaller, the curves converge uniformly to the circle of radius $r$, and their lengths stay $2\pi$. On a surface, one wave adds length in one direction only. Nash and Kuiper add waves in three directions in turn, with frequencies that grow from step to step, and they show that the limit has a continuous tangent plane but no curvature.

::: figure fig:ccs-beyond {fig=g3-ccs-beyond width=0.9}
The circle of radius $r = 0.7$ (dashed), and two corrugated curves of length $2\pi$ near it, with $N = 12$ and $N = 40$ waves. The second is closer to the circle and has the same length.
:::

In 2012 Borrelli, Jabrane, Lazarus and Thibert computed such an embedding of the flat torus and drew it [@borrelli2012]. Their surface has corrugations on several scales, each much finer than the last, and its normal turns in a pattern that repeats from scale to scale, close to a fractal. The pictures show a torus covered with waves inside waves.

## Bonnet pairs

Bonnet's theorem (@thm:egr-bonnet) says that the six functions $E$, $F$, $G$, $e$, $f$, $g$ fix a surface up to a rigid motion. Fewer data are not enough in general. A [Bonnet pair]{.idx} is a pair of surfaces that are isometric, with the same mean curvature at corresponding points, and that are not congruent. Bonnet found local examples in 1867. For a long time nobody knew whether a compact Bonnet pair exists. In 2025 Bobenko, Hoffmann and Sageman-Furnas built two tori in space that form one [@bobenko2025]. Their tori meet themselves, and the question for embedded compact surfaces is still open.

## Where the hyperbolic plane lives

Since no complete surface with $K = -1$ lies in space, the hyperbolic plane is studied as an abstract surface. With @thm:ccs-minding, @thm:ccs-hopf-rinow and @thm:ccs-hadamard one can prove that each complete, simply connected surface with $K = -1$ is isometric to $\mathbb{H}$. Together with the sphere and the plane, it is one of the three models of constant curvature. There are other pictures of it, such as the disc of Poincaré, which is the image of $\mathbb{H}$ under a map of the half-plane onto the unit disc that keeps angles.

::: check chk:ccs-beyond
1. The helicoid has $K = -1/(1 + v^2)^2$ in the chart $(v\cos u, \ v\sin u, \ u)$. Why does Efimov's theorem not apply to it?
2. Why does the flat torus have no isometric embedding of class $C^2$ in space?
3. The corrugated curves of @fig:ccs-beyond converge uniformly to the circle of radius $r$. Do their lengths converge to the length of the circle?
:::
