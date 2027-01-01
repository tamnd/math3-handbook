---
title: What is known
---

Macdonald found the identities for all affine root systems, and Dyson had found many of them before. Lepowsky and Wilson proved the sum sides of Rogers and Ramanujan with modules of level $3$.

## All affine root systems

Macdonald defines affine root systems and classifies the irreducible reduced ones. There are seven infinite families and seven exceptional systems. Each of them is a system $S(R)$ built from a finite root system $R$, or the dual of one [@macdonald1972, p. 94]. He notes on the same page that the list of their diagrams also occurs in the work of Moody on Euclidean Lie algebras. His main theorem, Theorem (8.1), is the general identity. His proof finds its last factor by specializing the identity in two different ways and comparing the results [@macdonald1972, p. 94].

In the language of this book the statement is short. For every affine matrix $A$, @thm:wkch-denominator reads
$$ \prod_{\alpha \in \Delta_+} \big(1 - e^{-\alpha}\big)^{\operatorname{mult}\alpha} = \sum_{w \in W} \varepsilon(w)\, e^{w\rho - \rho} , $$
and Chapter 5 gives the roots and their multiplicities. This chapter worked it out for the matrices $X_\ell^{(1)}$ in @thm:macd-identity and for $A_2^{(2)}$ in @prop:macd-quintuple. Demazure's report gives this proof of Kac, by the denominator identity [@demazure1977, pp. 196-197]. It also states the identities with the lattice of the coroots [@demazure1977, p. 192].

## Winquist, Dyson and Atkin

Particular cases had been found before Macdonald's paper [@macdonald1972, p. 94]. Winquist found the identity for the type $B_2$. He used the specialized form, a formula for $\varphi^{10}$, to give an elementary proof of Ramanujan's congruence $p(11n + 6) \equiv 0 \pmod{11}$ for the number of partitions. Dyson followed the methods of Winquist and found many cases, among them those for $R$ of the classical types. Atkin found others. Neither of them published these cases. Macdonald thanks Dyson for their correspondence on the subject [@macdonald1972, p. 95].

Both Macdonald and Demazure single out one formula of Dyson [@macdonald1972, p. 94; @demazure1977, p. 192]. It is @cor:macd-eta-function for $\mathfrak{sl}_5$. Take the roots $\varepsilon_i - \varepsilon_j$ in the plane $\sum_i u_i = 0$ of $\mathbb{R}^5$, with the standard inner product, which is the normalized form. Then $\dot\rho = (2, 1, 0, -1, -2)$, $h^\vee = 5$, $\dim \dot{\mathfrak{g}} = 24$, and $M$ is the set of integer vectors with sum $0$. The point $u = \dot\rho + 5\beta$ runs over the integer vectors with sum $0$ and $u_i \equiv 3 - i \pmod 5$. The Weyl dimension formula gives
$$ d(5\beta) = \prod_{i < j} \frac{u_i - u_j}{\dot\rho_i - \dot\rho_j} = \frac{1}{1!\,2!\,3!\,4!} \prod_{i < j} (u_i - u_j) , $$
and the exponent is $|u|^2/10$. Ramanujan's numbers $\tau(n)$ are the coefficients of $q\varphi(q)^{24} = \eta^{24} = \sum_{n \ge 1} \tau(n) q^n$, so @cor:macd-eta-function gives them. Reorder the coordinates by the even permutation $(u_2, u_1, u_5, u_4, u_3)$. Then
$$ \tau(n) = \frac{1}{288} \sum \prod_{1 \le i < j \le 5} (v_i - v_j) , $$ {#eq:macd-dyson}
where the sum runs over the integer vectors $v$ with $v_i \equiv i \pmod 5$, $\sum_i v_i = 0$ and $\sum_i v_i^2 = 10n$. These are the conditions that Macdonald gives [@macdonald1972, p. 94].

For $n = 1$ there is exactly one vector, $v = (1, 2, -2, -1, 0)$. Each coordinate has the smallest absolute value in its class, and already these squares add up to $10$. The ten differences $v_i - v_j$ have the product $288$, so $\tau(1) = 1$. The function `DysonTau` adds the terms of @eq:macd-dyson.

```go file=examples/A20/macdonald/macdonald.go region=dyson
// DysonTau returns τ(1), ..., τ(n) from the Macdonald identity of sl5: τ(k) is the sum of
// Π_{i<j} (v_i - v_j) / 288 over the integer vectors v with v_i ≡ i (mod 5), Σ v_i = 0 and Σ v_i^2 = 10k.
func DysonTau(n int) []int64 {
    r := 0
    for r*r <= 10*n {
        r++
    }
    tau := make([]int64, n+1)
    v := make([]int64, 5)
    var rec func(i int, sum, sq int64)
    rec = func(i int, sum, sq int64) {
        if sq > int64(10*n) {
            return
        }
        if i == 5 {
            if sum != 0 || sq%10 != 0 || sq == 0 {
                return
            }
            p := int64(1)
            for a := range 5 {
                for b := a + 1; b < 5; b++ {
                    p = mul(p, v[a]-v[b])
                }
            }
            if p%288 != 0 {
                panic("macdonald: the product is not divisible by 288")
            }
            tau[sq/10] = add(tau[sq/10], p/288)
            return
        }
        for x := -r; x <= r; x++ {
            if ((x-(i+1))%5+5)%5 == 0 {
                v[i] = int64(x)
                rec(i+1, sum+int64(x), sq+int64(x*x))
            }
        }
    }
    rec(0, 0, 0)
    return tau[1:]
}

```

The test `TestDysonTau` compares the result with the coefficients of $q\varphi(q)^{24}$ for $n \le 12$: $\tau(2) = -24$, $\tau(3) = 252$, $\tau(4) = -1472$, and so on.

Demazure's report adds Dyson's lecture "Missed opportunities" of 1972 to its references, as required reading [@demazure1977, p. 201].

## The sum sides of Rogers and Ramanujan

@prop:macd-level-three gives the products of @eq:macd-level-three. The sums of @eq:macd-rogers-ramanujan need the inner structure of the modules. Lepowsky and Wilson state the first identity as a statement about partitions. The partitions of $j$ into parts $\equiv \pm 1 \pmod 5$ are as many as the partitions of $j$ whose successive parts differ by at least $2$ [@lepowskywilson1984, p. 200].

Their earlier papers had given a proof by Lie algebras, but its explanation of the difference-two condition left many questions unanswered [@lepowskywilson1984, pp. 200-201]. In the paper of 1984 they build new algebras of operators on the standard modules. Relations among these operators write every monomial in them as a linear combination of monomials whose indices differ by at least $2$. This is their explanation of the difference-two condition [@lepowskywilson1984, p. 201].

The principally specialized characters then give Euler's identities at level $2$ and the Rogers-Ramanujan identities at level $3$ [@lepowskywilson1984, p. 277]. Corollary 10.5 states both identities of @eq:macd-rogers-ramanujan, with the products and the sums, for the modules $L(2\Lambda_0 + \Lambda_1)$ and $L(3\Lambda_0)$ [@lepowskywilson1984, p. 284].
