---
title: Small cubes under $C^1$ maps
---

In this section $U \subseteq \mathbb{R}^n$ is open and $\varphi : U \to \mathbb{R}^n$ is of class $C^1$ (@def:class-c1-rn). Its derivative $D\varphi(x)$ is an $n \times n$ matrix, and $\det D\varphi(x)$ is its Jacobian determinant (@def:jacobian-determinant). We write $\lVert A \rVert$ for the operator norm of a matrix $A$, and $Q(x, s)$ for the closed cube with the centre $x$ and the side $s$. Near $x$, the map $\varphi$ is close to the affine map $y \mapsto \varphi(x) + D\varphi(x)(y - x)$. So $\varphi(Q(x, s))$ is close to a parallelepiped of measure $|\det D\varphi(x)| \, s^n$. @fig:cvar-cube shows this for the map of @fig:cvar-opening.

::: figure fig:cvar-cube {fig=n6-cvar-cube width=0.85}
Left: the square $Q = [0.8, 1.2] \times [0.3, 0.7]$ with the centre $x_0 = (1, 0.5)$. Right: its image under $\varphi(x, y) = (x^2 - y^2, 2xy)$ (shaded), the parallelogram $P = \varphi(x_0) + D\varphi(x_0)(Q - x_0)$ (ink), and the copies of $P$ scaled by $0.8$ and $1.2$ about $\varphi(x_0)$ (dashed). Here $\det D\varphi(x_0) = 5$, so $m(P) = 0.8$, and $m(\varphi(Q)) \approx 0.817$.
:::

