---
title: Solutions
---

## Check yourself

::: answer chk:rtsp-opening
1. $h_1 - h_2 = 3$ and $h_1 - h_3 = 3$. The others have the values $0, 0, -3, -3$. So the two functions are $\varepsilon_1 - \varepsilon_2$ and $\varepsilon_1 - \varepsilon_3$.
2. $[E_{13}, E_{32}] = E_{12}$, and $(\varepsilon_1 - \varepsilon_3) + (\varepsilon_3 - \varepsilon_2) = \varepsilon_1 - \varepsilon_2$. $[E_{13}, E_{21}] = -E_{23}$, and $(\varepsilon_1 - \varepsilon_3) + (\varepsilon_2 - \varepsilon_1) = \varepsilon_2 - \varepsilon_3$.
3. There are $n(n - 1)$. With $\dim H = n - 1$ the sum is $(n - 1)(n + 1) = n^2 - 1$.
:::

::: answer chk:rtsp-toral
1. Yes. The matrix has the three different eigenvalues $1, -1, 0$, so it is diagonalizable. If $g$ makes it diagonal, then $\operatorname{ad}$ of it is diagonal in the conjugated matrix units. So all its multiples are semisimple elements.
2. Yes. The matrix is upper triangular with the diagonal $-1, 0, 1$. It has three different eigenvalues, and the argument of question 1 applies.
3. Yes. For $x_i \in T_i$ the operator $\operatorname{ad}(x_1 + x_2)$ is $\operatorname{ad} x_1$ on $L_1$ and $\operatorname{ad} x_2$ on $L_2$. Both are diagonalizable, so $x_1 + x_2$ is semisimple.
:::

::: answer chk:rtsp-weights
1. The products $e_ie_j$ with $i \leq j$ are eigenvectors of weight $\varepsilon_i + \varepsilon_j$. So the weights are $2\varepsilon_i$ and $\varepsilon_i + \varepsilon_j$ for $i < j$, all with multiplicity $1$.
2. $H^* = 0$, so the only weight is $0$, with $V_0 = V$ and $L_0 = L$.
3. The eigenvalues $z_i - z_j$ are $0$ for the places in the $2 \times 2$ block, $3$ for $E_{13}, E_{23}$ and $-3$ for $E_{31}, E_{32}$. The weight $0$ has multiplicity $2 + 2 = 4$, from $E_{12}, E_{21}$ and the two dimensions of diagonal matrices. The weights with the values $\pm3$ at $z$ have multiplicity $2$ each, and $4 + 2 + 2 = 8$.
:::

::: answer chk:rtsp-cartan
1. Step 2 fails: $C$ has dimension $4$ and contains $\operatorname{diag}(1, -1, 0)$, which is semisimple and not in $H$. Step 1 and step 3 hold for every toral $H$. Step 4 rests on step 2, and here $C$ contains a copy of $\mathfrak{sl}_2$ and is not nilpotent. Steps 5 and 6 rest on step 4.
2. $\mathbb{C}x$ is abelian. For $u = ax + by$, $[u, x] = -by$ is in $\mathbb{C}x$ only for $b = 0$. So $N_L(\mathbb{C}x) = \mathbb{C}x$, and it is a Cartan subalgebra. $\mathbb{C}y$ is an ideal, so its normalizer is $L$, and it is not a Cartan subalgebra.
3. $t_\alpha = \tfrac16\operatorname{diag}(0, 1, -1)$, since $6\operatorname{tr}(t_\alpha h) = h_2 - h_3$. So $\alpha(t_\alpha) = \tfrac16 + \tfrac16 = \tfrac13$.
:::

::: answer chk:rtsp-decomposition
1. $\kappa(x, x) = 0$, since $\alpha + \alpha = 2\alpha \neq 0$. $\kappa$ is not $0$ on the sum, since for $x \neq 0$ in $L_\alpha$ there is $y \in L_{-\alpha}$ with $\kappa(x, y) \neq 0$.
2. The parts are $\operatorname{diag}(1, 1, -2) \in H$, $E_{12} \in L_{\varepsilon_1 - \varepsilon_2}$ and $2E_{21} \in L_{\varepsilon_2 - \varepsilon_1}$. Only opposite parts pair: $\kappa(x, x) = 6(1 + 1 + 4) + 2 \cdot 6 \cdot 2\operatorname{tr}(E_{12}E_{21}) = 36 + 24 = 60$.
3. The sum is $12$. With $\alpha$ also $-\alpha$ is a weight of the adjoint module, since $\dim L_{-\alpha} = \dim L_\alpha$, and $-\alpha \neq \alpha$. So the roots come in pairs.
:::

