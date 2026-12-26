---
title: "Machines are recursive"
---

The converse of @thm:murec-recursive-computable needs a way to talk about a run of a register program with recursive functions. The way is the one of F2, where Gödel numbered formulas and proofs: give each configuration a number, and each run a number. Then "$s$ is the number of a halting run of $P_e$ on $x$" is a primitive recursive predicate of $e$, $x$ and $s$. The value of the run is a primitive recursive function of $s$. A single search over $s$ finds the run.

## Configurations as numbers

Let $e$ be the number of a program $P_e$ (@prop:rgm-numbering) and $k \ge 1$ the number of inputs. Let $m(e, k)$ be the larger of $k$ and the largest register that $P_e$ names. A configuration $(\ell; r_0, \dots, r_m)$ of @def:rgm-configuration, with $m = m(e, k)$, gets the code
$$ \ulcorner (\ell; r_0, \dots, r_m) \urcorner = \operatorname{code}(\ell, r_0, r_1, \dots, r_m) $$ {#eq:murec-config-code}
of the sequences of Chapter 1. So $\ell$ is entry $1$ of the code, and $r_j$ is entry $j + 2$. @fig:murec-coding computes one code.

::: figure fig:murec-coding {fig=f5-murec-coding width=1.0}
The first configuration $(1; 0, 1, 0, 0)$ of the program Add of Chapter 1 on the input $1, 0$, and its code. The code is built from the right: $\operatorname{code}(0) = 1$, $\operatorname{code}(0, 0) = 1 + \pi(0, 1) = 3$, $\operatorname{code}(1, 0, 0) = 1 + \pi(1, 3) = 14$, $\operatorname{code}(0, 1, 0, 0) = 1 + \pi(0, 14) = 120$, and $\operatorname{code}(1, 0, 1, 0, 0) = 1 + \pi(1, 120) = 7\,502$.
:::

A step changes one entry or two: the number $\ell$ of the next instruction, and perhaps one register. Changing one entry of a coded sequence is primitive recursive. Let $\operatorname{set}(z, i, a)$ be the code of the sequence $z$ with its $i$-th entry replaced by $a$, for $1 \le i \le \operatorname{lh}(z)$.

::: lemma lem:murec-set (Changing an entry) {lean="none: the proof needs the prime power coding of configurations, which this library has not stated yet"}
The function $\operatorname{set}$ is primitive recursive.
:::

::: proof
The code $\operatorname{code}(a_1, \dots, a_n) = 1 + \pi(a_1, \operatorname{code}(a_2, \dots, a_n))$ is increasing in each entry, by induction on $n$, since $\pi$ is increasing in each argument. Each entry of $z$ is at most $z$, since $\pi(a, w) \ge a$. So every entry of $\operatorname{set}(z, i, a)$ is at most $v = \max(z, a)$, and $\operatorname{set}(z, i, a)$ is at most the code $\operatorname{rep}(v, n)$ of $n = \operatorname{lh}(z)$ copies of $v$. The function $\operatorname{rep}$ is the primitive recursion $\operatorname{rep}(v, 0) = 0$, $\operatorname{rep}(v, n + 1) = \operatorname{cons}(v, \operatorname{rep}(v, n))$. Then
$$ \begin{aligned} \operatorname{set}(z, i, a) &= \mu w \le \operatorname{rep}(v, n) \, [\, \operatorname{lh}(w) = n \wedge \operatorname{entry}(w, i) = a \\ &\wedge \forall j \le n \, (j \ne i \rightarrow \operatorname{entry}(w, j) = \operatorname{entry}(z, j)) \,], \end{aligned} $$
a bounded minimization of a primitive recursive predicate (@thm:prec-closure, @prop:prec-coding). The search finds the code, since exactly one sequence has these entries and its code is below the bound.
:::

::: theorem thm:murec-step-primitive (A step is primitive recursive) {lean="none: the proof needs the prime power coding of configurations, which this library has not stated yet"}
For each $k \ge 1$ there are primitive recursive functions $\operatorname{init}_k(e, x)$ and $\operatorname{step}(e, c)$ and a primitive recursive predicate $\operatorname{Halt}(e, c)$ such that, for every program $P_e$ and input $x \in \mathbb{N}^k$:

1. $\operatorname{init}_k(e, x)$ is the code of the first configuration $(1; 0, x_1, \dots, x_k, 0, \dots, 0)$ of the run of $P_e$ on $x$;
2. if $c$ is the code of a configuration, $\operatorname{Halt}(e, c)$ holds exactly when that configuration is halting, and otherwise $\operatorname{step}(e, c)$ is the code of the next configuration.
:::

::: proof
The instructions are numbered as in @prop:rgm-numbering: $\mathrm{halt}$ is $0$, $\mathrm{inc}(r)$ is $2r + 1$ and $\mathrm{dec}(r, j)$ is $2\pi(r, j) + 2$, and $e$ is the code of the list of the numbers of the instructions. So the number of the $\ell$-th instruction is $a = \operatorname{entry}(e, \ell)$, its register is $\operatorname{reg}(a) = \operatorname{quot}(a \mathbin{\dot -} 1, 2)$ for odd $a$ and $\pi_1(\operatorname{quot}(a \mathbin{\dot -} 2, 2))$ for even $a \ge 2$, with $\operatorname{reg}(0) = 0$, and the target of a $\mathrm{dec}$ is $\pi_2(\operatorname{quot}(a \mathbin{\dot -} 2, 2))$. These are definitions by cases from primitive recursive functions.

1. The largest register that $P_e$ names is the bounded maximum of $\operatorname{reg}(\operatorname{entry}(e, i))$ over $1 \le i \le \operatorname{lh}(e)$, which is a primitive recursion on the bound. So $m(e, k)$ is primitive recursive, and
$$ \operatorname{init}_k(e, x) = \operatorname{cons}(1, \operatorname{cons}(0, \operatorname{cons}(x_1, \dots \operatorname{cons}(x_k, \operatorname{rep}(0, m(e, k) \mathbin{\dot -} k)) \dots))) $$
with $\operatorname{rep}$ from the proof of @lem:murec-set.
2. Let $\ell = \operatorname{entry}(c, 1)$ and $a = \operatorname{entry}(e, \ell)$. The configuration is halting when $\ell = 0$, or $\ell > \operatorname{lh}(e)$, or $a = 0$; that is $\operatorname{Halt}(e, c)$. Let $r = \operatorname{reg}(a)$ and $v = \operatorname{entry}(c, r + 2)$, the content of $R_r$. Define $\operatorname{step}(e, c)$ by cases:
   - if $\operatorname{Halt}(e, c)$: $c$;
   - if $a$ is odd: $\operatorname{set}(\operatorname{set}(c, r + 2, v + 1), 1, \ell + 1)$;
   - if $a$ is even and $v > 0$: $\operatorname{set}(\operatorname{set}(c, r + 2, v \mathbin{\dot -} 1), 1, \ell + 1)$;
   - if $a$ is even and $v = 0$: $\operatorname{set}(c, 1, \pi_2(\operatorname{quot}(a \mathbin{\dot -} 2, 2)))$.

   These are the three cases of @def:rgm-program. The register $r$ is named by $P_e$, so $r \le m(e, k)$ and $r + 2 \le \operatorname{lh}(c)$. The functions are compositions of primitive recursive functions and definitions by cases, so they are primitive recursive by @thm:prec-closure and @lem:murec-set.
:::

## Kleene's predicate

A halting run $c_0, c_1, \dots, c_t$ is a finite sequence of configurations, so it has a code too: the code of the sequence of the codes of its configurations.

::: definition def:murec-t-predicate (Kleene's T predicate) {lean="none: the definition uses the coding of runs of register machines, which this library has not stated yet"}
For $k \ge 1$, **Kleene's T predicate** $T_k(e, x, s)$, for $e, s \in \mathbb{N}$ and $x \in \mathbb{N}^k$, holds when
$$ s = \operatorname{code}(\ulcorner c_0 \urcorner, \ulcorner c_1 \urcorner, \dots, \ulcorner c_t \urcorner), $$
where $c_0, c_1, \dots, c_t$ is the run of $P_e$ on $x$ and $c_t$ is its first halting configuration. The *output function* is $U(s) = \operatorname{entry}(\operatorname{entry}(s, \operatorname{lh}(s)), 2)$, the content of $R_0$ in the last configuration coded in $s$.
:::

So $T_k(e, x, s)$ says "$s$ is the computation of $P_e$ on $x$, and it halts". For each $e$ and $x$ there is at most one such $s$, since a run is determined by the program and the input. There is one exactly when the run halts. We write $T$ for $T_1$.

::: algorithm alg:murec-t-predicate (Check a computation)
Input: $e$, $x \in \mathbb{N}^k$ and $s$. Output: whether $T_k(e, x, s)$.

1. decode $s$ into $z_1, \dots, z_n$; if $n = 0$, return false
2. if $z_1 \ne \operatorname{init}_k(e, x)$, return false
3. for $i = 1, \dots, n$: if $\operatorname{Halt}(e, z_i)$, return whether $i = n$; if $i < n$ and $z_{i + 1} \ne \operatorname{step}(e, z_i)$, return false
4. return false
:::

The function `T` of the package does this on big integers, with the configurations decoded to compute a step:

```go file=examples/F5/mu/kleene.go region=kleene
// History returns the code s of the computation of the program P_e on x:
// the code of the sequence of the codes of c_0, c_1, ..., c_t, where c_t is
// the first halting configuration. It returns false when the run does not
// halt within limit steps.
func History(e *big.Int, limit int, x ...int) (*big.Int, bool) {
    p := ProgramOf(e)
    tr := regm.Trace(p, limit, x...)
    if !p.Halted(tr[len(tr)-1]) {
        return nil, false
    }
    codes := make([]*big.Int, len(tr))
    for i, c := range tr {
        codes[i] = ConfigCode(c)
    }
    return SeqCode(codes...), true
}

// T is Kleene's predicate: s is the code of a halting computation of P_e
// on the input x. It checks the first configuration, each step, and that
// the last configuration halts and is the only one that does.
func T(e *big.Int, x []int, s *big.Int) bool {
    p := ProgramOf(e)
    cs := SeqDecode(s)
    if len(cs) == 0 {
        return false
    }
    want := ConfigCode(regm.Start(p, x...))
    for i, z := range cs {
        if z.Cmp(want) != 0 {
            return false
        }
        c, _ := ConfigOf(z)
        if p.Halted(c) {
            return i == len(cs)-1
        }
        p.Step(&c)
        want = ConfigCode(c)
    }
    return false
}

// U is the output of a computation: R0 in its last configuration.
func U(s *big.Int) int {
    cs := SeqDecode(s)
    c, _ := ConfigOf(cs[len(cs)-1])
    return c.Reg(0)
}
```

@fig:murec-t-predicate shows the run of Add on $1, 0$ and its code. The codes of the configurations have four digits, and the code $s$ of the run has $210$. Each pairing roughly squares the size of a number, so the code of a run of $t$ steps has about $2^t$ times as many digits as the code of one configuration. The test `TestKleene` checks $T$ on the runs of Add with $x + y \le 2$, which have at most nine configurations, and checks that $T$ fails at $s \pm 1$, $s \pm 2$ and $s \pm 3$.

::: figure fig:murec-t-predicate {fig=f5-murec-t-predicate width=1.0}
The run of Add on the input $1, 0$: six configurations, from $(1; 0, 1, 0, 0)$ to the halting $(7; 1, 0, 0, 0)$, with the codes $7\,502$, $2\,413$, $3\,318$, $3\,159$, $3\,399$ and $3\,648$. The code $s$ of the run is the code of these six numbers, a number with $210$ digits. $T_2(e, (1, 0), s)$ checks the first code against $\operatorname{init}_2$, each arrow against $\operatorname{step}$, and that only the last configuration halts. $U(s) = 1$ reads $R_0$ in the last code.
:::

::: theorem thm:murec-normal-form (Kleene normal form) {lean="none: the proof needs Kleene's T predicate, which this library has not stated yet"}
For each $k \ge 1$, the predicate $T_k$ and the function $U$ are primitive recursive, and for every $e$ and every $x \in \mathbb{N}^k$
$$ \varphi^{(k)}_e(x) \simeq U(\mu s \, [\, T_k(e, x, s) \,]). $$ {#eq:murec-normal-form}
In particular every computable function is partial recursive.
:::

::: proof
$T_k(e, x, s)$ is equivalent to
$$ \begin{aligned} &\operatorname{lh}(s) \ge 1 \wedge \operatorname{entry}(s, 1) = \operatorname{init}_k(e, x) \wedge \operatorname{Halt}(e, \operatorname{entry}(s, \operatorname{lh}(s))) \\ &\wedge \forall i < \operatorname{lh}(s) \, \bigl( i \ge 1 \rightarrow \neg \operatorname{Halt}(e, \operatorname{entry}(s, i)) \wedge \operatorname{entry}(s, i + 1) = \operatorname{step}(e, \operatorname{entry}(s, i)) \bigr). \end{aligned} $$
Indeed, the conditions say that the entries of $s$ are the codes of $c_0, c_1, \dots$ up to the first halting configuration, by induction on $i$ with @thm:murec-step-primitive. The quantifier is bounded by $\operatorname{lh}(s)$, so $T_k$ is primitive recursive by @thm:prec-closure and @prop:prec-coding, and $U$ is a composition of $\operatorname{entry}$ and $\operatorname{lh}$.

The function inside the search, $\overline{\operatorname{sg}}(\chi_{T_k}(e, x, s))$, is total. If the run of $P_e$ on $x$ halts, exactly one $s$ satisfies $T_k(e, x, s)$, the search finds it, and $U(s)$ is the content of $R_0$ at the end of the run, which is $\varphi^{(k)}_e(x)$. If the run does not halt, no $s$ satisfies $T_k$, the search never stops, and both sides of @eq:murec-normal-form are undefined.

A computable $f \colon \mathbb{N}^k \rightharpoonup \mathbb{N}$ is $\varphi^{(k)}_e$ for some $e$. Fix that $e$. Then the right side of @eq:murec-normal-form is a composition of primitive recursive functions with one minimization, so $f$ is partial recursive.
:::

The right side of @eq:murec-normal-form is the **Kleene normal form** of $\varphi^{(k)}_e$. The search is the whole difference between the primitive recursive functions and the partial recursive ones. @fig:murec-normal-form draws the shape. The search is hopeless as a way to compute: to find the run of Add on $1, 0$ it would test every number below a number with $210$ digits. The theorem is about what can be defined, not about speed.

::: figure fig:murec-normal-form {fig=f5-murec-normal-form width=1.0}
The normal form $U(\mu s \, [\, T_k(e, x, s) \,])$ as a pipeline. The search feeds $s = 0, 1, 2, \dots$ with the fixed $e$ and $x$ into the primitive recursive test $T_k$. It stops at the first $s$ that passes, and hands it to the primitive recursive $U$, which reads off the value. Everything except the loop around $T_k$ is primitive recursive.
:::

::: proposition prop:murec-one-mu (One search suffices)
Every partial recursive function $f \colon \mathbb{N}^k \rightharpoonup \mathbb{N}$ is denoted by a term with exactly one $\operatorname{Mu}$: there are primitive recursive $g$ and $u$ with $f(x) \simeq u(\mu s \, [\, g(x, s) = 0 \,])$. If $f$ is total, the search stops for every $x$.
:::

::: proof
By @thm:murec-recursive-computable, $f = \varphi^{(k)}_e$ for some $e$. By @thm:murec-normal-form, $f(x) \simeq U(\mu s \, [\, T_k(e, x, s) \,])$. Take $g(x, s) = \overline{\operatorname{sg}}(\chi_{T_k}(e, x, s))$ and $u = U$; both are primitive recursive, and the terms for them have no $\operatorname{Mu}$. If $f$ is total, the run halts on every $x$ and the search stops.
:::

::: lean prop:murec-one-mu
:::

A term may use many searches, nested inside each other and inside recursions. @prop:murec-one-mu says that they can all be traded for one search at the outside, at the price of compiling the term into a program and searching for the run.

The universal function is a further consequence. The function $(e, x) \mapsto \varphi^{(k)}_e(x)$ is $U(\mu s \, [\, T_k(e, x, s) \,])$ with $e$ now a variable, and that is a partial recursive function of $k + 1$ arguments. So it is computed by a program. Chapter 6 writes this program out, as the universal program.

::: check chk:murec-from-machines
1. Compute the code of the configuration $(2; 0, 0, 0, 0)$, and check it against @fig:murec-t-predicate.
2. Which instruction of Add does the step from the third to the fourth configuration of @fig:murec-t-predicate carry out, and which case of the proof of @thm:murec-step-primitive is it?
3. Why does the search of @eq:murec-normal-form never meet an undefined value?
:::
