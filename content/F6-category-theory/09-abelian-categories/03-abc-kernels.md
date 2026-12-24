---
title: Kernels and cokernels
---

This section defines the kernel and the cokernel of a morphism in a category with a zero object, by universal properties. A kernel is an equalizer with the zero morphism, and it is a monomorphism. In a preadditive category, a morphism is a monomorphism exactly when its kernel is zero. For integer matrices, the Smith normal form computes both the kernel and the cokernel.

## The definition

The kernel of a homomorphism $f \colon A \to B$ of abelian groups is a subgroup $K$ with the inclusion $k \colon K \to A$, and $f \circ k = 0$. Each homomorphism $g \colon W \to A$ with $f \circ g = 0$ takes its values in $K$, so $g = k \circ u$ for exactly one $u \colon W \to K$. This property names $k$ up to isomorphism without elements.

::: definition def:abc-kernel (Kernel and cokernel)
Let $\mathcal{C}$ be a category with a zero object, and let $f \colon X \to Y$ be a morphism. A **kernel of a morphism** $f$ is a morphism $k \colon K \to X$ with $f k = 0$, such that for each morphism $g \colon W \to X$ with $f g = 0$ there is exactly one $u \colon W \to K$ with $g = k u$. A **cokernel** of $f$ is a morphism $c \colon Y \to C$ with $c f = 0$, such that for each $h \colon Y \to V$ with $h f = 0$ there is exactly one $v \colon C \to V$ with $h = v c$.
:::

::: lean def:abc-kernel
:::

We write $\ker f \to X$ for a kernel and $Y \to \operatorname{coker} f$ for a cokernel, and we also write $\ker f$ and $\operatorname{coker} f$ for their objects. A kernel of $f$ is an [[equalizer]] of $f$ and $0 \colon X \to Y$ (@def:lim-equalizer), since $f g = 0 g$ says $f g = 0$. In $\mathsf{Ab}$ this is @prop:lim-kernel-equalizer. A cokernel is a [[coequalizer]] of $f$ and $0$. So a kernel is unique up to a unique isomorphism, like each [[categorical-limit|limit]]. A kernel is a monomorphism: if $k u = k u'$, then $g = k u$ satisfies $f g = 0$, and the uniqueness of $u$ gives $u = u'$. Dually, a cokernel is an epimorphism. Four instances follow.

1. *Modules.* In $\mathsf{Ab}$ and in $\mathsf{Mod}_R$, the kernel of $f$ is the inclusion of the submodule $\{x : f(x) = 0\}$, and the cokernel is the quotient map $B \to B / \operatorname{im} f$ (@def:modh-quotient). A homomorphism $h \colon B \to V$ with $h f = 0$ vanishes on $\operatorname{im} f$, so it factors through the quotient in exactly one way.
2. *Groups.* In $\mathsf{Grp}$ the kernel of $f \colon G \to H$ is the inclusion of the usual [[group-kernel|kernel]]. The cokernel is the quotient $H \to H / N$, where $N$ is the [[normal-closure|normal closure]] of $f(G)$. A homomorphism that kills $f(G)$ kills $N$. The image $f(G)$ is a subgroup that need not be normal, so $H/N$ can be smaller than one expects.
3. *Pointed sets.* In $\mathsf{Set}_\ast$ the kernel of $f \colon (X, x_0) \to (Y, y_0)$ is the inclusion of the preimage $f^{-1}(y_0)$, with the base point $x_0$. The cokernel is the map $Y \to Y / f(X)$ that collapses $f(X)$ to the base point and keeps the other points.
4. *Matrices.* In $\mathrm{Mat}_K$, let $A \colon m \to n$ be an $n \times m$ matrix of rank $r$. A kernel is the $m \times (m - r)$ matrix whose columns form a basis of the null space of $A$. A cokernel is an $(n - r) \times n$ matrix whose rows form a basis of the null space of $A^{\mathsf{T}}$.

## Kernels and monomorphisms

In $\mathsf{Ab}$ a homomorphism is injective exactly when its kernel is $0$. The proof subtracts: $f(x) = f(x')$ gives $f(x - x') = 0$. A category has no elements to subtract, but a preadditive category has differences of morphisms.

::: proposition prop:abc-mono-kernel (Monomorphisms and kernels)
Let $\mathcal{C}$ be a category with a zero object, and let $f \colon X \to Y$.

1. If $f$ is a [[monomorphism]], then $0 \to X$ is a kernel of $f$.
2. If $\mathcal{C}$ is preadditive, then the following are equivalent: $f$ is a monomorphism; each $g$ with $f g = 0$ is $0$; the morphism $0 \to X$ is a kernel of $f$.
:::

::: proof
For part 1, let $g \colon W \to X$ with $f g = 0$. Then $f g = f 0$, so $g = 0$ since $f$ is mono. So $g$ factors through $0 \to X$, and the factorization $W \to 0$ is unique. So $0 \to X$ is a kernel of $f$.

For part 2, the first statement gives the second, as in part 1. Suppose the second, and let $f g = f g'$. Then $f (g - g') = f g - f g' = 0$ by bilinearity, so $g - g' = 0$ and $g = g'$. So $f$ is mono. The second and the third statements are equivalent, since a morphism $g \colon W \to X$ factors through $0 \to X$ exactly when $g = 0$.
:::

::: lean prop:abc-mono-kernel
:::