::: answer chk:rtsp-sl2
1. No. Since $\dim L_{-\alpha} = 1$, $f_\alpha$ is a multiple of one vector, and $[e_\alpha, f_\alpha] = h_\alpha$ fixes the factor.
2. $\kappa(h_\alpha, h_\alpha) = 4\kappa(t_\alpha, t_\alpha)/\kappa(t_\alpha, t_\alpha)^2 = 4/\kappa(t_\alpha, t_\alpha)$. In $\mathfrak{sl}_3$ this is $4/\tfrac13 = 12$, and $6\operatorname{tr}\operatorname{diag}(1, 1, 0) = 12$.
3. $H^*$ has dimension $1$, so all roots are multiples of one root $\alpha$. By @thm:rtsp-dim-one, $\Phi = \{\alpha, -\alpha\}$, and both root spaces have dimension $1$. There is a root, since $\Phi$ spans $H^*$. So $\dim L = 1 + 2 = 3$.
:::

::: answer chk:rtsp-strings
1. $m = r + q = 3$, so it is $V(3)$. The values are $-3, -1, 1, 3$, and $\beta(h_\alpha) = r - q = 1$.
2. $r - q < 0$, so $q > r \geq 0$ and $q \geq 1$. So $\beta + \alpha$ is in the string.
3. $\alpha_1 - \alpha_2$ is not in the list, $\alpha_1 + \alpha_2$ is, and $\alpha_1 + 2\alpha_2$ is not. So the string is $\alpha_1, \alpha_1 + \alpha_2$, with $r = 0$ and $q = 1$, and $\alpha_1(h_{\alpha_2}) = -1$.
:::

::: answer chk:rtsp-euclidean
1. $h_\beta = \operatorname{diag}(1, 0, -1)$, so $\langle\alpha, \beta\rangle = \alpha(h_\beta) = 1$. $h_\alpha = \operatorname{diag}(1, -1, 0)$, so $\langle\beta, \alpha\rangle = 1$. With $(\alpha, \alpha) = (\beta, \beta) = \tfrac13$ we get $(\alpha, \beta) = \tfrac16$ and $\cos\theta = \tfrac12$, so the angle is $60$ degrees.
2. $\Phi = \{\alpha, -\alpha\}$, and the sum of the squares is $4 + 4 = 8$. So $1/(\alpha, \alpha) = 2$ and $(\alpha, \alpha) = \tfrac12$.
3. Both numbers are $(\alpha, \beta)$ times a number that is not $0$, so each is $0$ exactly when $(\alpha, \beta) = 0$.
:::

::: answer chk:rtsp-classical
1. For $\mathfrak{so}_6$, $n = 3$ and $2n(n - 1) = 12$. For $\mathfrak{sl}_4$ there are $4 \cdot 3 = 12$. In both cases $\dim H = 3$. Both algebras have dimension $15$.
2. Let $\beta = \varepsilon_1 - \varepsilon_2$ and $\alpha = 2\varepsilon_2$. Then $\beta + \alpha = \varepsilon_1 + \varepsilon_2$ is a root, and $\beta + 2\alpha$ and $\beta - \alpha = \varepsilon_1 - 3\varepsilon_2$ are not. So $r = 0$, $q = 1$ and $r - q = -1$. The coroot is $a_2$, and $\beta(a_2) = -1$.
3. With $1' = 3$ and $2' = 4$ they are $x = E_{14} - E_{23}$ and $y = E_{12} - E_{43}$. In $xy$ the products are $E_{14}E_{43} = E_{13}$ with the sign $-1$, and the others are $0$, so $xy = -E_{13}$. In $yx$ the only nonzero product is $E_{12}E_{23}$ with the sign $-1$, so $yx = -E_{13}$. So $[x, y] = 0$.
:::

## Exercises

::: solution exr:rtsp-sl3-roots
We have $\varepsilon_1 - \varepsilon_3 = \alpha_1 + \alpha_2$. The values follow from $h_1 - h_2 = 4$ and $h_2 - h_3 = 1$.

| Root | Combination | Root vector | Value |
| --- | --- | --- | --- |
| $\varepsilon_1 - \varepsilon_2$ | $\alpha_1$ | $E_{12}$ | $4$ |
| $\varepsilon_2 - \varepsilon_3$ | $\alpha_2$ | $E_{23}$ | $1$ |
| $\varepsilon_1 - \varepsilon_3$ | $\alpha_1 + \alpha_2$ | $E_{13}$ | $5$ |
| $\varepsilon_2 - \varepsilon_1$ | $-\alpha_1$ | $E_{21}$ | $-4$ |
| $\varepsilon_3 - \varepsilon_2$ | $-\alpha_2$ | $E_{32}$ | $-1$ |
| $\varepsilon_3 - \varepsilon_1$ | $-\alpha_1 - \alpha_2$ | $E_{31}$ | $-5$ |
:::

