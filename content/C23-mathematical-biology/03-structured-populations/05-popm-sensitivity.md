---
title: Which rate matters most?
---

Loggerhead sea turtles lay their eggs on beaches, and nearly all the work to protect them went into these eggs. Crouse, Crowder and Caswell asked in 1987 whether this is the best use of the effort [@crousecrowdercaswell1987, page 1412]. A change of one entry of a projection matrix changes $\lambda$. Which entry moves $\lambda$ the most, for the same small change?

## The derivative of a simple eigenvalue

::: theorem thm:popm-sensitivity (Sensitivity and elasticity) {lean="none: the proof uses cofactors and the implicit function theorem; Mathlib has both, but not this statement on eigenvalues"}
Let $A$ be a real $m \times m$ matrix, and let $\lambda$ be a real eigenvalue of algebraic multiplicity 1, with a right vector $w$ and a left vector $v$. Then $v^{\mathsf T} w \ne 0$, and we scale so that $v^{\mathsf T} w = 1$. There is a $C^1$ function $\lambda(\cdot)$ on a neighbourhood of $A$ in $\mathbb{R}^{m \times m}$, with $\lambda(A) = \lambda$, such that $\lambda(B)$ is an eigenvalue of $B$, and
$$ \frac{\partial \lambda}{\partial a_{ij}} = v_i w_j . $$ {#eq:popm-sensitivity}
If also $\lambda \ne 0$, the numbers $e_{ij} = \frac{a_{ij}}{\lambda} \frac{\partial \lambda}{\partial a_{ij}}$ have the sum $\sum_{i,j} e_{ij} = 1$.
:::

The number $\partial \lambda / \partial a_{ij}$ is the sensitivity of $\lambda$ to the entry $a_{ij}$. The number $e_{ij} = \partial \ln \lambda / \partial \ln a_{ij}$ is the **elasticity of the growth rate** to $a_{ij}$: the relative change of $\lambda$ for a small relative change of $a_{ij}$. For the Perron root of an irreducible matrix the theorem applies with $v, w > 0$, so all sensitivities are positive.

::: proof
Let $p(z, B) = \det(zI - B)$, a polynomial in $z$ and in the entries $b_{ij}$. Let $\operatorname{adj} M$ be the adjugate of $M$, the transpose of the matrix of its cofactors, so that $M \operatorname{adj} M = (\operatorname{adj} M) M = (\det M) I$.

Expand $\det(zI - B)$ along row $i$. The cofactors of row $i$ do not depend on the entries of row $i$, and the entry in place $(i, j)$ is $z \delta_{ij} - b_{ij}$. So $\partial p / \partial b_{ij} = -(\operatorname{adj}(zI - B))_{ji}$. The derivative in $z$ is the sum over $k$ of the derivatives in the diagonal entries $z$ of row $k$, so $\partial p / \partial z = \operatorname{tr} \operatorname{adj}(zI - B)$.

Let $M = \lambda I - A$. The eigenvalue is simple, so the kernel of $M$ is spanned by $w$, the kernel of $M^{\mathsf T}$ by $v$, and $M$ has rank $m - 1$. From $M \operatorname{adj} M = 0$, each column of $\operatorname{adj} M$ is a multiple of $w$. From $(\operatorname{adj} M) M = 0$, each row is a multiple of $v^{\mathsf T}$. So $\operatorname{adj} M = c \, w v^{\mathsf T}$ for a number $c$. Since $\lambda$ is a simple root of $p(\cdot, A)$,
$$ 0 \ne \frac{\partial p}{\partial z}(\lambda, A) = \operatorname{tr} \operatorname{adj} M = c \, v^{\mathsf T} w . $$
So $c \ne 0$ and $v^{\mathsf T} w \ne 0$. Scale so that $v^{\mathsf T} w = 1$; then $c = \partial p / \partial z \ne 0$. By @thm:implicit-function, the equation $p(z, B) = 0$ has a $C^1$ solution $z = \lambda(B)$ near $(\lambda, A)$, and
$$ \frac{\partial \lambda}{\partial a_{ij}} = - \frac{\partial p / \partial a_{ij}}{\partial p / \partial z} = \frac{(\operatorname{adj} M)_{ji}}{c} = \frac{c \, w_j v_i}{c} = v_i w_j . $$
Finally, $\sum_{i,j} a_{ij} v_i w_j = v^{\mathsf T} A w = \lambda v^{\mathsf T} w = \lambda$, so the elasticities have the sum 1.
:::

::: example ex:popm-three-elasticities (Elasticities of three classes)
For @ex:popm-three-vectors, $\lambda = 3/2$, $w = (1, 1/3, 1/9)$, $v = (1, 3, 3)$ and $v^{\mathsf T} w = 7/3$. Divide $v$ by $7/3$ to get $v^{\mathsf T} w = 1$. The four entries that are not $0$ have the elasticities
$$ e(f_2) = \frac{3 \cdot 1 \cdot \frac13}{\frac32 \cdot \frac73} = \frac27 , \quad e(f_3) = \frac{4.5 \cdot \frac19}{\frac72} = \frac17 , \quad e(s_1) = \frac{\frac12 \cdot 3 \cdot 1}{\frac72} = \frac37 , \quad e(s_2) = \frac{\frac12 \cdot 3 \cdot \frac13}{\frac72} = \frac17 . $$
The sum is 1. Survival in the first year has the largest elasticity, and $e(s_1) = e(f_2) + e(f_3)$, $e(s_2) = e(f_3)$. The next theorem explains these two identities.
:::

::: pitfall pit:popm-impossible-entry (The sensitivity of an impossible move)
@eq:popm-sensitivity also holds for the entries that are $0$. In @ex:popm-three-elasticities, $\partial \lambda / \partial a_{31} = v_3 w_1 / \bar T = 9/7$, as large as $\partial \lambda / \partial s_1$. But $a_{31}$ is the probability that a newborn skips the second class, which no animal can do. A sensitivity is a derivative of a formula, and it says nothing about which changes are possible. The elasticity of an entry $0$ is $0$, so elasticities do not have this fault.
:::

## Survival by age

In a Leslie matrix the elasticities have a simple form. Let $\omega$ be the last fertile age, the largest $i$ with $f_i > 0$.

::: theorem thm:popm-hamilton (Elasticity of survival by age) {lean="none: the proof differentiates the Euler-Lotka sum; Mathlib has the implicit function theorem, but no Leslie matrices"}
Let $L$ be the Leslie matrix @eq:popm-leslie with all $s_a > 0$ and some $\ell_i f_i > 0$, and let $\lambda$ be the root of @eq:popm-euler-lotka. Then $\lambda$ is a $C^1$ function of $f_1, \dots, f_m$ and $s_1, \dots, s_{m-1}$, with
$$ \frac{f_i}{\lambda} \frac{\partial \lambda}{\partial f_i} = \frac{\ell_i f_i \lambda^{-i}}{\bar T} , \qquad e_a = \frac{s_a}{\lambda} \frac{\partial \lambda}{\partial s_a} = \frac{1}{\bar T} \sum_{i > a} \ell_i f_i \lambda^{-i} , $$ {#eq:popm-hamilton}
where $\bar T$ is the generation time of @eq:popm-leslie-vectors. So $e_a$ does not increase with $a$, $e_a - e_{a+1}$ is the elasticity of $f_{a+1}$, and $e_a = 0$ for $a \ge \omega$.
:::

::: proof
Let $\varphi(x; f, s) = \sum_i \ell_i f_i x^{-i}$ for $x > 0$, $f \in \mathbb{R}^m$ and $s \in \mathbb{R}^{m-1}$, where $\ell_i = s_1 \cdots s_{i-1}$. This is an open set, and $\varphi$ is a polynomial in $x^{-1}$, $f$ and $s$, so it is $C^1$ there. At a point with $s_a > 0$, $\partial \ell_i / \partial s_a = \ell_i / s_a$ for $i > a$ and $0$ for $i \le a$. The root $\lambda$ solves $\varphi(\lambda; f, s) = 1$, and
$$ \frac{\partial \varphi}{\partial x}(\lambda) = - \sum_i i \, \ell_i f_i \lambda^{-i-1} = - \frac{\bar T}{\lambda} < 0 . $$
By @thm:implicit-function for the equation $\varphi = 1$ in the unknown $x$, the root near $\lambda$ is a $C^1$ function of $(f, s)$. Where all $f_i \ge 0$, this root is the only positive root, by @prop:popm-euler-lotka. Its derivatives are
$$ \frac{\partial \lambda}{\partial f_i} = \frac{\ell_i \lambda^{-i}}{\bar T / \lambda} , \qquad \frac{\partial \lambda}{\partial s_a} = \frac{\sum_{i > a} \ell_i f_i \lambda^{-i} / s_a}{\bar T / \lambda} . $$
Multiply by $f_i / \lambda$ and by $s_a / \lambda$. The sum in $e_a$ has fewer terms as $a$ grows, and all terms are $\ge 0$. For $a \ge \omega$ all its terms have $f_i = 0$.
:::

The proof does not use irreducibility. The matrix can have classes after the last fertile age, as most life tables do, and then $L$ is reducible. The root of @eq:popm-euler-lotka is still $\rho(L)$ and still simple, by @prop:popm-euler-lotka, and that is all the proof needs.

The growth rate is $r = \ln \lambda$, so $e_a = \partial r / \partial \ln s_a$. In the account of Baudisch, this derivative is Hamilton's indicator of the force of selection at age $a$. Baudisch writes that "because H† declines as age increases, Hamilton concluded that the force of selection must decline with age" [@baudisch2005; @hamilton1966]. Baudisch also writes that the indicators "imply that the force of selection drops to zero when reproduction ceases". @thm:popm-hamilton is the form of both statements in a Leslie model.

::: example ex:popm-force (A life table of twelve years)
Take $m = 12$ ages, with the fertilities $f = (0, 0, 0.5, 1, 1, 1, 0.8, 0.5, 0, 0, 0, 0)$ and the survival $s = (0.5, 0.7, 0.8, \dots, 0.8)$. These numbers are made up for this example. The root of @eq:popm-euler-lotka is $\lambda = 1.00604$. The elasticities of survival are

| Age $a$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 to 11 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $e_a$ | 0.2024 | 0.2024 | 0.1677 | 0.1123 | 0.0683 | 0.0333 | 0.0111 | 0 |

The first two are equal, since $f_2 = 0$. @fig:popm-force shows them with the elasticities of the fertilities. The function `SurvivalElasticity` of the examples computes @eq:popm-hamilton, and the test `TestHamilton` compares it with the elasticities of @thm:popm-sensitivity for 300 random Leslie matrices.
:::

::: figure fig:popm-force {fig=c23-popm-force width=0.75}
The elasticities $e_a$ of the survival $s_a$ (bars) and of the fertilities $f_a$ (dots) for the life table of @ex:popm-force. The elasticity of survival does not increase with age, and it is $0$ from the last fertile age 8 on.
:::

```go file=examples/C23/structured/leslie.go region=hamilton
// SurvivalElasticity returns e[a-1] = (1/T) sum_{i > a} l_i f_i lambda^{-i}, the elasticity
// of lambda to s_a for a = 1, ..., m-1, from the Euler-Lotka equation.
func SurvivalElasticity(f, s []float64) []float64 {
    lambda, _, _, gen := LeslieVectors(f, s)
    l := Survivorship(s, len(f))
    e := make([]float64, len(s))
    for a := range s {
        for i := a + 1; i < len(f); i++ {
            e[a] += l[i] * f[i] * math.Pow(lambda, -float64(i+1))
        }
        e[a] /= gen
    }
    return e
}
```

## The loggerhead turtles

Crouse, Crowder and Caswell built a model with seven stages from a life table of Frazer [@crousecrowdercaswell1987, Table 3, page 1415]. The stages are eggs and hatchlings, small juveniles of 1 to 7 years, large juveniles of 8 to 15 years, and subadults of 16 to 21 years. The last three are novice breeders of 22 years, first-year remigrants of 23 years, and mature breeders of 24 to 54 years. The values assume a population that declines by 3% each year. The yearly survival of the stages is $0.6747$, $0.7857$, $0.6758$, $0.7425$ and $0.8091$ for the last three, and the fertilities are 127, 4 and 80 eggs per year for the three breeding stages.

A stage of $d$ years with the yearly survival $p$ gives two entries: the probability $P$ to survive and stay, and the probability $G$ to survive and grow to the next stage [@crousecrowdercaswell1987, equations (1) and (2), page 1415]:
$$ P = p \, \frac{1 - p^{d-1}}{1 - p^d} , \qquad G = \frac{p^d (1 - p)}{1 - p^d} . $$ {#eq:popm-stage}

```go file=examples/C23/structured/turtle.go region=stage
// Stage returns the probability P to stay in a stage and the probability G to grow out of
// it, for the yearly survival p and the stage duration d in years, by equations (1) and (2)
// of Crouse, Crowder and Caswell (1987, page 1415).
func Stage(p float64, d int) (stay, grow float64) {
    pd := math.Pow(p, float64(d))
    stay = (1 - math.Pow(p, float64(d-1))) / (1 - pd) * p
    grow = pd * (1 - p) / (1 - pd)
    return stay, grow
}
```

The matrix of the paper [@crousecrowdercaswell1987, Table 4, page 1416] is
$$ A = \begin{pmatrix} 0 & 0 & 0 & 0 & 127 & 4 & 80 \\ 0.6747 & 0.7370 & 0 & 0 & 0 & 0 & 0 \\ 0 & 0.0486 & 0.6610 & 0 & 0 & 0 & 0 \\ 0 & 0 & 0.0147 & 0.6907 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0.0518 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 & 0.8091 & 0 & 0 \\ 0 & 0 & 0 & 0 & 0 & 0.8091 & 0.8089 \end{pmatrix} . $$ {#eq:popm-turtle}
Its graph has the cycle $1 \to 2 \to \dots \to 7 \to 1$ and a loop at stage 2, so $A$ is primitive. The paper gives $\lambda = 0.9450$ and $r = \ln \lambda = -0.0565$ [@crousecrowdercaswell1987, page 1416]. The program finds $\lambda = 0.94503$ and $r = -0.05654$.

::: example ex:popm-turtle (Where to protect the turtles)
The stable distribution has 21% eggs and hatchlings, 67% small juveniles, 11% large juveniles, and less than 1% in each of the other four stages. The reproductive values, with $v_1 = 1$, are $1$, $1.40$, $6.00$, $115.8$, $568.8$, $507.4$ and $587.7$. The elasticities of the entries that are not $0$ are

| Entry | $e_{ij}$ | Entry | $e_{ij}$ |
| --- | --- | --- | --- |
| $a_{21}$ | 0.0510 | $a_{54}$ | 0.0510 |
| $a_{22}$ | 0.1807 | $a_{65}$ | 0.0390 |
| $a_{32}$ | 0.0510 | $a_{76}$ | 0.0386 |
| $a_{33}$ | 0.1187 | $a_{77}$ | 0.2295 |
| $a_{43}$ | 0.0510 | $a_{15}$ | 0.0121 |
| $a_{44}$ | 0.1385 | $a_{16}$ | 0.0003 |
| | | $a_{17}$ | 0.0386 |

Their sum is 1, as in the paper [@crousecrowdercaswell1987, page 1417]. The four steps $a_{21}$, $a_{32}$, $a_{43}$ and $a_{54}$ have the same elasticity, since every line of descent passes each of them once. The survival of the eggs enters only through $a_{21}$, and its elasticity $0.0510$ is less than a quarter of that of $a_{77}$. The stays of the juveniles and of the mature breeders, $a_{22}$, $a_{33}$, $a_{44}$ and $a_{77}$, have the largest ones.

The effects of large changes agree with this. With the survival of eggs and hatchlings raised to 1, the program gives $\lambda = 0.96496$ and $r = -0.03567$, and the paper reports $r = -0.0357$ [@crousecrowdercaswell1987, page 1419]. The population still declines. Raise instead the yearly survival of the large juveniles from $0.6758$ in @eq:popm-stage, with $d = 8$:

| $p$ | $0.70$ | $0.75$ | $0.77$ | $0.80$ |
| --- | --- | --- | --- | --- |
| $\lambda$ | 0.9597 | 0.9902 | 1.0025 | 1.0208 |

The paper reports that a rise of the survival of stage 3 by 14%, from 67.6% to 77%, gives a stable population [@crousecrowdercaswell1987, page 1419]. At $p = 0.80$ the program gives $P = 0.7597$ and $G = 0.0403$, the values in Table 6 of the paper.
:::

The number $R_0$ of @eq:popm-r0, with the first row as births, is $0.3661$ for the turtles. So $R_0 < \lambda < 1$, as @thm:popm-r0 says for a matrix with $S \ne 0$.

::: check chk:popm-sensitivity
1. For a $2 \times 2$ Leslie matrix with $f = (f_1, f_2)$ and $s_1 > 0$, compute the four elasticities and check that their sum is 1.
2. Why do $a_{54}$, $a_{65}$ and $a_{76}$ of the turtles not have the same elasticity, although $a_{21}$ to $a_{54}$ do?
3. Show that $e_1 = (1 - f_1 / \lambda) / \bar T$ in @thm:popm-hamilton.
:::
