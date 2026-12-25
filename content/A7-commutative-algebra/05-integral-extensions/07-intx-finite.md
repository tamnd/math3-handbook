---
title: Finiteness of integral closure
---

The integral closure of $\mathbb{Z}$ in $\mathbb{Q}(\sqrt d)$ has a $\mathbb{Z}$-basis of two elements, by @prop:intx-quadratic. This section proves that such a finite basis exists for every number field, and more generally that the integral closure is a finite module (@thm:intx-finite-closure). The tool is the field trace of A5 (A5, @def:fext-norm-trace), which turns a basis of the field into a dual basis that bounds the integral closure. The proof has three steps, each a lemma. Throughout, $K$ is a field of fractions, $L/K$ is finite, $n = [L : K]$, and $\operatorname{Tr}$ is the trace from $L$ to $K$.

::: lemma lem:intx-denominators (Clearing denominators)
Let $A$ be a domain with field of fractions $K$, and $L/K$ algebraic. For each $y \in L$ there is a nonzero $a \in A$ with $ay$ integral over $A$. So $L$ has a $K$-basis that lies in the integral closure of $A$ in $L$.
:::

::: proof
Let $y^m + c_1 y^{m-1} + \dots + c_m = 0$ with $c_i \in K$, and let $a \ne 0$ be a common denominator, so all $ac_i \in A$. Multiplying by $a^m$ gives
$$ (ay)^m + (ac_1)(ay)^{m-1} + (a^2 c_2)(ay)^{m-2} + \dots + a^m c_m = 0 , $$
a monic equation over $A$. For the basis, multiply each vector of any $K$-basis of $L$ by such an $a$.
:::

::: lean lem:intx-denominators
:::

::: lemma lem:intx-trace-integral (Traces of integral elements)
Let $A$ be an integrally closed domain with field of fractions $K$, and $L/K$ finite. If $y \in L$ is integral over $A$, then $\operatorname{Tr}(y) \in A$.
:::

::: proof
Let $m_y$ be the minimal polynomial of $y$ over $K$, of degree $r$, and let $s = [L : K(y)]$. Choose a $K(y)$-basis $e_1, \dots, e_s$ of $L$. Then $L$ is the direct sum of the subspaces $K(y)e_j$, and multiplication by $y$ maps each one to itself. On each, its matrix in the basis $e_j, ye_j, \dots, y^{r-1}e_j$ is the companion matrix of $m_y$, by A5, @prop:fext-operator-minpoly. So the characteristic polynomial of $\mu_y$ on $L$ is $m_y^s$, and $\operatorname{Tr}(y) = -s u_1$, where $u_1$ is the coefficient of $x^{r-1}$ in $m_y$. By @lem:intx-minpoly, $m_y \in A[x]$, so $\operatorname{Tr}(y) \in A$.
:::

::: lean lem:intx-trace-integral
:::

For $y = \omega$ in $\mathbb{Q}(\sqrt{-3})$, $m_\omega = x^2 - x + 1$ gives $\operatorname{Tr}(\omega) = 1$. For $y = 1/2$, which is not integral, $\operatorname{Tr}(1/2) = 1 \in \mathbb{Z}$ as well, so the converse of the lemma fails.

## The trace form