::: solution exr:rtsp-toral-sl2
1. The subalgebra $0$ is toral. If $x \neq 0$ is semisimple, all its multiples are semisimple and commute, so $\mathbb{C}x$ is toral. Now let $T$ be toral. It is abelian, so for $x \neq 0$ in $T$ it lies in the space of the elements that commute with $x$. By @ex:rtsp-toral-sl2 this space is $\mathbb{C}x$. So $T = \mathbb{C}x$, and $x$ is semisimple.
2. By @ex:ssla-sl2-types an element that is not $0$ is semisimple exactly when its determinant is not $0$. For $e + h = \begin{bmatrix} 1 & 1 \\ 0 & -1 \end{bmatrix}$ it is $-1$, and for $e - f = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$ it is $1$. So these two lines are toral. For $h + e - f = \begin{bmatrix} 1 & 1 \\ -1 & -1 \end{bmatrix}$ it is $-1 + 1 = 0$, so this line is not toral.
:::

::: solution exr:rtsp-a2-strings
The four roots are $\pm\alpha_1$ and $\pm(\alpha_1 + \alpha_2)$.

- $\alpha = \alpha_1$: $\alpha_2 + \alpha_1$ is a root, $\alpha_2 + 2\alpha_1$ and $\alpha_2 - \alpha_1$ are not. The string is $\alpha_2, \alpha_2 + \alpha_1$, with $r = 0$, $q = 1$. With $h_\alpha = \operatorname{diag}(1, -1, 0)$, $\alpha_2(h_\alpha) = -1$.
- $\alpha = -\alpha_1$: the same two roots, with $r = 1$, $q = 0$ and $\alpha_2(h_\alpha) = 1$.
- $\alpha = \alpha_1 + \alpha_2$: $\alpha_2 - \alpha = -\alpha_1$ is a root, $\alpha_2 - 2\alpha$ and $\alpha_2 + \alpha$ are not. The string is $-\alpha_1, \alpha_2$, with $r = 1$, $q = 0$. With $h_\alpha = \operatorname{diag}(1, 0, -1)$, $\alpha_2(h_\alpha) = 0 + 1 = 1$.
- $\alpha = -\alpha_1 - \alpha_2$: the same two roots, with $r = 0$, $q = 1$ and $\alpha_2(h_\alpha) = -1$.

In all four cases $r - q = \alpha_2(h_\alpha)$.
:::

::: solution exr:rtsp-tensor-dual
Let $e_1^*, e_2^*, e_3^*$ be the dual basis. On the dual module $(he_j^*)(v) = -e_j^*(hv)$, so $e_j^*$ has the weight $-\varepsilon_j$. So $e_i \otimes e_j^*$ has the weight $\varepsilon_i - \varepsilon_j$. The weights are the six functions $\varepsilon_i - \varepsilon_j$ with $i \neq j$, with multiplicity $1$, and $0$ with multiplicity $3$, from $e_1 \otimes e_1^*$, $e_2 \otimes e_2^*$, $e_3 \otimes e_3^*$. The sum is $6 + 3 = 9$.

The adjoint module has the same six weights with multiplicity $1$, and $0$ with multiplicity $\dim H = 2$. The difference is one weight $0$. It comes from the scalar matrices: $\mathbb{C}^3 \otimes (\mathbb{C}^3)^* \cong \mathfrak{gl}_3 = \mathfrak{sl}_3 \oplus \mathbb{C}I$.
:::

::: solution exr:rtsp-toral-abelian
Let $T$ be toral. As in the first proof, $\operatorname{ad} x$ is diagonalizable on $T$ for $x \in T$. If it is not $0$ there, then there are $y \neq 0$ in $T$ and $a \neq 0$ with $[x, y] = ay$.

The space $K = \mathbb{C}\operatorname{ad} x + \mathbb{C}\operatorname{ad} y$ is a subalgebra of $\mathfrak{gl}(L)$, since $[\operatorname{ad} x, \operatorname{ad} y] = a\operatorname{ad} y$. Its derived algebra is $\mathbb{C}\operatorname{ad} y$, which is abelian. So $K$ is solvable. By @cor:nsol-triangular there is a basis of $L$ in which $\operatorname{ad} x$ and $\operatorname{ad} y$ are upper triangular. Then $a\operatorname{ad} y$, as a commutator of upper triangular matrices, has diagonal $0$. So $\operatorname{ad} y$ is nilpotent. It is also diagonalizable, since $y \in T$. So $\operatorname{ad} y = 0$ and $ay = [x, y] = -(\operatorname{ad} y)(x) = 0$. This contradicts $a \neq 0$ and $y \neq 0$.
:::

::: solution exr:rtsp-additive
Let $\varphi : L \otimes V \to V$ be the linear map with $\varphi(x \otimes v) = xv$. For $y \in L$,
$$ \varphi(y(x \otimes v)) = \varphi([y, x] \otimes v + x \otimes yv) = [y, x]v + x(yv) = y(xv) = y\varphi(x \otimes v) . $$
So $\varphi$ is a homomorphism of modules. Let $x \in L_\alpha$, $v \in V_\mu$ and $h \in H$. Then $h(x \otimes v) = \alpha(h)x \otimes v + x \otimes \mu(h)v = (\alpha + \mu)(h)\,x \otimes v$. A homomorphism of modules maps the weight space of $\alpha + \mu$ into the weight space of $\alpha + \mu$, since $h\varphi(u) = \varphi(hu)$. So $xv = \varphi(x \otimes v) \in V_{\mu + \alpha}$.
:::

