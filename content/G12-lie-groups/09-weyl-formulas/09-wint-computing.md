---
title: Computing
---

A character is a finite sum with whole coefficients. So a program can store it as a table from weights to integers, and there are no rounding errors. We store a weight $\mu$ by the numbers $\mu(\alpha_1^\vee), \dots, \mu(\alpha_\ell^\vee)$. Then $\rho = (1, \dots, 1)$, and $s_i\mu = \mu - \mu(\alpha_i^\vee)\alpha_i$.

## Characters

Let $n$ be the table of $e^{-\rho}A_{\lambda + \rho}$. By @eq:wint-a-rho we have to divide it by $1 - e^{-\alpha}$ for each $\alpha \in \Phi^+$. If $q$ is the quotient, then $q(\mu) - q(\mu + \alpha) = n(\mu)$. So
$$ q(\mu) = \sum_{j \ge 0} n(\mu + j\alpha) . $$ {#eq:wint-division}

::: algorithm alg:wint-character (The weights with their multiplicities)
Input: a base of the root system and a dominant weight $\lambda$. Output: the table of $\chi_\lambda$.

1. Find the points $w(\lambda + \rho)$ with the signs $\det(w)$: start with $\lambda + \rho$ and apply the $s_i$ until nothing new appears. Each step changes the sign.
2. Let $n$ be the table with the value $\det(w)$ at $w(\lambda + \rho) - \rho$.
3. For each positive root $\alpha$ replace $n$ by the sums @eq:wint-division.
:::

By @lem:wint-dominant the points in step 1 are all different, so the signs are well defined. After each division the table is finite: the product of the character with the factors that are left is a finite sum, and a quotient by $1 - e^{-\alpha}$ with finitely many terms is unique. In the listing `Orbit` does step 1.

```go file=examples/G12/weyl/weyl.go region=character
func (g Group) Character(lambda Weight) map[Weight]int {
    n := map[Weight]int{} // the numerator times e^(-rho)
    for x, sign := range g.Orbit(add(lambda, 1, g.rho())) {
        n[add(x, -1, g.rho())] = sign
    }
    for _, alpha := range g.PositiveRoots() {
        n = g.divide(n, alpha)
    }
    return n
}

// divide returns n/(1 - e^(-alpha)).
func (g Group) divide(n map[Weight]int, alpha Weight) map[Weight]int {
    q := map[Weight]int{}
    done := map[Weight]bool{}
    for _, x := range g.descending(n) {
        for sum := 0; !done[x]; x = add(x, -1, alpha) {
            done[x] = true
            sum += n[x] // the sum of n over x, x + alpha, x + 2 alpha, ...
            if sum == 0 {
                break
            }
            q[x] = sum
        }
    }
    return q
}
```

The keys come in descending order. So a sum starts at the top of its line in the direction $\alpha$. The tests compare the sum of the multiplicities with @cor:wint-dimension for $SU(n)$ with $n \le 5$, $Sp(n)$ with $n \le 4$, $SO(m)$ with $m \le 9$ and $G_2$. For $SO(m)$ the program also checks which weights are in $X^*(T)$. A torus as a factor of $G$ needs no program.

## Tensor products

How does $V(\lambda) \otimes V(\mu)$ split? One way takes off the highest weights: find the largest weight in the product of the two characters, subtract the character of its representation, and repeat. There is a faster way. As in @eq:wint-add-box
$$ \chi_\lambda\,A_{\mu + \rho} = \sum_\nu (\dim V(\lambda)_\nu)\,A_{\mu + \nu + \rho} , $$ {#eq:wint-tensor}
because $W$ permutes the weights $\nu$ of $V(\lambda)$ and keeps the multiplicities. This is @lem:wchf-tensor for the group. The left side is $\sum_\kappa n_\kappa A_{\kappa + \rho}$, where $n_\kappa$ is the multiplicity of $V(\kappa)$ in the product.

::: algorithm alg:wint-tensor (The parts of a tensor product)
Input: dominant weights $\lambda$ and $\mu$. Output: the multiplicities $n_\kappa$ of the $V(\kappa)$ in $V(\lambda) \otimes V(\mu)$.

1. Compute the weights $\nu$ of $V(\lambda)$ with their multiplicities $m$.
2. For each $\nu$ let $x = \mu + \nu + \rho$. Apply an $s_i$ with $x(\alpha_i^\vee) < 0$ until there is none, and change the sign each time. If some $x(\alpha_i^\vee)$ is $0$, then $A_x = 0$, and $\nu$ gives nothing.
3. Otherwise add $\pm m$ to $n_{x - \rho}$.
:::

```go file=examples/G12/weyl/weyl.go region=tensor
func (g Group) Tensor(lambda, mu Weight) map[Weight]int {
    parts := map[Weight]int{}
    for nu, m := range g.Character(lambda) {
        x := add(add(mu, 1, nu), 1, g.rho())
        if sign := g.toChamber(&x); sign != 0 {
            x = add(x, -1, g.rho())
            parts[x] += sign * m
            if parts[x] == 0 {
                delete(parts, x)
            }
        }
    }
    return parts
}

// toChamber moves x into the open chamber and returns det(w) of the element
// that was used, or 0 if x lies on a mirror.
func (g Group) toChamber(x *Weight) int {
    sign := 1
    for i := 0; i < len(g.Cartan); i++ {
        switch {
        case x[i] == 0:
            return 0
        case x[i] < 0:
            *x = add(*x, -x[i], g.Cartan[i])
            sign, i = -sign, -1 // start again
        }
    }
    return sign
}
```

Step 2 ends, because each $s_i$ makes $x$ larger in the order, and the orbit is finite. In the tests both ways agree for all groups of rank at most $3$ in the list and for small weights. Some results, with the representations named by their dimensions:

| Group | Product | Parts |
| --- | --- | --- |
| $SU(3)$ | $3 \otimes 3$ | $6 + \bar3$ |
| $SU(3)$ | $3 \otimes 3 \otimes 3$ | $10 + 8 + 8 + 1$ |
| $SU(3)$ | $8 \otimes 8$ | $27 + 10 + \overline{10} + 8 + 8 + 1$ |
| $SU(4)$ | $6 \otimes 6$ | $20 + 15 + 1$ |
| $Sp(2)$ | $4 \otimes 4$ | $10 + 5 + 1$ |
| $Sp(2)$ | $4 \otimes 5$ | $16 + 4$ |
| $G_2$ | $7 \otimes 7$ | $27 + 14 + 7 + 1$ |

## Patterns and averages

The file `unitary.go` lists the patterns with a given top row. For all $73$ partitions $\lambda$ of numbers up to $6$ into at most $n$ parts, with $n = 2, 3, 4$, they give the same multiplicities as @alg:wint-character. The function `Moment` computes $M_k(n)$ from @eq:wint-paths, and its values fill the table of Section 9.1. The test also counts the permutations of $k$ things that have no increasing subsequence longer than $n$. The two tables agree, and Exercise 15 says why.

::: check chk:wint-computing
1. Do @alg:wint-character by hand for $SU(2)$ and $\lambda = m\frac\alpha2$.
2. Do @alg:wint-tensor for $SU(3)$ and $V(1, 0) \otimes V(1, 0)$.
3. Why is it better to take the weights of the smaller representation in @alg:wint-tensor?
:::
