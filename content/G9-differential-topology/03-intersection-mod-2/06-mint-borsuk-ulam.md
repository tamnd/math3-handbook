---
title: Odd maps
---

A map $f$ between spheres is odd if $f(-\mathbf{x}) = -f(\mathbf{x})$. Can an odd map $S^n \to S^n$ be deformed to a constant map? Its degree is always odd, so the answer is no. This fact is the theorem of Borsuk and Ulam [@borsuk1933], and it halves $n$ sets at once.

## The degree of an odd map

::: lemma lem:mint-odd-smooth (Odd maps can be made smooth) {lean="none: a step of the proof of the degree theorem for odd maps"}
Each continuous odd map $f \colon S^m \to S^k$ is homotopic to a smooth odd map.
:::

::: proof
By @lem:trnv-euclidean there is a smooth $g_0 \colon S^m \to \mathbb{R}^{k+1}$ with $|g_0 - f| < 1$. Let $g_1(\mathbf{x}) = \frac12 (g_0(\mathbf{x}) - g_0(-\mathbf{x}))$. This map is smooth and odd. Since $f$ is odd, $|g_1 - f| < 1$, so the segment from $f(\mathbf{x})$ to $g_1(\mathbf{x})$ does not contain $\mathbf{0}$. Divide the points of the segments by their lengths. This is a homotopy from $f$ to $g_1/|g_1|$.
:::

::: theorem thm:mint-odd-map (Odd maps have degree 1) {lean="none: Mathlib has no degree of a smooth map"}
Let $n \geq 1$ and let $f \colon S^n \to S^n$ be continuous and odd. Then $\deg_2 f = 1$.
:::

The proof counts on a half sphere only and compares with its boundary, which is a sphere of dimension one less.

::: proof
By @lem:mint-odd-smooth let $f$ be smooth. Let $H = \{\mathbf{x} \in S^n : x_0 \geq 0\}$, with the boundary $E = \{x_0 = 0\} \cong S^{n-1}$. The image $f(E)$ has measure zero. So by Sard's theorem there is a regular value $\mathbf{a}$ of $f$ with $\mathbf{a} \notin f(E)$. Since $f$ is odd, $-\mathbf{a}$ is a regular value too, and $-\mathbf{a} \notin f(E)$.

If $f(\mathbf{x}) = \mathbf{a}$ with $\mathbf{x} \notin H$, then $-\mathbf{x} \in H$ and $f(-\mathbf{x}) = -\mathbf{a}$. Hence
$$ \# f^{-1}(\mathbf{a}) = \# \{\mathbf{x} \in H : f(\mathbf{x}) = \mathbf{a} \text{ or } f(\mathbf{x}) = -\mathbf{a}\} . $$ {#eq:mint-half-count}
Let $\varphi \colon H \to \mathbf{a}^\perp \cong \mathbb{R}^n$ be the map $\varphi(\mathbf{x}) = f(\mathbf{x}) - (f(\mathbf{x}) \cdot \mathbf{a})\mathbf{a}$. Its zeros are the points in @eq:mint-half-count, and none of them is on $E$. The tangent space of $S^n$ at $\pm\mathbf{a}$ is $\mathbf{a}^\perp$, so $d\varphi$ is $df$ there, and $\mathbf{0}$ is a regular value of $\varphi$. We show by induction on $n$ that the number of zeros is odd.

*$n = 1$.* The half circle $H$ is an interval, and $\varphi$ is a real function on it. At the ends it has opposite values that are not $0$, since $\varphi$ is odd on $E$. At each zero it changes its sign, since the derivative is not $0$. So the number of zeros is odd.

*$n \geq 2$.* By part 3 of @prop:mint-winding the number of zeros is congruent to $W_2(\varphi|_E, \mathbf{0})$. This is the degree of $\varphi/|\varphi| \colon E \to S^{n-1}$, which is an odd map between spheres of dimension $n - 1$. By the induction hypothesis it is $1$.
:::