::: solution exr:rtsp-orthogonality
Let $x \in L_\alpha$ and $y \in L_\beta$ with $\alpha + \beta \neq 0$. By @prop:rtsp-additive, $\operatorname{ad} y$ maps $L_\gamma$ into $L_{\gamma + \beta}$, and $\operatorname{ad} x \operatorname{ad} y$ maps $L_\gamma$ into $L_{\gamma + \alpha + \beta}$, for every weight $\gamma$. Take a basis of $L$ from bases of its weight spaces. The image of a basis vector of $L_\gamma$ lies in a different weight space, or is $0$, so its own coefficient in the image is $0$. So all diagonal entries of the matrix of $\operatorname{ad} x \operatorname{ad} y$ are $0$, and $\kappa(x, y) = 0$.
:::

::: solution exr:rtsp-sp4
By @ex:lalg-block-shapes the elements of $\mathfrak{sp}_4$ are $\begin{bmatrix} A & B \\ C & -A^T \end{bmatrix}$ with $B$ and $C$ symmetric. So
$$ x = \begin{bmatrix} a & c & p & q \\ d & b & q & r \\ u & v & -a & -d \\ v & w & -c & -b \end{bmatrix} . $$
There are ten parameters. $H$ is given by $a$ and $b$, that is, $h = \operatorname{diag}(a, b, -a, -b)$ with $\varepsilon_1(h) = a$ and $\varepsilon_2(h) = b$. The place $(i, j)$ is multiplied by the difference of the entries $i$ and $j$ of $h$.

| Parameter | Matrix | Root |
| --- | --- | --- |
| $c$ | $E_{12} - E_{43}$ | $\varepsilon_1 - \varepsilon_2$ |
| $d$ | $E_{21} - E_{34}$ | $\varepsilon_2 - \varepsilon_1$ |
| $p$ | $E_{13}$ | $2\varepsilon_1$ |
| $q$ | $E_{14} + E_{23}$ | $\varepsilon_1 + \varepsilon_2$ |
| $r$ | $E_{24}$ | $2\varepsilon_2$ |
| $u$ | $E_{31}$ | $-2\varepsilon_1$ |
| $v$ | $E_{32} + E_{41}$ | $-\varepsilon_1 - \varepsilon_2$ |
| $w$ | $E_{42}$ | $-2\varepsilon_2$ |

In each row with two places both differences agree. For $q$ they are $a - (-b)$ at $(1, 4)$ and $b - (-a)$ at $(2, 3)$. Each $\operatorname{ad} h$ is diagonal in the basis of the table and a basis of $H$, so $H$ is toral. The eight functions are different and not $0$, so the elements that commute with $H$ are those with only $a$ and $b$. So $H$ is maximal toral, and each root space is the line of the matrix in its row.
:::

::: solution exr:rtsp-sln-length
Let $\alpha = \varepsilon_i - \varepsilon_j$, with $h_\alpha = E_{ii} - E_{jj}$. For $\gamma = \varepsilon_k - \varepsilon_l$ the number $\gamma(h_\alpha)$ is the entry of $h_\alpha$ in place $k$ minus the entry in place $l$.

- It is $2$ only for $\gamma = \alpha$, and $-2$ only for $\gamma = -\alpha$.
- It is $1$ for $k = i$ and $l \neq i, j$, and for $l = j$ and $k \neq i, j$. These are $2(n - 2)$ roots. In the same way it is $-1$ for $2(n - 2)$ roots.
- It is $0$ when $k$ and $l$ are both different from $i$ and $j$. These are $(n - 2)(n - 3)$ roots.

The total is $2 + 4(n - 2) + (n - 2)(n - 3) = n^2 - n$, as it must be. The sum of the squares is $2 \cdot 4 + 4(n - 2) = 4n$. So $1/(\alpha, \alpha) = \tfrac14 \cdot 4n = n$.
:::

::: solution exr:rtsp-direct-sum
For $x_i \in L_i$ the operator $\operatorname{ad}(x_1 + x_2)$ acts on $L_1$ as $\operatorname{ad} x_1$ and on $L_2$ as $\operatorname{ad} x_2$. So for $h_i \in H_i$ the element $h_1 + h_2$ is semisimple, and $H$ is toral. If $x_1 + x_2$ commutes with $H$, then $x_i$ commutes with $H_i$, so $x_i \in C_{L_i}(H_i) = H_i$ by @thm:rtsp-centralizer. So $C_L(H) = H$. A larger toral subalgebra would be abelian and would lie in $C_L(H)$, so $H$ is maximal.

