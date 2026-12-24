---
title: Computing
---

Give the program a plan $E$ and two indices $\alpha$ and $\beta$. It answers with the index of $\aleph_\alpha^{\aleph_\beta}$ in the model $M[G]$ of @thm:east-easton. If the plan breaks a law, the program refuses it and names the fault. For this we need a rule for all powers $\kappa^\lambda$, not only for $2^\lambda$. SCH gives such a rule, and it needs only the values of $2^\lambda$.

::: proposition prop:east-powers (All powers under SCH)
Let SCH be true, and let $\kappa$ and $\lambda$ be infinite cardinals.

1. If $\kappa \le 2^\lambda$, then $\kappa^\lambda = 2^\lambda$.
2. If $2^\lambda < \kappa$ and $\lambda < \operatorname{cf}(\kappa)$, then $\kappa^\lambda = \kappa$.
3. If $2^\lambda < \kappa$ and $\operatorname{cf}(\kappa) \le \lambda$, then $\kappa^\lambda = \kappa^+$.
4. Let $\kappa$ be singular and $\rho = 2^{<\kappa}$. If $2^\mu = \rho$ for some $\mu < \kappa$, then $2^\kappa = \rho$. If not, then $2^\kappa = \rho^+$.
:::

::: proof
*Part 1.* $2^\lambda \le \kappa^\lambda \le (2^\lambda)^\lambda = 2^\lambda$.

*Parts 2 and 3.* We fix $\lambda$ and use induction on $\kappa > 2^\lambda$. First let $\kappa = \nu^+$. Then $\nu \ge 2^\lambda$, and by part 1 or by induction $\nu^\lambda \le \nu^+ = \kappa$. Hausdorff's formula (@thm:cof-hausdorff) gives $\kappa^\lambda = \kappa \cdot \nu^\lambda = \kappa$. This is part 2, since $\kappa$ is regular and $\lambda < \kappa$.

Now let $\kappa$ be a limit cardinal. For each cardinal $\nu < \kappa$ we have $\nu^\lambda < \kappa$, by part 1 or by induction. If $\lambda < \operatorname{cf}(\kappa)$, then each function from $\lambda$ to $\kappa$ is bounded. So $\kappa^\lambda$ is at most the sum of $|\alpha|^\lambda$ over all $\alpha < \kappa$, and this is at most $\kappa \cdot \kappa = \kappa$.

Let $\theta = \operatorname{cf}(\kappa) \le \lambda$. Then $\kappa$ is singular. Let $\kappa$ be the supremum of infinite cardinals $\kappa_i < \kappa$ for $i < \theta$. By König's theorem (@thm:cof-konig) we have $\kappa = \sum_{i < \theta} \kappa_i < \prod_{i < \theta} \kappa_i^+$. The cardinals $\nu_i = \kappa_i^+$ are below $\kappa$, and so are the powers $\nu_i^\lambda$. So
$$ \kappa^\lambda \le \Bigl( \prod_{i < \theta} \nu_i \Bigr)^\lambda = \prod_{i < \theta} \nu_i^\lambda \le \kappa^\theta \le \kappa^\lambda . $$
Hence $\kappa^\lambda = \kappa^\theta$. We have $2^\theta \le 2^\lambda < \kappa$, and SCH gives $\kappa^\theta = \kappa^+$.

*Part 4.* Let $\theta = \operatorname{cf}(\kappa)$. By @eq:east-singular-power we have $2^\kappa = \rho^\theta$. In the first case take $\mu < \kappa$ with $\mu \ge \theta$ and $2^\mu = \rho$. Then $\rho^\theta = 2^{\mu \cdot \theta} = \rho$. In the second case $\operatorname{cf}(\rho) = \theta$ and $2^\theta < \rho$. Part 3 for $\rho$ gives $\rho^\theta = \rho^+$.
:::

So under SCH the function $\kappa \mapsto 2^\kappa$ on the regular cardinals determines all powers. Part 4 agrees with @prop:east-singular, and it shows that the rule there needs only SCH.

## The calculator

