---
title: M-vectors and comass
---

A $1$-form measures vectors, and a unit vector gives at most the length of the form. An $m$-form measures $m$-dimensional pieces of planes. This section says how large such a value can be, and why the answer is not the Euclidean norm.

## Simple m-vectors

The space $\Lambda_m \mathbb{R}^n$ of the $m$-*vectors* is the exterior power of $\mathbb{R}^n$ (@def:wedge-exterior-power). The products $e_I = e_{i_1} \wedge \dots \wedge e_{i_m}$ with $i_1 < \dots < i_m$ form a basis, and we use the inner product in which this basis is orthonormal (@prop:wedge-inner). The space $\Lambda^m \mathbb{R}^n$ of the $m$-*covectors* is the dual space, with the dual basis $dx^I$. An alternating $m$-form $\varphi$ acts on $m$-vectors by $\langle \varphi, v_1 \wedge \dots \wedge v_m \rangle = \varphi(v_1, \dots, v_m)$. Both spaces are $\mathbb{R}$ for $m = 0$.

An $m$-vector is *simple* if it is a product $v_1 \wedge \dots \wedge v_m$; A2 says decomposable (@def:wedge-decomposable). By @thm:wedge-gram-volume its length is the volume of the parallelotope of the $v_i$, so $|v_1 \wedge \dots \wedge v_m| \le |v_1| \cdots |v_m|$. A simple $m$-vector $\xi \ne 0$ is $|\xi| \, u_1 \wedge \dots \wedge u_m$ for an orthonormal basis of the span of the $v_i$ (@prop:wedge-subspace). So a simple unit $m$-vector is an $m$-dimensional subspace with an orientation.

Every $m$-vector is simple for $m = 0, 1, n - 1, n$, where each number counts as simple. Only $m = n - 1$ needs a proof. For $\xi \in \Lambda_{n-1} \mathbb{R}^n$ the map $v \mapsto v \wedge \xi$ goes to the line $\Lambda_n \mathbb{R}^n$. Take an orthonormal basis $u_1, \dots, u_n$ whose first $n - 1$ members lie in its kernel. For $j < n$ the coefficient of $\xi$ at the product of all $u_i$ with $i \ne j$ is $\pm u_j \wedge \xi = 0$. So $\xi$ is a multiple of $u_1 \wedge \dots \wedge u_{n-1}$. In $\mathbb{R}^4$ the $2$-vector $e_1 \wedge e_2 + e_3 \wedge e_4$ is not simple, because its product with itself is not $0$ (@thm:wedge-decomposable).

## The two norms