For $\alpha \in \Phi_1$ let $\tilde\alpha \in H^*$ be the function $h_1 + h_2 \mapsto \alpha(h_1)$, and define $\tilde\beta$ for $\beta \in \Phi_2$ in the same way. For $x \in (L_1)_\alpha$, $[h_1 + h_2, x] = \alpha(h_1)x$. So these root spaces belong to the weights $\tilde\alpha$, and $L$ is the sum of $H$ and the spaces for all $\tilde\alpha$ and $\tilde\beta$. So the roots of $L$ are the functions $\tilde\alpha$ and $\tilde\beta$.

The Killing form of $L$ is $0$ between $L_1$ and $L_2$, since $\operatorname{ad} x_1 \operatorname{ad} x_2 = 0$ on $L$. On $L_1$ it is the Killing form of $L_1$ (@prop:kill-ideal-restriction). So for $\alpha \in \Phi_1$ the element $t_{\tilde\alpha}$ is $t_\alpha \in H_1$: it has the right values on $H_1$, and it gives $0$ on $H_2$. So $(\tilde\beta, \tilde\alpha) = \tilde\beta(t_{\tilde\alpha}) = 0$.
:::

::: solution exr:rtsp-compute
The test `TestPrint` of the package calls `Roots` on `SP(2)` and `SO(5)`, and prints each root by its values on $a_1$ and $a_2$, with the diagonal of its coroot. Run it with `go test ./A9/roots -run TestPrint -v` in the folder `examples`. The output for one root of each pair is as follows. The negatives have the opposite coroots.

| Algebra | Values on $a_1, a_2$ | Root | Diagonal of the coroot | In $a_1, a_2$ |
| --- | --- | --- | --- | --- |
| $\mathfrak{sp}_4$ | $2, 0$ | $2\varepsilon_1$ | $1, 0, -1, 0$ | $a_1$ |
| $\mathfrak{sp}_4$ | $0, 2$ | $2\varepsilon_2$ | $0, 1, 0, -1$ | $a_2$ |
| $\mathfrak{sp}_4$ | $1, 1$ | $\varepsilon_1 + \varepsilon_2$ | $1, 1, -1, -1$ | $a_1 + a_2$ |
| $\mathfrak{sp}_4$ | $1, -1$ | $\varepsilon_1 - \varepsilon_2$ | $1, -1, -1, 1$ | $a_1 - a_2$ |
| $\mathfrak{so}_5$ | $1, 0$ | $\varepsilon_1$ | $2, 0, -2, 0, 0$ | $2a_1$ |
| $\mathfrak{so}_5$ | $0, 1$ | $\varepsilon_2$ | $0, 2, 0, -2, 0$ | $2a_2$ |
| $\mathfrak{so}_5$ | $1, 1$ | $\varepsilon_1 + \varepsilon_2$ | $1, 1, -1, -1, 0$ | $a_1 + a_2$ |
| $\mathfrak{so}_5$ | $1, -1$ | $\varepsilon_1 - \varepsilon_2$ | $1, -1, -1, 1, 0$ | $a_1 - a_2$ |

The last column agrees with @eq:rtsp-classical-coroots. For each root $\alpha$ the value $\alpha(h_\alpha)$ is $2$: for example, $2\varepsilon_1$ has the value $2 \cdot 1$ at $a_1$, and $\varepsilon_1$ has the value $2$ at $2a_1$.
:::

::: solution exr:rtsp-lean
```lean
import Mathlib

open LieAlgebra LieModule

example (K L : Type*) [Field K] [CharZero K] [LieRing L] [LieAlgebra K L]
    [FiniteDimensional K L] [LieAlgebra.IsKilling K L]
    (H : LieSubalgebra K L) [H.IsCartanSubalgebra] [IsTriangularizable K H L]
    (α : Weight K H L) (hα : α.IsNonZero) :
    Module.finrank K (rootSpace H α) = 1 :=
  LieAlgebra.IsKilling.finrank_rootSpace_eq_one α hα
```

`IsKilling` says that the Killing form is nondegenerate. `IsTriangularizable` says that the elements of $H$ act on $L$ with all eigenvalues in $K$, which is automatic over $\mathbb{C}$. In Mathlib a `Weight` is a function with a nonzero weight space, so `hα` makes it a root.
:::

::: solution exr:rtsp-dim-one
Let $e, h, f$ be the triple of $\alpha$, with $h = h_\alpha$, and let
$$ P = \mathbb{C}f \oplus H \oplus \bigoplus_{k \geq 1} L_{k\alpha} . $$
*$P$ is stable under $\operatorname{ad} e$, $\operatorname{ad} f$ and $\operatorname{ad} h$.* For $\operatorname{ad} h$ this holds for each summand. $\operatorname{ad} e$ maps $f$ to $h \in H$, $H$ into $L_\alpha$ and $L_{k\alpha}$ into $L_{(k + 1)\alpha}$. $\operatorname{ad} f$ maps $f$ to $0$, $H$ into $\mathbb{C}f$, $L_\alpha$ into $H$ and $L_{k\alpha}$ into $L_{(k - 1)\alpha}$ for $k \geq 2$.

