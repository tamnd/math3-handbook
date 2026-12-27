---
title: Short proofs
---

The proofs so far grow with the statement: one box for each vertex, and many rounds. For statements about vectors in a group much shorter proofs exist. This section builds one in which a statement about two vectors of length $n$ is proved with $2 \log_2 n$ group elements and two numbers. Two tools carry it: a polynomial that is not zero is rarely zero at a random point, and a vector can be folded in half by a random challenge.

## Polynomials at random points

::: lemma lem:zkpf-schwartz-zippel (Schwartz and Zippel)
Let $F$ be a field, let $S \subseteq F$ be a finite set, and let $f \in F[X_1, \ldots, X_m]$ be a nonzero polynomial of total degree $d$. If $r_1, \ldots, r_m$ are independent and uniform in $S$, then
$$ \Pr[f(r_1, \ldots, r_m) = 0] \le \frac{d}{\lvert S \rvert} . $$ {#eq:zkpf-schwartz-zippel}
:::

For $m = 1$ this is the bound on roots (@prop:idom-roots): $f$ has at most $d$ roots, so at most $d$ of the $\lvert S \rvert$ values are zeros. The general case follows by induction on $m$, with $f$ written as a polynomial in $X_m$ whose coefficients are polynomials in the other variables. The proof is @exr:zkpf-schwartz-zippel, and the lemma is due to Schwartz [@schwartz1980] and Zippel [@zippel1979]. @fig:zkpf-schwartz-zippel shows two polynomials of degree 2 over $\mathbb{F}_{13}$. The lemma allows $2 \cdot 13 = 26$ zeros among the 169 points.

::: figure fig:zkpf-schwartz-zippel {fig=c9-zkpf-schwartz-zippel width=0.95}
The zeros in $\mathbb{F}_{13}^2$ of two polynomials of total degree 2. (a) $(X - Y)(X + Y - 1)$ is zero on two lines, $13 + 13 - 1 = 25$ points, since the lines meet at $(7, 7)$. (b) $X^2 + Y^2 - 1$ is zero at 12 points. Both stay under the bound of 26 points, a fraction $2/13$, and the first one nearly reaches it.
:::

The lemma turns a check of an identity into a check at one point. Two polynomials of degree at most $d$ that agree at a random point of a large field are equal, except with probability $d/\lvert F \rvert$. In a group of order $q \approx 2^{256}$ this is negligible even for $d = 2^{30}$. Section 9.8 builds a commitment on this idea.

## Folding a vector

Let $\mathbb{G}$ be a group of prime order $q$, and write $\mathbf{g}^{\mathbf{a}} = g_1^{a_1} \cdots g_n^{a_n}$ for a vector $\mathbf{g} \in \mathbb{G}^n$ and $\mathbf{a} \in (\mathbb{Z}/q\mathbb{Z})^n$. Let $\mathbf{g}, \mathbf{h} \in \mathbb{G}^n$ and $u \in \mathbb{G}$ be generators from an honest setup, with no known relation among them. The prover knows vectors $\mathbf{a}, \mathbf{b}$, and the common input is
$$ P = \mathbf{g}^{\mathbf{a}} \, \mathbf{h}^{\mathbf{b}} \, u^{\langle \mathbf{a}, \mathbf{b} \rangle} . $$ {#eq:zkpf-ipa-statement}
This is a Pedersen commitment to two vectors and to their inner product. Sending $\mathbf{a}$ and $\mathbf{b}$ would prove that the prover can open $P$, with $2n$ numbers. The **inner-product argument** of Bootle and others [@bootle2016], in the form of Bünz and others [@bunz2018], does it with far fewer.

Let $n$ be even, write $\mathbf{a} = (\mathbf{a}_L, \mathbf{a}_R)$ for the two halves, and the same for $\mathbf{b}$, $\mathbf{g}$ and $\mathbf{h}$. For a challenge $x \ne 0$ put
$$ \mathbf{a}' = x \mathbf{a}_L + x^{-1} \mathbf{a}_R , \quad \mathbf{b}' = x^{-1} \mathbf{b}_L + x \mathbf{b}_R , \quad \mathbf{g}' = \mathbf{g}_L^{x^{-1}} \circ \mathbf{g}_R^{x} , \quad \mathbf{h}' = \mathbf{h}_L^{x} \circ \mathbf{h}_R^{x^{-1}} , $$ {#eq:zkpf-fold}
where $\circ$ multiplies entry by entry. Each new vector has length $n/2$. Expand the products. The terms $g_{L,i}^{a_{L,i}}$ and $g_{R,i}^{a_{R,i}}$ come back unchanged, and so do $\langle \mathbf{a}_L, \mathbf{b}_L \rangle$ and $\langle \mathbf{a}_R, \mathbf{b}_R \rangle$, and the cross terms carry $x^2$ or $x^{-2}$:
$$ \mathbf{g}'^{\mathbf{a}'} \mathbf{h}'^{\mathbf{b}'} u^{\langle \mathbf{a}', \mathbf{b}' \rangle} = L^{x^2} P R^{x^{-2}}, \quad L = \mathbf{g}_R^{\mathbf{a}_L} \mathbf{h}_L^{\mathbf{b}_R} u^{\langle \mathbf{a}_L, \mathbf{b}_R \rangle}, \quad R = \mathbf{g}_L^{\mathbf{a}_R} \mathbf{h}_R^{\mathbf{b}_L} u^{\langle \mathbf{a}_R, \mathbf{b}_L \rangle} . $$ {#eq:zkpf-fold-identity}
So if the prover sends $L$ and $R$ before it sees $x$, both sides can compute $P' = L^{x^2} P R^{x^{-2}}$, and the statement for $(\mathbf{g}, \mathbf{h}, P)$ of length $n$ becomes the statement for $(\mathbf{g}', \mathbf{h}', P')$ of length $n/2$.

::: algorithm alg:zkpf-inner-product (The inner-product argument)
1. input: $\mathbf{g}, \mathbf{h} \in \mathbb{G}^n$ with $n$ a power of 2, $u$ and $P$; for the prover, $\mathbf{a}$ and $\mathbf{b}$ with @eq:zkpf-ipa-statement
2. while $n > 1$:
3. $\quad$ $\mathcal{P}$: send $L$ and $R$ of @eq:zkpf-fold-identity
4. $\quad$ $\mathcal{V}$: send a uniform $x \in (\mathbb{Z}/q\mathbb{Z}) \setminus \{0\}$
5. $\quad$ both: replace $\mathbf{g}, \mathbf{h}$ by $\mathbf{g}', \mathbf{h}'$ of @eq:zkpf-fold, and $P$ by $L^{x^2} P R^{x^{-2}}$; $\mathcal{P}$ also replaces $\mathbf{a}, \mathbf{b}$ by $\mathbf{a}', \mathbf{b}'$, and $n$ by $n/2$
6. $\mathcal{P}$: send the numbers $a$ and $b$ that are left
7. $\mathcal{V}$: accept if $P = g^a h^b u^{ab}$
:::

The listing runs both sides. It takes each challenge as a hash of $P$, $L$ and $R$, a method of Section 9.6; with a uniform challenge instead it is @alg:zkpf-inner-product. The generators are fixed by the setup, and a full hash input also names them, as Section 9.6 asks.

```go file=examples/C9/zkproofs/ipa.go region=folding
// IPAProve folds the vectors a and b, of length a power of two, until one
// number of each is left. At each level it sends L and R; the challenge x
// is the hash of P, L and R. The generators and the vectors fold by x and
// 1/x, and P becomes L^(x^2) P R^(x^-2).
func IPAProve(g, h []int64, u, p int64, a, b []int64) IPAProof {
    var pf IPAProof
    for len(a) > 1 {
        n := len(a) / 2
        aL, aR, bL, bR := a[:n], a[n:], b[:n], b[n:]
        gL, gR, hL, hR := g[:n], g[n:], h[:n], h[n:]
        L := Mul(MultiExp(gR, aL), MultiExp(hL, bR), Exp(u, Inner(aL, bR)))
        R := Mul(MultiExp(gL, aR), MultiExp(hR, bL), Exp(u, Inner(aR, bL)))
        pf.L, pf.R = append(pf.L, L), append(pf.R, R)
        x := Challenge(p, L, R)
        xi := Inv(x, Q)
        g2, h2 := make([]int64, n), make([]int64, n)
        a2, b2 := make([]int64, n), make([]int64, n)
        for i := 0; i < n; i++ {
            g2[i] = Mul(Exp(gL[i], xi), Exp(gR[i], x))
            h2[i] = Mul(Exp(hL[i], x), Exp(hR[i], xi))
            a2[i] = Mod(aL[i]*x+aR[i]*xi, Q)
            b2[i] = Mod(bL[i]*xi+bR[i]*x, Q)
        }
        p = Mul(Exp(L, x*x), p, Exp(R, xi*xi))
        g, h, a, b = g2, h2, a2, b2
    }
    pf.A, pf.B = a[0], b[0]
    return pf
}

// IPAVerify folds the generators and P in the same way, and at the end
// checks P = g^a h^b u^(ab) with one generator of each kind.
func IPAVerify(g, h []int64, u, p int64, pf IPAProof) bool {
    for k := range pf.L {
        L, R := pf.L[k], pf.R[k]
        x := Challenge(p, L, R)
        xi := Inv(x, Q)
        n := len(g) / 2
        g2, h2 := make([]int64, n), make([]int64, n)
        for i := 0; i < n; i++ {
            g2[i] = Mul(Exp(g[i], xi), Exp(g[n+i], x))
            h2[i] = Mul(Exp(h[i], x), Exp(h[n+i], xi))
        }
        p = Mul(Exp(L, x*x), p, Exp(R, xi*xi))
        g, h = g2, h2
    }
    return len(g) == 1 && p == Mul(Exp(g[0], pf.A), Exp(h[0], pf.B), Exp(u, pf.A*pf.B))
}
```

::: theorem thm:zkpf-inner-product (The inner-product argument)
Let $n = 2^k$. Then @alg:zkpf-inner-product has these properties.

1. The honest prover is always accepted.
2. The prover sends $2k = 2 \log_2 n$ group elements and two numbers, and the verifier makes $O(n)$ exponentiations.
3. Take accepting conversations that form a tree: at each level, four challenges $x$ with four different values of $x^2$. From such a tree, with $4^k = n^2$ leaves, an efficient algorithm computes either an opening $(\mathbf{a}, \mathbf{b})$ of $P$ as in @eq:zkpf-ipa-statement, or a nontrivial relation $\mathbf{g}^{\mathbf{e}} \mathbf{h}^{\mathbf{f}} u^{c} = 1$ among the generators.
:::

::: proof
1 follows from @eq:zkpf-fold-identity, level by level, and the last check is @eq:zkpf-ipa-statement for $n = 1$. For 2, each of the $k$ levels sends $L$ and $R$. The verifier folds vectors of lengths $n/2, n/4, \ldots, 1$, which costs $2(n/2 + n/4 + \cdots + 1) \cdot 2 < 4n$ exponentiations.

For 3 we go up the tree, from the leaves to the root. At a leaf the two numbers $a, b$ pass the check, so they open the $P$ of that leaf. Take a node with its generators $\mathbf{g}, \mathbf{h}, u$, its element $P$, its messages $L, R$, and four children with challenges $x_1, \ldots, x_4$ and $y_i = x_i^2$ all different. Suppose that each child has an opening $(\mathbf{a}'_i, \mathbf{b}'_i)$ of $P_i = L^{y_i} P R^{1/y_i}$ for the folded generators. By @eq:zkpf-fold, this writes $P_i$ as a product of powers of $\mathbf{g}, \mathbf{h}, u$ with the exponents
$$ \rho_i = \bigl( x_i^{-1} \mathbf{a}'_i, \; x_i \mathbf{a}'_i, \; x_i \mathbf{b}'_i, \; x_i^{-1} \mathbf{b}'_i, \; \langle \mathbf{a}'_i, \mathbf{b}'_i \rangle \bigr) , $$
a list of $2n + 1$ numbers, ordered as $\mathbf{g}_L, \mathbf{g}_R, \mathbf{h}_L, \mathbf{h}_R, u$. Since $y_1, y_2, y_3$ are different and nonzero, the system $\sum_{i \le 3} \nu_i = 1$, $\sum_{i \le 3} \nu_i y_i = 0$, $\sum_{i \le 3} \nu_i / y_i = 0$ has a solution: after we multiply column $i$ by $y_i$, its matrix becomes a Vandermonde matrix in the $y_i$. Then $\prod_i P_i^{\nu_i} = P$, so $\pi = \sum_i \nu_i \rho_i$ writes $P$ in the generators. In the same way we find exponents $\lambda$ for $L$ and $\mu$ for $R$.

Now $P_i = L^{y_i} P R^{1/y_i}$ is written in two ways, by $\rho_i$ and by $\pi + y_i \lambda + y_i^{-1} \mu$. If the two lists differ for some $i \le 4$, their difference is a nontrivial relation among the generators. Otherwise they agree for all four $i$. Write $\pi = (\mathbf{p}_L, \mathbf{p}_R, \mathbf{s}_L, \mathbf{s}_R, t)$, and the same way for $\lambda$ and $\mu$. The parts for $\mathbf{g}_L$ and $\mathbf{g}_R$ give
$$ x_i^{-1} \mathbf{a}'_i = \mathbf{p}_L + y_i \lambda_{gL} + y_i^{-1} \mu_{gL} , \qquad x_i \mathbf{a}'_i = \mathbf{p}_R + y_i \lambda_{gR} + y_i^{-1} \mu_{gR} . $$
Multiply the first by $y_i^2$, the second by $y_i$, and subtract. In each entry this gives $\lambda_{gL} y^3 + (\mathbf{p}_L - \lambda_{gR}) y^2 + (\mu_{gL} - \mathbf{p}_R) y - \mu_{gR} = 0$ at the four values $y = y_i$. A polynomial of degree at most 3 with four roots is zero (@prop:idom-roots), so $\lambda_{gL} = 0$, $\mu_{gL} = \mathbf{p}_R$ and $\mu_{gR} = 0$, and the first equation becomes $\mathbf{a}'_i = x_i \mathbf{p}_L + x_i^{-1} \mathbf{p}_R$. The parts for $\mathbf{h}$ give $\mathbf{b}'_i = x_i^{-1} \mathbf{s}_L + x_i \mathbf{s}_R$ in the same way. The part for $u$ is $\langle \mathbf{a}'_i, \mathbf{b}'_i \rangle = t + y_i \lambda_u + y_i^{-1} \mu_u$. With the forms of $\mathbf{a}'_i$ and $\mathbf{b}'_i$, its left side is $\langle \mathbf{p}, \mathbf{s} \rangle + y_i \langle \mathbf{p}_L, \mathbf{s}_R \rangle + y_i^{-1} \langle \mathbf{p}_R, \mathbf{s}_L \rangle$. After multiplication by $y_i$ both sides are polynomials of degree at most 2 in $y_i$ that agree at four points, so $t = \langle \mathbf{p}, \mathbf{s} \rangle$. Hence $(\mathbf{p}, \mathbf{s})$ opens $P$.

A relation among the generators of a node gives one among those of its parent: put in $\mathbf{g}' = \mathbf{g}_L^{x^{-1}} \circ \mathbf{g}_R^{x}$ and $\mathbf{h}'$, and an exponent $e \ne 0$ of $g'_j$ becomes the exponents $x^{-1} e \ne 0$ and $x e$. So a relation found anywhere becomes a relation at the root. Each node costs a polynomial number of operations, and there are fewer than $2 n^2$ nodes.
:::

A nontrivial relation is as hard to find as a discrete logarithm. Given $y = g^\alpha$, set each of the $2n + 1$ generators to $g^{s_j} y^{t_j}$ with fresh uniform $s_j, t_j$. Each generator is uniform, and given all of them each $t_j$ is still uniform. A relation with exponents $e_j$, not all zero, gives $\sum_j e_j s_j + \alpha \sum_j e_j t_j = 0$, and $\sum_j e_j t_j \ne 0$ with probability $1 - 1/q$. Then $\alpha = -\sum_j e_j s_j / \sum_j e_j t_j$, as in the proof of @thm:zkpf-pedersen. A prover that convinces the verifier with a probability that is not negligible lets an extractor find a tree as in part 3, in expected polynomial time [@bootle2016]. So the argument is sound for efficient provers: they must know an opening.

The argument is not zero-knowledge as it stands. The last numbers $a$ and $b$, and the elements $L$ and $R$, tell something about $\mathbf{a}$ and $\mathbf{b}$. Bulletproofs add random blinding vectors to hide them, and use the argument to prove that a committed number lies in a range, with $2 \log_2 n + O(1)$ group elements [@bunz2018] (@exr:zkpf-bulletproofs).

::: example ex:zkpf-ipa (The argument for length 8)
In the running group with $q = 1019$, take as $\mathbf{g}$ the squares modulo 2039 of the primes $2, 3, \ldots, 19$, as $\mathbf{h}$ those of $23, \ldots, 53$, and $u = 59^2 \bmod 2039 = 1442$. Let $\mathbf{a} = (1, 2, \ldots, 8)$ and $\mathbf{b} = (8, 7, \ldots, 1)$, with $\langle \mathbf{a}, \mathbf{b} \rangle = 120$. A run of the listing gives $P = 988$. The three levels send $(L, R) = (575, 1022)$, $(1863, 745)$ and $(81, 1435)$, and the hashed challenges are $x = 516, 467, 91$. After the first level $\mathbf{a}' = (360, 641, 922, 184)$; for instance $1 \cdot 516 + 5 \cdot 516^{-1} \equiv 360$, since $516^{-1} \equiv 784 \pmod{1019}$. The end values are $a = b = 753$, and the check $P = g^{753} h^{753} u^{753^2}$ holds for the folded $g$ and $h$. The proof has 6 group elements and 2 numbers, against 16 numbers for $\mathbf{a}$ and $\mathbf{b}$. For $n = 2^{20}$ it would have 40 group elements and 2 numbers. @fig:zkpf-folding shows the folding of $\mathbf{a}$.
:::

::: figure fig:zkpf-folding {fig=c9-zkpf-folding width=0.95}
The vector $\mathbf{a}$ of @ex:zkpf-ipa folded from length 8 to length 1. Each row comes from the row above as $x \mathbf{a}_L + x^{-1} \mathbf{a}_R$, where $\mathbf{a}_L$ is the shaded left half. At each level the prover first sends $L$ and $R$, shown at the right, and then gets the challenge $x$. Here $\mathbf{b}$ is the reverse of $\mathbf{a}$ in every row, so it ends at the same number 753.
:::

::: check chk:zkpf-short
1. A nonzero polynomial of degree 10 in three variables is evaluated at a uniform point of $\mathbb{F}_{101}^3$. Bound the probability that the value is 0.
2. Why must the prover send $L$ and $R$ before it gets $x$? What could it do with $x$ known in advance?
3. How many group elements does the argument send for $n = 1024$, and how many numbers would the direct proof send?
:::
