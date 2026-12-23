---
title: Exercises
---

::: exercise exr:cenum-evens {level=1}
Describe the set of even numbers in each of the four forms of @thm:cenum-equivalent-forms.
:::

::: exercise exr:cenum-squares {level=1}
Show that the range of $x \mapsto x^2$ is c.e. Then show that the range of every strictly increasing total computable function is decidable. Conclude that no program prints the members of $K$ in increasing order.
:::

::: exercise exr:cenum-injective {level=1}
Show that every infinite c.e. set is the range of an injective total computable function. Which c.e. sets are not?
:::

::: exercise exr:cenum-dlo {level=1}
Show that the theory $\mathrm{DLO}$ of dense linear orders without endpoints is decidable. Use @prop:dfn-dlo-complete.
:::

::: exercise exr:cenum-uniform {level=2}
Find total computable functions $u$ and $i$ of two arguments with $W_{u(a, b)} = W_a \cup W_b$ and $W_{i(a, b)} = W_a \cap W_b$ for all $a$ and $b$.
:::

::: exercise exr:cenum-decidable-subset {level=2}
Show that every infinite c.e. set has an infinite decidable subset.
:::

::: exercise exr:cenum-tot-diagonal {level=2}
Show without @thm:cenum-rice-shapiro that $\mathrm{Tot}$ is not c.e. Suppose that $\mathrm{Tot}$ is the range of a total computable $h$, and look at $x \mapsto \varphi_{h(x)}(x) + 1$.
:::

::: exercise exr:cenum-graph {level=2}
Show that a partial function $f \colon \mathbb{N} \rightharpoonup \mathbb{N}$ is computable if and only if its graph $\{ (x, y) : f(x) = y \}$ is c.e.
:::

::: exercise exr:cenum-cofinite {level=2}
Show that $\{ e : \mathbb{N} \setminus W_e \text{ is finite} \}$ is neither c.e. nor co-c.e.
:::

::: exercise exr:cenum-self-domain {level=2}
Show that there is an $e$ with $W_e = \{ e \}$, and an $e$ such that $P_e$ and $P_{e + 1}$ compute the same function.
:::

::: exercise exr:cenum-finite-codes {level=3}
Code a finite function $\theta$ with the domain $x_1 < \dots < x_k$ by $\operatorname{code}(\pi(x_1, \theta(x_1)), \dots, \pi(x_k, \theta(x_k)))$. Let $\mathcal{C}$ be a c.e. class. Show that the set of the codes of the finite functions in $\mathcal{C}$ is c.e.
:::

::: exercise exr:cenum-converse {level=3}
Let $\mathcal{C}$ be the class of the partial computable $\psi$ that are defined at some point of $\overline{K}$. Show that $\mathcal{C}$ has the property of @thm:cenum-rice-shapiro but is not c.e.
:::

::: exercise exr:cenum-index-inseparable {level=3}
Show with @thm:cenum-recursion that $\{ e : \varphi_e(0) = 0 \}$ and $\{ e : \varphi_e(0) = 1 \}$ are recursively inseparable.
:::

::: exercise exr:cenum-simple {level=3}
Post called a c.e. set $S$ *simple* if $\overline{S}$ is infinite and contains no infinite c.e. set [@post1944]. Let a program dovetail over all $e$, $x$ and $t$, and put into $S$, for each $e$, the first $x > 2e$ that it finds in $W_e$. Show that $S$ is simple and not decidable.
:::

::: exercise exr:cenum-kleene1938 {level=4 source=kleene1938}
Kleene stated the recursion theorem in this form: for every partial computable $\psi(z, x)$ there is an $e$ with $\varphi_e(x) \simeq \psi(e, x)$ for all $x$. Deduce it from @thm:cenum-recursion, and deduce @thm:cenum-recursion from it.
:::

::: exercise exr:cenum-thompson1984 {level=4 source=thompson1984}
Model Thompson's compiler. Let $h$ be total and computable, the honest compiler, and let $L \ne s$ and $L'$ be numbers: the login program, the source of a compiler, and a login program with a back door. Show that there is an $e$ with $\varphi_e(L) = L'$, $\varphi_e(s) = e$ and $\varphi_e(x) = h(x)$ for all other $x$. Explain why $e$, given the clean source $s$, reproduces itself.
:::

::: exercise exr:cenum-compute {level=2 compute=true}
Use the Go package `examples/F5/ce`.

1. Run `EnumerateK(60)`. How many members of $K$ does it list, and which numbers up to $60$ are missing?
2. Write a transformer for the Fibonacci numbers, as `fact` is one for the factorial in the tests, and run its fixed point on $20$. Does it finish with $1000$ units of fuel?
3. Write a Go program in the package `main` that prints its own text with `fmt.Printf`, and a test that compares its output with the file, byte for byte, as `TestQuine` does.
:::

::: exercise exr:cenum-lean {level=2 lean=true}
In Lean with Mathlib, prove that a predicate `p : ℕ → Prop` with a `DecidablePred` instance, `REPred p` and `REPred fun n => ¬p n` is computable. Use `ComputablePred.computable_iff_re_compl_re`, and say which theorem of this chapter it is.
:::

::: lean exr:cenum-lean
:::
