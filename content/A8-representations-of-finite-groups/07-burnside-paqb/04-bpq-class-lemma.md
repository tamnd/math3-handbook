---
title: Burnside's class lemma
---

The value $\chi(g)$ is a sum of $\chi(1)$ roots of unity, so $|\chi(g)| \le \chi(1)$. This section shows that a coprime class size pushes the value to one of the two ends: $\chi(g) = 0$ or $|\chi(g)| = \chi(1)$. The proof uses a fact about averages of roots of unity. We prove this fact with sums over primitive roots, so that no Galois theory is needed.

## Sums over primitive roots

Fix $n \ge 1$ and let $\zeta = e^{2\pi i/n}$. The $n$th roots of unity are $\zeta^j$ for $1 \le j \le n$. The root $\zeta^j$ is [[primitive-root-of-unity|primitive]] when $j$ is prime to $n$. Then its powers give all $n$th roots of unity. Let $s$ be the number of these $j$, so that $s$ is the value of [[euler-phi|Euler's function]] at $n$.

::: proposition prop:bpq-primitive-sums (Sums over primitive roots) {lean="none: the proof needs that a sum of roots of unity fixed by the Galois group of Q(zeta) is rational, which is long and left to a later pass"}
For each integer $k$, the sum $r_n(k) = \sum_j \zeta^{jk}$ over the $j$ with $1 \le j \le n$ prime to $n$ is an integer.
:::

::: proof
We use induction on $n$. For each $k$, the sum of $\zeta^{jk}$ over all $j$ from $1$ to $n$ is $n$ when $n \mid k$, and it is $0$ otherwise, since it is a geometric sum with the ratio $\zeta^k$. Let $e = \gcd(j, n)$ and $d = n/e$. Then $\zeta^j = \exp(2\pi i(j/e)/d)$ with $j/e$ prime to $d$, so $\zeta^j$ is a primitive $d$th root of unity. This $d$ is the order of $\zeta^j$, so it is unique. So the $n$th roots of unity split into the primitive $d$th roots of unity for the divisors $d$ of $n$, and
$$ \sum_{d \mid n} r_d(k) = \sum_{j=1}^n \zeta^{jk} \in \{0, n\} . $$
Each $r_d(k)$ with $d < n$ is an integer by induction. So $r_n(k)$ is an integer.
:::

For $n = 4$ the primitive roots are $\pm i$, and $r_4(k) = i^k + (-i)^k$ takes the values $2, 0, -2, 0$. For a prime $n = p$, the sum is $r_p(k) = -1$ when $p \nmid k$, and $r_p(k) = p - 1$ otherwise.

::: lemma lem:bpq-galois-average (Invariant values are rational) {lean="none: the proof needs the action of a Galois group on the values of characters, which is long and left to a later pass"}
Let $c(x)$ be a polynomial with rational coefficients. If $c(\zeta^j) = c(\zeta)$ for each $j$ prime to $n$, then $c(\zeta)$ is rational.
:::

::: proof
Write $c(x) = \sum_k c_kx^k$. Add the $s$ equal numbers $c(\zeta^j)$:
$$ s\,c(\zeta) = \sum_j \sum_k c_k\zeta^{jk} = \sum_k c_k\,r_n(k) . $$
The right side is rational by @prop:bpq-primitive-sums. Divide by $s$.
:::

## Averages of roots of unity

Let $\varepsilon_1, \dots, \varepsilon_d$ be $n$th roots of unity, and let $\alpha = (\varepsilon_1 + \dots + \varepsilon_d)/d$ be their average. The triangle inequality gives $|\alpha| \le 1$. For $j$ prime to $n$ we call
$$ \alpha_j = \frac{\varepsilon_1^j + \dots + \varepsilon_d^j}{d} $$
a companion of $\alpha$. So $\alpha_1 = \alpha$, and each companion is again an average of $d$ roots of unity.

::: lemma lem:bpq-average (Averages of roots of unity) {lean="none: the proof needs the action of a Galois group on the values of characters, which is long and left to a later pass"}
Let $\alpha$ be the average of $d$ $n$th roots of unity. If all the companions $\alpha_j$ of $\alpha$ are algebraic integers, then $\alpha = 0$ or $|\alpha| = 1$.
:::

::: proof
Write $\varepsilon_i = \zeta^{k_i}$ and $a(x) = (x^{k_1} + \dots + x^{k_d})/d$, so that $\alpha_j = a(\zeta^j)$. Let $j_1, \dots, j_s$ be the $j$ from $1$ to $n$ that are prime to $n$, and let
$$ P(x) = \prod_{t=1}^s (x - \alpha_{j_t}) . $$
Up to the sign, the coefficient of $x^{s-m}$ is the elementary symmetric function $e_m(\alpha_{j_1}, \dots, \alpha_{j_s}) = c_m(\zeta)$, with
$$ c_m(x) = e_m\bigl(a(x^{j_1}), \dots, a(x^{j_s})\bigr) . $$
This $c_m(x)$ is a polynomial with rational coefficients. Let $i$ be prime to $n$. Then $c_m(\zeta^i) = e_m(a(\zeta^{ij_1}), \dots, a(\zeta^{ij_s}))$. Multiplication by $i$ permutes the residues modulo $n$ that are prime to $n$, and $a(\zeta^{ij})$ depends on $ij$ only modulo $n$. So the numbers $a(\zeta^{ij_t})$ are the numbers $\alpha_{j_t}$ in another order. Since $e_m$ is symmetric, $c_m(\zeta^i) = c_m(\zeta)$, and $c_m(\zeta)$ is rational by @lem:bpq-galois-average.

Also $c_m(\zeta)$ is a sum of products of the algebraic integers $\alpha_j$, so it is an algebraic integer by @thm:bpq-ring. So it is an integer by @prop:bpq-rational, and $P(x)$ has integer coefficients. Write $P(x) = x^rQ(x)$ with $Q(0) \ne 0$. Then $Q(0)$ is a nonzero integer, and
$$ |Q(0)| = \prod_{\alpha_j \ne 0} |\alpha_j| \le 1 . $$
So $|Q(0)| = 1$, and each nonzero companion has the absolute value $1$. This holds for $\alpha = \alpha_1$.
:::

For $n = 5$ the average $\alpha = (1 + \zeta)/2$ has $|\alpha| \approx 0.809$, which is neither $0$ nor $1$. So by @lem:bpq-average some companion is not an algebraic integer. @fig:bpq-average shows the four companions. Their product $1/16$ is the constant term of $P$, and it is not an integer. Section 7.8 shows that $\alpha$ itself is not an algebraic integer.

::: figure fig:bpq-average {fig=a8-bpq-average width=0.85}
Left: the fifth roots of unity on the unit circle, and the average $\alpha = (1 + \zeta)/2$ with its four companions $(1 + \zeta^j)/2$. Their absolute values are $0.809$ for $j = 1, 4$ and $0.309$ for $j = 2, 3$. Right: these values as bars, with the product $1/16$. The polynomial $P(x) = x^4 - \frac{3}{2}x^3 + x^2 - \frac{1}{4}x + \frac{1}{16}$ does not have integer coefficients.
:::

## The class lemma

::: theorem thm:bpq-class-lemma (Burnside's class lemma) {lean="none: the proof needs the action of a Galois group on the values of characters, which is long and left to a later pass"}
Let $\chi \in \operatorname{Irr}(G)$, and let $C$ be a class of $G$ with $\gcd(|C|, \chi(1)) = 1$. Then for $g \in C$, either $\chi(g) = 0$ or $|\chi(g)| = \chi(1)$.
:::

::: proof
Let $\rho$ be a representation with the character $\chi$, let $d = \chi(1)$, and choose integers $a, b$ with $a|C| + bd = 1$. Let $n$ be the order of $g$. By @prop:chor-basic, part 2, the eigenvalues $\varepsilon_1, \dots, \varepsilon_d$ of $\rho(g)$ are $n$th roots of unity, and $\alpha = \chi(g)/d$ is their average. For $j$ prime to $n$, the matrix $\rho(g^j)$ has the eigenvalues $\varepsilon_i^j$, so the companion $\alpha_j$ is $\chi(g^j)/d$.

Since $j$ is prime to $n$, $g$ is a power of $g^j$, and $\langle g^j \rangle = \langle g \rangle$. So $g$ and $g^j$ commute with the same elements and have the same centralizer. By A3, @prop:act-class-size, the class $C_j$ of $g^j$ has the size $|C|$. So
$$ \alpha_j = \bigl(a|C| + bd\bigr)\frac{\chi(g^j)}{d} = a\,\omega_\chi(C_j) + b\,\chi(g^j) . $$
This is an algebraic integer by @prop:bpq-central-integral, @prop:bpq-character-values and @thm:bpq-ring. By @lem:bpq-average, $\alpha = 0$ or $|\alpha| = 1$.
:::

The second case means that $\rho(g)$ is a scalar, by part 4 of @prop:chor-basic. In $A_5$, five cells of the table have a degree above $1$ and a class size above $1$ that are coprime. @fig:bpq-a5-check shows them. Each holds $0$. In $S_4$, the class of $(1\ 2)(3\ 4)$ has $3$ elements, and $\chi_2$ of degree $2$ takes the value $2$ there. Here $\rho(g) = I$, because $(1\ 2)(3\ 4)$ lies in the kernel $V_4$ of $\chi_2$.

::: figure fig:bpq-a5-check {fig=a8-bpq-a5-check width=0.95}
The table of $A_5$ with the class sizes $1, 15, 20, 12, 12$ above the columns. A cell is marked when the degree and the class size are coprime and both are above $1$. The five marked cells are the degree $3$ at the class of size $20$, twice; the degree $4$ at size $15$; and the degree $5$ at the two classes of size $12$. Each marked cell holds $0$.
:::

## Checking by machine

The package `examples/A8/algint` tests both results on the tables of Chapter 4. It stores a value as a polynomial in $\zeta_m$, as in Chapter 3. A value $c(\zeta_m)$ is an algebraic integer when the polynomial $\prod_j (x - c(\zeta_m^j))$ over the $j$ prime to $m$ has integer coefficients, since $c(\zeta_m)$ is one of its roots.

::: algorithm alg:bpq-central-character (Central characters)
Input: the classes of $G$ and a table $T$ with values in $\mathbb{Q}(\zeta_m)$. Output: the table of the values $\omega_\chi(C)$, or the first value that fails.

1. For each row $\chi$ and class $C$ with $g \in C$, form $w = |C|\chi(g)/\chi(1)$.
2. If $w$ is rational, test that it is an integer.
3. Otherwise, form the polynomial $\prod_j (x - c(\zeta_m^j))$ for $w = c(\zeta_m)$, and test that its coefficients are integers.
:::

```go file=examples/A8/algint/algint.go region=central
omega := make([][]characters.Cyc, len(T))
for n, chi := range T {
    d, _ := chi[0].Rational()
    for k, v := range chi {
        r := new(big.Rat).Quo(big.NewRat(int64(cl.Size[k]), 1), d)
        w := v.Scale(r)
        ok, err := Integral(w)
        if err != nil {
            return nil, err
        }
        if !ok {
            return nil, fmt.Errorf("the value of row %d at class %d is not an algebraic integer", n, k)
        }
        omega[n] = append(omega[n], w)
    }
}
return omega, nil
```

The test passes for $S_4$, $A_5$, $S_5$ and $\mathrm{GL}_2(\mathbb{F}_3)$. For $S_5$ every value is an integer. For $\mathrm{GL}_2(\mathbb{F}_3)$, the central characters of the two faithful characters of degree $2$ take the values $\pm 3i\sqrt 2$ on the classes of elements of order $8$, and these are roots of $x^2 + 18$.

::: algorithm alg:bpq-class-lemma (Coprime cells)
Input: the classes of $G$ and a table $T$. Output: the cells $(\chi, C)$ with $\gcd(|C|, \chi(1)) = 1$, each marked as $0$ or not, or the first cell that fails @thm:bpq-class-lemma.

1. For each row $\chi$ and class $C$ with $\gcd(|C|, \chi(1)) = 1$, take $v = \chi(g)$ for $g \in C$.
2. If $v = 0$, record the cell as $0$. If $v\bar v = \chi(1)^2$, record it as full. Otherwise, fail.
:::

```go file=examples/A8/algint/algint.go region=class-lemma
var cells []Cell
for n, chi := range T {
    d, _ := chi[0].Rational()
    deg := d.Num().Int64()
    for k, v := range chi {
        if gcd(cl.Size[k], int(deg)) != 1 {
            continue
        }
        zero := characters.Equal(v, characters.Int(v.M, 0))
        full := characters.Equal(v.Mul(v.Conj()), characters.Int(v.M, deg*deg))
        if !zero && !full {
            return nil, fmt.Errorf("row %d, class %d: the value is not 0 and not of modulus %d", n, k, deg)
        }
        cells = append(cells, Cell{n, k, zero})
    }
}
return cells, nil
```

The class of $1$ and the linear characters give full cells in each table. Without them, $S_5$ has four cells, all $0$: the degree $4$ at the $15$ elements of type $2^21$, and the degree $5$ at the $24$ elements of order $5$. In $\mathrm{GL}_2(\mathbb{F}_3)$ the two characters of degree $3$ vanish on the two classes of size $8$, of the elements of orders $3$ and $6$.

::: check chk:bpq-class-lemma
1. Compute the companions of $\alpha = (1 + i)/2$ for $n = 4$, and decide whether $\alpha$ is an algebraic integer.
2. In $S_4$, which cells have a degree above $1$ and a class size above $1$ that are coprime? What values do they hold?
3. Let $\chi(1) = 5$ and $|C| = 12$. Can $\chi(g) = 1$ for $g \in C$?
:::
