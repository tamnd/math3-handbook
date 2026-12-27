---
title: Sizes that symplectic maps keep
---

A symplectic map of $\mathbb{R}^{2n}$ keeps the volume, but the volume does not see what Chapter 10 found. This section says which properties a better size must have, and which questions such a size can answer.

## What the volume cannot see

The volume of $Z(R)$ is infinite, and a ball of each radius has a finite volume. So the volume allows each ball in each cylinder, and it cannot give the non-squeezing theorem. The volume also changes like $\lambda^{2n}$ under $z \mapsto \lambda z$, while the form $\omega_0$ changes like $\lambda^2$.

A size for symplectic geometry must change like an area. It must not increase under symplectic maps. And it must be finite and the same on the ball $B^{2n}(1)$ and on the cylinder $Z(1)$, because the theorem of Gromov says that these two sets are equally large for symplectic maps. In @sec:hofr-capacities these three rules become the definition of a capacity. The theorem of Gromov is then the statement that capacities exist.

## Ellipsoids with the same volume

In @ex:slin-half-axes of Chapter 1 the two ellipsoids of $\mathbb{R}^4$ with the half axes $1, 2, 3, 4$ have the same volume. In the normal form of Williamson they are $E(2\pi, 12\pi)$ and $E(3\pi, 8\pi)$, and their linear widths are $2\pi$ and $3\pi$. So no linear symplectic map takes one onto the other. Chapter 1 asked if a nonlinear symplectic map can do it.

@prop:hofr-ellipsoid answers this question. Every capacity has the value $2\pi$ on the first ellipsoid and $3\pi$ on the second. A capacity does not increase under symplectic maps in either direction, so it is the same on two sets that a symplectic embedding takes onto each other. Hence no symplectic embedding of an open set takes the first ellipsoid onto the second, linear or not.

## Limits of symplectic maps

The second question concerns limits. The shears of @fig:hofr-limit keep the area, and they converge to the identity uniformly. Their derivatives
$$ d\varphi_k = \begin{pmatrix} 1 & \cos kp \\ 0 & 1 \end{pmatrix} $$ {#eq:hofr-shear-derivative}
do not converge at any point with $p \notin 2\pi\mathbb{Z}$. In this example the limit is symplectic, but nothing in the derivatives tells us why. Suppose that a sequence of symplectic diffeomorphisms converges uniformly to a diffeomorphism. Is the limit symplectic?

In the plane the answer is yes, and the reason is the measure. A map keeps the area exactly if it keeps the area of every disc, and a uniform limit keeps this property (@exr:hofr-volume-limit). This gives the determinant $1$ or $-1$ for the derivative. That the sign is $+1$ is part of @thm:hofr-eliashberg-gromov. In $\mathbb{R}^{2n}$ with $n \ge 2$ the form $\omega_0$ is not determined by the volume of sets. A capacity takes the place of the measure, and the answer is again yes (@thm:hofr-eliashberg-gromov). The reason is the theorem on linear maps of Chapter 1: a linear map that keeps the capacity of all ellipsoids keeps $\omega_0$ up to the sign.

## The energy of a motion

The third question concerns motion. By @thm:darb-transitive a Hamiltonian flow can move each point of a connected manifold to each other point. It can also move a ball $B^{2n}(r)$ of $\mathbb{R}^{2n}$ off itself. Take $H = 2rp_1$ near the ball and cut it off far away. Its flow moves the ball by $2r$ in the direction of $q_1$ in the time $1$. On the ball the values of $H$ fill an interval of the length $4r^2$.

The length of this interval measures the energy of the motion. We will see that a better function needs only $\pi r^2$ (@prop:hofr-displace-ball), and that no function needs less than $\frac12\pi r^2$ (@thm:hofr-energy-capacity). In $\mathbb{R}^{2n}$ this gives a distance on the group of Hamiltonian diffeomorphisms, the metric of Hofer.

::: check chk:hofr-opening
1. Show that $z \mapsto \lambda z$ multiplies the volume of each set by $\lambda^{2n}$. Which power of $\lambda$ does it give for the area of the disc in which a set meets the plane of $z_1$?
2. Compute the volume of $E(2\pi, 12\pi)$ and of $E(3\pi, 8\pi)$, and check that they are equal.
3. Let $\varphi_k$ be the shear of @fig:hofr-limit. Find the largest distance between $\varphi_k(z)$ and $z$, and the points where $d\varphi_k$ is the identity.
:::
