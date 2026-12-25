---
title: "Recursive functions are computable"
---

Each rule of @def:murec-partial-recursive is a way to build a program from programs. Composition is a sequence of calls, primitive recursion is a loop that runs $y$ times, and minimization is a loop that runs until a value is $0$. A compiler that follows the term does the rest.

::: algorithm alg:murec-compile (Compile a term into a register program)
Input: a partial recursive term $t$ of $k$ arguments. Output: a register program that computes the function of $t$.

1. build a macro program $M$ for $t$, with the arguments in $R_1, \dots, R_k$ and the value in $R_0$, by cases on the last rule of $t$:
   - $\operatorname{zero}$: $\mathrm{halt}$; $\operatorname{succ}$: $\mathrm{copy}(1, 0)$, $\mathrm{inc}(0)$, $\mathrm{halt}$; $\operatorname{proj}^k_i$: $\mathrm{copy}(i, 0)$, $\mathrm{halt}$;
   - $g \circ (f_1, \dots, f_l)$: the calls $R_{k + j} \leftarrow F_j(R_1, \dots, R_k)$ for $j = 1, \dots, l$, then $R_0 \leftarrow G(R_{k + 1}, \dots, R_{k + l})$ and $\mathrm{halt}$, where $F_j$ and $G$ are the programs compiled from $f_j$ and $g$;
   - $\operatorname{Rec}(f, g)$, with $y$ in $R_k$, a counter $c = k + 1$ and the value $h = k + 2$:
     1. $R_h \leftarrow F(R_1, \dots, R_{k - 1})$
     2. $\mathrm{dec}(k, 6)$
     3. $R_h \leftarrow G(R_1, \dots, R_{k - 1}, R_c, R_h)$
     4. $\mathrm{inc}(c)$
     5. go to 2
     6. $\mathrm{copy}(h, 0)$
     7. $\mathrm{halt}$
   - $\operatorname{Mu}(f)$, with the candidate $y = k + 1$ and the value $v = k + 2$:
     1. $R_v \leftarrow F(R_1, \dots, R_k, R_y)$
     2. $\mathrm{dec}(v, 5)$
     3. $\mathrm{inc}(y)$
     4. go to 1
     5. $\mathrm{copy}(y, 0)$
     6. $\mathrm{halt}$
2. return the expansion of $M$ by @alg:rgm-expand, with the fresh registers numbered after $R_k$ and after every register that $M$ names
:::

```go file=examples/F5/mu/compile.go region=compile
// Macro returns the macro program of Chapter 1 that computes t, with the
// arguments in R1, ..., Rk and the value in R0 (alg:murec-compile). Each
// part of t is compiled first and called with a line R := f[...]; the
// registers past Rk hold the values of the parts, the counter of a
// recursion and the candidate y of a search.
func Macro(t *Term) regm.MacroProgram {
    k := t.Arity()
    L, H, I, D := regm.L, regm.H, regm.I, regm.D
    args := func(n int) []int { // the registers 1, ..., n
        a := make([]int, n)
        for i := range a {
            a[i] = i + 1
        }
        return a
    }
    switch t.Kind {
    case KZero: // R0 is 0 at the start
        return regm.MacroProgram{L(H())}
    case KSucc:
        return regm.MacroProgram{regm.CopyL(1, 0), L(I(0)), L(H())}
    case KProj:
        return regm.MacroProgram{regm.CopyL(t.I, 0), L(H())}
    case KComp: // R(k+j) := f_j(x), then R0 := g(R(k+1), ..., R(k+l))
        var m regm.MacroProgram
        var ys []int
        for j, f := range t.Sub[1:] {
            m = append(m, regm.CallL(k+1+j, Compile(f), args(k)...))
            ys = append(ys, k+1+j)
        }
        return append(m, regm.CallL(0, Compile(t.Sub[0]), ys...), L(H()))
    case KRec: // y in R(k), the counter c in R(k+1), h in R(k+2)
        c, h := k+1, k+2
        step := append(args(k-1), c, h)
        return regm.MacroProgram{
            regm.CallL(h, Compile(t.Sub[0]), args(k-1)...), // 1: h := f(x)
            L(D(k, 6)), // 2: if y = 0 go to 6, else y := y - 1
            regm.CallL(h, Compile(t.Sub[1]), step...), // 3: h := g(x, c, h)
            L(I(c)),          // 4: c := c + 1
            regm.GotoL(2),    // 5
            regm.CopyL(h, 0), // 6: R0 := h
            L(H()),           // 7
        }
    default: // KMu: the candidate y in R(k+1), the value v in R(k+2)
        y, v := k+1, k+2
        return regm.MacroProgram{
            regm.CallL(v, Compile(t.Sub[0]), append(args(k), y)...), // 1: v := f(x, y)
            L(D(v, 5)),       // 2: if v = 0 go to 5
            L(I(y)),          // 3: y := y + 1
            regm.GotoL(1),    // 4
            regm.CopyL(y, 0), // 5: R0 := y
            L(H()),           // 6
        }
    }
}

// Compile returns the register program of t: the expansion of Macro(t),
// with the fresh registers after the k arguments of t.
func Compile(t *Term) regm.Program {
    return regm.ExpandK(Macro(t), t.Arity())
}
```

The fresh registers of step 2 must come after $R_k$ even when $M$ names fewer registers. The program $\mathrm{copy}(2, 0)$, $\mathrm{halt}$ for $\operatorname{proj}^3_2$ names only $R_0$ and $R_2$. If its expansion took $z = R_3$ as the register that is never increased, the third argument would land in $z$, and "go to" would fail. The function `ExpandK` of the package `regm` takes the number of arguments into account.

