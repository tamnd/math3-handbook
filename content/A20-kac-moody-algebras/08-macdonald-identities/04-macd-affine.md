---
title: The Macdonald identities
---

For an untwisted affine matrix the denominator identity becomes a product over the roots of $\dot{\mathfrak{g}}$ and the powers of $q$. Its sum runs over a lattice, and each term is a character of $\dot{\mathfrak{g}}$.

## The setting

In this section $A$ is an affine matrix of type $X_\ell^{(1)}$, with the notation of @sec:afla-roots and @sec:rirt-affine-weyl. So $\dot{\mathfrak{g}}$ is a simple Lie algebra of rank $\ell$ with the roots $\dot\Delta$ and the Weyl group $\dot W$. Its highest root is $\theta$, its root lattice is $\dot Q$, and its Weyl vector is $\dot\rho$. Let $M$ be the lattice spanned by $\dot W\theta$, as in @sec:rirt-affine-weyl. The form is the normalized form, so $(\theta \mid \theta) = 2$, and we write $|\mu|^2 = (\mu \mid \mu)$. Let $\dot\Lambda$ be the weight lattice of $\dot{\mathfrak{g}}$, which A9 writes $\Lambda$, and $\mathbb{Z}[\dot\Lambda]$ its group ring. For $\nu \in \dot\Lambda$ put
$$ J(\nu) = \sum_{\dot w \in \dot W} \varepsilon(\dot w)\, e^{\dot w\nu} , $$
the alternating sum that A9 writes $A_\nu$ (@eq:wchf-alternating). We keep the letter $A$ for the matrix. Replacing $\dot w$ by $\dot w\dot u^{-1}$ in the sum gives $J(\dot u\nu) = \varepsilon(\dot u) J(\nu)$.