::: definition def:curr-comass (Comass and mass norm)
The **comass** of an $m$-covector $\varphi$ is
$$ \lVert \varphi \rVert = \sup \{ \langle \varphi, \xi \rangle : \xi \text{ is a simple } m\text{-vector with } |\xi| \le 1 \} . $$ {#eq:curr-comass}
The *mass norm* of an $m$-vector $\xi$ is $\lVert \xi \rVert = \sup \{ \langle \varphi, \xi \rangle : \lVert \varphi \rVert \le 1 \}$.
:::

Both are norms, because the products $e_I$ are simple.

::: proposition prop:curr-comass-rules (Rules for the two norms) {lean="none: Mathlib has the exterior powers of a module but no comass and no mass norm"}
1. The mass norm $\lVert \xi \rVert$ is the least value of $\sum_i |\xi_i|$ over all finite sums $\xi = \sum_i \xi_i$ of simple $m$-vectors.
2. $\lVert \varphi \rVert \le |\varphi|$ and $|\xi| \le \lVert \xi \rVert$. The equality $|\xi| = \lVert \xi \rVert$ holds if and only if $\xi$ is simple.
3. If $m$ is $0$, $1$, $n - 1$ or $n$, then both norms are the Euclidean norms.
4. For a $1$-covector $\alpha$ and a vector $v$, $\lVert \alpha \wedge \varphi \rVert \le |\alpha| \, \lVert \varphi \rVert$ and $\lVert v \wedge \xi \rVert \le |v| \, \lVert \xi \rVert$.
5. For a linear map $L \colon \mathbb{R}^n \to \mathbb{R}^p$ with the operator norm $\lVert L \rVert$, $\lVert \Lambda_m L \, \xi \rVert \le \lVert L \rVert^m \lVert \xi \rVert$ and $\lVert L^* \psi \rVert \le \lVert L \rVert^m \lVert \psi \rVert$ for $\psi \in \Lambda^m \mathbb{R}^p$.
:::

::: proof
1. The set $S$ of the simple $m$-vectors of length $1$ is compact, and $S = -S$. Its convex hull $K$ is compact, and it is a neighborhood of $0$ because it contains all $\pm e_I$. By @eq:curr-comass the comass of $\varphi$ is the maximum of $\varphi$ on $K$. So $\lVert \xi \rVert \le 1$ for $\xi \in K$. If $\xi \notin K$, then @thm:hahn-separation-strict gives a $\varphi$ with $\langle \varphi, \xi \rangle > \max_K \varphi = \lVert \varphi \rVert$, and $\lVert \xi \rVert > 1$. So $K$ is the unit ball of the mass norm. A point of $K$ is a finite sum $\sum_i t_i \xi_i$ with $\xi_i \in S$, $t_i \ge 0$ and $\sum_i t_i = 1$. By scaling there is a sum with $\sum_i |\xi_i| = \lVert \xi \rVert$, and no sum has a smaller value because $\lVert \xi_i \rVert \le |\xi_i|$.
2. The first claim is the inequality of Cauchy and Schwarz. For a sum as in part 1, $|\xi| \le \sum_i |\xi_i|$, so $|\xi| \le \lVert \xi \rVert$, and both are equal for simple $\xi$. If $|\xi| = \lVert \xi \rVert$, take a sum with the least value. Then $|\sum_i \xi_i| = \sum_i |\xi_i|$, so all $\xi_i$ are nonnegative multiples of one of them, and $\xi$ is simple.
3. All $\xi$ are simple in these degrees, so $\lVert \xi \rVert = |\xi|$. The sup in @eq:curr-comass is over the whole unit ball, so $\lVert \varphi \rVert = |\varphi|$.
4. Let $\varphi$ have the degree $m - 1$, and let $\xi$ be a simple unit $m$-vector. We may write $\xi = u_1 \wedge \dots \wedge u_m$ with orthonormal $u_i$ such that $\alpha(u_i) = 0$ for $i \ge 2$. Then $|\alpha(u_1)| \le |\alpha|$ and
$$ \langle \alpha \wedge \varphi, \xi \rangle = \sum_{j=1}^m (-1)^{j-1} \alpha(u_j) \, \varphi(u_1, \dots, \widehat{u_j}, \dots, u_m) = \alpha(u_1) \, \varphi(u_2, \dots, u_m) \le |\alpha| \, \lVert \varphi \rVert . $$ {#eq:curr-wedge-one}
For simple $\xi$ the product $v \wedge \xi$ is simple with length at most $|v| |\xi|$. For a general $\xi$ add over a sum with the least value from part 1.
5. For orthonormal $u_i$ the $m$-vector $L u_1 \wedge \dots \wedge L u_m$ is simple, and its length is at most $\lVert L \rVert^m$. Part 1 gives the claim for $\xi$, and $\langle L^* \psi, \xi \rangle = \langle \psi, \Lambda_m L \, \xi \rangle$ gives the claim for $\psi$.
:::

::: example ex:curr-two-planes (Two planes in four dimensions)
Let $\varphi = dx^1 \wedge dx^2 + dx^3 \wedge dx^4$ on $\mathbb{R}^4$. Let $J$ be the rotation with $J e_1 = e_2$, $J e_2 = -e_1$, $J e_3 = e_4$, $J e_4 = -e_3$. Then $\varphi(v, w) = \langle J v, w \rangle$, and $J$ keeps lengths. So $\varphi(v, w) \le |v| |w|$, and $\varphi$ has the comass $1$. Its Euclidean norm is $\sqrt{2}$. The value $1$ is taken on every plane that is spanned by $v$ and $Jv$. These are the complex lines of $\mathbb{C}^2$.

For the $2$-vector $\xi = \lambda \, e_1 \wedge e_2 + \mu \, e_3 \wedge e_4$ the mass norm is $|\lambda| + |\mu|$. It is at most this number by part 1. If $\lambda, \mu \ge 0$, then $\langle \varphi, \xi \rangle = \lambda + \mu$ shows equality, and other signs need a change of signs in $\varphi$. The three norms are in @fig:curr-comass.
:::

::: figure fig:curr-comass {fig=n20-curr-comass width=0.95}
(a) The unit spheres of the three norms in the plane of $\lambda \, e_1 \wedge e_2 + \mu \, e_3 \wedge e_4$: the square of the comass, the Euclidean circle, and the inner square of the mass norm. (b) The values of $\varphi$ on two families of planes, spanned by $\cos\theta \, e_1 + \sin\theta \, e_3$ and $\cos\theta \, e_2 \pm \sin\theta \, e_4$. With the plus sign the plane is a complex line for each $\theta$.
:::

::: pitfall pit:curr-two-norms (Two norms on forms)
Some books define the mass of a current with the Euclidean norm of forms. The two definitions can differ, but they agree for all currents that have a simple $m$-vector at almost every point. These are all currents of surfaces, and all currents of the dimensions $0$, $1$, $n - 1$ and $n$.
:::

::: check chk:curr-comass
1. Compute the comass and the Euclidean norm of $3 \, dx^1 \wedge dx^2 + 4 \, dx^2 \wedge dx^3$ on $\mathbb{R}^3$.
2. Why is the comass of $dx^1 \wedge dx^2 + dx^3 \wedge dx^4$ equal to $1$, although two unit planes each give the value $1$?
3. Where does part 5 use that $L$ maps simple $m$-vectors to simple $m$-vectors?
:::