*The trace.* On $P$ we have $\operatorname{ad} h = [\operatorname{ad} e, \operatorname{ad} f]$, so its trace is $0$. On the summands $h$ acts by the numbers $-2$, $0$ and $2k$. So
$$ 0 = -2 + 2\dim L_\alpha + 4\dim L_{2\alpha} + 6\dim L_{3\alpha} + \dots . $$
Since $\dim L_\alpha \geq 1$, we get $\dim L_\alpha = 1$ and $L_{k\alpha} = 0$ for $k \geq 2$. This holds for every root. So $k\alpha \notin \Phi$ for integers $k \geq 2$, and by @lem:rtsp-root-facts also for $k \leq -2$.

*All complex multiples.* Let $c\alpha \in \Phi$ with $c \in \mathbb{C}$. Then $c \neq 0$. The eigenvalues of $h_\alpha$ on the module $L$ are integers (@cor:ssla-integer-eigenvalues), so $2c = (c\alpha)(h_\alpha) \in \mathbb{Z}$. For the root $\gamma = c\alpha$ we have $\alpha = \tfrac1c\gamma$, so also $\tfrac2c \in \mathbb{Z}$. The integers $2c$ and $2/c$ have the product $4$, so $2c \in \{\pm1, \pm2, \pm4\}$. The case $c = \pm2$ was excluded. If $c = \pm\tfrac12$, then $\alpha = \pm2\gamma$, which was excluded for the root $\gamma$. So $c = \pm1$.
:::

::: solution exr:rtsp-string
Let $e, h, f$ be the triple of $\alpha$. Let $a \leq i \leq b$ be a run as in the exercise, and $R$ the sum of its root spaces. Since $L_{\beta + (a - 1)\alpha} = 0$ and $L_{\beta + (b + 1)\alpha} = 0$, $R$ is stable under $\operatorname{ad} e$ and $\operatorname{ad} f$. So the trace of $\operatorname{ad} h = [\operatorname{ad} e, \operatorname{ad} f]$ on $R$ is $0$. The root spaces have dimension $1$, so
$$ 0 = \sum_{i=a}^b (\beta(h) + 2i) = (b - a + 1)(\beta(h) + a + b), \qquad \beta(h) = -(a + b) . $$

*Parts 1 and 2.* Suppose there are two different runs, $a \leq i \leq b$ and $a' \leq i \leq b'$, with $b < a'$. Then $a < a'$ and $b < b'$, but $a + b = -\beta(h) = a' + b'$. This is a contradiction. So there is one run. It contains $0$, so $a = -r$ and $b = q$ with $r, q \geq 0$, and $\beta(h) = r - q$.

*Part 3.* Let $\alpha + \beta \in \Phi$, so $q \geq 1$. Suppose $[e, L_\beta] = 0$. Then the sum of the $L_{\beta + i\alpha}$ with $-r \leq i \leq 0$ is stable under $\operatorname{ad} e$ and $\operatorname{ad} f$. The same trace argument gives $\beta(h) = r$. But $\beta(h) = r - q$, so $q = 0$, a contradiction. So $[e, L_\beta]$ is a nonzero subspace of the line $L_{\alpha + \beta}$, and it is equal to it.
:::

::: solution exr:rtsp-so-odd
Let $L = \mathfrak{so}_{2n+1}$, the operators $x$ of $V$ with $B(xu, u') + B(u, xu') = 0$.

*The image lies in $L$.* Let $y = \varphi(v \wedge w)$. The map $(v, w) \mapsto y$ is bilinear and alternating, so $\varphi$ is defined on $\Lambda^2V$. Now $B(yu, u') = B(w, u)B(v, u') - B(v, u)B(w, u')$. Exchanging $u$ and $u'$ changes the sign, so $B(yu, u') + B(u, yu') = 0$.

*$\varphi$ is a homomorphism.* For $x \in L$, use $B(w, xu) = -B(xw, u)$:
$$ \begin{aligned} [x, y]u &= x(yu) - y(xu) \\ &= B(w, u)xv - B(v, u)xw + B(xw, u)v - B(xv, u)w \\ &= \varphi(xv \wedge w)u + \varphi(v \wedge xw)u . \end{aligned} $$
So $[x, \varphi(v \wedge w)] = \varphi(x(v \wedge w))$.

*$\varphi$ is bijective.* For a basis vector $e_a$ let $e_{\bar a}$ be the one with $B(e_a, e_{\bar a}) = 1$, so $\bar i = i'$, $\overline{i'} = i$, $\bar o = o$. Then $\varphi(e_a \wedge e_b) = E_{a\bar b} - E_{b\bar a}$. For different pairs $a \neq b$ these matrices are independent, since they use different places. So $\varphi$ is injective. Both spaces have dimension $n(2n + 1)$, so $\varphi$ is an isomorphism.

