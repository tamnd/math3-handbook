---
title: Computably enumerable means sigma-one
---

A $\Sigma_1$ formula $\exists y \, \varphi(x, y)$ is a search: try $y = 0, 1, 2, \dots$ and decide $\varphi$ each time. So every $\Sigma_1$ set is c.e. This section proves the converse. It writes the run of a register program as a $\Sigma_1$ formula, with Gödel's $\beta$ function to quantify over the whole run.

## The graph of a program

Recall $\beta(c, d, i)$, the remainder of $c$ divided by $1 + (i + 1) d$ (@def:inc-beta). By @thm:inc-beta, every finite sequence is $\beta(c, d, 0), \beta(c, d, 1), \dots$ for some $c$ and $d$. F2 wrote a bounded formula $B(c, d, i, w)$ that says $w = \beta(c, d, i)$ (@sec:inc-beta). Since $\beta(c, d, i) \leq c$, a quantifier $\exists u$ over entries can be bounded by $S(c)$.

Let $P$ be a register program with $n$ instructions and registers $0, \dots, m$, run on the inputs $x_1, \dots, x_k$ with $k \leq m$. A configuration is $m + 2$ numbers: the number $\ell$ of the next instruction, then the registers. Put $b = m + 2$. The run $c_0, c_1, \dots, c_t$ is one sequence of length $b(t + 1)$, in which configuration $c_s$ fills the places $bs, \dots, bs + m + 1$. @fig:ginc-beta shows it for the addition program of @prop:rgm-add.

::: figure fig:ginc-beta {fig=f5-ginc-beta width=1.0}
The run of the addition program on $(2, 1)$ as one sequence. Each of the $12$ configurations $c_0, \dots, c_{11}$ gives $5$ entries: the next instruction $\ell$ and the registers $R_0$ to $R_3$. Configuration $c_s$ starts at the place $5s$. The $60$ entries are $\beta(c, d, i)$ for $d = 59!$ and a number $c$ of $4891$ digits.
:::

::: algorithm alg:ginc-sigma-one (Translate a program into a $\Sigma_1$ formula)
Input: a register program $P$ and the number $k$ of inputs. Output: a $\Sigma_1$ formula $\mathrm{Graph}_P(x_1, \dots, x_k, y)$. Write $B(i, u)$ for $B(c, d, i, u)$ and $\ell(s)$, $R_r(s)$ for the terms $\bar{b} \cdot s$ and $\bar{b} \cdot s + \overline{r + 1}$.

1. $\mathrm{Init}$ is the conjunction of $B(\ell(0), \bar{1})$, of $B(R_r(0), x_r)$ for $1 \leq r \leq k$, and of $B(R_r(0), 0)$ for the other $r$.
2. For an instruction $j$ that is not halt, $\mathrm{Step}_j(s)$ is the conjunction of $B(\ell(s), \bar{j})$, of the effect of $j$ on its register $r$ and on $\ell(S(s))$, and of $\exists u < S(c) \, (B(R_q(s), u) \wedge B(R_q(S(s)), u))$ for each register $q \neq r$.
3. The effect of $\mathrm{inc}(r)$ is $B(\ell(S(s)), \overline{j + 1}) \wedge \exists u < S(c) \, (B(R_r(s), u) \wedge B(R_r(S(s)), S(u)))$.
4. The effect of $\mathrm{dec}(r, k')$ is $\exists u < S(c) \, \bigl(B(R_r(s), u) \wedge (Z \vee D)\bigr)$, where $Z$ is $u = 0 \wedge B(R_r(S(s)), 0) \wedge B(\ell(S(s)), \bar{k}')$, and $D$ is $\exists v < u \, (B(R_r(S(s)), v) \wedge S(v) = u \wedge B(\ell(S(s)), \overline{j + 1}))$.
5. $\mathrm{Fin}$ is the disjunction of $B(\ell(t), \bar{h})$ over the halting numbers $h$, together with $B(R_0(t), y)$. The halting numbers are the halts, $n + 1$ and the jump targets that are not instructions.
6. Return $\exists c \, \exists d \, \exists t \, \bigl(\mathrm{Init} \wedge \forall s < t \, \bigvee_j \mathrm{Step}_j(s) \wedge \mathrm{Fin}\bigr)$.
:::

The function `Formula` of `examples/F5/arith` carries out the algorithm on the trees of formulas of F2, and `Expand` replaces each atom $B$ by its bounded definition. For the addition program the formula has $76$ atoms $B$. @fig:ginc-formula shows where they sit.

::: figure fig:ginc-formula {fig=f5-ginc-formula width=1.0}
The parts of $\mathrm{Graph}_P$ for the addition program, with the number of atoms $B$ in each. $\mathrm{Init}$ has $5$, each step of $\mathrm{inc}$ has $10$ and each step of $\mathrm{dec}$ has $12$, and $\mathrm{Fin}$ has $3$, for $76$ in all.
:::

