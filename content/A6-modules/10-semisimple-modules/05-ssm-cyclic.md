---
title: Group algebras of cyclic groups
---

## When is the group algebra semisimple?

Let $C_n = \langle g \rangle$ be the cyclic group of order $n$, and $k$ a field. By Chapter 1, $k[C_n] \cong k[x]/(x^n - 1)$, with $g \mapsto x$ (@def:lmod-group-algebra). A $k[C_n]$-module is a vector space $V$ with an operator $A$, the action of $g$, such that $A^n = I$ (@prop:lmod-group-action). Its submodules are the $A$-invariant subspaces. So the results on operators apply.

::: theorem thm:ssm-cyclic-group (The group algebra of a cyclic group) {lean="none: this library has only one direction of part 1, and not the splitting over the rational numbers"}
Let $k$ be a field and $n \geq 1$.

1. $k[C_n]$ is a semisimple module over itself exactly when $\operatorname{char} k$ does not divide $n$.
2. If $\operatorname{char} k \nmid n$, then each $k[C_n]$-module of finite dimension over $k$ is semisimple.
3. Over $\mathbb{Q}$, $\mathbb{Q}[C_n] \cong \prod_{d \mid n} \mathbb{Q}[x]/(\Phi_d)$. The factors are fields of dimension $\varphi(d)$, and they are simple $\mathbb{Q}[C_n]$-modules, no two of them isomorphic.
:::

Here $\Phi_d$ is the cyclotomic polynomial, the product of $x - \zeta$ over the complex roots of unity $\zeta$ of order exactly $d$. The proof recalls the facts that we need about it.

::: proof
1. Let $f = x^n - 1$. Multiplication by $x$ on $k[x]/(f)$ is an operator whose minimal polynomial is $f$, since $(f)$ is the annihilator of the module $k[x]/(f)$ (@prop:canf-annihilator-minpoly). Its submodules over $k[x]$ and over $k[C_n]$ are the same. So by @thm:ssm-operator, $k[C_n]$ is semisimple exactly when $f$ has no square factor.