The program works with indices and not with cardinals. It takes ordinals $\alpha < \omega_\omega$ of the form
$$ \alpha = \omega_k \cdot c_{k + 1} + \dots + \omega_1 \cdot c_2 + \omega \cdot c_1 + c_0 $$ {#eq:east-index}
with natural numbers $c_i$. It keeps the list $(c_0, c_1, \dots, c_{k + 1})$. Two such ordinals are compared at the last place where the lists differ. If $c_0 > 0$, then $\aleph_\alpha$ is a successor cardinal and regular. If $c_0 = 0$ and $\alpha > 0$, then the last term decides the cofinality: $\operatorname{cf}(\alpha) = \omega_j$ for the least $j$ with $c_{j + 1} > 0$. For example, $\operatorname{cf}(\aleph_{\omega_2 + \omega_1}) = \aleph_1$.

A table for $E$ is a list of rules with increasing starts. There are two kinds of rules.

- "$2^{\aleph_\alpha} = \aleph_\gamma$" gives one value.
- "$2^{\aleph_\alpha} = \aleph_{\alpha + k}$ from $\aleph_\delta$ on" gives the values at all regular cardinals up to the start of the next rule.

So $E(\aleph_0) = \aleph_3$, $E(\aleph_1) = \aleph_5$ is a table with two rules of the first kind. The plan $\aleph_n \mapsto \aleph_{n + 2}$ is one rule of the second kind.

::: algorithm alg:east-calculator (A calculator for powers of alephs)
Input: a table for $E$, and indices $\alpha$ and $\beta$ of the form @eq:east-index. Output: the index $\gamma$ with $\aleph_\alpha^{\aleph_\beta} = \aleph_\gamma$ in $M[G]$, or a rule of the table that breaks a law.

1. For each rule of the table: if its first value is less than an earlier value, or its cofinality is not greater than the cardinal at which it stands, then refuse the table and name the rule.
2. Find $\pi$ with $2^{\aleph_\beta} = \aleph_\pi$.
   1. If $\aleph_\beta$ is regular, then $\aleph_\pi$ is the value in the table, or the least cardinal that part 3 of @thm:east-easton allows.
   2. If $\aleph_\beta$ is singular, find $\sigma$ such that $\aleph_\sigma$ is the supremum of the $2^{\aleph_\delta}$ with $\delta < \beta$. If $\operatorname{cf}(\aleph_\sigma) > \aleph_\beta$, then $\pi = \sigma$. If not, then $\pi = \sigma + 1$.
3. If $\alpha \le \pi$, answer $\pi$.
4. If $\aleph_\beta < \operatorname{cf}(\aleph_\alpha)$, answer $\alpha$. If not, answer $\alpha + 1$.
:::

Step 1 is enough for all cardinals of the domain. In a rule of the second kind the first value is a successor cardinal, and so are the later ones, so the law of cofinality holds for them too. Step 2 is @thm:east-easton for regular $\aleph_\beta$ and @prop:east-singular for singular ones. Steps 3 and 4 are the first three parts of @prop:east-powers. We may use them, because SCH is true in $M[G]$ by @prop:east-sch-models.

::: figure fig:east-calculator {fig=f9-east-calculator width=0.95}
The decisions of the calculator for $\aleph_\alpha^{\aleph_\beta}$. The upper questions find $\pi$ with $2^{\aleph_\beta} = \aleph_\pi$. The lower questions compare $\aleph_\alpha$ with it. The marked path is the computation of $\aleph_\omega^{\aleph_1}$ in the model with $2^{\aleph_0} = \aleph_3$ and $2^{\aleph_1} = \aleph_5$.
:::

The test of the laws is a loop over the rules.

```go file=examples/F9/easton/calculator.go region=laws
for i, r := range t {
    first, value := r.From, r.Value
    if !first.Regular() && r.Shift > 0 {
        first = first.Plus(1)
    }
    if r.Shift > 0 {
        value = first.Plus(r.Shift)
    }
    if !first.Regular() || i > 0 && !t[i-1].From.Less(r.From) {
        return fmt.Errorf("rule %d: the start is not regular, or the starts do not increase", i)
    }
    if value.Cof().Cmp(first) <= 0 {
        return fmt.Errorf("rule %d: cf(aleph_%v) is not greater than aleph_%v", i, value, first)
    }
    if i > 0 && value.Less(t[:i].sup(first)) {
        return fmt.Errorf("rule %d: aleph_%v is less than an earlier value", i, value)
    }
}
```

For the plan $E(\aleph_0) = \aleph_\omega$ it answers "rule 0: cf(aleph_w) is not greater than aleph_0". Here is step 2, with $a$ in place of $\beta$. The function `below` finds the supremum.

```go file=examples/F9/easton/calculator.go region=two
if a.Regular() {
    return t.regular(a)
}
s := t.below(a) // aleph_s is the supremum of 2^aleph_b for b < a
if a.Less(s.Cof()) {
    return s
}
return s.Plus(1)
```

Steps 3 and 4 are one `switch`.

```go file=examples/F9/easton/calculator.go region=power
p := t.Two(b)
switch {
case a.Cmp(p) <= 0: // aleph_a <= 2^aleph_b
    return p
case b.Less(a.Cof()): // aleph_b < cf(aleph_a)
    return a
default:
    return a.Plus(1)
}
```

::: example ex:east-table (Powers in five models)
The rows are Easton functions over a model of GCH, and the columns are cardinals $\kappa$. The program finds $2^\kappa$.

| Easton function | $\aleph_0$ | $\aleph_1$ | $\aleph_3$ | $\aleph_\omega$ | $\aleph_{\omega + 1}$ |
|---|---|---|---|---|---|
| none (GCH) | $\aleph_1$ | $\aleph_2$ | $\aleph_4$ | $\aleph_{\omega + 1}$ | $\aleph_{\omega + 2}$ |
| $\aleph_0 \mapsto \aleph_3$, $\aleph_1 \mapsto \aleph_5$ | $\aleph_3$ | $\aleph_5$ | $\aleph_5$ | $\aleph_{\omega + 1}$ | $\aleph_{\omega + 2}$ |
| $\aleph_\alpha \mapsto \aleph_{\alpha + 2}$ | $\aleph_2$ | $\aleph_3$ | $\aleph_5$ | $\aleph_{\omega + 1}$ | $\aleph_{\omega + 3}$ |
| $\aleph_n \mapsto \aleph_{\omega + 1}$ | $\aleph_{\omega + 1}$ | $\aleph_{\omega + 1}$ | $\aleph_{\omega + 1}$ | $\aleph_{\omega + 1}$ | $\aleph_{\omega + 2}$ |
| $\aleph_0 \mapsto \aleph_{\omega_1}$ | $\aleph_{\omega_1}$ | $\aleph_{\omega_1 + 1}$ | $\aleph_{\omega_1 + 1}$ | $\aleph_{\omega_1 + 1}$ | $\aleph_{\omega_1 + 1}$ |

In the model of the second row the program also finds these powers with other bases:
$$ \aleph_2^{\aleph_0} = \aleph_3, \quad \aleph_4^{\aleph_0} = \aleph_4, \quad \aleph_4^{\aleph_1} = \aleph_5, \quad \aleph_\omega^{\aleph_0} = \aleph_\omega^{\aleph_1} = \aleph_{\omega + 1}, \quad \aleph_{\omega_1}^{\aleph_0} = \aleph_{\omega_1}, \quad \aleph_{\omega_1}^{\aleph_1} = \aleph_{\omega_1 + 1} . $$
The first and the third value agree with @ex:east-powers. For $\aleph_{\omega_1}$ the exponent decides. A function from $\omega$ to $\omega_{\omega_1}$ is bounded, and a function from $\omega_1$ need not be.
:::

The tests of the program check more than these values. For eleven tables and many pairs of indices they check the two laws, $\kappa^\kappa = 2^\kappa$, $\kappa^{\operatorname{cf}(\kappa)} > \kappa$, $(\kappa^\lambda)^\lambda = \kappa^\lambda$ and Hausdorff's formula. A second program lists all lists of four indices from 1 to 6 that satisfy the two laws. It finds 90 of them, and in @exr:east-count-lists you find the same number by hand.

The program answers for the models of Easton. It cannot answer for every model of ZFC, since SCH can fail. Then the values at the regular cardinals do not determine the power of $\aleph_\omega$, and no table of this kind is enough.

::: check chk:east-computing
1. Follow the steps for $\aleph_3^{\aleph_\omega}$ in the model with $\aleph_n \mapsto \aleph_{\omega + 1}$.
2. Find the cofinality of $\aleph_{\omega_1 \cdot 2 + \omega}$ and of $\aleph_{\omega_3}$.
3. The table has the rules $2^{\aleph_\alpha} = \aleph_{\alpha + 3}$ from $\aleph_0$ on, and $2^{\aleph_4} = \aleph_5$. Which law does it break?
4. In GCH, for which $\alpha \le \omega$ is $\aleph_\alpha^{\aleph_0} \ne \aleph_\alpha$?
:::
