---
title: The search for the plane of order 10
---

The order $10$ is not a prime power, and @thm:fnpl-bruck-ryser does not exclude it, since $10 = 3^2 + 1^2$. So $10$ was the first order for which nobody knew the answer. In 1989 Lam, Thiel and Swiercz reported a computer search which, with earlier results, shows that no plane of order $10$ exists. Their paper says that this is the first example where the condition of Bruck and Ryser is not sufficient [@lam1989].

This section has three kinds of sentences, and each sentence says which kind it is. A *theorem* has its proof here. A *stated* result comes from a source that we name, and we do not prove it. A *search* is a result of a computer program, reported by a source that we name. The program of this chapter runs none of these searches.

## The code of a plane of order 10

Let $\Pi$ be a projective plane of order $10$. Then $v = 111$. Let $C = C_2(\Pi) \subseteq \mathbb{F}_2^{111}$ be its binary code and $\hat C \subseteq \mathbb{F}_2^{112}$ the extended code of @sec:fnpl-code. Over $\mathbb{F}_2$ we have $-1 = 1$, so the form @eq:fnpl-form is the ordinary dot product $x \cdot y + x_\infty y_\infty$ of $\mathbb{F}_2^{112}$. We write $w_k$ for the number of words of weight $k$ in $C$.

::: corollary cor:fnpl-ten-code (The code of a plane of order 10) {lean="none: this library has not stated it yet"}
Let $\Pi$ be a projective plane of order $10$, $C = C_2(\Pi)$ and $\hat C$ its extended code.

1. The code $C$ has dimension $56$. The extended code $\hat C$ has length $112$, and it is equal to its dual for the ordinary dot product.
2. The weight of each word of $\hat C$ is divisible by $4$. The weight of each word of $C$ is $0$ or $3$ modulo $4$.
3. The word $\mathbf{1}$ with all entries $1$ is in $C$. So $w_k = w_{111 - k}$ for each $k$.
4. Each nonzero word of $C$ has weight at least $11$, and $w_{11} = 111$: the words of weight $11$ are the words $\chi_L$ of the lines.
5. The words of weight $12$ are the words $\chi_H$ of the hyperovals $H$ of $\Pi$. So $w_{12}$ is the number of hyperovals of $\Pi$.
:::

::: proof
*Part 1.* The prime $2$ divides $10$ once. So @thm:fnpl-code applies with $p = 2$. It gives $\dim C = (100 + 10 + 2)/2 = 56$, and $\hat C^\perp = \hat C$ for @eq:fnpl-form, which is here the dot product.

*Part 2.* For words $x$ and $y$ of $\mathbb{F}_2^{112}$ with supports $X$ and $Y$, the support of $x + y$ is the set of points in exactly one of $X$ and $Y$. So
$$ \mathrm{wt}(x + y) = \mathrm{wt}(x) + \mathrm{wt}(y) - 2 |X \cap Y| , $$
and $x \cdot y$ is $|X \cap Y|$ modulo $2$. Over $\mathbb{F}_2$ each word of $\hat C$ is a sum of distinct words $\hat\chi_L$. We use induction on the number of terms. The empty sum $0$ has weight $0$. Let $x \in \hat C$ have a weight divisible by $4$, and let $y = \hat\chi_L$, with weight $11 + 1 = 12$. By part 1, $x \cdot y = 0$, so $|X \cap Y|$ is even and $4$ divides $2 |X \cap Y|$. So $4$ divides $\mathrm{wt}(x + y)$.

Now let $c = \sum_L a_L \chi_L$ be in $C$. The word $\sum_L a_L \hat\chi_L = (c, \sigma(c))$ is in $\hat C$, and $\sigma(c)$ depends only on $c$ since $2$ divides $10$. By the remark after @thm:fnpl-weight, $\sigma(c)$ is the weight of $c$ modulo $2$. So $4$ divides $\mathrm{wt}(c) + \sigma(c)$. If $\mathrm{wt}(c)$ is even, then $\sigma(c) = 0$ and $\mathrm{wt}(c) \equiv 0 \pmod 4$. If $\mathrm{wt}(c)$ is odd, then $\sigma(c) = 1$ and $\mathrm{wt}(c) \equiv 3 \pmod 4$.

*Part 3.* Let $X$ be a point. The $11$ lines through $X$ all contain $X$, and each other point is on exactly one of them. Since $11$ is odd, the sum of their words is $\mathbf{1}$. The map $c \mapsto c + \mathbf{1}$ is a bijection of $C$ onto itself, and it maps the words of weight $k$ onto the words of weight $111 - k$.

