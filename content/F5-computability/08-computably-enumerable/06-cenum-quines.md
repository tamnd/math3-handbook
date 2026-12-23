---
title: Programs that print themselves
---

Can a program print its own text? A first try writes the text inside a print command, but the text then contains the print command, which contains the text again. The recursion theorem cuts this regress.

::: proposition prop:cenum-quine (A program that outputs its number)
There is an $e$ with $\varphi_e(x) = e$ for every $x$.
:::

::: proof
Let $P_b$ on $(z, x)$ output $z$, and let $f(z) = s^1_1(b, z)$. Then $\varphi_{f(z)}$ is the constant $z$, and $f$ is total and computable. By @thm:cenum-recursion, $f$ has a fixed point $e$, and $\varphi_e = \varphi_{f(e)}$ is the constant $e$.
:::

::: lean prop:cenum-quine
:::

A program that prints its own text, on no input, is a **quine**, a name that Hofstadter gave after the philosopher W. V. O. Quine [@hofstadter1979]. The program $P_e$ of @prop:cenum-quine is a quine for register programs, with the text replaced by the number. We do not print it. The program Add of Chapter 1 already has a number with $99$ digits, and $P_e$ must write $e$ in unary into $R_0$, which takes at least $e$ steps.

In a language with strings the construction is short. The file `quine.go` of the package `examples/F5/ce` is drawn in @fig:cenum-quine. Its function `Quine` follows @alg:cenum-quine. It holds the text of the file as a template $s$, with a hole `%q` in the place of the template itself. It returns `fmt.Sprintf(s, s)`, which fills the hole with $s$ in quotes, with its line breaks, tabs and quotes escaped. The result is the file. The test `TestQuine` reads `quine.go` from the disk and compares it with the output of `Quine`, byte for byte.

::: algorithm alg:cenum-quine (Quine from a template)
1. write the text of the program with a hole in the place of the string that holds $s$, and call this text $s$
2. in the program, set $s$ to this text as a string
3. output $s$ with the hole filled by $s$ in quotes, with its line breaks, tabs and quotes escaped
:::

::: figure fig:cenum-quine {fig=f5-cenum-quine width=1.0}
A Go quine. Left, the template $s$ as it is printed, with the hole `%q`. Right, the output of `Quine()`, in which the hole holds $s$ in quotes, broken here over three lines. The output is the file `quine.go`.
:::

The quine follows the proof of the recursion theorem. The template $s$ is the program $P_v$, which describes what to do with a text. The call `Sprintf(s, s)`, which feeds the template its own quotation, is the map $d(x)$, which feeds $x$ to itself. The diagonal lemma of F2 (@thm:inc-diagonal) builds a sentence $\sigma$ that says $\psi(\ulcorner \sigma \urcorner)$ in the same way, from a formula with a hole and the function $\mathrm{diag}$ that substitutes into it. The three constructions are one idea: self-reference costs no more than a quotation and a substitution.

The idea has uses outside logic. A computer virus is a program that copies its own text into other files, and the recursion theorem guarantees that a program may use its own text as data. Thompson's compiler is the classic example [@thompson1984]. It recognizes the login program and compiles a back door into it. It also recognizes the source of a compiler and compiles itself, back door and all, into the new binary. After one round, the source of the compiler is clean, and every compiler built from it still carries the trick. The step "compile itself" is a quine (@exr:cenum-thompson1984).

::: check chk:cenum-quines
1. Why can a program not print itself by a print command that contains its whole text?
2. In the proof of @prop:cenum-quine, what does $P_{f(z)}$ do with its input?
3. Which part of the Go quine plays the role of $P_v$, and which the role of $d$?
:::