::: example ex:mint-odd-cube (The cube on the circle)
Let $f(z) = z^3$ on $S^1$ and $\mathbf{a} = i$, and let $H$ be the upper half. This is $\{x_0 \geq 0\}$ if $x_0$ is the imaginary part. On $H$ the values $\pm i$ occur at the angles $30^\circ$, $90^\circ$ and $150^\circ$, with $f = i, -i, i$. The point at $90^\circ$ stands for its opposite at $270^\circ$. So $f^{-1}(i)$ consists of the points at $30^\circ$, $150^\circ$ and $270^\circ$. @fig:mint-odd-map shows this, and the function $\varphi$, the real part of $z^3$, which is $\cos 3\theta$. It goes from $1$ to $-1$ with three zeros.
:::

::: figure fig:mint-odd-map {fig=g9-mint-odd-map width=0.9}
(a) The three points of the upper half circle where $z^3 = \pm i$. The hollow point is the opposite of the point at $90^\circ$, and $z^3 = i$ there. (b) The function $\varphi(\theta) = \cos 3\theta$ on the half circle. Its end values are opposite, so the number of its simple zeros is odd.
:::

## Common zeros

::: corollary cor:mint-common-zero (Theorem of Borsuk and Ulam) {lean="none: Mathlib has no theorem of Borsuk and Ulam"}
Let $n \geq 1$.

1. There is no continuous odd map $S^n \to S^{n-1}$.
2. $n$ continuous odd functions $S^n \to \mathbb{R}$ have a common zero.
3. For each continuous $f \colon S^n \to \mathbb{R}^n$ there is an $\mathbf{x}$ with $f(\mathbf{x}) = f(-\mathbf{x})$.
:::

::: proof
1. Compose such a map with the inclusion of $S^{n-1}$ as the equator of $S^n$. The result is an odd map $S^n \to S^n$ that is not surjective, so its degree is $0$, against @thm:mint-odd-map.
2. If $f = (f_1, \dots, f_n)$ had no zero, $f/|f|$ would be a map as in part 1.
3. Use part 2 for the components of $f(\mathbf{x}) - f(-\mathbf{x})$.
:::

G5 proves part 3 with the cohomology ring of $\mathbb{R}P^n$ (@thm:cup-borsuk-ulam). Here two theorems on parity are enough.

::: corollary cor:mint-ham-sandwich (One hyperplane halves $n$ sets) {lean="none: Mathlib has no theorem of Borsuk and Ulam"}
Let $A_1, \dots, A_n \subset \mathbb{R}^n$ be bounded measurable sets, with $n \geq 1$. There is a hyperplane such that for each $i$ both of its sides contain half of the volume of $A_i$.
:::

::: proof
For $\mathbf{x} = (x_0, \mathbf{x}') \in S^n$ with $\mathbf{x}' \in \mathbb{R}^n$ let $D_{\mathbf{x}} = \{\mathbf{y} \in \mathbb{R}^n : \mathbf{x}' \cdot \mathbf{y} + x_0 > 0\}$, and
$$ f_i(\mathbf{x}) = \operatorname{vol}(A_i \cap D_{\mathbf{x}}) - \operatorname{vol}(A_i \cap D_{-\mathbf{x}}) . $$
Each $f_i$ is odd. It is continuous at the points with $\mathbf{x}' \neq \mathbf{0}$ by dominated convergence, since the hyperplane $\mathbf{x}' \cdot \mathbf{y} + x_0 = 0$ has volume $0$. Near the two points with $\mathbf{x}' = \mathbf{0}$ it is constant, since the sets are bounded and lie on one side. By @cor:mint-common-zero there is a common zero $\mathbf{x}$. If $\mathbf{x}' \neq \mathbf{0}$, the hyperplane of $\mathbf{x}$ halves all sets. If $\mathbf{x}' = \mathbf{0}$, then $f_i(\mathbf{x}) = \pm \operatorname{vol}(A_i) = 0$ for all $i$, and each hyperplane does it.
:::

For $n = 2$ the corollary halves two bounded sets in the plane by one line, and for $n = 3$ three bodies by one plane. For three sets in the plane it fails: three discs whose centres are not on a line have no common halving line.

::: check chk:mint-borsuk-ulam
1. Is there an odd map $S^2 \to S^2$ of degree $0$ modulo 2? Is there an odd map $S^1 \to S^2$?
2. At this moment there are two opposite points of the earth with the same temperature and the same air pressure. What do you assume?
3. In the proof of @thm:mint-odd-map for $n = 1$, where do we use that $\mathbf{a}$ is a regular value?
:::