*Part 4.* By part 2 of @thm:fnpl-weight each nonzero word has weight at least $11$, with equality only for a nonzero multiple of a line word. Over $\mathbb{F}_2$ the only nonzero multiple of $\chi_L$ is $\chi_L$, and different lines give different words. So $w_{11} = 111$.

*Part 5.* Let $c$ have weight $12$. The weight is even, so $\sigma(c) = 0$, and by part 3 of @thm:fnpl-weight the support of $c$ is a hyperoval. Conversely, let $H$ be a hyperoval. By @prop:fnpl-arc-bound each line meets $H$ in $0$ or $2$ points, so $\chi_H \cdot \chi_M = 0$ for each line $M$, and $\chi_H \in C^\perp$. By part 3 of @thm:fnpl-code, $C^\perp \subseteq C$. So $\chi_H$ is a word of weight $12$ in $C$. A word is fixed by its support, so the hyperovals and the words of weight $12$ correspond one to one.
:::

By parts 2 and 4 the possible weights of nonzero words are
$$ 11, \ 12, \ 15, \ 16, \ 19, \ 20, \ 23, \ 24, \ \dots , $$
and by part 3 the list ends with $111$. The sources call a set of $12$ points with no three on a line an *oval* of the plane of order $10$ [@bright2020]. In this chapter such a set is a hyperoval, since $12 = n + 2$.

## Four cases

The next facts are stated here and not proved. Their proofs use the theory of weight enumerators of self-orthogonal codes, which this book does not develop.

- Stated. Assmus and Mattson showed that all numbers $w_k$, for $0 \le k \le 111$, follow from $w_{12}$, $w_{15}$ and $w_{16}$. This is in a report of 1970, cited in [@lam1989] and in [@bright2020b].
- Stated. If $w_{12} = w_{15} = w_{16} = 0$, then $w_{19} = 24{,}675$ [@bright2020b; @lam1989].
- Stated. MacWilliams, Sloane and Thompson reduced the search to four cases, the weights $12$, $15$, $16$ and $19$ [@bright2020b].

So a plane of order $10$ has a word of weight $12$, $15$, $16$ or $19$. If none of the four weights occurs, there is no plane. Each of the four searches below starts with a set of points of one of these weights, and it tries to complete the incidence matrix around it.

For the weight $19$ there is more structure. Let $S$ be the support of a word of weight $19$. Its weight is odd, so $\sigma = 1$, and by @eq:fnpl-code-dot each line meets $S$ in an odd number of points. Hall showed that $6$ lines meet $S$ in $5$ points, $37$ lines meet it in $3$ points, and $68$ lines meet it in $1$ point. This is stated, from the summary in [@lam1989]. Lam, Thiel and Swiercz call the $6$ lines the *heavy lines* and the $37$ lines the *triple lines* [@lam1989].

## The searches

@fig:fnpl-timeline puts the searches in order. The times are those that the sources report.

*Weight 15.* Search, reported in [@lam1989] and [@bright2020b]. MacWilliams, Sloane and Thompson showed with a computer in 1973 that $w_{15} = 0$. Their search used $3$ hours on a General Electric 635 computer. Bruen and Fisher pointed out that $w_{15} = 0$ also follows from an earlier computer result of Denniston, which used $90$ minutes on an Elliott 4130 computer.

*Weight 12.* Search, reported in [@lam1989] and [@bright2020]. In 1983 Lam, Thiel, Swiercz and McKay showed that a word of weight $12$ cannot be completed to a plane. So $w_{12} = 0$, and by part 5 of @cor:fnpl-ten-code a plane of order $10$ has no hyperoval. The search used about $4{,}400$ hours on a VAX-11/780 computer.

*Weight 16.* Search, reported in [@lam1989] and [@bright2020c]. In his thesis of 1974 Carter showed that there are six starting configurations of $16$ points, and he completed the search for four of them and part of the fifth. In 1985 Lam, Thiel and Swiercz completed the remaining cases, so $w_{16} = 0$. These are the counts of [@lam1989]. The paper [@bright2020c] counts ten cases for the first eight rows of the matrix, five done by Carter and five by Lam, Thiel and Swiercz. The two papers split the cases in different ways. These searches used about $2{,}000$ hours [@bright2020c].

*Weight 19.* Search, reported in [@lam1989]. With $w_{12} = w_{15} = w_{16} = 0$ a plane must have $24{,}675$ words of weight $19$. There are $66$ ways in which the $6$ heavy lines can meet the $19$ points. Theory removes $21$ of these starting cases, and the search removes the other $45$. The search used the equivalent of $800$ days on a VAX-11/780 computer and an estimated $2{,}000$ hours on a CRAY-1A computer.