Put $q = e^{-\delta}$. By @prop:afla-roots the positive roots are the $\alpha + n\delta$ with $n \ge 1$ and $\alpha \in \dot\Delta$, the $\alpha \in \dot\Delta_+$, and the $n\delta$ with $n \ge 1$, of multiplicity $\ell$. So the product side of @eq:wkch-denominator is
$$ \prod_{\alpha \in \dot\Delta_+} (1 - e^{-\alpha}) \cdot \prod_{n \ge 1} \Big( (1 - q^n)^\ell \prod_{\alpha \in \dot\Delta} (1 - q^n e^{\alpha}) \Big) , $$ {#eq:macd-affine-product}
where we used $-\dot\Delta = \dot\Delta$. By part 4 of @prop:afla-weights, $\rho = \dot\rho + h^\vee\Lambda_0$. The other Weyl vectors are $\rho + c\delta$. Since $\langle \delta, \alpha_i^\vee \rangle = 0$ for all $i$, every $w \in W$ fixes $\delta$, so $w(\rho + c\delta) - (\rho + c\delta) = w\rho - \rho$. The identity does not see the choice of $c$.

## The character of any weight

::: lemma lem:macd-chi (Alternating sums) {lean="none: planned for Math3/A20/Ch08Macdonald.lean, which is not written yet"}
Let $\lambda \in \dot\Lambda$.

1. If $(\lambda + \dot\rho \mid \alpha) = 0$ for some $\alpha \in \dot\Delta$, then $J(\lambda + \dot\rho) = 0$.
2. Otherwise there is exactly one $\dot w \in \dot W$ such that $\mu = \dot w(\lambda + \dot\rho) - \dot\rho$ is dominant, and
$$ J(\lambda + \dot\rho) = \varepsilon(\dot w)\, J(\dot\rho)\, \operatorname{ch} L(\mu) . $$
:::

::: proof
Let $\nu = \lambda + \dot\rho$. In part 1, $r_\alpha\nu = \nu$, so $J(\nu) = J(r_\alpha\nu) = -J(\nu)$, and $J(\nu) = 0$ in $\mathbb{Z}[\dot\Lambda]$. In part 2, $\nu$ lies on no wall, so it lies in a chamber. By @thm:wgrp-regular exactly one $\dot w$ maps this chamber to the fundamental chamber. Then the numbers $\langle \dot w\nu, \alpha_i^\vee \rangle$ are integers $> 0$, so they are $\ge 1$, and $\mu = \dot w\nu - \dot\rho$ is dominant, since $\langle \dot\rho, \alpha_i^\vee \rangle = 1$. Conversely, if $\dot w'\nu - \dot\rho$ is dominant, then $\dot w'\nu$ lies in the fundamental chamber, so $\dot w' = \dot w$. Now $J(\nu) = J(\dot w^{-1}(\mu + \dot\rho)) = \varepsilon(\dot w) J(\mu + \dot\rho)$, and @thm:wchf-character-formula gives $J(\mu + \dot\rho) = J(\dot\rho) \operatorname{ch} L(\mu)$.
:::

::: definition def:macd-chi (The character $\dot\chi(\lambda)$) {lean="none: planned for Math3/A20/Ch08Macdonald.lean, which is not written yet"}
For $\lambda \in \dot\Lambda$ let $\dot\chi(\lambda) = 0$ in case 1 of @lem:macd-chi, and $\dot\chi(\lambda) = \varepsilon(\dot w) \operatorname{ch} L(\mu)$ in case 2. We write
$$ \dot\chi(\lambda) = \frac{J(\lambda + \dot\rho)}{J(\dot\rho)} . $$ {#eq:macd-chi}
:::

The notation is fair. By the lemma, $J(\dot\rho)\,\dot\chi(\lambda) = J(\lambda + \dot\rho)$ in both cases. The ring $\mathbb{Z}[\dot\Lambda]$ is an integral domain and $J(\dot\rho) \ne 0$, so this equation fixes $\dot\chi(\lambda)$. So $\dot\chi(\lambda)$ is $0$ or $\pm$ an irreducible character, and $\dot\chi(\lambda) = \operatorname{ch} L(\lambda)$ for dominant $\lambda$. If $\lambda \in \dot Q$, then $\dot\chi(\lambda) \in \mathbb{Z}[\dot Q]$. Indeed $r_i\dot\rho = \dot\rho - \alpha_i$ gives $\dot w\dot\rho - \dot\rho \in \dot Q$, so $\mu = \dot w\lambda + (\dot w\dot\rho - \dot\rho) \in \dot Q$, and every weight of $L(\mu)$ lies in $\mu - \dot Q_+$.

For $\mathfrak{sl}_2$, with $\dot\rho = \alpha/2$ and $z = e^{\alpha/2}$, we get $\dot\chi(m\alpha/2) = (z^{m+1} - z^{-m-1})/(z - z^{-1})$. For $m = -1$ this is $0$. For $m = -3$ it is $-(z + z^{-1})$, which is $-\operatorname{ch} L(\alpha/2)$. The function `Chi` computes $\dot\chi(\lambda)$: it forms $e^{-\dot\rho} J(\lambda + \dot\rho)$ and divides it by the factors $1 - e^{-\alpha}$ one at a time.

```go file=examples/A20/macdonald/affine.go region=chi
// Chi returns χ̇(λ) = A_{λ+ρ̇} / A_{ρ̇} for any weight λ, as a Laurent polynomial. It forms e^{-ρ̇} A_{λ+ρ̇} and divides
// it by 1 - e^{-α} for each α > 0, one root at a time. Each quotient is exact, since the factors are prime in Z[P].
func (f *Finite) Chi(lambda Weight) Poly {
    ws := f.weyl()
    var mu Weight
    for i := range f.A {
        mu[i] = lambda[i] + 1
    }
    p := Poly{}
    for k, e := range ws {
        v := f.apply(ws, k, mu)
        for i := range f.A {
            v[i]--
        }
        x := int64(1)
        if e.length%2 == 1 {
            x = -1
        }
        p.addAt(v, x)
    }
    for _, r := range f.Pos {
        p = divide(p, f.weight(r))
    }
    return p
}

```

## The identity

For $\beta \in M$ put
$$ n(\beta) = (\dot\rho \mid \beta) + \frac{h^\vee}{2} |\beta|^2 = \frac{|\dot\rho + h^\vee\beta|^2 - |\dot\rho|^2}{2h^\vee} . $$ {#eq:macd-exponent}
Let $\mathbb{Z}[\dot Q][\![q]\!]$ be the ring of power series in $q$ with coefficients in $\mathbb{Z}[\dot Q] = \mathbb{Z}[e^{\pm\alpha_1}, \dots, e^{\pm\alpha_\ell}]$.

::: theorem thm:macd-identity (Macdonald identity) {lean="none: planned for Math3/A20/Ch08Macdonald.lean, which is not written yet"}
Let $\dot{\mathfrak{g}}$ be a simple Lie algebra of rank $\ell$, with the normalized form and the [[dual-coxeter-number|dual Coxeter number]] $h^\vee$. In $\mathbb{Z}[\dot Q][\![q]\!]$,
$$ \prod_{n \ge 1} \Big( (1 - q^n)^\ell \prod_{\alpha \in \dot\Delta} (1 - q^n e^{\alpha}) \Big) = \sum_{\beta \in M} \dot\chi(h^\vee\beta)\, q^{n(\beta)} . $$ {#eq:macd-identity}
Each $n(\beta)$ is an integer $\ge 0$, and for each $N$ only finitely many $\beta \in M$ have $n(\beta) \le N$.
:::

The identities @eq:macd-identity, one for each simple $\dot{\mathfrak{g}}$, are the **Macdonald identities**.

The plan of the proof has four lines.

1. Send the denominator identity of $A$ into a ring of power series in $q$.
2. Write each $w \in W$ as $t_\beta\dot w$, and compute $e^{w\rho - \rho}$.
3. Collect the terms of each $\beta$ into an alternating sum $J$.
4. Divide by the denominator of $\dot{\mathfrak{g}}$.

::: proof
*Step 1.* By part 1 of @thm:gcmx-form, $A$ is symmetrizable, so @thm:wkch-denominator applies. Put $x_i = e^{-\alpha_i}$ for $i = 0, \dots, \ell$. As in @sec:macd-triple, the elements of $\mathcal{E}$ with support in $-Q_+$ form the ring $\mathbb{Z}[\![x_0, \dots, x_\ell]\!]$, and both sides of @eq:wkch-denominator lie in it. By part 2 of @prop:gcmx-highest-root, $\theta = \sum_{i \ge 1} a_i\alpha_i$, and $\alpha_0 = \delta - \theta$. So
$$ x_0^{m_0} x_1^{m_1} \cdots x_\ell^{m_\ell} = q^{m_0}\, e^{m_0\theta - m_1\alpha_1 - \dots - m_\ell\alpha_\ell} . $$
Let $R = \mathbb{Z}[\![x_1, \dots, x_\ell]\!][(x_1 \cdots x_\ell)^{-1}]$. It is an integral domain and contains $\mathbb{Z}[\dot Q]$. Define $\sigma : \mathbb{Z}[\![x_0, \dots, x_\ell]\!] \to R[\![q]\!]$ by the display above, term by term. The coefficient of $q^N$ in $\sigma(f)$ is $e^{N\theta}$ times a power series in $x_1, \dots, x_\ell$, so it lies in $R$. The map $(m_0, m_1, \dots, m_\ell) \mapsto (m_0, m_0a_1 - m_1, \dots, m_0a_\ell - m_\ell)$ is a linear bijection of $\mathbb{Z}^{\ell+1}$. So $\sigma$ sends each coefficient of $f$ to one coefficient of $\sigma(f)$, and it keeps sums and products. It also keeps every sum that is defined coefficient by coefficient, such as the sum over $W$.

For the product, note that the monomial $e^{-(\alpha + n\delta)}$ is divisible by $x_0^n$, and only finitely many positive roots have $n \le N$. So modulo $x_0^{N+1}$ the infinite product is the finite product of these factors, and $\sigma$ maps $x_0^{N+1}$ into $q^{N+1}R[\![q]\!]$. In $R[\![q]\!]$ the same holds modulo $q^{N+1}$. So $\sigma$ maps the product side of @eq:wkch-denominator to @eq:macd-affine-product.

*Step 2.* By @thm:rirt-affine-weyl each $w \in W$ is $t_\beta\dot w$ for exactly one pair $(\beta, \dot w) \in M \times \dot W$. The group $T$ is generated by the $t_{\dot u\theta} = \dot ur_0r_\theta\dot u^{-1}$ (@lem:rirt-translations), and $\varepsilon(r_0r_\theta) = 1$. So $\varepsilon(t_\beta) = 1$ and $\varepsilon(w) = \varepsilon(\dot w)$. The element $\dot w$ fixes $\Lambda_0$, so $\dot w\rho = \dot w\dot\rho + h^\vee\Lambda_0$, of level $h^\vee$. By @eq:rirt-translation,
$$ w\rho = \dot w\dot\rho + h^\vee\Lambda_0 + h^\vee\beta - \Big( (\dot w\dot\rho \mid \beta) + \frac{h^\vee}{2}|\beta|^2 \Big)\delta . $$
So $e^{w\rho - \rho} = q^{c}\, e^{\dot w\dot\rho + h^\vee\beta - \dot\rho}$ with $c = (\dot w\dot\rho \mid \beta) + \frac{h^\vee}{2}|\beta|^2$. Since $\rho - w\rho \in Q_+$ and $\alpha_0 = \delta - \theta$, the number $c$ is the coefficient of $\alpha_0$ in $\rho - w\rho$, an integer $\ge 0$.

*Step 3.* The lattice $M$ is stable under $\dot W$, so $(\beta, \dot w) \mapsto (\dot w\beta, \dot w)$ is a bijection of $M \times \dot W$. Replace $\beta$ by $\dot w\beta$. Then $(\dot w\dot\rho \mid \dot w\beta) = (\dot\rho \mid \beta)$, $|\dot w\beta| = |\beta|$ and $\dot w\dot\rho + h^\vee\dot w\beta = \dot w(\dot\rho + h^\vee\beta)$. So $c$ becomes $n(\beta)$, which is therefore an integer $\ge 0$, and
$$ \sum_{w \in W} \varepsilon(w)\, e^{w\rho - \rho} = \sum_{\beta \in M} q^{n(\beta)}\, e^{-\dot\rho} J(\dot\rho + h^\vee\beta) . $$
If $n(\beta) \le N$, the second form of @eq:macd-exponent bounds $|\dot\rho + h^\vee\beta|$. The form is positive definite on the real span of $\dot Q$, so only finitely many $\beta \in M$ qualify.

*Step 4.* Multiply @eq:wchf-identity by $e^{-\dot\rho} = \prod_{\alpha \in \dot\Delta_+} e^{-\alpha/2}$. This gives $\prod_{\alpha \in \dot\Delta_+}(1 - e^{-\alpha}) = e^{-\dot\rho} J(\dot\rho)$. By @eq:macd-chi, $e^{-\dot\rho} J(\dot\rho + h^\vee\beta) = e^{-\dot\rho} J(\dot\rho)\, \dot\chi(h^\vee\beta)$. So both sides of the identity in $R[\![q]\!]$ have the factor $e^{-\dot\rho} J(\dot\rho) \ne 0$. We cancel it, since $R[\![q]\!]$ is an integral domain. The two sides that remain are the two sides of @eq:macd-identity.
:::

For $\dot{\mathfrak{g}} = \mathfrak{sl}_2$ we have $h^\vee = 2$, $M = \mathbb{Z}\alpha$ and $n(k\alpha) = 2k^2 + k$. With $z = e^{\alpha/2}$, @eq:macd-identity reads
$$ \prod_{n \ge 1} (1 - q^n)(1 - q^nz^2)(1 - q^nz^{-2}) = \sum_{k \in \mathbb{Z}} q^{2k^2 + k}\, \frac{z^{4k+1} - z^{-4k-1}}{z - z^{-1}} . $$
This is @eq:macd-triple with $u = qz^2$ and $v = z^{-2}$, divided by its factor $1 - v$. On the right, the terms of $j = 2k$ and $j = -2k - 1$ of @eq:macd-triple give the term of $k$. The function `AffineSide` multiplies out the left side of @eq:macd-identity, and `SumSide` adds the terms $\dot\chi(h^\vee\beta)\,q^{n(\beta)}$.

```go file=examples/A20/macdonald/affine.go region=affine
// AffineSide returns Π_{n=1}^{N} (1 - q^n)^ℓ Π_{α ∈ Φ} (1 - q^n e^α), the left side of the Macdonald identity,
// up to q^N, as one Laurent polynomial for each power of q.
func (f *Finite) AffineSide(n int) []Poly {
    s := make([]Poly, n+1)
    for k := range s {
        s[k] = Poly{}
    }
    s[0][Weight{}] = 1
    mulBy := func(e int, mu Weight) { // multiply by 1 - q^e e^μ
        for k := n; k >= e; k-- {
            for w, x := range s[k-e] {
                var v Weight
                for i := range v {
                    v[i] = w[i] + mu[i]
                }
                s[k].addAt(v, -x)
            }
        }
    }
    for m := 1; m <= n; m++ {
        for range f.A {
            mulBy(m, Weight{})
        }
        for _, r := range f.Pos {
            a := f.weight(r)
            var neg Weight
            for i := range a {
                neg[i] = -a[i]
            }
            mulBy(m, a)
            mulBy(m, neg)
        }
    }
    return s
}

// SumSide returns Σ_β q^{n(β)} χ̇(h^∨β) up to q^N, the right side of the Macdonald identity.
func (f *Finite) SumSide(n int) []Poly {
    s := make([]Poly, n+1)
    for k := range s {
        s[k] = Poly{}
    }
    for _, t := range f.Terms(n) {
        b := make([]int, len(t.Beta))
        for i, x := range t.Beta {
            b[i] = int(f.HDual) * x
        }
        for w, x := range f.Chi(f.weight(b)) {
            s[t.N].addAt(w, x)
        }
    }
    return s
}

```

The test `TestMacdonald` checks @eq:macd-identity as an equation of Laurent polynomials in each power of $q$: up to $q^{12}$ for $A_2$, $q^8$ for $B_2$, $q^6$ for $G_2$ and $q^5$ for $A_3$.

## The lattice $M$

::: lemma lem:macd-lattice (The lattice of the identity) {lean="none: planned for Math3/A20/Ch08Macdonald.lean, which is not written yet"}
1. The long roots of $\dot\Delta$ form one orbit $\dot W\theta$.
2. $M$ is spanned by the elements $2\alpha_i/|\alpha_i|^2 = \nu(\alpha_i^\vee)$, $i = 1, \dots, \ell$. So $M = \nu(\dot Q^\vee)$ is the image of the coroot lattice.
3. $M \subseteq \dot Q$, and $M = \dot Q$ exactly when all roots have the same length.
:::

::: proof
*Part 1.* Every root is $\dot W$-conjugate to a dominant root (@thm:wgrp-regular). Let $\beta$ be a dominant root. Then $\theta - \beta \in \dot Q_+$ by @prop:dynk-highest, so $(\theta - \beta \mid \theta + \beta) \ge 0$, since $\theta + \beta$ is dominant. This gives $|\theta| \ge |\beta|$, so $\theta$ is long. Now let $\beta \ne \theta$ be long and dominant. Then $(\beta \mid \theta) = |\beta|^2 + (\beta \mid \theta - \beta) > 0$. By @prop:rsys-pairs, two roots of equal length with $\beta \ne \pm\theta$ have $\langle \beta, \theta^\vee \rangle \in \{0, \pm 1\}$, so $(\beta \mid \theta) = \frac12|\theta|^2 = \frac12|\beta|^2$. Then $(\beta \mid \theta - \beta) = -\frac12|\beta|^2 < 0$, against the dominance of $\beta$. So $\beta = \theta$.

*Part 2.* Let $L$ be the span of the $2\alpha_i/|\alpha_i|^2$. We have $r_j(2\alpha_i/|\alpha_i|^2) = 2\alpha_i/|\alpha_i|^2 - \langle \alpha_j, \alpha_i^\vee \rangle\, 2\alpha_j/|\alpha_j|^2$, by @eq:ivbf-coroot. So $L$ is stable under $\dot W$, and it contains $2\alpha/|\alpha|^2$ for every root $\alpha = \dot w\alpha_i$. A long root $\alpha$ has $2\alpha/|\alpha|^2 = \alpha$, so $M \subseteq L$ by part 1. Conversely, $\alpha_i \in M$ for a long simple root $\alpha_i$. Let $\alpha$ be a short simple root next to a long simple root $\gamma$ in the Dynkin diagram. By @prop:rsys-pairs, $\langle \alpha, \gamma^\vee \rangle = -1$, so $(\alpha \mid \gamma) = -1$, and
$$ r_\alpha\gamma - \gamma = -\frac{2(\gamma \mid \alpha)}{|\alpha|^2}\,\alpha = \frac{2\alpha}{|\alpha|^2} \in M . $$
Two adjacent short simple roots $\alpha, \alpha'$ have $r_\alpha r_{\alpha'}\alpha = \alpha'$. So $2\alpha'/|\alpha'|^2 = r_\alpha r_{\alpha'}(2\alpha/|\alpha|^2)$, and $M$ is stable under $\dot W$. The diagram is connected, so every short simple root is reached by a chain of such steps, and $L \subseteq M$.

*Part 3.* The squared lengths are $2$ and $2/r$ with $r \in \{1, 2, 3\}$, so $2\alpha_i/|\alpha_i|^2 \in \{\alpha_i, r\alpha_i\} \subset \dot Q$. If all roots are long, $M = L = \dot Q$. If $\alpha$ is short, then $\alpha \notin M$. Indeed, for long roots $\gamma, \gamma'$ we have $|\gamma|^2 = 2$ and $(\gamma \mid \gamma') = \langle \gamma, \gamma'^\vee \rangle \in \mathbb{Z}$, so every element of $M$ has an even squared length. But $|\alpha|^2 = 2/r$ with $r \in \{2, 3\}$.
:::

So $M$ is the lattice of the coroots, moved into $\dot{\mathfrak{h}}^*$ by $\nu$. Demazure states the identities with this lattice [@demazure1977, p. 192]. For $B_2$ take the roots $\pm e_1 \pm e_2$ (long) and $\pm e_1$, $\pm e_2$ (short). Then $\dot Q = \mathbb{Z}^2$, and $M$ is the set of $(a, b)$ with $a + b$ even, of index $2$. For $G_2$ with $\alpha_1$ short, $M = \mathbb{Z}\,3\alpha_1 + \mathbb{Z}\alpha_2$, of index $3$. The test `TestLattice` computes the index for every simple type of rank at most $8$. It finds $2$ for $B_\ell$, $2^{\ell - 1}$ for $C_\ell$, $4$ for $F_4$ and $3$ for $G_2$, and $1$ for the types $A$, $D$ and $E$.

::: check chk:macd-affine
1. For $\mathfrak{sl}_2$, compute $\dot\chi(-2\alpha)$ and $n(-\alpha)$.
2. Why does the left side of @eq:macd-identity not change under $e^\alpha \mapsto e^{\dot w\alpha}$? What does this say about the right side?
:::