::: proposition prop:ginc-graph (Graphs are $\Sigma_1$) {lean="none: the proof needs the beta function inside the language of arithmetic, and it is long"}
For each register program $P$ and each $k$, the formula $\mathrm{Graph}_P$ of @alg:ginc-sigma-one is $\Sigma_1$. It holds in $\mathfrak{N}$ at $n_1, \dots, n_k, m$ exactly when $P$ halts on $(n_1, \dots, n_k)$ with the output $m$. The map $P \mapsto \mathrm{Graph}_P$ is computable.
:::

::: proof
The bounds in steps 2 to 4 are terms in which the bound variable does not occur, so the formula after $\exists c \, \exists d \, \exists t$ is bounded. Suppose that $P$ halts after $t$ steps with output $m$. By @thm:inc-beta, some $c$ and $d$ code the run. Init holds, each $s < t$ satisfies the step of the instruction $\ell(s)$, and Fin holds. Conversely, let $c$, $d$, $t$ satisfy the formula, and let $c'_s$ be the configuration read from the places $bs, \dots, bs + m + 1$. Init says $c'_0$ is the start. For $s < t$, the disjunct that holds names an instruction that is not halt, and it forces $c'_{s+1}$ to be the next configuration. By induction, $c'_s$ is the configuration of the run after $s$ steps. Fin says the run halts at $t$ with $m$ in register $0$.
:::

## Witnesses

A true instance of $\mathrm{Graph}_P$ has a witness, and a witness can be checked.

::: algorithm alg:ginc-witness (Build and check a witness)
Input: a program $P$ and inputs $n_1, \dots, n_k$. Output: $c$, $d$, $t$ and $m$ that satisfy $\mathrm{Graph}_P$, or nothing when $P$ does not halt.

1. Run $P$. If it halts after $t$ steps with output $m$, write the run as one sequence of length $b(t + 1)$.
2. Find $c$ and $d$ for the sequence by @alg:inc-beta.
3. Check the bounded part. An atom $B(i, u)$ is a remainder. A quantifier $\exists u < S(c)$ whose first conjunct is $B(i, u)$ has one candidate, $u = \beta(c, d, i)$. The quantifier $\forall s < t$ runs through $t$ values.
:::

Step 3 is the only shortcut. The bound $S(c)$ has thousands of digits, and the search through it in @alg:pa-delta-zero would never end. The answer is the same, since $B(i, u)$ holds for one $u$. This listing of `examples/F5/arith` builds the effect of steps 3 and 4.

```go file=examples/F5/arith/sigma.go region=effect
if in.Op == regm.Inc {
    return fol.Conj(Beta(l, Num(j+1)),
        Ex("u", fol.F("S", fol.V("c")), fol.Conj(Beta(a, u), Beta(b, fol.F("S", u)))))
}
zero := conj([]*fol.Formula{fol.Equals(u, Num(0)), Beta(b, Num(0)), Beta(l, Num(in.K))})
down := Ex("v", u, conj([]*fol.Formula{Beta(b, v), fol.Equals(fol.F("S", v), u), Beta(l, Num(j+1))}))
return Ex("u", fol.F("S", fol.V("c")), fol.Conj(Beta(a, u), fol.Disj(zero, down)))
```

For the addition program on $(2, 1)$ the run takes $11$ steps. The witness has $d = 59!$, and $c$ has $4891$ digits. The tests check the witnesses of the programs for addition, multiplication and truncated subtraction on small inputs, and check that a wrong output fails.

## Sigma-one sets

::: theorem thm:ginc-ce-sigma-one (C.e. sets are $\Sigma_1$) {lean="none: the proof needs that the graphs of partial recursive functions are Sigma one, which this library has not stated yet"}
A set $A \subseteq \mathbb{N}^k$ is c.e. exactly when it is $\Sigma_1$. It is decidable exactly when $A$ and its complement are both $\Sigma_1$.
:::

::: proof
Let $\exists y_1 \cdots \exists y_n \, \varphi$ define $A$. By @alg:pa-delta-zero, $\varphi$ defines a decidable relation, and $A$ is its projection. So $A$ is c.e. by @prop:cenum-projection, used through the pairing function (@alg:rgm-pair). Conversely, let $A$ be the domain of the function of a program $P$ (@def:cenum-ce). Then $A$ is defined by $\exists y \, \mathrm{Graph}_P(x_1, \dots, x_k, y)$, which is $\Sigma_1$ after moving $\exists y$ into the block. The second claim follows by @thm:cenum-complement, again through the pairing.
:::

In particular the halting set $K$ (@def:halt-halting-set) is $\Sigma_1$. Let $U$ be the universal program of @alg:halt-universal, and put $\kappa(x) = \exists y \, \mathrm{Graph}_U(x, x, y)$. Then $e \in K$ exactly when $\mathfrak{N} \models \kappa(\bar{e})$. Chapter 10 counts quantifiers further: the sets of this section are the first level of a hierarchy.

::: check chk:ginc-definable
1. How many atoms $B$ does $\mathrm{Init}$ have for a program with registers $0$ to $3$?
2. Why must the steps of $\mathrm{Graph}_P$ exclude halt instructions?
3. Is the complement of $K$ a $\Sigma_1$ set?
:::
