---
title: Quasisymmetric functions
---

We work with the series in the variables $x_1, x_2, \dots$ with integer coefficients, as in @sec:symf-ring. A symmetric function gives the same coefficient to $x_1^2 x_2$ and to $x_1 x_2^2$. The series of this chapter must give equal coefficients to a smaller family of monomials. For example, $x_1^2 x_2$, $x_1^2 x_3$ and $x_2^2 x_5$ must have one coefficient, since the smaller index carries the square in each of them.

## Compositions and monomials

A composition $\alpha = (\alpha_1, \dots, \alpha_k)$ of $n$ is a sequence of positive integers with the sum $n$ (@def:smb-composition). We write $\alpha \vDash n$, $\lvert \alpha \rvert = n$ and $\ell(\alpha) = k$. The empty composition $\varnothing$ is the one composition of $0$. Each monomial of positive degree has exactly one form $x_{i_1}^{\alpha_1} \cdots x_{i_k}^{\alpha_k}$ with $i_1 < \dots < i_k$ and all $\alpha_j \ge 1$. We call $\alpha$ its composition: the exponents, read in the order of the indices.

::: definition def:qsym-ring (Quasisymmetric function) {lean="none: Mathlib has no quasisymmetric functions"}
A **quasisymmetric function** is a series $f$ of bounded degree in $x_1, x_2, \dots$ with integer coefficients that has the following property. For each composition $\alpha$, all monomials with the composition $\alpha$ have the same coefficient in $f$. The quasisymmetric functions form the set $\operatorname{QSym}$. Let $\operatorname{QSym}^n$ be the set of those that are homogeneous of degree $n$, together with $0$. For $\alpha = (\alpha_1, \dots, \alpha_k)$, the **monomial quasisymmetric function** is