*The roots.* $V$ has the weights $\varepsilon_i, -\varepsilon_i, 0$, each with multiplicity $1$. If $v$ and $w$ have the weights $\mu$ and $\nu$, then $v \wedge w$ has the weight $\mu + \nu$. So the weights of $\Lambda^2V$ are the sums over the pairs of two different basis vectors. The pairs $\varepsilon_i, -\varepsilon_i$ give the weight $0$ with multiplicity $n = \dim H$. The others are $\pm\varepsilon_i \pm \varepsilon_j$ with $i < j$, and $\pm\varepsilon_i + 0$, each once. So $\Phi$ has $4 \cdot \tfrac12n(n - 1) + 2n = 2n^2$ elements, as in the table.
:::

::: solution exr:rtsp-nilpotent-cartan
1. $K$ acts on the quotient space $L/K$ by $y(x + K) = [y, x] + K$, which is well defined since $[K, K] \subseteq K$. For $y \in K$ the operator $\operatorname{ad} y$ is nilpotent on $L$, since $L$ is nilpotent. So $y$ acts on $L/K$ as a nilpotent operator. Since $L/K \neq 0$, @thm:nsol-engel-common gives a vector $x + K \neq 0$ that all $y \in K$ map to $0$. This says that $x \notin K$ and $[y, x] \in K$ for all $y \in K$. So $x \in N_L(K)$ and $x \notin K$.
2. $L$ is nilpotent, and $N_L(L) = L$. So $L$ is a Cartan subalgebra. A subalgebra $K \neq L$ is not equal to its normalizer by part 1, so it is not one. In the Heisenberg algebra let $x = ap + bq + cz$. Then $[x, p] = -bz$, which lies in $\mathbb{C}p$ only for $b = 0$. So $N_L(\mathbb{C}p) = \mathbb{C}p \oplus \mathbb{C}z$, which is larger than $\mathbb{C}p$.
:::

::: solution exr:rtsp-sln-conjugate
1. Each $x \in T$ is a semisimple element of $\mathfrak{sl}_n$, so it acts on $\mathbb{C}^n$ by a diagonalizable matrix (@thm:ssla-preserve-jordan). By @prop:rtsp-weight-decomposition, $\mathbb{C}^n$ has a basis of common eigenvectors $v_1, \dots, v_n$ of $T$. Multiply $v_1$ by a number so that the matrix $P$ with these columns has determinant $1$. Then $P^{-1}xP$ is diagonal of trace $0$ for all $x \in T$. Put $g = P^{-1}$.

2. The map $x \mapsto gxg^{-1}$ is an automorphism of $\mathfrak{sl}_n$. So it maps a maximal toral subalgebra $T$ onto a maximal toral subalgebra, and by part 1 this lies in $D$. $D$ is toral, so $gTg^{-1} = D$ and $T = g^{-1}Dg$.

3. Let $x \in K$. By @thm:ssla-abstract-jordan, $\operatorname{ad} x_s$ is the diagonalizable part of $\operatorname{ad} x$. So it is a polynomial in $\operatorname{ad} x$ (@thm:minp-jordan-chevalley). It has no constant term: for $x \neq 0$ the equation $[x, x] = 0$ shows that $0$ is an eigenvalue of $\operatorname{ad} x$, and $\operatorname{ad} x_s$ is $0$ on its eigenvector $x$. So the polynomial has the value $0$ at $0$. Since $[x, K] \subseteq K$, we get $[x_s, K] \subseteq K$. So $x_s \in N(K) = K$, and $x_n = x - x_s \in K$.

$K$ is nilpotent, so $\operatorname{ad} x$ is nilpotent on $K$. So $\operatorname{ad} x_s$, a polynomial in $\operatorname{ad} x$ without constant term, is nilpotent on $K$. It is also diagonalizable. So $[x_s, K] = 0$. By @prop:rtsp-commuting-toral, the span $T$ of the $x_s$ is a toral subalgebra. It lies in $K$, and $[T, K] = 0$. Each element of $T$ is semisimple and in $K$, so it is its own part $x_s$. So $T$ is the set of the $x_s$.

4. Let $\mathbb{C}^n = V_1 \oplus \dots \oplus V_r$ be the decomposition into the weight spaces of $T$. Since $K$ commutes with $T$, each $V_i$ is stable under $K$. On $V_i$ every $x \in K$ has one eigenvalue, that of $x_s$, since $x_n$ is nilpotent and commutes with $x_s$. By @cor:nsol-triangular choose in each $V_i$ a basis in which $K$ is upper triangular. Together they form a basis of $\mathbb{C}^n$. Let $\mathfrak{n}$ be the set of the matrices that map each $V_i$ into itself and are strictly upper triangular there. So $x_n \in \mathfrak{n}$ for $x \in K$, and $K = T \oplus \mathfrak{m}$ with $\mathfrak{m} = K \cap \mathfrak{n}$.

