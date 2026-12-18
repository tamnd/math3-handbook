---
title: "Numbers, truth values and pairs"
---

The pure calculus has no numbers, so numbers must be coded as terms. Church's code takes $n$ to the act of doing something $n$ times.

::: definition def:lcalc-church-numeral (Church numeral)
For $n \in \mathbb{N}$, the **Church numeral** of $n$ is
$$ c_n = \lambda f x.\, f^n x, $$ {#eq:lcalc-numeral}
where $f^0 x = x$ and $f^{n + 1} x = f (f^n x)$. So $c_0 = \lambda f x.\, x$, $c_1 = \lambda f x.\, f x$ and $c_2 = \lambda f x.\, f (f x)$.
:::

Numerals are normal forms, so by @thm:lcalc-unique-normal-form two different ones are not β-equal. Since $c_n F A \twoheadrightarrow_\beta F^n A$, the operations are
$$ \begin{aligned} \mathsf{succ} &= \lambda n f x.\, f (n f x), & \mathsf{add} &= \lambda m n f x.\, m f (n f x), \\ \mathsf{mult} &= \lambda m n f.\, m (n f), & \mathsf{exp} &= \lambda m n.\, n m. \end{aligned} $$ {#eq:lcalc-arith}

::: proposition prop:lcalc-arithmetic (Arithmetic on numerals)
For all $m, n \in \mathbb{N}$: $\mathsf{succ}\, c_n \twoheadrightarrow_\beta c_{n + 1}$, $\mathsf{add}\, c_m c_n \twoheadrightarrow_\beta c_{m + n}$, $\mathsf{mult}\, c_m c_n \twoheadrightarrow_\beta c_{m n}$, and $\mathsf{exp}\, c_m c_n \twoheadrightarrow_\beta c_{m^n}$ for $n \ge 1$.
:::

::: proof
$\mathsf{succ}\, c_n \twoheadrightarrow_\beta \lambda f x.\, f (c_n f x) \twoheadrightarrow_\beta \lambda f x.\, f (f^n x)$, which is $c_{n + 1}$. $\mathsf{add}\, c_m c_n \twoheadrightarrow_\beta \lambda f x.\, c_m f (c_n f x) \twoheadrightarrow_\beta \lambda f x.\, f^m (f^n x)$, which is $c_{m + n}$. $\mathsf{mult}\, c_m c_n \twoheadrightarrow_\beta \lambda f.\, c_m (c_n f)$, and $c_n f \twoheadrightarrow_\beta \lambda y.\, f^n y$. Applying this $m$ times to $x$ gives $f^{m n} x$, so $\mathsf{mult}\, c_m c_n \twoheadrightarrow_\beta c_{m n}$.

For the power, $\mathsf{exp}\, c_m c_n \twoheadrightarrow_\beta \lambda f.\, c_m (c_m (\cdots (c_m f)))$, with $n$ copies of $c_m$, and by induction on $k \ge 1$, $k$ copies applied to $f$ reduce to $\lambda y.\, f^{m^k} y$, as for $\mathsf{mult}$.
:::

For $n = 0$ the power gives $\lambda x.\, x$, not $c_1$ (@exr:lcalc-exp-zero). In normal order $\mathsf{succ}\, c_2$ takes $3$ steps, $\mathsf{add}\, c_2 c_3$ takes $6$, $\mathsf{mult}\, c_2 c_3$ takes $7$, and $\mathsf{exp}\, c_2 c_3$ takes $16$, where applicative order takes $10$. @fig:lcalc-numerals traces $c_2 c_2$.

::: figure fig:lcalc-numerals {fig=f5-lcalc-numerals width=1.0}
The normal-order reduction of $c_2 c_2$, the power $2^2$, in $6$ steps. The redex contracted at each step is underlined. Bound variables are renamed with primes where two of them would have the same name.
:::

::: algorithm alg:lcalc-church (Numerals in and out)
Input: $n \in \mathbb{N}$, or a term $t$. Output: the term $c_n$, or the number $n$ with $t = c_n$, or "not a numeral".

1. to build $c_n$, apply $f$ to $x$ $n$ times, and put $\lambda f x$ in front
2. to read $t = \lambda f x.\, B$, strip and count the applications $f (\cdot)$ in $B$, and check that $x$ remains
:::

`Numeral` and `Int` in `church.go` do this.

## Truth values and pairs

A truth value is coded as a choice between two arguments:
$$ \mathsf{true} = \lambda x y.\, x, \quad \mathsf{false} = \lambda x y.\, y, \quad \mathsf{if} = \lambda b x y.\, b x y, \quad \mathsf{iszero} = \lambda n.\, n (\lambda z.\, \mathsf{false})\, \mathsf{true}. $$ {#eq:lcalc-bool}
Then $\mathsf{if}\, \mathsf{true}\, M N \twoheadrightarrow_\beta M$ and $\mathsf{if}\, \mathsf{false}\, M N \twoheadrightarrow_\beta N$. The test $\mathsf{iszero}\, c_0$ reduces to $\mathsf{true}$, and $\mathsf{iszero}\, c_{n + 1}$ to $\mathsf{false}$.

A pair is a term that waits for a selector:
$$ \mathsf{pair} = \lambda x y p.\, p x y, \quad \mathsf{fst} = \lambda p.\, p\, \mathsf{true}, \quad \mathsf{snd} = \lambda p.\, p\, \mathsf{false}. $$ {#eq:lcalc-pair}
So $\mathsf{fst}\, (\mathsf{pair}\, a b) \twoheadrightarrow_\beta a$ and $\mathsf{snd}\, (\mathsf{pair}\, a b) \twoheadrightarrow_\beta b$.

## The predecessor

Adding one to a numeral is easy, but a numeral cannot apply $f$ one time fewer. Kleene found the way in 1932: iterate on pairs, and keep the previous value. Let
$$ \mathsf{next} = \lambda p.\, \mathsf{pair}\, (\mathsf{snd}\, p)\, (\mathsf{succ}\, (\mathsf{snd}\, p)), \qquad \mathsf{pred} = \lambda n.\, \mathsf{fst}\, (n\, \mathsf{next}\, (\mathsf{pair}\, c_0 c_0)). $$ {#eq:lcalc-pred}

::: proposition prop:lcalc-predecessor (Predecessor)
$\mathsf{pred}\, c_0 \twoheadrightarrow_\beta c_0$, and $\mathsf{pred}\, c_{n + 1} \twoheadrightarrow_\beta c_n$ for every $n$.
:::

::: proof
Let $P_0 = \mathsf{pair}\, c_0 c_0$. By induction on $k \ge 1$, $\mathsf{next}^k P_0 =_\beta \mathsf{pair}\, c_{k - 1} c_k$, since $\mathsf{next}\, (\mathsf{pair}\, a\, c_k) =_\beta \mathsf{pair}\, c_k c_{k + 1}$. Since $c_{n + 1}\, \mathsf{next}\, P_0 \twoheadrightarrow_\beta \mathsf{next}^{n + 1} P_0$, we get $\mathsf{pred}\, c_{n + 1} =_\beta \mathsf{fst}\, (\mathsf{pair}\, c_n c_{n + 1}) =_\beta c_n$, and $\mathsf{pred}\, c_0 =_\beta \mathsf{fst}\, P_0 =_\beta c_0$. A numeral is a normal form, so part 3 of @thm:lcalc-unique-normal-form turns each $=_\beta$ into $\twoheadrightarrow_\beta$.
:::

The rest of the chapter works this way: compute up to $=_\beta$, and let confluence turn the result into a reduction. $\mathsf{pred}\, c_3$ takes $36$ steps in normal order and $43$ in applicative order, which reduces the unused values in the pairs.

::: check chk:lcalc-numerals
1. Reduce $\mathsf{succ}\, c_1$ to normal form, writing each step.
2. Show that $\mathsf{if}\, (\mathsf{iszero}\, c_2)\, M N \twoheadrightarrow_\beta N$.
3. What is $\mathsf{next}\, (\mathsf{pair}\, c_4 c_5)$, up to $=_\beta$?
:::
