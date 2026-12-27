---
title: Inequalities
---

Inequalities fill the proofs of analysis. Most of their steps add hypotheses, multiply by a positive number, or note that a square is not negative. This section gives `linarith` for linear inequalities and proves the theorem behind it. Then it gives `nlinarith`, `positivity` and `gcongr` for the steps that are not linear.

## linarith

The tactic `linarith` proves a goal that follows from the hypotheses by adding them with nonnegative coefficients. Here is a system without a solution: $x \ge 1$, $y \ge 1$ and $x + y \le 1$.

```lean
example (x y : ℝ) (h1 : 1 ≤ x) (h2 : 1 ≤ y) (h3 : x + y ≤ 1) : False := by linarith
```

The three half-planes of @fig:auto-linarith-certificate have no common point. The sum of the three inequalities shows it in one line. Write them as $1 - x \le 0$, $1 - y \le 0$ and $x + y - 1 \le 0$, and add: the variables cancel, and the sum is $1 \le 0$, which is false. The option `trace.linarith` shows that `linarith` found exactly this. Here are the first and the last lines of its long trace:

```text
[linarith] after preprocessing, linarith has 3 facts:
  [1 - x ≤ 0, 1 - y ≤ 0, x + y - 1 ≤ 0]
...
    [linarith] found a contradiction: [(0, 1), (1, 1), (2, 1), (3, 1)]
  [linarith] ✅️  Building final expression
    [linarith]
          -1 + (1 - x) + (1 - y) + (x + y - 1)
        should be both 0 and negative
```

The fact with number 0 is $-1 < 0$, which `linarith` adds to every problem. The facts 1, 2 and 3 are the hypotheses, and each gets the coefficient 1. The sum $-1 + (1 - x) + (1 - y) + (x + y - 1)$ is $0$ by `ring`, but it is also negative, since it is a sum of one negative term and three terms that are at most $0$. This gives `False`.

::: figure fig:auto-linarith-certificate {fig=f4-auto-linarith-certificate width=0.8}
The half-planes $x \ge 1$, $y \ge 1$ and $x + y \le 1$. The first two meet in the shaded quarter-plane, which lies above the line $x + y = 2$, so it misses the third half-plane. The sum of the three inequalities with the coefficients $1, 1, 1$ is the false inequality $1 \le 0$.
:::

To prove a goal $t \le c$, `linarith` adds its negation $t > c$ to the hypotheses and looks for a contradiction in the same way. The coefficients are the important output of the search.

::: definition def:auto-certificate (Certificate) {lean="none: a notion about the output of a search, used in many forms"}
A **certificate** for a statement is data that a program finds, from which a proof of the statement can be checked quickly, without the search. For a system of linear inequalities without a solution, a certificate is a list of nonnegative coefficients, one for each inequality. The sum of the inequalities with these coefficients must be a false inequality between numbers.
:::

The search for a certificate can be long and complicated, but the check is one call of `ring` and the addition of inequalities. So `linarith` does not need to be correct; only the check must be, and the kernel does the check. Mathlib calls the search an oracle. At the pin, the default oracle uses the simplex method, and `linarith (oracle := .fourierMotzkin)` uses the method below.

## The lemma of Farkas

Why does a certificate exist whenever the system has no solution? For linear inequalities over an ordered field, such as `ℚ` or `ℝ`, this is a theorem. Write each inequality as $a \cdot x \le b$ or $a \cdot x < b$, where $a \in K^n$, $b \in K$, and $a \cdot x$ is the sum of $a_j x_j$.

::: theorem thm:auto-farkas (Farkas)
Let $K$ be an ordered field, and let $a_i \cdot x \le b_i$ for $i \in I$ and $a_i \cdot x < b_i$ for $i \in J$ be a finite system of linear inequalities in $x \in K^n$. The system has no solution if and only if there are $\lambda_i \ge 0$ for $i \in I \cup J$ with $\sum_i \lambda_i a_i = 0$ and either $\sum_i \lambda_i b_i < 0$, or $\sum_i \lambda_i b_i = 0$ and $\lambda_i > 0$ for some $i \in J$.
:::