::: proposition prop:cvar-cube-image (The image of a small cube)
Let $x \in U$ and $\varepsilon > 0$. There is $\delta > 0$ such that for $0 < s < \delta$ the cube $Q(x, s)$ lies in $U$ and
$$ m\big( \varphi(Q(x, s)) \big) \le \big( |\det D\varphi(x)| + \varepsilon \big) \, s^n . $$ {#eq:cvar-cube}
If $K \subseteq U$ is compact, one $\delta$ serves for all the points $x \in K$ with $\det D\varphi(x) = 0$.
:::

::: proof
The plan has three steps. Near $x$ the map $\varphi$ is close to its derivative $A$. If $\det A = 0$, the image of the cube lies in a thin box. If $\det A \ne 0$, then $A^{-1}$ pulls the image back into a slightly larger cube.

Put $A = D\varphi(x)$. Take $r > 0$ such that the compact set $K_r = \{ y : |y - z| \le r \text{ for some } z \in K \}$ lies in $U$, where $K = \{x\}$ in the first claim. Let $M = \max_{K_r} \lVert D\varphi \rVert$. Given $\eta > 0$, the uniform continuity of $D\varphi$ on $K_r$ gives $\delta \le r / \sqrt{n}$ with $\lVert D\varphi(y) - D\varphi(z) \rVert \le \eta$ for $z \in K$ and $|y - z| \le \sqrt{n} \, \delta$. Let $|h| \le \frac{\sqrt n}{2} s$ with $s < \delta$. The mean value inequality (@thm:mean-value-inequality) for $y \mapsto \varphi(y) - Ay$ gives
$$ |\varphi(x + h) - \varphi(x) - Ah| \le \eta \, |h| \le \tfrac{\sqrt{n}}{2} \eta s . $$
So each point of $\varphi(Q(x, s)) - \varphi(x)$ lies within $\frac{\sqrt n}{2} \eta s$ of the set $A(Q(0, s))$, whose points have norm at most $\frac{\sqrt n}{2} M s$.

Let $\det A = 0$. The image of $A$ lies in a hyperplane, and by @prop:cvar-rotation we may rotate it to $\{ y_n = 0 \}$. Then $\varphi(Q(x, s))$ lies in a box with $n - 1$ sides $\sqrt{n} (M + \eta) s$ and one side $\sqrt{n} \, \eta s$. Its measure is at most $n^{n/2} (M + \eta)^{n-1} \eta \, s^n$, which is at most $\varepsilon s^n$ for a small $\eta$. This $\eta$ depends only on $n$, $M$ and $\varepsilon$, so it serves for all the points of $K$ with $\det D\varphi = 0$.

Let $\det A \ne 0$. Then $A^{-1}(\varphi(Q(x, s)) - \varphi(x))$ lies in $Q(0, s) + Q(0, t)$ with $t = \sqrt{n} \lVert A^{-1} \rVert \eta s$, that is, in the cube $Q(0, s + t)$. By @thm:cvar-linear,
$$ m\big( \varphi(Q(x, s)) \big) \le |\det A| \, \big( 1 + \sqrt{n} \lVert A^{-1} \rVert \eta \big)^n s^n , $$
and a small $\eta$ makes this at most $(|\det A| + \varepsilon) s^n$.
:::

The image of a set of measure zero has measure zero, if the map does not stretch too much. This is how a $C^1$ map keeps measurability. @fig:cvar-lipschitz shows the idea for a segment in the plane: cover the null set by small squares, and the image of each square lies in a square that is larger by a fixed factor.

::: figure fig:cvar-lipschitz {fig=n6-cvar-lipschitz width=0.95}
Left: the segment $N = [0.25, 1.25] \times \{0.5\}$, a null set, covered by $8$ squares of side $s = \frac18$. Right: its image under $\psi(x, y) = (x, y + 0.25 \sin 2\pi x)$, which is Lipschitz with $L \approx 2.06$. The images of the squares are shaded, and each lies in a square of side $L \sqrt{2} \, s$. These squares have the total area $2L^2 / 8 \approx 1.06$, a fixed multiple of $\frac18$.
:::

::: theorem thm:cvar-lipschitz-null (Lipschitz maps keep null sets)
Let $E \subseteq \mathbb{R}^n$, and let $\psi : E \to \mathbb{R}^n$ satisfy $|\psi(x) - \psi(y)| \le L |x - y|$ for all $x, y \in E$. If $Z \subseteq E$ and $m^*(Z) = 0$, then $m^*(\psi(Z)) = 0$.
:::

::: proof
Let $\varepsilon > 0$. By @lem:omeas-outer-regular (in $\mathbb{R}^n$ by @sec:omeas-rn) there is an open set $G \supseteq Z$ with $m(G) < \varepsilon$. By @prop:salg-dyadic, $G$ is a countable union of disjoint dyadic cubes $Q_k$ with sides $s_k$. The diameter of $Z \cap Q_k$ is at most $\sqrt{n} \, s_k$, so the diameter of $\psi(Z \cap Q_k)$ is at most $L \sqrt{n} \, s_k$. A set of diameter $d$ lies in a cube of side $d$. So
$$ m^*(\psi(Z)) \le \sum_k (L \sqrt{n} \, s_k)^n = (L \sqrt{n})^n m(G) < (L \sqrt{n})^n \varepsilon . $$
:::

::: corollary cor:cvar-c1-measurable
A $C^1$ map $\varphi : U \to \mathbb{R}^n$ carries null sets to null sets, and measurable sets to measurable sets.
:::

::: proof
The open set $U$ is a countable union of closed balls $B_j \subseteq U$. On each $B_j$ the norm $\lVert D\varphi \rVert$ has a maximum $M_j$, and the mean value inequality makes $\varphi$ Lipschitz on $B_j$ with the constant $M_j$. If $m(Z) = 0$, then $\varphi(Z) = \bigcup_j \varphi(Z \cap B_j)$ is null by @thm:cvar-lipschitz-null. A measurable $E \subseteq U$ is $H \cup N$ with $H$ an $F_\sigma$ set and $m(N) = 0$. Write $H = \bigcup_i F_i$ with closed sets $F_i$. Then $H$ is the countable union of the compact sets $F_i \cap B_j$, so $\varphi(H)$ is a countable union of compact sets. So $\varphi(E) = \varphi(H) \cup \varphi(N)$ is measurable.
:::

A point $x \in U$ with $\det D\varphi(x) = 0$ is a critical point of $\varphi$, and $\varphi(x)$ is a critical value. This is not the critical point of a real function in N2 (@def:critical-point), where the gradient is $0$. Here $D\varphi(x)$ is a square matrix that is not invertible.

::: example ex:cvar-fold
The fold $\varphi(x, y) = (x, y^2)$ has $\det D\varphi(x, y) = 2y$. Its critical points form the line $\{ y = 0 \}$, and its critical values form the same line, a null set. Each point $(u, v)$ with $v > 0$ has the two points $(u, \pm\sqrt{v})$ over it.
:::

The next theorem is the easy case of **Sard's theorem for maps of $\mathbb{R}^n$ into $\mathbb{R}^n$**: the set of critical values has measure zero.

::: theorem thm:cvar-sard (Critical values)
Let $\varphi : U \to \mathbb{R}^n$ be $C^1$, and let $C = \{ x \in U : \det D\varphi(x) = 0 \}$. Then $m(\varphi(C)) = 0$.
:::

::: proof
The set $U$ is a countable union of closed cubes $K \subseteq U$, so it is enough to show $m(\varphi(C \cap K)) = 0$. Let $K$ have the side $a$, and let $\varepsilon > 0$. Take $\delta$ from @prop:cvar-cube-image for $K$. Cut $K$ into $k^n$ cubes of side $a / k$ with $2a / k < \delta$. If one of them holds a point $y \in C$, it lies in $Q(y, 2a/k)$, and $m(\varphi(Q(y, 2a/k))) \le \varepsilon (2a / k)^n$. There are at most $k^n$ such cubes, so $m^*(\varphi(C \cap K)) \le \varepsilon \, 2^n a^n$.
:::

::: check chk:cvar-cubes
1. For $\varphi(x, y) = (x^2 - y^2, 2xy)$ find $\det D\varphi(1, 0.5)$, and the area of the parallelogram of the derivative for a square of side $0.4$ centred at $(1, 0.5)$.
2. Is $\psi(x) = \sqrt{|x|}$ Lipschitz on $\mathbb{R}$? Does it carry null sets to null sets?
3. Find the critical points and the critical values of $\varphi(x, y) = (x^2 - y^2, 2xy)$.
:::
