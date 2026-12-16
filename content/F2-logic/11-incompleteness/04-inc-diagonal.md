---
title: The diagonal lemma
---

Cantor's diagonal argument (@thm:cantor-diagonal) lists sequences $f(0), f(1), \dots$ and reads the table along the diagonal, $f(k)_k$. The same idea, with formulas in place of sequences, gives sentences that speak about their own Gödel numbers. List the formulas $\chi(x)$ with one free variable by their numbers, and apply each formula to the numerals of all numbers. The diagonal entry applies the formula with the number $m$ to the numeral $\bar{m}$, as the function $\mathrm{diag}$ does. @fig:inc-diagonal shows the two tables.

::: figure fig:inc-diagonal {fig=f2-inc-diagonal width=0.95}
Two diagonals. Left: the table of Cantor's argument, with the sequence $f(k)$ in row $k$, and the diagonal entries $f(k)_k$ marked. Right: the table of formulas, with the formula $\chi_m(x)$ of number $m$ in row $m$, the sentence $\chi_m(\bar{n})$ in column $n$, and the diagonal entries $\chi_m(\bar{m})$ marked. The function $\mathrm{diag}$ maps the number of $\chi_m$ to the number of $\chi_m(\bar{m})$.
:::

Cantor changes each diagonal entry and finds a row that is missing. The diagonal lemma instead applies a formula $\psi$ to the diagonal, and finds a row where the diagonal entry says what $\psi$ says about it.

::: theorem thm:inc-diagonal (Diagonal lemma)
For each formula $\psi(y)$ of $\mathcal{L}_A$ with one free variable $y$, there is a sentence $\sigma$ with
$$ \mathsf{Q} \vdash \sigma \leftrightarrow \psi(\overline{\ulcorner \sigma \urcorner}) . $$
:::

The proof uses the formula $\mathrm{Diag}(x, y)$ of @sec:inc-representable, which represents $\mathrm{diag}$ in $\mathsf{Q}$. This is the only place where the proof uses @prop:inc-representability.

::: proof
Rename the bound variables of $\psi$ if necessary, so that $x$ does not occur in $\psi$. Let
$$ \chi(x) = \exists y \, \bigl( \mathrm{Diag}(x, y) \wedge \psi(y) \bigr) , $$
let $m = \ulcorner \chi \urcorner$, and let $\sigma = \chi(\bar{m})$. So $\sigma$ is the sentence $\exists y \, (\mathrm{Diag}(\bar{m}, y) \wedge \psi(y))$, and by the definition of $\mathrm{diag}$,
$$ \mathrm{diag}(m) = \ulcorner \chi(\bar{m}) \urcorner = \ulcorner \sigma \urcorner . $$
Since $\mathrm{Diag}$ represents $\mathrm{diag}$,
$$ \mathsf{Q} \vdash \forall y \, \bigl( \mathrm{Diag}(\bar{m}, y) \leftrightarrow y = \overline{\ulcorner \sigma \urcorner} \bigr) . $$
Work in $\mathsf{Q}$. Suppose $\sigma$, and take $y$ with $\mathrm{Diag}(\bar{m}, y)$ and $\psi(y)$. Then $y = \overline{\ulcorner \sigma \urcorner}$, so $\psi(\overline{\ulcorner \sigma \urcorner})$ by the rules for equality. Conversely, suppose $\psi(\overline{\ulcorner \sigma \urcorner})$. Then $y = \overline{\ulcorner \sigma \urcorner}$ satisfies $\mathrm{Diag}(\bar{m}, y)$ and $\psi(y)$, so $\sigma$ holds by ${\exists}\mathrm{I}$. With ${\to}\mathrm{I}$ and ${\wedge}\mathrm{I}$ these two derivations give $\mathsf{Q} \vdash \sigma \leftrightarrow \psi(\overline{\ulcorner \sigma \urcorner})$.
:::

The sentence $\sigma$ is called a *fixed point* of $\psi$. It does not contain the numeral of its own Gödel number, and it cannot: a string that contains the numeral $\bar{n}$ has more than $n$ symbols, so its Gödel number is larger than $n$. Instead it contains the number $m$ of $\chi$ and a description, $\mathrm{Diag}$, of how to compute $\ulcorner \sigma \urcorner$ from $m$. This result is the **diagonal lemma**. It works for each theory that contains $\mathsf{Q}$, and it holds in $\mathfrak{N}$: $\mathfrak{N} \models \sigma$ if and only if $\mathfrak{N} \models \psi[\ulcorner \sigma \urcorner]$.

The diagonal lemma has a version for formulas with more free variables, with the same proof: for each $\psi(y, z_1, \dots, z_j)$ there is $\chi(z_1, \dots, z_j)$ with $\mathsf{Q} \vdash \chi \leftrightarrow \psi(\overline{\ulcorner \chi \urcorner}, z_1, \dots, z_j)$. We only need the version for one variable.

A program can do the same thing. A program can print its own text: it holds a template with a hole, and it prints the template with the text of the template quoted in the hole. The template plays the role of $\chi$, and filling the hole with a quotation plays the role of $\mathrm{diag}$.

::: check chk:inc-diagonal
1. Apply the diagonal lemma to $\psi(y) = (y = y)$. What does the fixed point say, and is it true in $\mathfrak{N}$?
2. The proof uses ${\exists}\mathrm{I}$ once. Which term does it put in place of $y$?
3. Where does the proof use that $\mathsf{Q}$ proves the values of $\mathrm{diag}$, and not only that $\mathrm{Diag}$ defines its graph in $\mathfrak{N}$?
:::
