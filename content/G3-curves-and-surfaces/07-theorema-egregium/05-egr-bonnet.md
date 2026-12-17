---
title: Bonnet's theorem
---

The fundamental theorem of curves (@thm:scv-fundamental) says that the curvature and the torsion determine a curve up to a rigid motion, and that any pair of functions with $\kappa > 0$ occurs. For surfaces the data are the six functions $E$, $F$, $G$, $e$, $f$, $g$. By @sec:egr-compatibility they must satisfy the equations of Gauss and of Codazzi and Mainardi. Bonnet's theorem says that these are the only conditions, and that the data determine the surface.

## The statement

::: theorem thm:egr-bonnet (Bonnet's theorem)
Let $U \subseteq \mathbb{R}^2$ be open, and let $E$, $F$, $G$, $e$, $f$, $g$ be smooth functions on $U$ with $E > 0$ and $EG - F^2 > 0$. Define the Christoffel symbols by @eq:egr-christoffel-systems and $K = (eg - f^2)/(EG - F^2)$, and suppose that @eq:egr-gauss and @eq:egr-codazzi hold on $U$. Then each point of $U$ has an open neighbourhood $V$ with a regular parametrization $\mathbf{x} \colon V \to \mathbb{R}^3$ whose fundamental forms have the coefficients $E$, $F$, $G$ and $e$, $f$, $g$. If $V$ is path-connected, two such parametrizations differ by a rigid motion. So the six functions fix the surface up to a rigid motion.
:::

We call this **Bonnet's theorem** on surfaces. Its last two sentences are @thm:egr-bonnet-unique below. We do not prove the existence part. The Gauss-Weingarten equations are a system of partial differential equations for the frame $\mathbf{x}_u$, $\mathbf{x}_v$, $\mathbf{N}$, with a derivative in $u$ and one in $v$. Such a system has a solution exactly when the two derivatives are compatible, and this is a theorem of Frobenius on systems of the first order. The compatibility condition is the equality of the mixed derivatives of the frame, and @sec:egr-compatibility shows that it consists of the Gauss and the Codazzi-Mainardi equations. When $U$ is a disc, one map $\mathbf{x}$ on all of $U$ exists, but it need not be one to one. Chapter 12 uses the existence part to build surfaces with $K = -1$.

## Uniqueness

The uniqueness part needs only the linear systems of Chapter 1. A rigid motion here is a map $T(\mathbf{p}) = Q\mathbf{p} + \mathbf{b}$ with an [[orthogonal-matrix|orthogonal matrix]] $Q$ of determinant $1$.

::: theorem thm:egr-bonnet-unique (The forms determine the surface)
Let $U \subseteq \mathbb{R}^2$ be open and [[path-connected|path-connected]], and let $\mathbf{x}, \bar{\mathbf{x}} \colon U \to \mathbb{R}^3$ be regular parametrizations with the chart normals. Suppose that they have the same coefficients $E$, $F$, $G$ and $e$, $f$, $g$. Then there is a rigid motion $T$ with $\bar{\mathbf{x}} = T \circ \mathbf{x}$ on $U$.
:::

::: proof
Fix $\mathbf{q}_0 \in U$. Let $P$ be the matrix with the columns $\mathbf{x}_u$, $\mathbf{x}_v$, $\mathbf{N}$ at $\mathbf{q}_0$, and $\bar P$ the same for $\bar{\mathbf{x}}$. Both have the matrix of inner products
$$ P^{\mathsf T}P = \bar P^{\mathsf T}\bar P = \begin{pmatrix} E & F & 0 \\ F & G & 0 \\ 0 & 0 & 1 \end{pmatrix} , $$
and both have the determinant $\langle \mathbf{x}_u \times \mathbf{x}_v, \mathbf{N} \rangle = \sqrt{EG - F^2} > 0$. Let $Q = \bar P P^{-1}$. Then $Q^{\mathsf T}Q = (P^{-1})^{\mathsf T}\bar P^{\mathsf T}\bar P P^{-1} = (P^{-1})^{\mathsf T}P^{\mathsf T}P\,P^{-1} = I$ and $\det Q = \det\bar P/\det P > 0$. So $Q$ is orthogonal with $\det Q = 1$. Let $T(\mathbf{p}) = Q\mathbf{p} + \bar{\mathbf{x}}(\mathbf{q}_0) - Q\mathbf{x}(\mathbf{q}_0)$.

The chart $T \circ \mathbf{x}$ has the derivatives $Q\mathbf{x}_u$ and $Q\mathbf{x}_v$, so it has the same $E$, $F$, $G$ as $\mathbf{x}$. Since $\det Q = 1$, $Q\mathbf{a} \times Q\mathbf{b} = Q(\mathbf{a} \times \mathbf{b})$, so its chart normal is $Q\mathbf{N}$, and @eq:gmap-efg gives the same $e$, $f$, $g$. At $\mathbf{q}_0$ it has the same value and the same frame as $\bar{\mathbf{x}}$. So we may replace $\mathbf{x}$ by $T \circ \mathbf{x}$ and assume that $\mathbf{x}$ and $\bar{\mathbf{x}}$ agree at $\mathbf{q}_0$ together with their frames. We show that then $\mathbf{x} = \bar{\mathbf{x}}$ on $U$.

Let $A$ be the set of $\mathbf{q} \in U$ at which $\mathbf{x} = \bar{\mathbf{x}}$, $\mathbf{x}_u = \bar{\mathbf{x}}_u$, $\mathbf{x}_v = \bar{\mathbf{x}}_v$ and $\mathbf{N} = \bar{\mathbf{N}}$. It contains $\mathbf{q}_0$, and it is closed in $U$, since all these maps are continuous. We show that it is open. Let $\mathbf{q}_1 \in A$, and let $B \subseteq U$ be an open disc with centre $\mathbf{q}_1$. For $\mathbf{q} \in B$ let $\mathbf{w} = \mathbf{q} - \mathbf{q}_1$ and $\mathbf{c}(s) = \mathbf{q}_1 + s\mathbf{w}$ for $s \in [0, 1]$. Let $\Phi(s)$ be the $3 \times 3$ matrix with the rows $\mathbf{x}_u$, $\mathbf{x}_v$, $\mathbf{N}$ at $\mathbf{c}(s)$. By @eq:egr-frame and @eq:gmap-weingarten,
$$ \Phi'(s) = \big( w_1 C_1(\mathbf{c}(s)) + w_2 C_2(\mathbf{c}(s)) \big)\,\Phi(s) , \quad C_1 = \begin{pmatrix} \Gamma^1_{11} & \Gamma^2_{11} & e \\ \Gamma^1_{12} & \Gamma^2_{12} & f \\ a_{11} & a_{21} & 0 \end{pmatrix} , \quad C_2 = \begin{pmatrix} \Gamma^1_{12} & \Gamma^2_{12} & f \\ \Gamma^1_{22} & \Gamma^2_{22} & g \\ a_{12} & a_{22} & 0 \end{pmatrix} . $$ {#eq:egr-frame-system}
The entries of $C_1$ and $C_2$ are functions of the six coefficients and their derivatives, by @prop:egr-christoffel-formulas and @thm:gmap-weingarten. So the matrix $\bar\Phi(s)$ of $\bar{\mathbf{x}}$ satisfies the same linear system, and $\bar\Phi(0) = \Phi(0)$. Each column of $\Phi$ solves a linear system of the form @eq:scv-linear-system, so $\Phi = \bar\Phi$ on $[0, 1]$ by @thm:scv-linear-ode. Then $(\mathbf{x} - \bar{\mathbf{x}})(\mathbf{c}(s))$ has the derivative $w_1(\mathbf{x}_u - \bar{\mathbf{x}}_u) + w_2(\mathbf{x}_v - \bar{\mathbf{x}}_v) = \mathbf{0}$, so it is constant, and it is $\mathbf{0}$ at $s = 0$. So $\mathbf{q} \in A$, and $B \subseteq A$.

The set $A$ is open, closed in $U$ and not empty. So the function that is $1$ on $A$ and $0$ on $U \setminus A$ is continuous on $U$, since both sets are open. By @prop:path-connected-ivt it cannot take the two values $0$ and $1$ without the values between them. So it is $1$ at all points, and $A = U$.
:::

The proof is the proof of @thm:scv-fundamental, with the Gauss-Weingarten equations in place of the Frenet equations. The new point is that the frame depends on two variables, and we follow it along segments. The orthonormal Frenet frame there becomes a frame with the fixed matrix of inner products here.

## Using the theorem

::: example ex:egr-bonnet-plane (Surfaces with the forms of the plane)
Let $\bar{\mathbf{x}} \colon U \to \mathbb{R}^3$ be a chart on a path-connected $U$ with $E = G = 1$, $F = 0$ and $e = f = g = 0$. The chart $(u, v, 0)$ of the plane has the same six functions. So $\bar{\mathbf{x}}(u, v) = Q(u, v, 0) + \mathbf{b}$ for a rigid motion, and the image of $\bar{\mathbf{x}}$ is an open set of a plane.
:::

::: example ex:egr-bonnet-sphere (Surfaces with the forms of a sphere)
The chart $\mathbf{x}(\theta, \varphi) = r(\cos\varphi\cos\theta, \cos\varphi\sin\theta, \sin\varphi)$ of the sphere has $E = r^2\cos^2\varphi$, $F = 0$, $G = r^2$, and with the chart normal $e = -r\cos^2\varphi$, $f = 0$, $g = -r$. So $e = -E/r$, $f = -F/r$, $g = -G/r$. A chart on a path-connected set with these six functions is a piece of a sphere of radius $r$, moved by a rigid motion.
:::

The data of a surface are usually not given by six functions. The theorem matters for what it says about the equations. Each solution of them is a surface, so questions about surfaces with given curvatures become questions about these equations. A surface with $K = -1$ has coordinates in which $E = G = 1$, $F = \cos\theta$, $e = g = 0$ and $f = \sin\theta$ for an angle $\theta(u, v)$. Then the Gauss equation becomes the single equation $\theta_{uv} = \sin\theta$. Chapter 12 shows this, and it uses @thm:egr-bonnet to turn each solution $\theta$ back into a surface.

::: check chk:egr-bonnet
1. Two charts on the same path-connected $U$ have the same $E$, $F$, $G$ but $e$, $f$, $g$ of opposite signs. How are they related?
2. Why does the proof of @thm:egr-bonnet-unique fail if $U$ is the union of two disjoint discs?
:::
