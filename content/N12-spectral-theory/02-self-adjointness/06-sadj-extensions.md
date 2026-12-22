---
title: Self-adjoint extensions
---

Let $A$ be closed and symmetric. A self-adjoint operator $B$ with $A \subset B$ is a **self-adjoint extension** of $A$. Taking adjoints in $A \subset B = B^*$ gives $B \subset A^*$, so every self-adjoint extension lies between $A$ and $A^*$, and by von Neumann's formula it is the restriction of $A^*$ to $D(A)$ plus a subspace of $K_+ \oplus K_-$. This section finds the right subspaces.

## The boundary form

For $y, z \in D(A^*)$ let
$$ [y, z] = \langle A^* y, z \rangle - \langle y, A^* z \rangle . $$ {#eq:sadj-boundary-form}
The name comes from differential operators, where this is the boundary term of an integration by parts. The form vanishes if $y$ or $z$ lies in $D(A)$, by the definition of $A^*$. So for $y = x + u_+ + u_-$ and $z = x' + v_+ + v_-$ as in @eq:sadj-von-neumann-formula, only the deficiency parts count, and expanding with $A^* u_\pm = \pm i u_\pm$ gives
$$ [y, z] = 2 i \big( \langle u_-, v_- \rangle - \langle u_+, v_+ \rangle \big) . $$ {#eq:sadj-boundary-form-deficiency}
Let $B$ be an operator with $A \subset B \subset A^*$. Then $B^* \subset A^*$, and a $y \in D(A^*)$ lies in $D(B^*)$ if and only if $\langle y, B z \rangle = \langle A^* y, z \rangle$ for all $z \in D(B)$. Since $B z = A^* z$, this gives
$$ D(B^*) = \{ y \in D(A^*) : [y, z] = 0 \text{ for all } z \in D(B) \} , \qquad B^* = A^* \text{ on } D(B^*) . $$ {#eq:sadj-extension-adjoint}
In particular $B$ is symmetric if and only if $[y, z] = 0$ for all $y, z \in D(B)$.

::: theorem thm:sadj-extensions (Von Neumann's extension theorem)
Let $A$ be closed and symmetric, with deficiency subspaces $K_\pm$.

1. For every unitary map $U$ from $K_+$ onto $K_-$, the operator $A_U$ with
$$ D(A_U) = \{ x + u + U u : x \in D(A), \ u \in K_+ \} , \qquad A_U(x + u + U u) = A x + i u - i U u , $$
is a self-adjoint extension of $A$.
2. Every self-adjoint extension of $A$ is $A_U$ for exactly one $U$.
3. $A$ has a self-adjoint extension if and only if $n_+ = n_-$. If $n_+ = n_- = n < \infty$, the self-adjoint extensions of $A$ are exactly the symmetric operators $B$ with $A \subset B$ and $\dim D(B) / D(A) = n$.
:::

This is **von Neumann's extension theorem**. The dimension of $K_\pm$ is the Hilbert dimension, the cardinality of an orthonormal basis.

::: proof
Part 1. $A_U$ is the restriction of $A^*$ to $D(A_U)$, and for $u, v \in K_+$, @eq:sadj-boundary-form-deficiency gives $[u + U u, v + U v] = 2 i (\langle U u, U v \rangle - \langle u, v \rangle) = 0$. So $A_U$ is symmetric. Let $y = x + u_+ + u_- \in D(A_U^*)$. By @eq:sadj-extension-adjoint, for all $v \in K_+$, $0 = [y, v + U v] = 2 i \big( \langle u_-, U v \rangle - \langle u_+, v \rangle \big) = 2 i \langle U^{-1} u_- - u_+, v \rangle$, since $U^{-1} = U^*$. So $u_+ = U^{-1} u_-$, that is $u_- = U u_+$, and $y \in D(A_U)$. Hence $A_U^* \subset A_U$, and $A_U$ is self-adjoint.

Part 2. Let $B$ be a self-adjoint extension. Then $A \subset B \subset A^*$, and since $D(A) \subset D(B)$, the space $D(B)$ is $D(A) \oplus M$ with $M = D(B) \cap (K_+ \oplus K_-)$. For $u_+ + u_- \in M$, $[y, y] = 0$ and @eq:sadj-boundary-form-deficiency give $\lVert u_+ \rVert = \lVert u_- \rVert$. So $u_+$ determines $u_-$, and $M$ is the graph $\{ u + U u : u \in D_U \}$ of an isometry $U$ from a subspace $D_U \subset K_+$ into $K_-$. If $v \in K_+$ is orthogonal to $D_U$, then $[v, x + u + U u] = -2 i \langle v, u \rangle = 0$ on $D(B)$, so $v \in D(B^*) = D(B)$, that is $v \in D_U$ with $U v = 0$, and $v = 0$. In the same way the range of $U$ is dense in $K_-$. The domain and the range of $U$ are closed, because $M$ is closed in $D(A^*)$ and $U$ is isometric. So $U$ is unitary from $K_+$ onto $K_-$, and $B = A_U$. The map $U$ is determined by $D(B)$.

Part 3. A unitary map from $K_+$ onto $K_-$ exists if and only if the two spaces have the same dimension, so the first claim follows from parts 1 and 2. Let $n_\pm = n < \infty$. Each $A_U$ has $\dim D(A_U) / D(A) = n$. Conversely, let $B \supset A$ be symmetric with $\dim D(B) / D(A) = n$. Then $B \subset B^* \subset A^*$, and as in part 2 the space $M$ is the graph of an isometry from an $n$-dimensional subspace of $K_+$, which is $K_+$, into $K_-$. An isometry between spaces of the same finite dimension is unitary, so $B = A_U$.
:::

If $n_+ = n_- = 0$, the only extension is $A$ itself, which is then self-adjoint. If $n_+ \ne n_-$, there is none. If $n_+ = n_- = n \ge 1$, the self-adjoint extensions form a copy of the unitary group $U(n)$, a manifold of real dimension $n^2$.

::: example ex:sadj-momentum-extensions (The circle of momenta)
For $\bar A_0$ on $(0, 1)$, $K_+ = \mathbb{C} e^{-x}$ and $K_- = \mathbb{C} e^{x}$, and $\lVert e^{x - 1} \rVert = \lVert e^{-x} \rVert$ because $e^{x - 1} = e^{-(1 - x)}$. So the unitary maps are $U e^{-x} = \alpha e^{x - 1}$ with $|\alpha| = 1$, and $D(A_U) = H^1_0(0, 1) \oplus \mathbb{C} f$ with $f(x) = e^{-x} + \alpha e^{x - 1}$. Now $f(0) = 1 + \alpha e^{-1}$ and $f(1) = e^{-1} + \alpha$, so every $u \in D(A_U)$ satisfies $u(1) = \beta u(0)$ with $\beta = \frac{\alpha + e^{-1}}{1 + e^{-1} \alpha}$. For $|\alpha| = 1$ we have $|\alpha + e^{-1}| = |\bar\alpha(\alpha + e^{-1})| = |1 + e^{-1} \bar \alpha| = |1 + e^{-1} \alpha|$, so $|\beta| = 1$, and $\alpha \mapsto \beta$ is a bijection of the unit circle (a Möbius map that fixes the circle). Both $D(A_U)$ and $D(A_\theta)$ with $e^{i\theta} = \beta$ contain $H^1_0(0, 1)$ with codimension $1$, and $D(A_U) \subset D(A_\theta)$, so they are equal. Hence the self-adjoint extensions of $A_0$ are exactly the operators $A_\theta$ of @sec:sadj-opening, $\theta \in [0, 2\pi)$.

On $(0, \infty)$ the indices are $(1, 0)$, and $-i \frac{d}{dx}$ on $C_c^\infty(0, \infty)$ has no self-adjoint extension at all. A particle on a half-line with a wall at $0$ has no momentum observable, though its energy $-\frac{d^2}{dx^2}$ is fine (@exr:sadj-half-line-indices and @sec:sadj-weyl).
:::

## The second derivative on an interval

Let $A = -\frac{d^2}{dx^2}$ on $C_c^\infty(0, 1)$. By @sec:sadj-adjoint, $A^*$ is $-\frac{d^2}{dx^2}$ on $H^2(0, 1)$. The equations $-u'' = \pm i u$ have two independent smooth solutions each, all in $L^2(0, 1)$, so the indices are $(2, 2)$, and the self-adjoint extensions form a copy of $U(2)$, of real dimension $4$. Two integrations by parts give the boundary form for $y, z \in H^2(0, 1)$:
$$ [y, z] = \overline{y(1)} z'(1) - \overline{y'(1)} z(1) - \overline{y(0)} z'(0) + \overline{y'(0)} z(0) . $$ {#eq:sadj-boundary-form-interval}

Let $\beta(u) = (u(0), u'(0), u(1), u'(1)) \in \mathbb{C}^4$. Polynomials of degree $3$ take all values of $\beta$, so $\beta$ is onto. If $x \in D(\bar A)$, then $[z, x] = 0$ for all $z \in H^2(0, 1)$, because $\bar A = A^{**}$; with polynomials $z$ this gives $\beta(x) = 0$. Since $\dim H^2(0, 1) / D(\bar A) = n_+ + n_- = 4 = \dim H^2(0, 1) / \ker \beta$, we get $D(\bar A) = \ker \beta$. By part 3 of @thm:sadj-extensions the self-adjoint extensions are the restrictions of $A^*$ to $\{ u \in H^2(0, 1) : \beta(u) \in L \}$, where $L \subset \mathbb{C}^4$ is a $2$-dimensional subspace on which the form @eq:sadj-boundary-form-interval vanishes. Four families of examples:

1. Dirichlet: $u(0) = u(1) = 0$, the operator $A_D$ of @ex:sadj-dirichlet, with eigenvalues $(k\pi)^2$, $k \ge 1$.
2. Neumann: $u'(0) = u'(1) = 0$, with eigenvalues $(k\pi)^2$, $k \ge 0$, and eigenfunctions $\cos k\pi x$.
3. Periodic: $u(0) = u(1)$ and $u'(0) = u'(1)$, with eigenvalues $(2\pi k)^2$, each of multiplicity $2$ for $k \ge 1$.
4. Robin: $u'(0) = h u(0)$ and $u'(1) = -h u(1)$ for a real $h$. The form @eq:sadj-boundary-form-interval is $-h \overline{y(1)} z(1) + h \overline{y(1)} z(1) - h \overline{y(0)} z(0) + h \overline{y(0)} z(0) = 0$.

For $h = 0$ the Robin condition is the Neumann condition, and as $h \to \infty$ it tends to the Dirichlet condition, since $u(0) = \frac{1}{h} u'(0)$. To find the eigenvalues, note that the condition is symmetric under $x \mapsto 1 - x$, so the eigenfunctions may be taken even or odd about $\frac{1}{2}$. For $\lambda = k^2 > 0$, the even function $\cos k(x - \frac{1}{2})$ and the odd function $\sin k(x - \frac{1}{2})$ satisfy the condition exactly when
$$ F_e(\lambda) = k \sin \tfrac{k}{2} - h \cos \tfrac{k}{2} = 0 , \qquad F_o(\lambda) = \cos \tfrac{k}{2} + \frac{h}{k} \sin \tfrac{k}{2} = 0 . $$ {#eq:sadj-robin-equations}
For $\lambda = -\kappa^2 < 0$ the functions $\cosh$ and $\sinh$ give $F_e = -\kappa \sinh \frac{\kappa}{2} - h \cosh \frac{\kappa}{2}$ and $F_o = \cosh \frac{\kappa}{2} + \frac{h}{\kappa} \sinh \frac{\kappa}{2}$, and at $\lambda = 0$, $F_e = -h$ and $F_o = 1 + \frac{h}{2}$. Both functions are continuous in $\lambda$.

Where do the eigenvalues lie? For $u$ in the domain, an integration by parts gives $\langle u, -u'' \rangle = \int_0^1 |u'|^2 \, dx + h \big( |u(0)|^2 + |u(1)|^2 \big)$, so for $h \ge 0$ all eigenvalues are $\ge 0$. For $h < 0$ a negative root $\lambda = -\kappa^2$ has $\kappa = |h| \tanh \frac{\kappa}{2}$ or $\kappa \tanh \frac{\kappa}{2} = |h|$, and both force $\kappa < 2 |h| + 2$. So a scan from $-(2|h| + 2)^2$ finds all eigenvalues.

::: algorithm alg:sadj-robin-eigenvalues (The Robin eigenvalues by bisection)
1. input: the parameter $h$, the number $n$ of eigenvalues, a step $\delta$ (we use $\delta = 0.01$)
2. let $L = -1$ if $h \ge 0$, and $L = -(2|h| + 2)^2 - 1$ if $h < 0$
3. for each of $F_e$ and $F_o$ of @eq:sadj-robin-equations, walk $\lambda = L, L + \delta, L + 2\delta, \dots$, and when $F$ changes sign on $[\lambda, \lambda + \delta]$, bisect to the width $10^{-12}$ and keep the root
4. stop when each function has $n$ roots, and return the $n$ smallest roots in increasing order
:::

```go file=examples/N12/extensions/extensions.go region=robin
lo := -1.0
if h < 0 {
    lo = -(2*math.Abs(h)+2)*(2*math.Abs(h)+2) - 1
}
var roots []float64
for _, f := range []func(float64) float64{evenFn, oddFn} {
    found := 0
    for a := lo; found < n; a += step {
        b := a + step
        if fa, fb := f(a), f(b); fa == 0 || fa*fb < 0 {
            roots = append(roots, bisect(f, a, b))
            found++
        }
    }
}
sort.Float64s(roots)
return roots[:n]
```

The even and the odd roots are found separately, so two eigenvalues that nearly coincide, as for $h = -10$, are not lost. The table gives the first three eigenvalues; @fig:sadj-robin shows them as $h$ runs over the line.

| $h$ | $\lambda_1$ | $\lambda_2$ | $\lambda_3$ |
| --- | --- | --- | --- |
| $-10$ | $-100.0181$ | $-99.9818$ | $15.0716$ |
| $0$ | $0$ | $9.8696$ | $39.4784$ |
| $10$ | $6.9047$ | $28.1677$ | $65.0787$ |
| $100$ | $9.4865$ | $37.9473$ | $85.3867$ |

For $h = 0$ these are the Neumann values $0$, $\pi^2$ and $4\pi^2$, and as $h \to \infty$ they rise to the Dirichlet values $\pi^2 = 9.8696$, $4\pi^2 = 39.4784$ and $9\pi^2 = 88.8264$. As $h \to -\infty$ the first two fall like $-h^2$ (@exr:sadj-robin-compute).

::: figure fig:sadj-robin {fig=n12-sadj-robin width=0.9}
The first three eigenvalues of $-\frac{d^2}{dx^2}$ on $(0, 1)$ with the Robin condition $u'(0) = h u(0)$, $u'(1) = -h u(1)$, against $\arctan h$, so that the whole line of parameters fits. At $h = 0$ they are the Neumann values $0$, $\pi^2$, $4\pi^2$; as $h \to \infty$ they tend to the Dirichlet values $\pi^2$, $4\pi^2$, $9\pi^2$ (dashed); as $h \to -\infty$ two of them fall to $-\infty$.
:::

## Common mistakes

1. Calling an operator self-adjoint because $\langle y, A x \rangle = \langle A y, x \rangle$ on its domain. This is symmetry; self-adjointness also asks that $D(A^*) = D(A)$, and $A_0$ on $(0, 1)$ shows the gap.
2. Computing $A^*$ from the formula without the domain. The adjoint of $-i \frac{d}{dx}$ is $-i \frac{d}{dx}$ on a domain that depends on the domain of $A$: a smaller $D(A)$ gives a larger $D(A^*)$.
3. Looking for solutions of $A^* u = \pm i u$ only among smooth functions with the boundary conditions of $A$. The solutions lie in $D(A^*)$, which has no boundary conditions where $A$ has the strongest ones.
4. Concluding from $n_+ = n_-$ that the self-adjoint extension is unique. Equal indices give existence; uniqueness needs $n_+ = n_- = 0$.

::: check chk:sadj-extensions
1. Which $\alpha$ in @ex:sadj-momentum-extensions gives the periodic condition $u(1) = u(0)$?
2. Show that the condition $u(0) = 0$, $u'(1) = 0$ gives a self-adjoint extension of $-\frac{d^2}{dx^2}$ on $C_c^\infty(0, 1)$, and find its eigenvalues.
3. Why does the condition $u(0) = u(1) = u'(0) = 0$ not give a self-adjoint extension?
:::