::: theorem thm:fnpl-ten (Lam, Thiel and Swiercz) {lean="none: the proof is a computer search; this library has not stated it"}
There is no projective plane of order $10$.
:::

This theorem is stated here and not proved. Its proof is @cor:fnpl-ten-code, the stated facts on $w_{19}$ and the four searches [@lam1989]. No proof in this book uses it. The text uses it only to fill the entry for $10$ in @fig:fnpl-orders.

::: figure fig:fnpl-timeline {fig=g25-fnpl-timeline width=0.97}
The search for the plane of order $10$. Above the axis are the theorem of Bruck and Ryser, the first searches and the second search of Roy, and below it are the searches whose results a computer can check. The years and the cases come from [@lam1989], [@bright2020], [@bright2020b], [@bright2020c] and [@bright2021].
:::

## What a reader must trust

A reader who checks the proof of @thm:fnpl-ten by hand can check @cor:fnpl-ten-code, as in this section. The stated facts on weight enumerators come from the coding theory papers that [@lam1989] cites, and they have proofs there. The searches are a different matter. The reader cannot repeat them by hand.

*The search of 1989.* Lam, Thiel and Swiercz discuss two kinds of mistakes, errors in the programs and errors in the hardware [@lam1989]. Against errors in the programs they used two different programs where possible, and they compared the counts. They also checked counts inside the program while it removed copies of the same configuration. They write that the only definite statement is that there is no hint of errors in the programs. They hoped that someone else would repeat the search, and they kept a log of all searches for this purpose.

Against errors in the hardware they give this argument [@lam1989]. The CRAY-1A was reported to have an undetected hardware error about once in a thousand hours, and they found one such error. A plane of order $10$ would have $24{,}675$ words of weight $19$. So the search would meet the plane once for each of them, and there are about half a million partial cases of the same kind in the search. If the plane has two different partial cases among the $24{,}675$, then a random error must hit both. Earlier results show that such a plane has no collineation except the identity. Because of this, they think it likely that two different partial cases occur.

*The search of 2011.* Roy repeated the search in his thesis of 2011, with $3.2$ months of computer time on $15$ processor cores [@bright2020; @bright2020b]. He found no plane. He did not search for the hyperovals again, since his search did not need this [@bright2020]. This is a second search with other programs, so a mistake must now be in both programs.

*The certificates of 2020 and 2021.* Bright, Cheung, Stevens, Kotsireas, Ganesh and, for the weight $15$, Roy wrote each case as a problem of Boolean logic. A program for such problems, a SAT solver, then searched each case. The solver also wrote a *certificate*, a list of steps that another program can check one by one. The cases are the hyperovals [@bright2020], the weight $15$ [@bright2020b], the weight $16$ [@bright2020c] and the weight $19$ [@bright2021]. For the weight $16$ the search used about $30$ hours on a desktop computer, and the certificates have about $1$ terabyte [@bright2020c]. For the weight $19$ the search used about $24$ months on desktop processors, and the certificates have about $110$ tebibytes [@bright2021].

This work found errors in the old searches. Before the main search for weight $19$, each search makes a list of partial cases. The counts of [@bright2021] for this list do not agree with the counts of 1989 or with those of 2011, and the two old counts also do not agree with each other [@bright2021]. For the weight $15$, [@bright2020b] found an error in one program of 2010, and it found that the search of 2011 for this case was likely incomplete. With the certificates, the result no longer depends on these programs.

The authors of [@bright2021] say what a reader must still trust. Their work is not a completely formal proof. It uses a result of Carter of 1974: a plane of order $10$ must have a word of weight $15$, of weight $16$, or of a kind of weight $19$ that they call primitive. This result has no proof that a computer can check. It also uses programs that write the problems of Boolean logic, and these programs are not checked [@bright2021]. In this form the case of the hyperovals is a second check of the search of 1983, and the final argument does not need it.

::: check chk:fnpl-ten
1. Which weights between $1$ and $30$ can a nonzero word of the code of a plane of order $10$ have?
2. Let $a_i$ be the number of lines that meet a set $S$ of $19$ points in exactly $i$ points. Show that $\sum_i a_i = 111$, $\sum_i i a_i = 209$ and $\sum_i i (i - 1) a_i = 342$. Do Hall's counts $a_5 = 6$, $a_3 = 37$ and $a_1 = 68$ satisfy these equations?
3. Let $L \ne M$ be two lines of a plane of order $10$. What is the weight of $\chi_L + \chi_M$, and does it agree with part 2 of @cor:fnpl-ten-code?
:::