*$\mathfrak{m} = \mathfrak{n}$.* The algebra $\mathfrak{n}$ is nilpotent. If $\mathfrak{m} \neq \mathfrak{n}$, then by @exr:rtsp-nilpotent-cartan there is $y \in \mathfrak{n}$, $y \notin \mathfrak{m}$, with $[y, \mathfrak{m}] \subseteq \mathfrak{m}$. Also $[y, T] = 0$, since $T$ acts on each $V_i$ by scalars. So $y \in N(K) = K$ and $y \in K \cap \mathfrak{n} = \mathfrak{m}$, a contradiction.

*All $V_i$ have dimension $1$.* Suppose $\dim V_i \geq 2$. Let $u$ be the diagonal matrix with the entries $1, -1$ at the first two basis vectors of $V_i$ and $0$ elsewhere. It has trace $0$, it commutes with $T$, and $[u, \mathfrak{n}] \subseteq \mathfrak{n}$. So $u \in N(K) = K = T \oplus \mathfrak{n}$. But the elements of $T \oplus \mathfrak{n}$ have equal diagonal entries on $V_i$, a contradiction.

So $\mathfrak{n} = 0$ and $K = T$ is a toral subalgebra. It is maximal: a larger toral subalgebra is abelian, so it lies in $N(K) = K$. By part 2, $K$ is conjugate to $D$.
:::

::: solution exr:rtsp-g2
1. Since $\beta(h_\alpha) = -3 \neq \pm2$, we have $\beta \neq \pm\alpha$. Let $r - q = \beta(h_\alpha) = -3$ for the string of $\beta$ along $\alpha$. So $q \geq 3$, and $\beta + \alpha$, $\beta + 2\alpha$, $\beta + 3\alpha$ are roots. The value of $\gamma = 3\alpha + \beta$ at $h_\beta$ is $3 \cdot (-1) + 2 = -1$. By @cor:rtsp-reflection-closed, $\gamma + \beta = 3\alpha + 2\beta$ is a root. With each root its negative is a root. This gives the $12$ functions. They are different, since $\alpha$ and $\beta$ are independent.

2. From $2(\beta, \alpha)/(\alpha, \alpha) = -3$ and $2(\beta, \alpha)/(\beta, \beta) = -1$ we get $(\beta, \beta) = 3(\alpha, \alpha)$. Choose the unit such that $(\alpha, \alpha) = 1$. Then $(\beta, \beta) = 3$ and $(\alpha, \beta) = -\tfrac32$. So $\cos\theta = -\tfrac{3}{2\sqrt3} = -\tfrac{\sqrt3}{2}$, and the angle from $\alpha$ to $\beta$ is $150$ degrees. In coordinates $\alpha = (1, 0)$ and $\beta = (-\tfrac32, \tfrac{\sqrt3}{2})$. This gives:

| Root | Vector | Squared length | Angle |
| --- | --- | --- | --- |
| $\alpha$ | $(1, 0)$ | $1$ | $0$ |
| $3\alpha + \beta$ | $(\tfrac32, \tfrac{\sqrt3}{2})$ | $3$ | $30$ |
| $2\alpha + \beta$ | $(\tfrac12, \tfrac{\sqrt3}{2})$ | $1$ | $60$ |
| $3\alpha + 2\beta$ | $(0, \sqrt3)$ | $3$ | $90$ |
| $\alpha + \beta$ | $(-\tfrac12, \tfrac{\sqrt3}{2})$ | $1$ | $120$ |
| $\beta$ | $(-\tfrac32, \tfrac{\sqrt3}{2})$ | $3$ | $150$ |

With the negatives there is one of the $12$ vectors at every multiple of $30$ degrees. Suppose there is one more root $\gamma$. By @thm:rtsp-dim-one it is not a multiple of any of them. So it makes an angle $\theta$ with $0 < \theta \leq 15$ degrees with some $\delta$ of the $12$ roots. Then
$$ \langle\gamma, \delta\rangle\langle\delta, \gamma\rangle = \frac{4(\gamma, \delta)^2}{(\gamma, \gamma)(\delta, \delta)} = 4\cos^2\theta . $$
The left side is an integer. The right side is less than $4$ and at least $4\cos^2 15^\circ = 2 + \sqrt3 > 3.7$. This is a contradiction. So $\Phi$ has exactly $12$ elements.

3. On $H$ the operator $\operatorname{ad} h$ is $0$, and on each $L_\gamma$, of dimension $1$, it is $\gamma(h)$. So $\dim L = 2 + 12 = 14$, and the characteristic polynomial is
$$ \begin{gathered} t^2(t^2 - a^2)(t^2 - b^2)(t^2 - (a + b)^2)(t^2 - (2a + b)^2) \\ {} \cdot (t^2 - (3a + b)^2)(t^2 - (3a + 2b)^2) . \end{gathered} $$
The exercise shows what $L$ must look like. That such an algebra exists is a separate fact, which Chapter 9 proves.
:::