::: theorem thm:murec-recursive-computable (Partial recursive functions are computable) {lean="none: the proof needs register programs for minimization and composition, which this library has not stated yet"}
Every partial recursive function is computable in the sense of @def:rgm-computable. The program of @alg:murec-compile computes it.
:::

::: proof
By induction on the term $t$; let $k$ be its number of arguments. We show that the macro program $M$ of step 1 computes the function of $t$; @prop:rgm-macro, with the fresh registers after $R_k$, then gives the same for its expansion. The induction hypothesis says that the programs $F$, $G$, $F_j$ compiled from the parts compute the functions of the parts. A call $R_s \leftarrow F(\dots)$ runs for ever when $F$ does not halt, and otherwise sets $R_s$ to the value and changes no other register of $M$.

The initial functions: $R_0$ is $0$ at the start, $\mathrm{copy}(i, 0)$ puts $x_i$ into $R_0$, and $\mathrm{copy}(1, 0)$, $\mathrm{inc}(0)$ puts $x_1 + 1$. The composite: this is the macro program of @prop:rgm-macro, part 2, which halts exactly when every $f_j(x)$ and then $g$ is defined, as part 1 of @prop:murec-composition-partial requires.

The recursion: let $x = (x_1, \dots, x_{k - 1})$ and $y = x_k$. If $f(x)$ is undefined, line 1 runs for ever, and $h(x, y)$ is undefined by part 2 of @prop:murec-composition-partial. Otherwise, after line 1 we have $R_h = h(x, 0)$ and $R_c = 0$. Suppose the loop of lines 2 to 5 has made $i < y$ passes, with $R_c = i$, $R_h = h(x, i)$ and $R_k = y - i$. Line 2 subtracts $1$ from $R_k$, and line 3 ends with $R_h = g(x, i, h(x, i)) = h(x, i + 1)$ when that is defined, and runs for ever when it is not. So by induction on $i$ the program reaches line 2 with $R_k = 0$ and $R_h = h(x, y)$ when $h(x, y)$ is defined, and runs for ever otherwise. With $R_k = 0$, line 2 jumps to line 6, which puts $h(x, y)$ into $R_0$.

The minimization: before pass $i$ of the loop of lines 1 to 4, $R_y = i$. Line 1 runs for ever if $f(x, i)$ is undefined, and otherwise sets $R_v = f(x, i)$. Line 2 jumps to line 5 when $f(x, i) = 0$, and otherwise lines 3 and 4 go on with $i + 1$. So the program halts exactly when there is a $y$ with $f(x, y) = 0$ and $f(x, i)$ defined and nonzero for $i < y$, and then with the least such $y$ in $R_0$. This is @def:murec-minimization.
:::

@fig:murec-compile shows the program for multiplication, $\operatorname{mult} = \operatorname{Rec}(\operatorname{zero}, \operatorname{add} \circ (\operatorname{proj}^3_1, \operatorname{proj}^3_3))$, block by block. The compiled programs are long. Each call clears a block of registers and copies its arguments, and the calls nest as far down as the term does. The table lists, for five terms, the lines of the macro program and the instructions and registers of the expansion. It also lists the steps of its run on the given arguments, and the calls of @alg:murec-eval on the same arguments.

::: figure fig:murec-compile {fig=f5-murec-compile width=1.0}
The register program compiled from the term for $x \cdot y$. The macro program has seven lines; each line expands into a block of plain instructions. Line 1, $R_4 \leftarrow \operatorname{zero}(R_1)$, is instructions $1$ to $23$. Line 3, the call $R_4 \leftarrow G(R_1, R_3, R_4)$ of the step $G = \operatorname{add}(\operatorname{proj}^3_1, \operatorname{proj}^3_3)$, is instructions $25$ to $571$. The test $\mathrm{dec}(2, 6)$ is instruction $24$, the counter is $572$, the jump back is $573$, the final copy is $574$ to $582$, and $\mathrm{halt}$ is $583$.
:::

| term | arguments | value | lines | instructions | registers | steps | calls |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $\operatorname{add}$ | $3, 2$ | $5$ | $7$ | $215$ | $28$ | $846$ | $8$ |
| $\operatorname{mult}$ | $3, 2$ | $6$ | $7$ | $583$ | $57$ | $2\,440$ | $21$ |
| $\operatorname{pred}$ | $3$ | $2$ | $4$ | $224$ | $29$ | $509$ | $8$ |
| $\dot -$ | $3, 2$ | $1$ | $7$ | $528$ | $53$ | $1\,591$ | $21$ |
| $\lfloor \sqrt{\cdot} \rfloor$ | $10$ | $3$ | $6$ | $2\,406$ | $175$ | $126\,673$ | $604$ |

The program for $\operatorname{add}$ has $215$ instructions where the program Add of Chapter 1 has $7$, and it takes $846$ steps where Add takes $3 \cdot 3 + 3 \cdot 2 + 2 = 17$ on $3, 2$ (@prop:rgm-add). A compiler that follows the term is easy to prove correct and wasteful to run. The theorem needs only that some program exists.

::: check chk:murec-compile
1. Write the macro program of @alg:murec-compile for $\operatorname{Mu}(\operatorname{proj}^2_2)$. What does it compute?
2. In the program for $\operatorname{Rec}(f, g)$, why does the counter $R_c$ start at $0$ without a $\mathrm{clear}$?
3. Why does line 1 of the program for $\operatorname{Mu}(f)$ not need $R_v$ to be $0$?
:::