If $\operatorname{char} k \nmid n$, then $n \neq 0$ in $k$, and $f' = n x^{n-1}$. From $x f' - n f = n$ we get $\gcd(f, f') = 1$. A square factor $q^2$ of $f$ would make $q$ divide $f'$ (@lem:irrt-squarefree), so $f$ has none. If $\operatorname{char} k = p$ divides $n = pm$, then $x^n - 1 = (x^m - 1)^p$, since the $p$th power is additive in characteristic $p$. So $x^m - 1$ is a square factor of $f$.

2. Let $V$ be such a module, and $A$ the action of $g$. Since $A^n = I$, the minimal polynomial $m_A$ divides $x^n - 1$. By part 1 it has no square factor, so $V_A$ is semisimple by @thm:ssm-operator. The $k[C_n]$-submodules of $V$ are its $k[x]$-submodules.

3. Each complex root of $x^n - 1$ has an order $d$ with $d \mid n$. Grouping the roots by their order gives $x^n - 1 = \prod_{d \mid n} \Phi_d$, and $\deg \Phi_d = \varphi(d)$. The $\Phi_d$ have rational coefficients and are irreducible over $\mathbb{Q}$ (@thm:cycl-irreducible). They are distinct, so they are pairwise coprime. The Chinese remainder theorem (@thm:rcrt-crt) gives the isomorphism of rings. Each factor $\mathbb{Q}[x]/(\Phi_d)$ is a field, and a simple $\mathbb{Q}[x]$-module. Its annihilator is $(\Phi_d)$, so no two factors are isomorphic.
:::

The proof of part 1 says more: the $k[x]/(q)$, for the irreducible factors $q$ of $x^n - 1$, are the simple summands of $k[C_n]$. @fig:ssm-cyclic shows them for $n = 6$, the case of the opening:
$$ x^6 - 1 = (x - 1)(x + 1)(x^2 + x + 1)(x^2 - x + 1) , $$ {#eq:ssm-x6}
so $\mathbb{Q}[C_6] \cong \mathbb{Q} \times \mathbb{Q} \times \mathbb{Q}(\omega) \times \mathbb{Q}(\omega)$, with $\omega = e^{2\pi i/3}$. The last factor is $\mathbb{Q}[x]/(\Phi_6)$, and $\Phi_6$ has the root $-\omega$, which also generates $\mathbb{Q}(\omega)$. The fields are equal, but the modules are not isomorphic: $g$ acts on the third factor with $g^3 = 1$, and on the fourth with $g^3 = -1$.

::: figure fig:ssm-cyclic {fig=a6-ssm-cyclic width=0.75}
The six roots of $x^6 - 1$ on the unit circle, grouped by their order $d$. The root $1$ of $\Phi_1$ and the root $-1$ of $\Phi_2$ each give a summand of dimension $1$. The roots $\omega, \omega^2$ of $\Phi_3$ and $-\omega, -\omega^2$ of $\Phi_6$ each give a summand of dimension $2$.
:::

Over $\mathbb{C}$ the polynomial $x^n - 1$ has $n$ distinct roots $\zeta^j$, with $\zeta = e^{2\pi i/n}$. So $\mathbb{C}[C_n] \cong \mathbb{C}^n$, and the simple modules are the lines on which $g$ acts as $\zeta^j$. The lines can be written down. For $0 \leq j < n$ let
$$ e_j = \frac{1}{n} \sum_{t=0}^{n-1} \zeta^{-jt} g^t . $$ {#eq:ssm-fourier}
A shift of the index $t$ gives $g e_j = \zeta^j e_j$. So $g^t e_l = \zeta^{lt} e_l$, and $e_j e_l = \frac{1}{n} \sum_t \zeta^{(l - j)t} e_l = \delta_{jl} e_l$. The sum $\sum_j \zeta^{-jt}$ is $n$ for $t = 0$ and $0$ otherwise, so $\sum_j e_j = 1$. So $\mathbb{C}[C_n] = \bigoplus_j \mathbb{C} e_j$, and the coordinates of an element in the basis $e_j$ are its discrete Fourier transform. For $n = 2$ the two idempotents are $(1 + g)/2$ and $(1 - g)/2$. Over $\mathbb{F}_p$ with $p \nmid n$, A4 found the factors: $\Phi_d$ splits into $\varphi(d)/e$ irreducible factors of degree $e$, the order of $p$ modulo $d$ (@prop:irrt-cyclotomic-mod-q). For example, $x^7 - 1 = (x + 1)(x^3 + x + 1)(x^3 + x^2 + 1)$ over $\mathbb{F}_2$, so $\mathbb{F}_2[C_7] \cong \mathbb{F}_2 \times \mathbb{F}_8 \times \mathbb{F}_8$.

::: algorithm alg:ssm-cyclic (The simple summands of a cyclic group algebra) {lean="none: the proof that the method is correct needs the factors of x^n - 1 by cyclotomic polynomials over the rationals and over finite fields, a long argument that is not in Lean yet"}
Input: $n \geq 1$, and $p = 0$ for the field $\mathbb{Q}$ or a prime $p$ for $\mathbb{F}_p$. Output: the dimensions of the simple summands of $k[C_n]$, or "not semisimple".

1. if $p > 0$ and $p \mid n$: return "not semisimple"
2. if $p = 0$: return the list of $\varphi(d) = \deg \Phi_d$ for $d \mid n$
3. factor $x^n - 1$ over $\mathbb{F}_p$, and return the degrees of the factors
:::

The function `Dims` in `examples/A6/semisimple` follows the algorithm. It finds $\Phi_d$ by the division of A4 (`irreducible.Cyclotomic`), and it factors over $\mathbb{F}_p$ by the search of A4 (`irreducible.FactorFp`):

```go file=examples/A6/semisimple/semisimple.go region=cyclic
if p > 0 && n%p == 0 {
    return nil, false // x^n - 1 = (x^(n/p) - 1)^p has a square factor
}
if p == 0 {
    for d := 1; d <= n; d++ {
        if n%d == 0 {
            dims = append(dims, irreducible.Cyclotomic(d).Deg()) // phi(d)
        }
    }
    return dims, true
}
f := fpoly.Monomial(p, 1, n).Sub(fpoly.New(p, 1))
for _, g := range irreducible.FactorFp(f) {
    dims = append(dims, g.Deg())
}
return dims, true
```

The tests check the dimensions over $\mathbb{Q}$ for $n \leq 30$, and the degrees over $\mathbb{F}_2$, $\mathbb{F}_3$ and $\mathbb{F}_5$ against the orders of $p$.

## The smallest case that fails

::: proposition prop:ssm-f2-c2 (The group algebra of $C_2$ over $\mathbb{F}_2$) {lean="none: the list of all submodules needs the group algebra as a concrete type and a case check, a long computation that is not in Lean yet"}
The ring $\mathbb{F}_2[C_2] = \{0, 1, g, 1 + g\}$ has exactly three submodules as a module over itself: $0$, $L = \{0, 1 + g\}$ and the whole ring. So $L$ has no complement, and $\mathbb{F}_2[C_2]$ is not semisimple.
:::

::: proof
A submodule that contains $1$ or $g$ contains $g \cdot g = 1$, so it is the whole ring. So a proper submodule lies in $\{0, 1 + g\}$, and $L$ is a submodule, since $g(1 + g) = g + 1$. A complement of $L$ would be a submodule $N$ with $N \cap L = 0$ and $N \neq 0$, and there is none.
:::

In the language of the theorem, $x^2 - 1 = (x + 1)^2$ over $\mathbb{F}_2$, and $\mathbb{F}_2[C_2] \cong \mathbb{F}_2[x]/((x + 1)^2)$. The action of $g$ on the basis $1, g$ is the matrix $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$, with the only invariant line spanned by $1 + g$ (@fig:ssm-not-semisimple). It is similar to the Jordan block $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$, since $g$ acts with $(g - 1)^2 = 0$ and $g \neq 1$.

::: figure fig:ssm-not-semisimple {fig=a6-ssm-not-semisimple width=0.8}
Left: the four elements of $\mathbb{F}_2[C_2]$. Multiplication by $g$ swaps $1$ and $g$, and it fixes $0$ and $1 + g$. Right: the three submodules, a chain. The middle one, $L = \{0, 1 + g\}$, is simple, and it has no complement.
:::

For any finite group $G$, Maschke's theorem says that $k[G]$ is semisimple when $\operatorname{char} k$ does not divide $|G|$ [@maschke1899]. Part 1 of @thm:ssm-cyclic-group is the case of a cyclic group, together with the converse. A8 proves the theorem for each finite group, and @exr:ssm-maschke1899 gives the main step.

::: check chk:ssm-cyclic
1. Write $\mathbb{C}[C_3]$ and $\mathbb{Q}[C_3]$ as products of fields.
2. Is $\mathbb{F}_3[C_3]$ semisimple? Is $\mathbb{F}_2[C_3]$?
3. Find the dimensions of the simple summands of $\mathbb{Q}[C_8]$.
:::
