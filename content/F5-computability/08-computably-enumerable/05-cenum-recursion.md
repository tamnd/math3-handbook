---
title: The recursion theorem
---

A compiler, an optimizer and a program that inserts a counter into a program are total computable maps $f$ from programs to programs. Each may change the function that a program computes. **Kleene's recursion theorem** says that each of them leaves the function of some program unchanged [@kleene1938].

::: theorem thm:cenum-recursion (Kleene's recursion theorem)
For every total computable $f \colon \mathbb{N} \to \mathbb{N}$ there is an $e$ with $\varphi_{f(e)} = \varphi_e$.
:::

::: lean thm:cenum-recursion
:::

Such an $e$ is a *fixed point* of $f$. It is a fixed point of functions, not of numbers: $f(e) = e + 1$ has no fixed number, but each of its fixed points $e$ has $P_e$ and $P_{e + 1}$ with the same function.

::: proof
Let $P_c$ be the program of two inputs that, on $(x, y)$, runs $P_x$ on $x$ and, if that halts with an output $z$, runs $P_z$ on $y$. Let $d(x) = s^1_1(c, x)$, which is total and computable by @thm:halt-smn. Then
$$ \varphi_{d(x)} = \varphi_{\varphi_x(x)} \quad \text{whenever } \varphi_x(x) \downarrow . $$ {#eq:cenum-d}
The composite $f \circ d$ is total and computable. Let $v$ be an index of it. Then $\varphi_v(v) = f(d(v))$ is defined, and @eq:cenum-d gives $\varphi_{d(v)} = \varphi_{f(d(v))}$. So $e = d(v)$ is a fixed point.
:::

@fig:cenum-recursion draws the three programs. The program $P_{d(x)}$ uses $x$ twice, as code and as data, like the term $x \, x$ inside the combinator $\mathsf{Y}$ of Chapter 5 (@thm:lcalc-fixed-point). The function $f$ plays the part of $F$, and $v$ that of $\lambda x.\, F (x x)$. Then $e = d(v)$ is the analogue of $\mathsf{Y} F$.

::: figure fig:cenum-recursion {fig=f5-cenum-recursion width=1.0}
The three programs of the proof. $P_{d(x)}$ on $y$ runs $P_x$ on $x$ and then the program $P_z$ that it outputs. $P_v$ on $x$ outputs $f(d(x))$. The fixed point $e = d(v)$ on $y$ runs $P_v$ on $v$, which outputs $f(e)$, and then runs $P_{f(e)}$ on $y$.
:::

The fixed point is not unique. Each $\operatorname{pad}^k(v)$ is an index of $f \circ d$ too (@prop:halt-padding), so each $d(\operatorname{pad}^k(v))$ is a fixed point. The function $d$ is injective (@exr:halt-smn-length), and $v < \operatorname{pad}(v) < \cdots$, so $f$ has infinitely many fixed points.

The proof is an algorithm that computes a fixed point from an index of $f$.

::: algorithm alg:cenum-fixed-point (Fixed point of a transformation)
1. input: an index $a$ of a total computable $f$
2. let $c$ be the program that on $(x, y)$ runs $P_x$ on $x$ and, on an output $z$, runs $P_z$ on $y$
3. let $v$ be an index of $x \mapsto f(s^1_1(c, x))$, computed from $a$ by @thm:halt-smn
4. return $e = s^1_1(c, v)$
:::

The Go function `FixedPoint` carries out @alg:cenum-fixed-point in a model in which programs are Go values and the s-m-n theorem builds a closure.

```go file=examples/F5/ce/fixed.go region=fixed
v := &Prog{Name: "v", Run: func(x Val, fuel *int) (Val, bool) {
    xp, isProg := x.(*Prog)
    if !isProg {
        return nil, false
    }
    return f(Diag(xp)), true
}}
return Diag(v)
```

Here `Diag` builds $d(x)$. Let $f$ send a program $p$ to the program that maps $0$ to $1$ and $n > 0$ to $n \cdot p(n - 1)$. Then the fixed point $e$ computes the factorial, and the tests check $e(5) = 120 = f(e)(5)$. No program in the model calls itself by name, yet recursion appears. For the $f$ that sends $p$ to the program $x \mapsto p(x) + 1$, the fixed point must satisfy $\varphi_e = \varphi_e + 1$, so it is defined nowhere, and its run spends all the fuel it gets.

The theorem gives a second proof of Rice's theorem, as Chapter 7 announced.

::: proof (of @thm:rice-rice, by the recursion theorem)
Let $A$ be an index set with $a \in A$ and $b \notin A$, and suppose that $A$ is decidable. Let $f(x) = b$ for $x \in A$ and $f(x) = a$ for $x \notin A$. Then $f$ is total and computable, so it has a fixed point $e$. If $e \in A$, then $\varphi_b = \varphi_e$ and $b \notin A$, which is impossible for an index set. If $e \notin A$, then $\varphi_a = \varphi_e$ and $a \in A$, again impossible.
:::

Mathlib states the theorem for its codes as `Nat.Partrec.Code.fixed_point`: for every computable `f`, some code `c` has `(f c).eval = c.eval`.

The fixed point can also be chosen uniformly in a parameter.

::: proposition prop:cenum-parameters (Recursion theorem with parameters)
For every total computable $f \colon \mathbb{N}^2 \to \mathbb{N}$ there is a total computable $n$ with $\varphi_{n(y)} = \varphi_{f(n(y), y)}$ for every $y$.
:::

::: proof
Let $P_b$ on $(y, x)$ output $f(d(x), y)$, and let $v(y) = s^1_1(b, y)$. Then $v(y)$ is an index of $x \mapsto f(d(x), y)$. Let $n(y) = d(v(y))$. By @eq:cenum-d, $\varphi_{n(y)} = \varphi_{\varphi_{v(y)}(v(y))} = \varphi_{f(n(y), y)}$.
:::

::: lean prop:cenum-parameters
:::

Kleene's paper has another form: for every partial computable $\psi(z, x)$ there is an $e$ with $\varphi_e(x) \simeq \psi(e, x)$ (@exr:cenum-kleene1938). Mathlib has it as `Nat.Partrec.Code.fixed_point₂`. It lets a program refer to its own index. To define a program, one may write "on $x$, let $e$ be my own number, and then ..." and the theorem supplies the $e$.

::: check chk:cenum-recursion
1. Find, without the theorem, a fixed point of $f = \operatorname{pad}$.
2. What does a fixed point $e$ of $f$ do if $\varphi_{f(x)}$ is the constant $x$ for every $x$?
3. Why does the theorem not give an $e$ with $f(e) = e$?
:::
