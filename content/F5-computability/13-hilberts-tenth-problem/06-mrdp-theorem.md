---
title: The MRDP theorem
---

All the pieces are in place. The first proof below follows the formulas of Chapter 9, the second follows the machines of Chapter 1.

## Proof from $\Sigma_1$ formulas

::: proof (Proof of @thm:mrdp-mrdp)
Let $A \subseteq \mathbb{N}^k$ be c.e. By @thm:ginc-ce-sigma-one, $A$ is defined by a formula $\exists y_1 \cdots \exists y_n \, \varphi$ with $\varphi$ bounded (@def:pa-delta-zero). Since @prop:mrdp-closure allows existential quantifiers, it is enough to show that every bounded formula defines a Diophantine relation.

Push each negation inward with $\neg \forall z < t \, \psi \equiv \exists z < t \, \neg \psi$ and its dual, and with De Morgan's laws. The result is a bounded formula in which $\neg$ stands only in front of atomic formulas. We prove by induction on such formulas that each defines a Diophantine relation of its free variables. A term of $\mathcal{L}_A$ (@def:pa-language) denotes a polynomial with coefficients in $\mathbb{N}$.

Atomic and negated atomic formulas. $s = t$ is Diophantine, and so is $s < t$, as $\exists w \, (s + w + 1 = t)$. Then $s \ne t$ is $s < t \vee t < s$, and $\neg (s < t)$ is $t < s \vee s = t$.

$\wedge$, $\vee$ and $\exists z < t$. The first two are @prop:mrdp-closure, and $\exists z < t \, \psi$ is $\exists z \, (z < t \wedge \psi)$.

$\forall z < t \, \psi$. Let $\psi$ define the Diophantine relation $R(z, b)$, where $b$ lists the other free variables. Then $\forall z < t \, \psi$ holds exactly when $t = 0$, or there is $y$ with $y + 1 = t$ and $\forall z \le y \, R(z, b)$. The last relation is Diophantine by @cor:mrdp-bounded, and substituting the polynomial $t$ keeps it so.
:::

With @thm:mrdp-ce, the c.e. sets are exactly the Diophantine sets. This theorem is the milestone of the volume. Chapter 1 asked what a computer can do, and Chapter 6 found the halting problem; the answer now reaches back to a question about integers that Hilbert posed in 1900. By @thm:mrdp-tenth, no program decides whether a polynomial equation with integer coefficients has a solution. The proof took seventy years and four steps (@fig:mrdp-history).

::: figure fig:mrdp-history {fig=f5-mrdp-history width=1.0}
A time line from Hilbert's problem of 1900 to the theorem. Davis's normal form came in 1953 and Julia Robinson's hypothesis in 1952. Davis, Putnam and Robinson proved in 1961 that c.e. sets are exponential Diophantine, and Matiyasevich proved the hypothesis in 1970. Later papers gave the prime polynomial in 1976 and the register proof in 1984.
:::

## Proof from register machines

Jones and Matiyasevich wrote a whole run of a register machine as digits of a few large numbers [@jonesmatiyasevich1984]. Their proof avoids formulas and the bounded quantifier theorem.

A program $I_1, \dots, I_n$ (@def:rgm-program) is in *normal form* if it has no $\mathrm{halt}$ and every jump $k$ of a $\mathrm{dec}(r, k)$ lies in $1, \dots, n + 1$. Each program can be put in normal form with the same halting inputs. Replace $\mathrm{halt}$ by $\mathrm{dec}(z, n + 1)$ for a register $z$ that the program never uses, and each jump outside $1, \dots, n$ by a jump to $n + 1$. Then the run halts (@def:rgm-configuration) exactly when it reaches line $n + 1$.

Fix a run with $s$ steps and configurations $(\ell_t; r_{0, t}, \dots, r_{m, t})$, and a base $B = 2^K$. Put each step $t$ at the place $B^t$: let $I = \sum_{t \le s} B^t$, $R_j = \sum_t r_{j, t} B^t$, let $Z_j$ have digit $1$ where $r_{j, t} > 0$, and let $L_i$ have digit $1$ where $\ell_t = i$. For a line $i$ that holds $\mathrm{dec}(r, k)$, let $M_i$ have digit $1$ where $\ell_t = i$ and $r_{r, t} > 0$, and let $X_i = L_i + Z_r - 2 M_i$.

::: proposition prop:mrdp-register (Arithmetization of a run)
Let $I_1, \dots, I_n$ be a program in normal form with registers $R_0, \dots, R_m$, and let $x \in \mathbb{N}^k$, with $x_j = 0$ for $j = 0$ and $j > k$. The run on $x$ reaches line $n + 1$ exactly when there are $s$, $K$, $B$, $I$, $R_j$, $Z_j$, $L_i$, $M_i$ and $X_i$ with

