---
title: "The equivalence of the models"
---

Three definitions of a computable function are now on the table: by register programs (@def:rgm-computable), by Turing machines (@def:turm-computable) and by recursive terms (@def:murec-partial-recursive). They were made in different ways, with different primitives, and they agree.

::: theorem thm:murec-equivalence (Equivalence of the models) {lean="none: the proof needs the normal form and the programs for the partial recursive functions, which this library has not stated yet"}
For a partial function $f \colon \mathbb{N}^k \rightharpoonup \mathbb{N}$ with $k \ge 1$, the following are equivalent:

1. $f$ is computable by a register program;
2. $f$ is Turing computable;
3. $f$ is partial recursive.

Moreover $f$ is total recursive exactly when it is total and computable.
:::

::: proof
1 and 2 are equivalent by @thm:turm-equivalence. 3 implies 1 by @thm:murec-recursive-computable, and 1 implies 3 by @thm:murec-normal-form. The last sentence follows, since a total recursive function is a partial recursive function that is total.
:::

Each arrow of @fig:murec-opening is a compiler: it turns a description in one model into a description in another, with the same function. The compilers of Chapter 2 and of @sec:murec-to-machines are programs that one can run, as the packages `tm` and `mu` do. The arrow from register programs to recursive terms is a compiler too: the term $U(\mu s \, [\, T_k(e, x, s) \,])$ is written down from $e$, with $T_k$ and $U$ fixed once for all programs.

Since the three classes agree, the volume uses the words *computable*, *partial recursive* and *Turing computable* for the same partial functions, and picks the model that makes an argument shortest. A total computable function is the same as a total recursive function. A set is *decidable* when its indicator function is computable (@def:rgm-decidable), which is the same as *recursive* in the sense of @def:murec-total-recursive.

## Strings, integers and lists

The models compute on numbers, and the codes of Chapter 1 carry the computations to other finite objects. A function on strings, on integers or on lists is computable when the function that it induces on the codes is. For integers we use the code $\zeta(n) = 2n$ for $n \ge 0$ and $\zeta(n) = -2n - 1$ for $n < 0$, which lists $0, -1, 1, -2, 2, \dots$ as $0, 1, 2, 3, 4, \dots$. Lists of natural numbers have the codes of @thm:rgm-sequence-coding, and strings over $\{1, \dots, b\}$ the codes $\operatorname{str}_b$ of @prop:rgm-strings.

::: proposition prop:murec-strings (Computing on codes) {lean="none: the proof is long and is left to a later pass"}
The following functions of the codes are primitive recursive.

1. For strings over $\{1, \dots, b\}$: the last letter, the rest without the last letter, adding a letter at the end, the length and concatenation.
2. The changes between the two codes of a string: from $\operatorname{str}_b(w)$ to $\operatorname{code}(w)$, the code of $w$ as a sequence of letters, and back.
3. For integers: the sign, the absolute value, addition, subtraction and multiplication, on the codes $\zeta$.
4. For lists: the length, the $i$-th entry, adding an entry in front, concatenation and reversal.
:::

::: proof
1. Part 2 of @prop:rgm-strings gives $\operatorname{last}(z) = \operatorname{rem}(z \mathbin{\dot -} 1, b) + 1$, $\operatorname{rest}(z) = \operatorname{quot}(z \mathbin{\dot -} \operatorname{last}(z), b)$ and the map $z \mapsto bz + c$, all primitive recursive for $z > 0$, and set to $0$ at $z = 0$ by cases. Let $\operatorname{rest}^{(n)}$ be $\operatorname{rest}$ applied $n$ times, a primitive recursion in $n$. Since $\operatorname{rest}(z) < z$ for $z > 0$, the length is $|z| = \mu n \le z \, [\, \operatorname{rest}^{(n)}(z) = 0 \,]$. Concatenation is $(u, v) \mapsto u \cdot b^{|v|} + v$.
2. From $\operatorname{str}_b$ to $\operatorname{code}$: let $S(z, 0) = 0$ and $S(z, n + 1) = \operatorname{cons}(\operatorname{last}(\operatorname{rest}^{(n)}(z)), S(z, n))$. Then $S(z, n)$ is the code of the last $n$ letters, in order, and the change is $S(z, |z|)$. Back: let $V(w, 0) = 0$ and $V(w, n + 1) = b \, V(w, n) + \operatorname{entry}(w, n + 1)$; then $V(w, \operatorname{lh}(w))$ is the $\operatorname{str}_b$ code of the letters of $w$.
3. The sign of the integer with the code $z$ is the parity of $z$, and its absolute value is $\operatorname{quot}(z + \operatorname{rem}(z, 2), 2)$. Each operation is a definition by cases on the two signs, with $+$, $\mathbin{\dot -}$ and $\cdot$ on the absolute values, and an encoding by $\zeta$ at the end. For example the sum of two integers of opposite signs has the absolute value $|a - b|$, which is $(a \mathbin{\dot -} b) + (b \mathbin{\dot -} a)$.
4. The length, the entries and $\operatorname{cons}$ are primitive recursive by @prop:prec-coding. The concatenation of the lists $u$ and $v$ is $C(u, v, \operatorname{lh}(u))$ with $C(u, v, 0) = v$ and $C(u, v, n + 1) = \operatorname{cons}(\operatorname{entry}(u, \operatorname{lh}(u) \mathbin{\dot -} n), C(u, v, n))$, which puts the entries of $u$ in front of $v$ from the last to the first. The reversal of $u$ is $R(u, \operatorname{lh}(u))$ with $R(u, 0) = 0$ and $R(u, n + 1) = \operatorname{cons}(\operatorname{entry}(u, n + 1), R(u, n))$.
:::

Part 2 is why the choice of code does not matter. A function on strings is computable for one code exactly when it is computable for the other, since the two differ by primitive recursive changes on both sides. The same argument works for any two codes that are computable from each other. A Turing machine computes on words directly. It gives the same functions on strings as computing on the codes. This follows from @thm:turm-equivalence and from Turing machines that change a word into the unary numeral of its code and back. Such machines can be built with the methods of Chapter 2, and the volume does not use this fact.

::: check chk:murec-equivalence
1. Compute $\zeta(-3)$, $\zeta(3)$, and the integer with the code $8$.
2. For $z = \operatorname{str}_2(121) = 9$, compute $|z|$, $S(z, 1)$, $S(z, 2)$ and $S(z, |z|)$ as codes of sequences of letters.
3. Which arrow of @fig:murec-opening shows that the Ackermann-Péter function is Turing computable?
:::
