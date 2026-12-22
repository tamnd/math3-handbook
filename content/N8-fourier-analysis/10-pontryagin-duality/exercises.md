---
title: Exercises
---

::: exercise exr:pont-z6 {level=1}
List the characters of $\mathbb{Z}/6\mathbb{Z}$ by their values at $1$. Which of them generate the dual group, and which are $1$ on the subgroup $\{0, 3\}$?
:::

::: exercise exr:pont-torus {level=1}
Let $A$ be an integer $m \times m$ matrix, and let it act on $\mathbb{T}^m$ by $\theta \mapsto A\theta$. Let $\chi_n(\theta) = e^{i n \cdot \theta}$ for $n \in \mathbb{Z}^m$. Show that $\chi_n(A\theta) = \chi_{A^{\mathsf T} n}(\theta)$.
:::

::: exercise exr:pont-circle-haar {level=1}
Let $\mu$ be the Haar measure of total mass $1$ on the circle $\{|z| = 1\}$. Compute $\int z^n \, d\mu(z)$ for $n \in \mathbb{Z}$. What is the image of $\mu$ under $z \mapsto z^2$?
:::

::: exercise exr:pont-dual-z {level=2}
Use $\hat{\mathbb{T}} \cong \mathbb{Z}$ and @prop:pont-subgroups to find all closed subgroups of $\mathbb{T}$.
:::

::: exercise exr:pont-dual-r {level=2}
Let $G$ be the group $(0, \infty)$ under multiplication with the Haar measure $\frac{dx}{x}$. Find $\hat G$ and the dual measure. Write the transform of $f(x) = x e^{-x}$ with the Gamma function.
:::

::: exercise exr:pont-total-mass {level=2}
1. Let $G$ be compact with $\mu(G) = M$. Compute the transform of the constant $1$, and show that each point of $\hat G$ has the dual mass $\frac1M$.
2. Let $G$ be discrete and let each point have the mass $m$. Show that $\hat G$ has the total dual mass $\frac1m$.
:::

::: exercise exr:pont-exp-positive {level=2}
Prove without inversion that $e^{-|x|}$ is positive definite on $\mathbb{R}$. Use @eq:pont-square with $f(x) = e^{-x}$ for $x > 0$ and $f(x) = 0$ for $x \le 0$.
:::

::: exercise exr:pont-schur {level=2}
Let $\varphi$ and $\psi$ be positive definite on $G$. Show that $\varphi \psi$ and $e^{\varphi}$ are positive definite. Do not use Bochner's theorem.
:::

::: exercise exr:pont-which {level=2}
Which of these functions on $\mathbb{R}$ are positive definite? Find the measure in each such case.
$$ \cos^2 2\pi x , \qquad \frac{1}{1 + x^2} , \qquad e^{-x^4} , \qquad \cos 2\pi x - \tfrac12 . $$
:::

::: exercise exr:pont-dual-examples {level=3}
This sharpens part 1 of @thm:pont-dual-examples.

1. Let $\chi \colon \mathbb{R} \to \mathbb{C}$ be Lebesgue measurable with @eq:pont-wave. Show that $\chi$ is continuous.
2. Construct a homomorphism from $\mathbb{R}$ into the circle that is not continuous.
:::

::: exercise exr:pont-compact-discrete {level=3}
This adds to @thm:pont-compact-discrete.

1. Let $G$ be compact with a countable base. Show that $\hat G$ is countable.
2. Let $G$ be discrete and countable. Show that $\hat G$ is metrizable.
:::

::: exercise exr:pont-plancherel {level=3}
Let $G$ be compact with $\mu(G) = 1$, and suppose that the characters separate the points of $G$. Prove @thm:pont-plancherel and @thm:pont-inversion for $G$, with counting measure on $\hat G$. Do not use Bochner's theorem.
:::

::: exercise exr:pont-duality {level=3}
Let $G$ be compact, and suppose that the characters separate the points of $G$. Prove @thm:pont-duality for $G$.
:::

::: exercise exr:pont-krein {level=3}
Let $\varphi$ be positive definite on an LCA group. Show that
$$ |\varphi(x) - \varphi(y)|^2 \le 2 \varphi(0) \operatorname{Re} \big( \varphi(0) - \varphi(x - y) \big) . $$
Deduce that $\varphi$ is uniformly continuous on $G$ if it is continuous at $0$.
:::

::: exercise exr:pont-pontryagin {level=4 source=pontryagin1934}
Prove Pontryagin's duality for compact and for discrete groups.

1. Let $G$ be discrete. Extend each character of a subgroup to $G$, and deduce that the characters separate points. Prove @thm:pont-duality for $G$.
2. Let $G$ be compact and $f \in C(G)$ with $f = f^*$. Show that $T g = f * g$ is a compact self-adjoint operator on $L^2(G)$, and that its eigenspaces are invariant under translation. Find characters in them, and deduce that the characters separate points. Use @exr:pont-duality.
:::

::: exercise exr:pont-weil {level=4 source=weil1940}
Let $H$ be a closed subgroup of an LCA group $G$.

1. For $f \in C_c(G)$ let $f^\flat(x + H) = \int_H f(x + h) \, dh$. Show that $f \mapsto f^\flat$ maps $C_c(G)$ onto $C_c(G/H)$, and that a suitable Haar measure on $G/H$ gives $\int_G f = \int_{G/H} f^\flat$.
2. Assume inversion on $G/H$. State a Poisson summation formula with $\int_H f$ and $\int_{H^\perp} \hat f$, and prove it for a suitable class of functions.
:::

::: exercise exr:pont-scaling-compute {level=2 compute=true}
Apply @alg:pont-scaling to $e^{-\pi x^2}$ and to $e^{-|x|}$ for $N = 16, 64, 256, 1024$. Compare the largest errors at the points $\xi_k$. Explain why the first error falls below rounding at once, while the second behaves like $\frac{0.297}{N}$ for large $N$.
:::

::: exercise exr:pont-lean {level=2 lean=true}
State in Lean that the map $x \mapsto e_x$ from a finite abelian group into the dual of its dual is a bijection, and that $e_x(\chi) = \chi(x)$. Prove both from Mathlib.
:::

## Talk about it

- Explain to a friend why the coefficients of a function on the circle are indexed by integers, and not by real numbers.
- Discuss with your group: a finite group is isomorphic to its dual, but one needs a choice of generators. Why does the map into the double dual need no choice?
- Teach the main idea in your own words: how does the measure on a group fix the factor in the inversion formula?
- Project: compute the matrix $(\varphi(x_j - x_k))$ and its least eigenvalue for the tent and the box at random points of the line. Compare with the signs of the transforms.