::: lean thm:auto-farkas
:::

The coefficients $\lambda_i$ are the certificate: the combination reads $0 \le c$ with $c < 0$, or $0 < 0$. The name of the **Farkas lemma** comes from Julius Farkas, who proved a form of it in 1902 [@farkas1902]. The proof below uses the elimination of one variable at a time, which Fourier described in 1826 [@fourier1826] and Motzkin studied again in 1936 [@motzkin1936].

Elimination of $x_n$ works as follows. Each inequality with a positive coefficient of $x_n$ gives an upper bound on $x_n$, and each with a negative coefficient gives a lower bound. For each pair of an upper and a lower bound, multiply the two inequalities by positive numbers so that the coefficients of $x_n$ become opposite, and add. The new inequality does not contain $x_n$. It says that the lower bound is at most the upper bound. Keep also the inequalities that do not contain $x_n$. @fig:auto-fourier-motzkin shows the step for $n = 2$: the new system describes the shadow of the old set on the axis of $x_1$.

::: figure fig:auto-fourier-motzkin {fig=f4-auto-fourier-motzkin width=1.0}
The elimination of $y$ from four inequalities. Left: the set of solutions in the plane, with two upper bounds on $y$ (in colour) and two lower bounds. Right: each pair of an upper and a lower bound gives one inequality without $y$, and these four describe the projection of the set on the $x$-axis.
:::

::: proof
If the coefficients exist, there is no solution: for a solution $x$, multiply each inequality by $\lambda_i \ge 0$ and add. The left side is $(\sum_i \lambda_i a_i) \cdot x = 0$, so $0 \le \sum_i \lambda_i b_i$, and $0 < \sum_i \lambda_i b_i$ when some $\lambda_i > 0$ belongs to a strict inequality. Both cases contradict the choice of the $\lambda_i$.

For the converse we use induction on $n$, and we prove a little more. Each inequality of the systems below is a combination with nonnegative coefficients of the inequalities of the first system. It is strict exactly when a strict inequality has a positive coefficient in it.

If $n = 0$, each inequality reads $0 \le b_i$ or $0 < b_i$. The system has no solution, so one of them is false: $b_i < 0$, or $i \in J$ and $b_i \le 0$. Take $\lambda_i = 1$ and all other coefficients $0$.

Let $n \ge 1$. Split the system into the set $P$ of inequalities with $a_{i,n} > 0$, the set $N$ with $a_{i,n} < 0$, and the set $Z$ with $a_{i,n} = 0$. For $p \in P$ and $q \in N$, the inequality $(-a_{q,n})$ times $p$ plus $a_{p,n}$ times $q$ has coefficient $0$ at $x_n$; it is strict when $p$ or $q$ is strict. Let $S'$ be the system of these inequalities for all pairs, together with $Z$. It has the variables $x_1, \dots, x_{n-1}$ only.

We show that $S'$ has no solution. Suppose that $y = (x_1, \dots, x_{n-1})$ satisfies $S'$. Each $p \in P$ gives an upper bound $x_n \le u_p$ or $x_n < u_p$, where $u_p$ is computed from $y$. Each $q \in N$ gives a lower bound $\ell_q \le x_n$ or $\ell_q < x_n$. The inequality of $S'$ for the pair $(p, q)$ says that $\ell_q \le u_p$, and $\ell_q < u_p$ when $p$ or $q$ is strict. If $P$ and $N$ are both nonempty, let $\ell$ be the largest $\ell_q$ and $u$ the smallest $u_p$. Then $\ell \le u$. If $\ell < u$, take $x_n = (\ell + u)/2$, which exists since $K$ is a field. If $\ell = u$, then no bound that attains this value is strict, and $x_n = \ell$ works. If $N$ is empty, take $x_n = u - 1$, and if $P$ is empty, take $x_n = \ell + 1$ (or $0$, if both are empty). In each case $(y, x_n)$ satisfies the first system, a contradiction.

