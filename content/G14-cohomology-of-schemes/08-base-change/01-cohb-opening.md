---
title: A dimension that jumps
---

## Bundles on a line

Let $k$ be a field. For each $c \in k$ the class $c \cdot [x_0^{-1}x_1^{-1}]$ in $H^1(\mathbb{P}^1_k, \mathcal{O}(-2)) = k$ belongs to an extension
$$ 0 \to \mathcal{O}(-2) \to \mathcal{E}_c \to \mathcal{O} \to 0 $$ {#eq:cohb-extension}
of sheaves on $\mathbb{P}^1_k$ (@prop:shfc-ext-one). The sheaf $\mathcal{E}_c$ is locally free of rank $2$, and we get a family of bundles with the parameter $c$. How many sections has $\mathcal{E}_c$?

The groups $H^0(\mathcal{O}(-2))$ and $H^1(\mathcal{O})$ are $0$ (@thm:cpsp-cohomology). So the long exact sequence is
$$ 0 \to H^0(\mathcal{E}_c) \to k \xrightarrow{\ c\ } k \to H^1(\mathcal{E}_c) \to 0 , $$ {#eq:cohb-line-sequence}
because the connecting map sends $1$ to the class of the extension. For $c \neq 0$ it is an isomorphism, and $h^0(\mathcal{E}_c) = h^1(\mathcal{E}_c) = 0$. For $c = 0$ it is $0$, and $h^0(\mathcal{E}_0) = h^1(\mathcal{E}_0) = 1$. In fact $\mathcal{E}_0 = \mathcal{O}(-2) \oplus \mathcal{O}$. For $c \neq 0$ the only sum of two line bundles with degree $-2$ in total and without sections is $\mathcal{O}(-1) \oplus \mathcal{O}(-1)$, so this is $\mathcal{E}_c$ (@thm:cpsp-splitting). @fig:cohb-jump shows the two numbers.

::: figure fig:cohb-jump {fig=g14-cohb-jump width=0.8}
The numbers $h^0(\mathcal{E}_c)$ and $h^1(\mathcal{E}_c)$ along the line of the parameters $c$. Both are $0$ for $c \neq 0$, and both jump to $1$ at $c = 0$. The difference stays $0$.
:::

We note three things. Both numbers jump up at the special point, not down. They jump at the same point by the same amount, so $\chi(\mathcal{E}_c) = h^0 - h^1$ does not change. And the section of $\mathcal{E}_0$ does not extend: no small change of $c$ carries it along.

## Points on a cubic

The second family lives on one curve. Let $k$ be algebraically closed, $E \subset \mathbb{P}^2_k$ a smooth cubic and $O \in E$ a fixed point. For each point $P \in E$ we have the line bundle $\mathcal{O}_E(P - O)$. Its sections are the rational functions on $E$ that vanish at $O$ and have at most a simple pole at $P$. For $P = O$ the sheaf is $\mathcal{O}_E$, and its sections are the constants. For $P \neq O$ there is no such function except $0$: a function with exactly one simple pole gives an isomorphism $E \cong \mathbb{P}^1$ (@cor:cdiv-one-pole). But $h^1(\mathcal{O}_E) = 1$ (@prop:cpsp-hypersurface) and $h^1(\mathcal{O}_{\mathbb{P}^1}) = 0$. So
$$ h^0(E, \mathcal{O}_E(P - O)) = \begin{cases} 1 & \text{if } P = O , \\ 0 & \text{if } P \neq O . \end{cases} $$ {#eq:cohb-elliptic}
The two cases are in @fig:cohb-elliptic.

::: figure fig:cohb-elliptic {fig=g14-cohb-elliptic width=0.95}
Left: a smooth cubic with the fixed point $O$ and a moving point $P$. Right: the number $h^0(\mathcal{O}_E(P - O))$ as a function of $P \in E$. It is $1$ at one point of the curve and $0$ at all others.
:::

The parameter $P$ runs through the curve $E$ itself, and again the number jumps at one point. The Euler characteristic of $\mathcal{O}_E(P - O)$ is $0$ for each $P$. We see this from the sequences $0 \to \mathcal{O}_E(-O) \to \mathcal{O}_E \to \kappa(O) \to 0$ and $0 \to \mathcal{O}_E(-O) \to \mathcal{O}_E(P - O) \to \kappa(P) \to 0$. So $h^1$ jumps too, and in the same way.

## Questions

Let $f : X \to Y$ be a proper morphism and $\mathcal{F}$ a coherent sheaf on $X$. We think of the fibres $X_y$ with the sheaves $\mathcal{F}_y$ as a family with the parameter $y \in Y$. There are two ways to do cohomology:

- on each fibre: the vector spaces $H^i(X_y, \mathcal{F}_y)$ over the residue fields $\kappa(y)$,
- for the whole family: the coherent sheaves $R^if_\ast\mathcal{F}$ on $Y$ (@thm:sfin-proper).

A class of the family restricts to each fibre. This gives a map
$$ R^if_\ast\mathcal{F} \otimes \kappa(y) \to H^i(X_y, \mathcal{F}_y) . $$ {#eq:cohb-fibre-map}
In both examples it is not onto for $i = 0$ and the special point. In the first example, let the base be the affine line with the coordinate $c$. Then the direct image is $0$, as we shall see, but the special fibre has a section. We ask three questions.

1. How do the numbers $h^i(X_y, \mathcal{F}_y)$ depend on $y$? Sections 8.2 and 8.3 answer: for a *flat* family they jump up on closed subsets, and their alternating sum is locally constant.
2. When is @eq:cohb-fibre-map an isomorphism? Section 8.4 gives a test at a single point $y$.
3. What does the family know if the map is not an isomorphism, or if there is no flatness? Section 8.7 answers with infinitesimal neighbourhoods of the fibre, and Section 8.8 draws conclusions about connected fibres.

Section 8.5 applies the first two answers to line bundles that vary with a parameter, and Section 8.6 studies the smallest families of all: those over the ring $k[\varepsilon]$ with $\varepsilon^2 = 0$. There cohomology groups are the answers to geometric questions, for example in how many directions a scheme can vary.

::: check chk:cohb-opening

1. Replace $\mathcal{O}(-2)$ in @eq:cohb-extension by $\mathcal{O}(-1)$. Which extensions of $\mathcal{O}$ by $\mathcal{O}(-1)$ exist?
2. Find $h^0$ and $h^1$ of $\mathcal{E}_c \otimes \mathcal{O}(1)$ for all $c \in k$.
3. Let $P, Q \in E$ be two points. For which pairs is $h^0(E, \mathcal{O}_E(P - Q)) \neq 0$?
:::