The *trace form* of $L/K$ is the $K$-bilinear form $(x, y) \mapsto \operatorname{Tr}(xy)$ on $L$. For a $K$-basis $w_1, \dots, w_n$ of $L$, its matrix is $G = (\operatorname{Tr}(w_i w_j))$, and the *discriminant* of the basis is
$$ \operatorname{disc}(w_1, \dots, w_n) = \det\bigl( \operatorname{Tr}(w_i w_j) \bigr)_{i, j} . $$ {#eq:intx-discriminant}
If $w'_i = \sum_j p_{ij} w_j$ is another basis, the matrix of the form becomes $PGP^{\mathsf T}$, so
$$ \operatorname{disc}(w'_1, \dots, w'_n) = \det(P)^2 \operatorname{disc}(w_1, \dots, w_n) . $$ {#eq:intx-disc-change}

::: lemma lem:intx-trace-form (The trace form is nondegenerate)
Let $L/K$ be finite separable. Then the discriminant of every $K$-basis of $L$ is nonzero.
:::

::: proof
By @eq:intx-disc-change, it is enough to show this for one basis. By the primitive element theorem (A5, @thm:sepn-primitive-element), $L = K(\alpha)$ for some $\alpha$. Take the basis $1, \alpha, \dots, \alpha^{n-1}$. Let $\alpha_1, \dots, \alpha_n$ be the roots of $m_\alpha$ in a splitting field $M$. They are distinct since $L/K$ is separable. By A5, @prop:fext-operator-minpoly, the characteristic polynomial of $\mu_\alpha$ is $m_\alpha$. Over $M$, the operator $\mu_\alpha$ has the $n$ distinct eigenvalues $\alpha_i$, so it is diagonalizable, and $\mu_\alpha^h = \mu_{\alpha^h}$ has the eigenvalues $\alpha_i^h$. Hence
$$ \operatorname{Tr}(\alpha^h) = \alpha_1^h + \dots + \alpha_n^h . $$
Let $V$ be the Vandermonde matrix with entries $V_{ij} = \alpha_i^{j}$ for $1 \le i \le n$ and $0 \le j \le n - 1$. Then $\operatorname{Tr}(\alpha^{j}\alpha^{l}) = \sum_i \alpha_i^{j}\alpha_i^{l}$ is the entry $(j, l)$ of $V^{\mathsf T}V$. So the discriminant is $\det(V)^2 = \prod_{i < j} (\alpha_j - \alpha_i)^2$, which is nonzero.
:::

::: lean lem:intx-trace-form
:::

Separability is needed here. For $K = \mathbb{F}_p(t)$ and $L = K(t^{1/p})$, every element of $L$ has trace $0$. Each power of $\alpha = t^{1/p}$ either lies in $K$, with trace $p\,\alpha^h = 0$, or has minimal polynomial $x^p - t^h$, with trace $0$.

## The theorem

::: theorem thm:intx-finite-closure (The integral closure is finite)
Let $A$ be an integrally closed Noetherian domain with field of fractions $K$, and let $L/K$ be a finite separable extension. Then the integral closure $B$ of $A$ in $L$ is a finite $A$-module. In particular $B$ is a Noetherian ring.
:::

::: proof
By @lem:intx-denominators, $L$ has a $K$-basis $w_1, \dots, w_n$ inside $B$. By @lem:intx-trace-form, the map $L \to \operatorname{Hom}_K(L, K)$ that sends $y$ to $x \mapsto \operatorname{Tr}(xy)$ is injective. Both spaces have dimension $n$, so it is bijective. So there is a [[dual-basis|dual basis]] $w_1^*, \dots, w_n^*$ of $L$ with $\operatorname{Tr}(w_i w_j^*) = 1$ for $i = j$ and $0$ otherwise.

Let $b \in B$, and write $b = \sum_j c_j w_j^*$ with $c_j \in K$. Then $\operatorname{Tr}(b w_i) = c_i$. Since $b w_i \in B$ is integral over $A$, @lem:intx-trace-integral gives $c_i \in A$. So
$$ B \subseteq A w_1^* + \dots + A w_n^* , $$
a finitely generated $A$-module. Since $A$ is Noetherian, its submodule $B$ is finitely generated (A4, @prop:noeth-fg-module). Every ideal of $B$ is an $A$-submodule of $B$, so it is finitely generated too, and $B$ is a Noetherian ring.
:::

::: lean thm:intx-finite-closure
:::

For $A = \mathbb{Z}$ and $L$ a number field, $B$ is the *ring of integers* $\mathcal{O}_L$. It is a submodule of a free $\mathbb{Z}$-module of rank $n$, and it contains the basis $w_i$, so it is free of rank $n$ (A4, @thm:snf-submodule-free). Chapter 10 shows that $\mathcal{O}_L$ is a Dedekind domain, and this theorem is the step that gives it a finite basis.

## The discriminant of a quadratic ring

For a $\mathbb{Z}$-basis of a ring $R \subseteq L$, the discriminant does not depend on the basis. Two bases differ by an integer matrix $P$ with integer inverse, so $\det P = \pm 1$, and @eq:intx-disc-change gives the same value. We write $\operatorname{disc} R$.

::: proposition prop:intx-discriminant (Discriminants of quadratic rings)
Let $d \ne 0, 1$ be a squarefree integer.

1. $\operatorname{disc}\mathbb{Z}[\sqrt d] = 4d$.
2. For $d \equiv 1 \pmod 4$, $\operatorname{disc}\mathbb{Z}\bigl[\tfrac{1 + \sqrt d}{2}\bigr] = d$.
3. If $R' \subseteq R$ both have $\mathbb{Z}$-bases with $n$ elements and $R'$ has index $m$ in $R$, then $\operatorname{disc} R' = m^2 \operatorname{disc} R$.
:::

::: proof
1. $\operatorname{Tr}(1) = 2$, $\operatorname{Tr}(\sqrt d) = 0$ and $\operatorname{Tr}(d) = 2d$, so the matrix is $\begin{pmatrix} 2 & 0 \\ 0 & 2d \end{pmatrix}$ with determinant $4d$.
2. For $\omega = (1 + \sqrt d)/2$, $\operatorname{Tr}(\omega) = 1$ and $\omega^2 = (1 + d + 2\sqrt d)/4$ has trace $(1 + d)/2$. The determinant of $\begin{pmatrix} 2 & 1 \\ 1 & (1 + d)/2 \end{pmatrix}$ is $1 + d - 1 = d$.
3. A basis of $R'$ is $P$ times a basis of $R$ for an integer matrix $P$ with $|\det P| = m$. To see this, bring $P$ to its Smith normal form (A4, @thm:snf-smith): the index $m$ is the product of the diagonal entries. Apply @eq:intx-disc-change.
:::

::: lean prop:intx-discriminant
:::

So the discriminant of the integral closure of $\mathbb{Z}$ in $\mathbb{Q}(\sqrt d)$ is $d$ when $d \equiv 1 \pmod 4$, and $4d$ otherwise. The ring $\mathbb{Z}[\sqrt{-3}]$ has $\operatorname{disc} = -12 = 2^2 \cdot (-3)$, and part 3 confirms that it has index 2 in $\mathbb{Z}[\omega]$. The discriminant gives a test. If $\operatorname{disc} R$ is squarefree, then $R$ is the whole ring of integers, since a larger ring of index $m > 1$ would give the factor $m^2$. The converse fails: $\mathbb{Z}[i]$ is integrally closed, and $\operatorname{disc}\mathbb{Z}[i] = -4$.

The dual basis is a lattice picture (@fig:intx-trace). For $\mathbb{Z}[i]$ and $x = a + bi$, $y = c + ei$, the trace form is $\operatorname{Tr}(xy) = 2(ac - be)$. The dual basis of $1, i$ is $1/2, -i/2$, and the dual lattice $\tfrac12\mathbb{Z}[i]$ contains $\mathbb{Z}[i]$ with index $4 = |\operatorname{disc}\mathbb{Z}[i]|$. This holds in general: since $w_i = \sum_j \operatorname{Tr}(w_i w_j) w_j^*$, the matrix from the dual basis to the basis is $G$, and the index is $|\det G|$.

::: figure fig:intx-trace {fig=a7-intx-trace width=0.6}
The trace form of $\mathbb{Z}[i]$. Filled points are $\mathbb{Z}[i]$. Filled and hollow points together are the dual lattice $\tfrac12\mathbb{Z}[i]$ of the $y$ with $\operatorname{Tr}(xy) \in \mathbb{Z}$ for all $x \in \mathbb{Z}[i]$. The arrows show the dual basis $1/2$ and $-i/2$. The shaded unit square without its top and right sides holds 4 points of the dual lattice, one for each coset of $\mathbb{Z}[i]$.
:::

The program below computes the discriminant of a basis of a quadratic ring from the trace form, with exact rational arithmetic. The tests check $-4$ for $\mathbb{Z}[i]$, $-20$ for $\mathbb{Z}[\sqrt{-5}]$, $-12$ for $\mathbb{Z}[\sqrt{-3}]$, $-3$ for $\mathbb{Z}[\omega]$, $8$ for $\mathbb{Z}[\sqrt 2]$, and $5$ for $\mathbb{Z}[(1 + \sqrt 5)/2]$.

::: algorithm alg:intx-discriminant (The discriminant of a quadratic ring)
Input: two numbers $w_0, w_1$ of $\mathbb{Q}(\sqrt d)$, a $\mathbb{Z}$-basis of a ring. Output: $\det(\operatorname{Tr}(w_i w_j))$.

```go file=examples/A7/integral/integral.go region=discriminant
var m [2][2]*big.Rat
for i := range 2 {
    for j := range 2 {
        m[i][j] = Trace(Mul(w[i], w[j])) // the trace form on the basis
    }
}
det := new(big.Rat).Mul(m[0][0], m[1][1])
return det.Sub(det, new(big.Rat).Mul(m[0][1], m[1][0]))
```
:::

::: check chk:intx-finite
1. Find $\operatorname{disc}\mathbb{Z}[2i]$, and compare it with $\operatorname{disc}\mathbb{Z}[i]$.
2. In $\mathbb{Q}(\sqrt 2)$, find the dual basis of $1, \sqrt 2$ under the trace form.
3. Why does @lem:intx-trace-integral need $A$ to be integrally closed? Try $A = \mathbb{Z}[\sqrt{-3}]$, $L = \mathbb{Q}(\sqrt{-3})$ and $y = \omega$.
:::