By induction, $S'$ has coefficients $\mu_k \ge 0$ with the property of the theorem. Each inequality $k$ of $S'$ is a combination of the first system with coefficients $c_{k,i} \ge 0$. Let $\lambda_i = \sum_k \mu_k c_{k,i} \ge 0$. The combination with the $\lambda_i$ is the combination of $S'$ with the $\mu_k$. Its coefficients at $x_1, \dots, x_{n-1}$ are $0$ by the choice of the $\mu_k$, and at $x_n$ since each inequality of $S'$ has coefficient $0$ there. Its right side is the same. If it is $0$, some strict inequality $k$ of $S'$ has $\mu_k > 0$, and that inequality has a positive coefficient at some strict inequality $i$ of the first system, so $\lambda_i > 0$.
:::

The proof is an algorithm. It also shows why `linarith` is complete over ordered fields: if the hypotheses and the negated goal have no common solution, a certificate exists, and the oracle finds one. Over `ℤ` and `ℕ` this fails. The system $0 < 2x$ and $2x < 2$ has the rational solution $x = 1/2$ but no integer solution, so `linarith` fails on it. `omega` of Section 7.2 proves it.

::: algorithm alg:auto-fourier-motzkin (Elimination of Fourier and Motzkin, with a certificate)
1. given $m$ inequalities in $n$ variables; give inequality $i$ the coefficient vector $e_i$
2. for $j \leftarrow 1$ to $n$
3. | split the inequalities by the sign of the coefficient of $x_j$ into $P$, $N$ and $Z$
4. | replace the system by $Z$ and, for each $p \in P$ and $q \in N$, the sum $(-a_{q,j})\,p + a_{p,j}\,q$, with the same sum of coefficient vectors
5. for each inequality of the form $0 \le b$ with $b < 0$, or $0 < b$ with $b \le 0$
6. | return its coefficient vector: the system has no solution
7. return "a solution exists"
:::

The program `examples/F4/fm` implements this over the exact rationals `big.Rat`, together with the choice of $x_n$ from the proof, which gives a solution when there is one. Its function `Check` tests a certificate and does not trust the code that found it:

```go file=examples/F4/fm/fm.go region=check
// Check tests a certificate without trusting the code that found it: the
// multipliers are nonnegative, the combination of the left sides is zero,
// and the combination of the right sides is negative, or zero with a
// strict inequality in the combination.
func Check(sys []Ineq, n int, cert []*big.Rat) bool {
    if len(cert) != len(sys) {
        return false
    }
    sum := make([]*big.Rat, n)
    for k := range sum {
        sum[k] = rat(0)
    }
    b, strict := rat(0), false
    for i, q := range sys {
        if cert[i].Sign() < 0 {
            return false
        }
        for k := range n {
            sum[k].Add(sum[k], new(big.Rat).Mul(cert[i], q.A[k]))
        }
        b.Add(b, new(big.Rat).Mul(cert[i], q.B))
        strict = strict || q.Strict && cert[i].Sign() > 0
    }
    for k := range n {
        if sum[k].Sign() != 0 {
            return false
        }
    }
    return b.Sign() < 0 || b.Sign() == 0 && strict
}
```

On the system of @fig:auto-linarith-certificate the program returns the coefficients $(1, 1, 1)$, as `linarith` did. With $x + y \le 3$ in place of $x + y \le 1$, it returns the solution $(5/4, 3/2)$. The test runs 2000 random systems with up to three variables and five inequalities; 510 have no solution, and each answer passed `Check`.

Elimination has a cost. With $m/2$ upper and $m/2$ lower bounds, one step gives $m^2/4$ inequalities, and the next step squares again. In a test with three variables, 16 inequalities became 64, then 477, then 40 901. This growth is the reason that Mathlib uses the simplex method by default, which is the method of linear programming.

## nlinarith

Many inequalities need a product of hypotheses. From $0 \le a \le b$ follows $a^2 \le b^2$, but `linarith` sees $a^2$ and $b^2$ as atoms and fails:

```text
example (a b : ℝ) (ha : 0 ≤ a) (hab : a ≤ b) : a ^ 2 ≤ b ^ 2 := by linarith
error: linarith failed to find a contradiction
a b : ℝ
ha : 0 ≤ a
hab : a ≤ b
a✝ : b ^ 2 < a ^ 2
⊢ False
failed
```

