---
title: "Numbers, truth values and pairs"
---

The pure calculus has no numbers. To compute with it, numbers must be coded as terms, and the operations on numbers as terms that act on the codes. Church's code takes the number $n$ to the act of doing something $n$ times.

::: definition def:lcalc-church-numeral (Church numeral)
For $n \in \mathbb{N}$, the **Church numeral** of $n$ is
$$ c_n = \lambda f x.\, f^n x, $$ {#eq:lcalc-numeral}
where $f^0 x = x$ and $f^{n + 1} x = f (f^n x)$. So $c_0 = \lambda f x.\, x$, $c_1 = \lambda f x.\, f x$ and $c_2 = \lambda f x.\, f (f x)$.
:::

Each numeral is in β-normal form, and two different numerals are different normal forms, so by @thm:lcalc-unique-normal-form they are not β-equal. The numeral $c_n$ applied to $F$ and $A$ gives $F^n A$ in two steps. The operations follow from this:
$$ \begin{aligned} \mathsf{succ} &= \lambda n f x.\, f (n f x), & \mathsf{add} &= \lambda m n f x.\, m f (n f x), \\ \mathsf{mult} &= \lambda m n f.\, m (n f), & \mathsf{exp} &= \lambda m n.\, n m. \end{aligned} $$ {#eq:lcalc-arith}

::: proposition prop:lcalc-arithmetic (Arithmetic on numerals)
For all $m, n \in \mathbb{N}$: $\mathsf{succ}\, c_n \twoheadrightarrow_\beta c_{n + 1}$, $\mathsf{add}\, c_m c_n \twoheadrightarrow_\beta c_{m + n}$, $\mathsf{mult}\, c_m c_n \twoheadrightarrow_\beta c_{m n}$, and $\mathsf{exp}\, c_m c_n \twoheadrightarrow_\beta c_{m^n}$ for $n \ge 1$.
:::

::: proof
The first three are direct. $\mathsf{succ}\, c_n \twoheadrightarrow_\beta \lambda f x.\, f (c_n f x) \twoheadrightarrow_\beta \lambda f x.\, f (f^n x)$, which is $c_{n + 1}$. $\mathsf{add}\, c_m c_n \twoheadrightarrow_\beta \lambda f x.\, c_m f (c_n f x) \twoheadrightarrow_\beta \lambda f x.\, f^m (f^n x)$, which is $c_{m + n}$. $\mathsf{mult}\, c_m c_n \twoheadrightarrow_\beta \lambda f.\, c_m (c_n f)$, and $c_n f \twoheadrightarrow_\beta \lambda y.\, f^n y$. Applying this $m$ times to $x$ gives $f^{m n} x$, so $\mathsf{mult}\, c_m c_n \twoheadrightarrow_\beta c_{m n}$.

For the power, $\mathsf{exp}\, c_m c_n \twoheadrightarrow_\beta c_n c_m \twoheadrightarrow_\beta \lambda f.\, c_m (c_m (\cdots (c_m f)))$, with $n$ copies of $c_m$. By induction on $k \ge 1$, $k$ copies of $c_m$ applied to $f$ reduce to $\lambda y.\, f^{m^k} y$. For $k = 1$ this is the step above. For the induction step, $c_m (\lambda y.\, f^{m^k} y)$ reduces to $\lambda y.\, f^{m^k \cdot m} y$, as for $\mathsf{mult}$.
:::

For $n = 0$ the power gives $c_0 c_m \twoheadrightarrow_\beta \lambda x.\, x$, which is not $c_1 = \lambda f x.\, f x$, although the two agree on every argument (@exr:lcalc-exp-zero). The numbers of normal-order steps are small: $\mathsf{succ}\, c_2$ takes $3$, $\mathsf{add}\, c_2 c_3$ takes $6$, $\mathsf{mult}\, c_2 c_3$ takes $7$, and $\mathsf{exp}\, c_2 c_3$ takes $16$, where applicative order takes $10$. @fig:lcalc-numerals shows the $6$ steps of $c_2 c_2 \twoheadrightarrow_\beta c_4$.

::: figure fig:lcalc-numerals {fig=f5-lcalc-numerals width=1.0}
The normal-order reduction of $c_2 c_2$, the power $2^2$, in $6$ steps. The redex contracted at each step is underlined. Bound variables are renamed with primes where two of them would have the same name.
:::

::: algorithm alg:lcalc-church (Numerals in and out)
Input: $n \in \mathbb{N}$, or a term $t$. Output: the term $c_n$, or the number $n$ with $t = c_n$, or "not a numeral".

1. to build $c_n$, start with the body $x$, apply $f$ to it $n$ times, and put $\lambda f x$ in front
2. to read $t$, check that it is $\lambda f x.\, B$; strip applications $f (\cdot)$ from $B$, counting them, and check that $x$ remains
:::

```go file=examples/F5/lambda/church.go region=church
// Numeral returns the Church numeral c_n = λf x. f (f (... (f x))), with
// n applications of f (def:lcalc-church-numeral).
func Numeral(n int) *Term {
    body := Var(0)
    for range n {
        body = App(Var(1), body)
    }
    return Lam("f", Lam("x", body))
}

// Int returns n when t is the numeral c_n, up to α-equivalence, and false
// when t is not a numeral.
func Int(t *Term) (int, bool) {
    if t.Kind != KLam || t.F.Kind != KLam {
        return 0, false
    }
    n, u := 0, t.F.F
    for ; u.Kind == KApp && u.F.Kind == KVar && u.F.I == 1; u = u.A {
        n++
    }
    return n, u.Kind == KVar && u.I == 0
}
```

## Truth values and pairs

A truth value is coded as a choice between two arguments:
$$ \mathsf{true} = \lambda x y.\, x, \quad \mathsf{false} = \lambda x y.\, y, \quad \mathsf{if} = \lambda b x y.\, b x y, \quad \mathsf{iszero} = \lambda n.\, n (\lambda z.\, \mathsf{false})\, \mathsf{true}. $$ {#eq:lcalc-bool}
Then $\mathsf{if}\, \mathsf{true}\, M N \twoheadrightarrow_\beta M$ and $\mathsf{if}\, \mathsf{false}\, M N \twoheadrightarrow_\beta N$, and $N$ or $M$ is dropped unreduced. The test $\mathsf{iszero}\, c_0$ reduces to $\mathsf{true}$, and $\mathsf{iszero}\, c_{n + 1}$ to $\mathsf{false}$, since $(\lambda z.\, \mathsf{false})$ applied to anything is $\mathsf{false}$. The connectives are terms too: $\mathsf{and} = \lambda p q.\, p q p$, and $\mathsf{and}\, \mathsf{true}\, \mathsf{false}$ reaches $\mathsf{false}$ in $4$ steps.

A pair is a term that waits for a selector:
$$ \mathsf{pair} = \lambda x y p.\, p x y, \quad \mathsf{fst} = \lambda p.\, p\, \mathsf{true}, \quad \mathsf{snd} = \lambda p.\, p\, \mathsf{false}. $$ {#eq:lcalc-pair}
So $\mathsf{fst}\, (\mathsf{pair}\, a b) \twoheadrightarrow_\beta a$, in $6$ steps, and $\mathsf{snd}\, (\mathsf{pair}\, a b) \twoheadrightarrow_\beta b$.

## The predecessor

Adding one to a numeral is easy: one more $f$. Taking one away is not, since a numeral can only apply $f$ $n$ times, and cannot apply it one time fewer. Church did not see how to do it. Kleene found the way in 1932: iterate on pairs, and keep the previous value. Let
$$ \mathsf{next} = \lambda p.\, \mathsf{pair}\, (\mathsf{snd}\, p)\, (\mathsf{succ}\, (\mathsf{snd}\, p)), \qquad \mathsf{pred} = \lambda n.\, \mathsf{fst}\, (n\, \mathsf{next}\, (\mathsf{pair}\, c_0 c_0)). $$ {#eq:lcalc-pred}

::: proposition prop:lcalc-predecessor (Predecessor)
$\mathsf{pred}\, c_0 \twoheadrightarrow_\beta c_0$, and $\mathsf{pred}\, c_{n + 1} \twoheadrightarrow_\beta c_n$ for every $n$.
:::

::: proof
Let $P_0 = \mathsf{pair}\, c_0 c_0$. By induction on $k \ge 1$, $\mathsf{next}^k P_0 =_\beta \mathsf{pair}\, c_{k - 1} c_k$. For $k = 1$, $\mathsf{next}\, P_0 =_\beta \mathsf{pair}\, c_0 (\mathsf{succ}\, c_0) =_\beta \mathsf{pair}\, c_0 c_1$. The step from $k$ to $k + 1$ is the same, with $\mathsf{snd}$ picking $c_k$. Since $c_{n + 1}\, \mathsf{next}\, P_0 \twoheadrightarrow_\beta \mathsf{next}^{n + 1} P_0$, we get $\mathsf{pred}\, c_{n + 1} =_\beta \mathsf{fst}\, (\mathsf{pair}\, c_n c_{n + 1}) =_\beta c_n$, and $\mathsf{pred}\, c_0 =_\beta \mathsf{fst}\, P_0 =_\beta c_0$. A numeral is a normal form, so part 3 of @thm:lcalc-unique-normal-form turns each $=_\beta$ into $\twoheadrightarrow_\beta$.
:::

The proof shows a way of working that the rest of the chapter uses: compute up to $=_\beta$, which allows steps in both directions, and let confluence turn the result into a reduction. $\mathsf{pred}\, c_3$ takes $36$ steps in normal order and $43$ in applicative order. Normal order is slower on $\mathsf{exp}$ and faster here, since the pairs carry values that are never used.

::: check chk:lcalc-numerals
1. Reduce $\mathsf{succ}\, c_1$ to normal form, writing each step.
2. Show that $\mathsf{if}\, (\mathsf{iszero}\, c_2)\, M N \twoheadrightarrow_\beta N$.
3. What is $\mathsf{next}\, (\mathsf{pair}\, c_4 c_5)$, up to $=_\beta$?
:::