$$ M_\alpha = \sum_{i_1 < i_2 < \dots < i_k} x_{i_1}^{\alpha_1} x_{i_2}^{\alpha_2} \cdots x_{i_k}^{\alpha_k} , $$ {#eq:qsym-monomial}

and $M_\varnothing = 1$.
:::

So $M_{21} = x_1^2 x_2 + x_1^2 x_3 + x_2^2 x_3 + \cdots$. It is quasisymmetric, but it is not symmetric: the monomial $x_1 x_2^2$ has the coefficient $0$ in $M_{21}$.

Each symmetric function is quasisymmetric. Indeed, a symmetric $f$ gives one coefficient to all rearrangements of an exponent, and the monomials with one composition are rearrangements of each other. The monomial symmetric function $m_\lambda$ is the sum of the monomials whose exponents, sorted, give $\lambda$. Group them by their composition, and you get

$$ m_\lambda = \sum_{\alpha} M_\alpha , $$ {#eq:qsym-m-in-M}

over the distinct rearrangements $\alpha$ of the parts of $\lambda$. For example, $m_{21} = M_{21} + M_{12}$ and $m_{211} = M_{211} + M_{121} + M_{112}$. So $\Lambda \subseteq \operatorname{QSym}$.

## Compositions as sets

For $\alpha \vDash n$ let $D(\alpha) = \{\alpha_1, \alpha_1 + \alpha_2, \dots, \alpha_1 + \dots + \alpha_{k-1}\}$ be the set of its partial sums below $n$. For $n \ge 1$ the map $\alpha \mapsto D(\alpha)$ is a bijection from the compositions of $n$ to the subsets of $\{1, \dots, n - 1\}$. Its inverse cuts the row $1, 2, \dots, n$ after each element of the subset and counts the lengths of the pieces. So there are $2^{n-1}$ compositions of $n \ge 1$. @fig:qsym-compositions shows the case $n = 4$.

We say that $\beta$ **refines** $\alpha$ if $D(\alpha) \subseteq D(\beta)$. Then $\beta$ comes from $\alpha$ by cutting parts into smaller parts. For example, $(1, 2, 1)$ refines $(3, 1)$, since $\{3\} \subseteq \{1, 3\}$.

::: figure fig:qsym-compositions {fig=d6-qsym-compositions width=0.97}
Left (a): the subsets of $\{1, 2, 3\}$, ordered by inclusion, with the empty set at the bottom. Right (b): the compositions of $4$ at the same places. A line goes up from $\alpha$ to $\beta$ when $\beta$ cuts one part of $\alpha$ into two.
:::

::: definition def:qsym-fundamental (Fundamental quasisymmetric function) {lean="none: Mathlib has no quasisymmetric functions"}
Let $n \ge 0$ and $D \subseteq \{1, \dots, n - 1\}$. The **fundamental quasisymmetric function** is

$$ F_{n,D} = \sum x_{i_1} x_{i_2} \cdots x_{i_n} , $$ {#eq:qsym-fundamental}

over the sequences $i_1 \le i_2 \le \dots \le i_n$ of positive integers with $i_j < i_{j+1}$ for each $j \in D$. For $\alpha \vDash n$ we write $F_\alpha = F_{n, D(\alpha)}$. For $n = 0$ the one empty sequence gives $F_\varnothing = F_{0, \varnothing} = 1$.
:::

Two cases are familiar. For $D = \varnothing$ the sequence only has to increase weakly, so $F_{n, \varnothing} = h_n$. For $D = \{1, \dots, n - 1\}$ it has to increase strictly, so $F_{n, \{1, \dots, n-1\}} = e_n$. In degree $3$,

$$ F_{21} = F_{3, \{2\}} = M_{21} + M_{111} , \qquad F_{12} = F_{3, \{1\}} = M_{12} + M_{111} . $$

::: proposition prop:qsym-bases (Two bases) {lean="none: Mathlib has no quasisymmetric functions"}
Let $n \ge 0$.

1. The $M_\alpha$ with $\alpha \vDash n$ are a $\mathbb{Z}$-basis of $\operatorname{QSym}^n$. Each $f \in \operatorname{QSym}$ is the finite sum of its homogeneous parts, and each part lies in $\operatorname{QSym}$.
2. For $\alpha \vDash n$, $F_\alpha = \sum_\beta M_\beta$ over the $\beta \vDash n$ that refine $\alpha$.
3. For $\alpha \vDash n$, $M_\alpha = \sum_\beta (-1)^{\ell(\beta) - \ell(\alpha)} F_\beta$ over the $\beta \vDash n$ that refine $\alpha$.
4. The $F_\alpha$ with $\alpha \vDash n$ are a $\mathbb{Z}$-basis of $\operatorname{QSym}^n$.

So $\operatorname{QSym}^n$ is free of rank $2^{n-1}$ for $n \ge 1$, and of rank $1$ for $n = 0$.
:::

::: proof
1. Let $f \in \operatorname{QSym}^n$, and let $c_\alpha$ be the common coefficient of the monomials with the composition $\alpha$. Each monomial of degree $n$ has a composition of $n$, so $f = \sum_{\alpha \vDash n} c_\alpha M_\alpha$. No monomial occurs in two of the $M_\alpha$, so the coefficients $c_\alpha$ are unique. The condition of @def:qsym-ring speaks about one monomial at a time, and all monomials with the composition $\alpha$ have the degree $\lvert \alpha \rvert$. So each homogeneous part of a quasisymmetric $f$ is quasisymmetric. There are finitely many parts, since $f$ has bounded degree.
2. Let $D = D(\alpha)$. A sequence $i_1 \le \dots \le i_n$ gives the monomial $x_{i_1} \cdots x_{i_n}$. Let its composition be $\beta$. The equal indices stand together in the sequence, in blocks of the lengths $\beta_1, \beta_2, \dots$. So $i_j < i_{j+1}$ holds exactly for $j \in D(\beta)$. Conversely, each monomial of degree $n$ comes from exactly one weakly increasing sequence: list its indices in order, each as often as its exponent. So the monomial has the coefficient $1$ in $F_{n,D}$ if $D \subseteq D(\beta)$, and $0$ otherwise. This is the claim.
3. Write $A = D(\alpha)$. For sets $A \subseteq C$ the sum $\sum_{A \subseteq B \subseteq C} (-1)^{\lvert B \rvert - \lvert A \rvert}$ is $1$ if $A = C$ and $0$ otherwise, by the binomial theorem for $(1 - 1)^{\lvert C \setminus A \rvert}$. Note $\ell(\beta) - \ell(\alpha) = \lvert D(\beta) \rvert - \lvert A \rvert$. By part 2,
$$ \sum_{D(\beta) \supseteq A} (-1)^{\ell(\beta) - \ell(\alpha)} F_\beta = \sum_{D(\gamma) \supseteq A} M_\gamma \sum_{A \subseteq D(\beta) \subseteq D(\gamma)} (-1)^{\lvert D(\beta) \rvert - \lvert A \rvert} = M_\alpha . $$
4. By part 3 the $F_\alpha$ span $\operatorname{QSym}^n$. They are as many as the $M_\alpha$. Order the compositions in any way that extends the inclusion of the sets $D(\alpha)$. Then part 2 relates the two families by a triangular matrix with $1$ on the diagonal. Such a matrix is invertible over $\mathbb{Z}$, so the $F_\alpha$ are a basis.
:::

For example, $M_{21} = F_{21} - F_{111}$, since the compositions that refine $(2, 1)$ are $(2, 1)$ and $(1, 1, 1)$.

## The product

The sum of two quasisymmetric functions is quasisymmetric. For the product we need a way to merge two compositions.

::: definition def:qsym-overlapping-shuffle (Overlapping shuffle) {lean="none: Mathlib has no quasisymmetric functions"}
Let $\alpha$ have $k$ parts and $\beta$ have $l$ parts, and let $m \ge 0$. An **overlapping shuffle** of $\alpha$ and $\beta$ with $m$ places is a pair of strictly increasing maps $\rho \colon \{1, \dots, k\} \to \{1, \dots, m\}$ and $\tau \colon \{1, \dots, l\} \to \{1, \dots, m\}$. Their images together must cover $\{1, \dots, m\}$. It gives the composition $\gamma(\rho, \tau)$ of $\lvert \alpha \rvert + \lvert \beta \rvert$ with $m$ parts

$$ \gamma_r = \sum_{\rho(i) = r} \alpha_i + \sum_{\tau(j) = r} \beta_j , \qquad r = 1, \dots, m . $$
:::

Each place $r$ receives at most one part of $\alpha$ and at most one part of $\beta$, and at least one part in all. So $\max(k, l) \le m \le k + l$. For $\alpha = (1)$ and $\beta = (2)$ there are three overlapping shuffles. With $m = 2$ the part $1$ goes first or second, which gives $(1, 2)$ and $(2, 1)$. With $m = 1$ both parts share the place, which gives $(3)$.

::: proposition prop:qsym-product (The product of monomial functions) {lean="none: Mathlib has no quasisymmetric functions"}
For all compositions $\alpha$ and $\beta$,

$$ M_\alpha M_\beta = \sum_{(\rho, \tau)} M_{\gamma(\rho, \tau)} , $$ {#eq:qsym-product}

over all overlapping shuffles $(\rho, \tau)$ of $\alpha$ and $\beta$ with any number of places. So $\operatorname{QSym}$ is a subring of the ring of series, and $\operatorname{QSym}^a \operatorname{QSym}^b \subseteq \operatorname{QSym}^{a+b}$.
:::

::: proof
Let $k = \ell(\alpha)$ and $l = \ell(\beta)$. The product $M_\alpha M_\beta$ is the sum of $x_{i_1}^{\alpha_1} \cdots x_{i_k}^{\alpha_k} \, x_{j_1}^{\beta_1} \cdots x_{j_l}^{\beta_l}$ over all pairs of sequences $i_1 < \dots < i_k$ and $j_1 < \dots < j_l$. We count how often a given monomial occurs.

Take such a pair. Let $s_1 < \dots < s_m$ be the elements of the set $\{i_1, \dots, i_k, j_1, \dots, j_l\}$. Define $\rho(a) = r$ if $i_a = s_r$, and $\tau(b) = r$ if $j_b = s_r$. Both maps increase strictly, and their images cover $\{1, \dots, m\}$. The product of the two terms is $x_{s_1}^{\gamma_1} \cdots x_{s_m}^{\gamma_m}$ with $\gamma = \gamma(\rho, \tau)$. Conversely, an overlapping shuffle $(\rho, \tau)$ and a sequence $s_1 < \dots < s_m$ give back the pair by $i_a = s_{\rho(a)}$ and $j_b = s_{\tau(b)}$. So the pairs of sequences correspond one to one to the triples of $\rho$, $\tau$ and $s$.

A monomial $x_{s_1}^{\gamma_1} \cdots x_{s_m}^{\gamma_m}$ with $s_1 < \dots < s_m$ determines $s$ and its composition $\gamma$. Hence its coefficient in $M_\alpha M_\beta$ is the number of overlapping shuffles $(\rho, \tau)$ with $\gamma(\rho, \tau) = \gamma$. This number depends only on $\gamma$, which proves @eq:qsym-product and shows that $M_\alpha M_\beta$ is quasisymmetric of degree $\lvert \alpha \rvert + \lvert \beta \rvert$.

Now let $f, g \in \operatorname{QSym}$. By part 1 of @prop:qsym-bases each is a $\mathbb{Z}$-linear combination of functions $M_\alpha$. The sum is finite, because there are finitely many compositions of each size up to the bound on the degree. The product is bilinear, so $fg$ is a finite combination of products $M_\alpha M_\beta$, and it is quasisymmetric. Also $1 = M_\varnothing$ lies in $\operatorname{QSym}$, and so does $-f$.
:::

For $\alpha = (1)$ and $\beta = (2)$ the three overlapping shuffles above give

$$ M_1 M_2 = M_{12} + M_{21} + M_3 . $$

On the left, $(x_1 + x_2 + \cdots)(x_1^2 + x_2^2 + \cdots)$ contains $x_1 x_2^2$, $x_2 x_1^2$ and $x_1^3$ once each, and these are the first terms of the three functions on the right. The package builds the overlapping shuffles by their first place. That place holds the first part of $\alpha$, the first part of $\beta$, or both.

```go file=examples/D6/quasi/quasi.go region=quasi-shuffle
add(a[0], quasiShuffles(a[1:], b))
add(b[0], quasiShuffles(a, b[1:]))
add(a[0]+b[0], quasiShuffles(a[1:], b[1:]))
```

::: check chk:qsym-ring
1. Write $m_{31}$ and $m_{22}$ in the basis $M_\alpha$.
2. Which compositions refine $(2, 2)$? Write $F_{22}$ in the basis $M_\alpha$.
3. List the overlapping shuffles of $(1)$ and $(1)$, and find $M_1 M_1$.
:::