The tactic `nlinarith` first multiplies the hypotheses in pairs and adds the products to the list. Here $(b - a) \cdot a \ge 0$ and $(b - a)(b - a) \ge 0$ give, with the negated goal, a linear certificate in the atoms $a^2$, $ab$ and $b^2$. Often you must give the right product as a hint:

```lean
example (a b : ℝ) (ha : 0 ≤ a) (hab : a ≤ b) : a ^ 2 ≤ b ^ 2 := by nlinarith
example (a b : ℝ) : 2 * a * b ≤ a ^ 2 + b ^ 2 := by nlinarith [sq_nonneg (a - b)]
```

Without the hint `sq_nonneg (a - b)`, the second goal fails, since there are no hypotheses to multiply. With it, the goal is linear in the atoms: $(a - b)^2 \ge 0$ is $a^2 - 2ab + b^2 \ge 0$.

## positivity

The tactic `positivity` proves goals of the form `0 < e`, `0 ≤ e` and `e ≠ 0`. It walks the syntax tree of $e$ from the leaves up, as in @fig:auto-positivity-tree, and gives each node a sign from the signs of its children. For example, a square is $\ge 0$, an exponential is $> 0$, a sum of a positive and a nonnegative term is $> 0$, and so on.

::: figure fig:auto-positivity-tree {fig=f4-auto-positivity-tree width=0.9}
The tree of $x^2 + |x| + e^y + 1$, with the sign that `positivity` gives each node. The leaves are a variable (no sign), and the constant $1 > 0$. The square, the absolute value and the exponential get a sign from their form. Each sum gets the stronger sign of its terms when the other term is $\ge 0$.
:::

```lean
example (x y : ℝ) : 0 < x ^ 2 + |x| + Real.exp y + 1 := by positivity
example (x : ℝ) (hx : 0 < x) : 0 < x ^ 2 + x / 3 + Real.sqrt x := by positivity
```

A variable gets a sign only from a hypothesis such as `hx`. `positivity` does no arithmetic: on `0 < x - 1 + 2` it fails, since `x - 1` has no sign. (Here the goal is false for $x = -2$, but `positivity` also fails on true goals of this kind, such as `0 < x - 1 + 2` with the hypothesis `0 < x`.) On `0 < x ^ 2` it fails with the honest message `failed to prove strict positivity, but it would be possible to prove nonnegativity if desired`. With a hypothesis `x ≠ 0` it succeeds.

## gcongr

To compare two expressions of the same shape, compare the parts where they differ. The tactic `gcongr` does this: it matches the two sides, and leaves as goals the comparisons of the parts that differ, plus the side conditions such as the sign of a factor. It closes these goals from the hypotheses when it can.

```lean
example (a b c : ℝ) (h : a ≤ b) (hc : 0 ≤ c) : a * c ≤ b * c := by gcongr
example (a b : ℝ) (h : a ≤ b) : Real.exp a + 1 ≤ Real.exp b + 1 := by gcongr
example (x : ℝ) (hx : 0 < x) (h1 : x < 1) : x ^ 2 < 1 := by
  calc x ^ 2 < 1 ^ 2 := by gcongr
    _ = 1 := one_pow 2
```

Without `hc`, the first example leaves the goal `0 ≤ c`, which `gcongr` cannot prove. This is right, since $a \le b$ does not give $ac \le bc$ for negative $c$. The tactic `bound` combines `gcongr`, `positivity` and a search with `aesop` from Section 7.5; it proves, for example, $x^n \le y^n$ from $0 \le x \le y$.

::: check chk:auto-inequalities
1. Find a certificate by hand for $x \le 2$, $y \le 3$, $x + y \ge 6$.
2. Over `ℝ`, `linarith` proves `x ≤ 8 / 7` from $x + 2y \le 4$ and $3x - y \le 2$, but not `x ≤ 1`. Why can no certificate exist for `x ≤ 1`? Give the point that shows it.
3. Why does `positivity` fail on `0 < x ^ 2` but succeed on `0 < x ^ 2 + 1`?
:::