Part 2 fails without the preadditive structure. In $\mathsf{Set}_\ast$ let $f \colon \{\ast, a, b\} \to \{\ast, c\}$ send $\ast$ to $\ast$ and both $a$ and $b$ to $c$. The preimage of the base point is $\{\ast\}$, so the kernel of $f$ is $0$. But $f$ is not injective, so it is not a monomorphism. The dual of @prop:abc-mono-kernel says that in a preadditive category $f$ is an [[epimorphism]] exactly when $Y \to 0$ is a cokernel of $f$. In $\mathsf{Ab}$ this says that an epimorphism is surjective, since $B / \operatorname{im} f = 0$.

## Computing kernels of integer matrices

An $n \times k$ integer matrix $A$ is a homomorphism $\mathbb{Z}^k \to \mathbb{Z}^n$. Its kernel in $\mathsf{Ab}$ is a subgroup of $\mathbb{Z}^k$, which is free (@thm:snf-submodule-free). Its cokernel is the group $\mathbb{Z}^n / A \mathbb{Z}^k$. The [[smith-normal-form|Smith normal form]] $P A Q = D$ (@thm:snf-smith) finds both. Here $P$ and $Q$ are invertible integer matrices, and $D$ has the diagonal entries $d_1 \mid d_2 \mid \dots \mid d_r$, all nonzero, and zeros elsewhere.

::: algorithm alg:abc-kernel (Kernel and cokernel of an integer matrix) {lean="none: Mathlib proves only that a Smith normal form exists and does not compute the two invertible matrices and the diagonal, and the other steps read off this form"}
1. compute $P$, $Q$ and $D = P A Q$ in Smith normal form, with rank $r$
2. let $K$ be the $k \times (k - r)$ matrix of the columns $r + 1, \dots, k$ of $Q$
3. let $T$ be the list of the $d_i$ with $d_i > 1$
4. return $K$ as a basis of $\ker A$, and $\operatorname{coker} A \cong \mathbb{Z}^{n - r} \oplus \bigoplus_{d \in T} \mathbb{Z}/d$
:::

The columns in step 2 lie in the kernel, since $A Q = P^{-1} D$ and column $j$ of $D$ is zero for $j > r$. They span the kernel. If $A x = 0$, write $x = Q y$, then $D y = P A x = 0$, so $y_j = 0$ for $j \le r$. They are independent since $Q$ is invertible. For the cokernel, $P$ maps $A \mathbb{Z}^k = A Q \mathbb{Z}^k$ onto $D \mathbb{Z}^k$, so $\mathbb{Z}^n / A \mathbb{Z}^k \cong \mathbb{Z}^n / D \mathbb{Z}^k$, which is the sum in step 4. The cost is that of the Smith normal form (@alg:snf-smith). The function `KernelCokernel` calls the package `smith` of A4.

```go file=examples/F6/abelian/abelian.go region=kernel
s := smith.Smith[*big.Int](smith.Int{}, smith.Ints(a))
k := len(a[0])
var ker [][]*big.Int
for j := s.Rank; j < k; j++ { // A Q e_j = P^{-1} D e_j = 0
    v := make([]*big.Int, k)
    for i := range v {
        v[i] = s.Q[i][j]
    }
    ker = append(ker, v)
}
coker := smith.StructureOf(a) // Z^{n-r} ⊕ Z/d_1 ⊕ ... ⊕ Z/d_r
```

@fig:abc-kernel runs the algorithm on a $2 \times 3$ matrix.

::: figure fig:abc-kernel {fig=f6-abc-kernel width=0.95}
The kernel and the cokernel of the integer matrix $A$ with the rows $(2, 4, 4)$ and $(-6, 6, 12)$, as a map $\mathbb{Z}^3 \to \mathbb{Z}^2$, by its Smith normal form. Left: invertible integer matrices $P$ and $Q$ with $P A Q = D$, where $D$ has the diagonal entries $2$ and $6$ and a zero third column. Right: the exact sequence $0 \to \mathbb{Z} \to \mathbb{Z}^3 \to \mathbb{Z}^2 \to \mathbb{Z}/2 \oplus \mathbb{Z}/6 \to 0$. The third column $(-2, 4, -3)$ of $Q$ spans the kernel, and the diagonal of $D$ gives the cokernel. The program checks $P A Q = D$, $\det P = 1$ and $\det Q = -1$. It checks that $A k = 0$ and that the entries of $k$ have gcd $1$, and that $\mathbb{Z}^2 / A \mathbb{Z}^3$ has $12$ classes, the gcd of the $2 \times 2$ minors $36$, $48$ and $24$ of $A$.
:::

Over $\mathbb{Q}$ the same matrix has a kernel of dimension $1$ and a cokernel $0$, since its rank is $2$. Over $\mathbb{Z}$ the cokernel $\mathbb{Z}/2 \oplus \mathbb{Z}/6$ records the torsion that the rational computation misses. The kernel over $\mathbb{Z}$ is the set of integer points on the rational kernel line, spanned by the primitive vector $(-2, 4, -3)$.

::: check chk:abc-kernels
1. Find the kernel and the cokernel of multiplication by $4$ on $\mathbb{Z}/12$.
2. In $\mathsf{Grp}$, find the cokernel of the inclusion of the alternating group $A_3$ in $S_3$.
3. Find the kernel and the cokernel of the integer matrix $\left(\begin{smallmatrix} 2 & 4 \end{smallmatrix}\right)$ as a map $\mathbb{Z}^2 \to \mathbb{Z}$.
:::