1. $B = 2^K$, $B / 2 > n + 1$ and $B / 2 > x_j$ for every $j$;
2. $1 + (B - 1) I = B^{s + 1}$;
3. $R_j \preceq (B/2 - 1) I$;
4. $L_i, Z_j, M_i, X_i \preceq I$;
5. $L_1 + \cdots + L_{n + 1} = I$ and $L_{n + 1} = B^s$;
6. $L_i + Z_r = 2 M_i + X_i$ for each line $i$ with $\mathrm{dec}(r, k)$;
7. $(B/2) Z_j \preceq R_j + (B/2 - 1) I \preceq (B/2) Z_j + (B/2 - 1) I$;
8. $L_j = [j = 1] + B S_j$, where $S_j$ adds $L_i$ for $\mathrm{inc}$ at $i = j - 1$, $M_i$ for $\mathrm{dec}$ at $i = j - 1$, and $L_i - M_i$ for each $\mathrm{dec}(r, j)$ at $i$;
9. $R_j + B \sum M_i \equiv x_j + B R_j + B \sum L_i \pmod{B^{s + 1}}$, over the lines $i$ with $\mathrm{dec}$ of $R_j$ on the left and $\mathrm{inc}(j)$ on the right.
:::

::: proof
If the run reaches line $n + 1$ after $s$ steps, take the numbers above with $B / 2 > n + 1$ and $B / 2 > x_j + s$ for all $j$, so every digit of $R_j$ is below $B/2$. Then each condition holds digit by digit. (2) sums a geometric series. (6) is $[\ell] + [r > 0] = 2 [\ell \wedge r > 0] + [\text{exactly one}]$. (7) says that bit $K - 1$ of the digit $r_{j, t} + B/2 - 1$ is set exactly when $r_{j, t} > 0$. (8) says where step $t + 1$ comes from, and (9) says that $r_{j, t + 1} + [\text{dec}] = r_{j, t} + [\text{inc}]$ and $r_{j, 0} = x_j$.

We only sketch the converse; [@jonesmatiyasevich1984] has the details. By (2) the numbers have digits at the places $0, \dots, s$. By (4) and (5), each place $t$ has exactly one $i$ with digit $1$ in $L_i$; call it $\ell_t$. By (3) the digits of $R_j$ are below $B/2$, and by (1) so is each $x_j$. So the sums in (7) and (9) have no carries, and (1) does the same for (8). Then (7) makes $Z_j$ the indicator of $r_{j, t} > 0$, and (6) makes $M_i$ the indicator of $\ell_t = i$ and $r_{r, t} > 0$. By induction on $t$, with the invariant that $(\ell_t; r_{0, t}, \dots)$ is the configuration of the run at step $t$, (8) and (9) give step $t + 1$. By (5), line $n + 1$ is reached at step $s$.
:::

::: proof (Second proof of @thm:mrdp-mrdp)
Let $A \subseteq \mathbb{N}^k$ be c.e. By @def:cenum-ce it is the domain of a partial computable function, so a program halts exactly on the inputs in $A$ (@def:rgm-computable). Put it in normal form. In @prop:mrdp-register, $\preceq$ is Diophantine by @prop:mrdp-binomial, and $2^K$ and $B^{s + 1}$ are Diophantine by @thm:mrdp-exponential. The other conditions are polynomial equations and congruences, and the number of unknowns depends only on the program. So $A$ is the projection of a Diophantine relation, and @prop:mrdp-closure ends the proof.
:::

::: algorithm alg:mrdp-arithmetize (The numbers of a run)
Input: a program in normal form, an input $x$, and a step limit.

1. Run the program. If it does not reach line $n + 1$ within the limit, stop.
2. Choose the least $K$ with $B/2 > n + 1$ and $B/2 > x_j + s$, and build each number from its digits, step $s$ first.
3. Check conditions (1) to (9) of @prop:mrdp-register.
:::

```go file=examples/F5/dioph/register.go region=arithmetize
a.I = digits(func(regm.Config) int { return 1 })
for j := 0; j <= m; j++ {
    a.R[j] = digits(func(c regm.Config) int { return c.Reg(j) })
    a.Z[j] = digits(func(c regm.Config) int { return b2i(c.Reg(j) > 0) })
}
for i := 1; i <= n+1; i++ {
    a.L[i] = digits(func(c regm.Config) int { return b2i(c.L == i) })
}
for i, in := range p {
    if in.Op == regm.Dec {
        a.M[i+1] = digits(func(c regm.Config) int { return b2i(c.L == i+1 && c.Reg(in.R) > 0) })
        a.X[i+1] = sub(add(a.L[i+1], a.Z[in.R]), mul(bi(2), a.M[i+1]))
    }
}
```

`EvenNormal` is the program $\mathrm{dec}(1, 4)$, $\mathrm{dec}(1, 2)$, $\mathrm{dec}(2, 1)$, which reaches line $4$ exactly on even inputs. On the input $4$ it takes $s = 7$ steps, so $K = 5$ and $B = 32$ (@fig:mrdp-register). Changing one digit of $R_1$ breaks condition (9), and `Check` reports it.

::: figure fig:mrdp-register {fig=f5-mrdp-register width=1.0}
The run of `EvenNormal` on the input $4$, one column for each step $t = 0, \dots, 7$, in base $B = 32$. The row $R_1$ has the digits $4, 3, 2, 2, 1, 0, 0, 0$, so $R_1 = 1116260$. The rows $L_1, L_2, L_3, L_4$ mark the line of each step, and $Z_1$, $M_1$, $X_1$ follow conditions (6) and (7).
:::

::: check chk:mrdp-theorem
1. In the first proof, which step uses the bounded quantifier theorem?
2. In @fig:mrdp-register, read off the digits of $L_1$ and $M_1$.
3. Why does the normal form use a register that the program never uses?
:::
