---
title: "Newton: series and fluxions"
---

Isaac Newton's tract Analysis per Æquationes numero Terminorum Infinitas opens the Commercium epistolicum of 1712. The preface to the reader says so: "Cùm D. Newtonus Analysin istam scripto traderet, quæ sub initium horum Collectaneorum impressa est" [@commercium1712]. In our English: when Mr Newton put in writing the Analysis that is printed at the start of this collection. This preface, Ad Lectorem, has no page number. The report of the Royal Society at the end of the book says that Isaac Barrow sent it to John Collins in July 1669 [@commercium1712, p. 121]. We call the tract De analysi, and we read it only in this print of 1712. The section reads its numerical example, the rule for the binomial of 1676, the dotted letters of 1704 and the anagram of 1676.

## The example of De analysi

De analysi has a part with the heading "Numeralis Æquationum affectarum Resolutio", the numerical solution of equations with several terms [@commercium1712, p. 9]. Newton explains why it comes first: "Quia tota difficultas in Resolutione latet, modum quo ego utor in Æquatione Numerali primum illustrabo." [@commercium1712, p. 9] In our English: since the whole difficulty lies in the solution, I first show my way on a numerical equation.

"Sit y³ − 2y − 5 = 0, resolvenda: Et sit 2, numerus qui minus quam decima sui parte differt a Radice quæsita." [@commercium1712, p. 9] Let $y^3 - 2y - 5 = 0$ be the equation to solve, and let 2 be a number that differs from the root by less than a tenth of itself. "Tum pono 2+p = y", then I put $y = 2 + p$ [@commercium1712, p. 9]. The substitution gives $p^3 + 6p^2 + 10p - 1 = 0$. Newton drops $p^3 + 6p^2$ "ob parvitatem", because they are small. So $10p - 1 = 0$, and $p = 0.1$ "prope veritatem est", is near the truth [@commercium1712, p. 9].

He repeats the step. He puts $p = 0.1 + q$ and gets a new equation in $q$. Its linear part $11.23q + 0.061$ gives $q$ "fere" $-0.0054$, nearly [@commercium1712, p. 9]. He then puts $q = -0.0054 + r$ in $6.3q^2 + 11.23q + 0.061$, "scilicet primo ejus termino (q³) propter exilitatem suam neglecto" [@commercium1712, p. 10]. That is, he leaves out the first term $q^3$ because it is so small. The three equations of his table are
$$ \begin{aligned} y = 2 + p &: \quad p^3 + 6p^2 + 10p - 1 = 0 , \\ p = 0.1 + q &: \quad q^3 + 6.3q^2 + 11.23q + 0.061 = 0 , \\ q = -0.0054 + r &: \quad 6.3r^2 + 11.16196r + 0.000541708 = 0 . \end{aligned} $$ {#eq:ancl-newton-table}
From the last one he drops $6.3r^2$ and gets "r = −0,000541708/11,16195 = −0,00004853 fere" [@commercium1712, p. 10]. The divisor is printed as 11,16195, where the equation has 11,16196. Both divisors give $-0.00004853$ to the places that Newton keeps.

His table keeps the positive corrections apart from the negative ones [@commercium1712, p. 9]. At the end he subtracts: "Denique negativam partem Quotientis ab Affirmativa subducens habeo 2,09455147 Quotientem quæsitam." [@commercium1712, p. 10] Finally, taking the negative part of the quotient from the positive part, I have $2.09455147$, the quotient sought. So
$$ y \approx 2 + 0.1 - 0.0054 - 0.00004853 = 2.09455147 . $$

Newton also says how many figures to keep. For $q$ he divides "donec tot eliciantur Figuræ, quot locis primæ Figuræ hujus & principalis quotientis exclusive distant" [@commercium1712, p. 9]. In our English: until he has as many figures as there are places between two figures, the two not counted. These are the first figure of $q$ and the first figure of the quotient. The first figure of $q$ stands three places after the first figure 2, so $q$ gets two figures, $-0.0054$. For the next step he wants "ad bis tot figuras tantum quot in quotiente jam reperiuntur una dempta" [@commercium1712, p. 9]. That is, twice as many figures as the quotient has now, less one. The quotient $2.0946$ has five figures, and $2.09455147$ has nine.

He ends with a modest remark. "Hæc Methodus resolvendi Æquationes pervulgata an sit nescio, certe mihi videtur præ reliquis simplex, & usui accommodata." [@commercium1712, p. 10] In our English: I do not know whether this way of solving equations is widely known. But it seems to me simpler than the others, and fit for use.

The package does the same steps with exact fractions. In each step it cuts the polynomial to the degree that Newton keeps, shifts it by the last correction, and solves the linear part.

```go file=examples/F12/calculus/calculus.go region=newton1669
c = Shift(Truncate(c, keep[i]), g) // put y = g + p
d := new(big.Rat).Quo(c[0], c[1])  // the linear part a0 + a1 p = 0
d.Neg(d)                           // gives p = -a0/a1
d = RoundSig(d, sig[i])            // Newton keeps a few digits
root.Add(root, d)
g = d
```

The function `Shift` computes the coefficients of $f(h + p)$ by the scheme of Horner. With the degrees 3, 3, 2 and with 1, 2 and 4 figures, the test gets the three rows of @eq:ancl-newton-table exactly. It gets the corrections $1/10$, $-54/10000$ and $-4853/10^8$, and the value $209455147/10^8$. The unrounded third correction is $-0.0000485316$.

The dropped cube is the main error. The root is $2.0945514815423$, and Newton's value is too small by $1.154 \cdot 10^{-8}$. If we keep $q^3$, the constant of the third row is $0.000541550536$, and the linear term is $11.16204748\,r$. The linear step then gives $2.0945514829$, which is too large by only $1.3 \cdot 10^{-9}$.

## The modern method

Newton's step is the same in each row. He writes $y = g + p$ and keeps the part $a_0 + a_1 p$ of the new polynomial. For a polynomial $f$, the expansion
$$ f(g + p) = f(g) + f^{\prime}(g)\, p + \frac{f^{\prime\prime}(g)}{2}\, p^2 + \dots $$
is exact and finite. So $a_0 = f(g)$ and $a_1 = f^{\prime}(g)$, and the linear part gives $p = -f(g)/f^{\prime}(g)$. This is [[newton-method|Newton's method]] in the form of N1:
$$ x_{k+1} = x_k - \frac{f(x_k)}{f^{\prime}(x_k)} . $$ {#eq:ancl-newton-step}
The point $x_{k+1}$ is where the [[tangent-line|tangent line]] at $(x_k, f(x_k))$ meets the axis. @fig:ancl-newton draws the first step of Newton's example.

::: figure fig:ancl-newton {fig=f12-ancl-newton width=0.6}
The first step of Newton's example $y^3 - 2y - 5 = 0$. At $y = 2$ the value is $-1$ and the slope is $10$. The dashed tangent there meets the axis at $2.1$, which is Newton's $p = 0.1$. The next tangent, at $2.1$, is not drawn: it meets the axis at $2.0945681$. The root is $2.0945514815$.
:::

The package runs @eq:ancl-newton-step in floating point.

```go file=examples/F12/calculus/calculus.go region=newton
xs := []float64{x}
for i := 0; i < n; i++ {
    x -= f(x) / df(x) // the tangent at x meets the axis here
    xs = append(xs, x)
}
return xs
```

From $x_0 = 2$ it gives $2.1$, $2.0945681211$, $2.0945514817$ and $2.0945514815423$. The errors of the first three steps are $5.4485 \cdot 10^{-3}$, $1.66396 \cdot 10^{-5}$ and $1.5589 \cdot 10^{-10}$. So the number of correct places goes from 2 to 4 to 9, and it about doubles in each step. The theorem of N1 on [[newton-method|Newton's method]] gives the reason (@thm:newton-quadratic): near a simple root, $\lvert e_{k+1} \rvert \le K e_k^2$ for a constant $K$. The quotients $e_2/e_1^2 = 0.5605$ and $e_3/e_2^2 = 0.5630$ approach $f^{\prime\prime}(y)/(2f^{\prime}(y)) = 0.5630$ at the root $y$.

Before the rounding, the two forms agree in the first two steps, because Newton keeps the whole polynomial there. For instance, $-0.061/11.23 = -0.0054319$, and $2.1 - 0.0054319 = 2.0945681$ is the second modern step. His rule for the figures also fits the doubling: from five figures he goes to nine. This is our reading of the rule, and Newton does not explain it on pp. 9 and 10.

The restatement loses some things and adds others. Newton does not evaluate a fixed $f$ and its slope. He changes the polynomial in each step, and he keeps the new coefficients. He rounds each correction to a few figures, and in the third step he drops $q^3$. On pp. 9 and 10 he draws no tangent and names no slope. The formula @eq:ancl-newton-step is not on these pages.

## The rule for the binomial

In 1676 Newton wrote two letters for Leibniz. The first has the heading "Epistola prior D. Isaaci Newton" [@commercium1712, p. 49]. It goes to Henry Oldenburg, the secretary of the Royal Society, with the date "13 Junii 1676" [@commercium1712, p. 49]. The heading says that the letter is "cum Illustrissimo Viro D. Godfredo Guilielmo Leibnitio (eo mediante) communicanda" [@commercium1712, p. 49]. That is, Oldenburg is to pass it on to Leibniz.

The letter starts with series. "Fractiones in Infinitas Series reducuntur per Divisionem; & Quantitates Radicales per Extractionem Radicum" [@commercium1712, p. 49]. Fractions become infinite series by division, and radical quantities by the extraction of roots. "Sed Extractiones Radicum multum abbreviantur per hoc Theorema." [@commercium1712, p. 49] But the extractions of roots are much shortened by this theorem:
$$ \begin{aligned} (P + PQ)^{m/n} = P^{m/n} &+ \frac{m}{n}\, AQ + \frac{m - n}{2n}\, BQ \\ &+ \frac{m - 2n}{3n}\, CQ + \frac{m - 3n}{4n}\, DQ + \dots \end{aligned} $$ {#eq:ancl-newton-rule}
The letter prints it in one line, with "&c." at the end [@commercium1712, p. 49].

Newton then gives the meaning of each letter. $P$ is "Primum Terminum quantitatis ejus", the first term of the quantity. $Q$ is "reliquos terminos divisos per primum", the other terms divided by the first [@commercium1712, p. 49]. The exponent $m/n$ may be whole or "(ut ita loquar) Fracta", broken so to speak, and positive or negative [@commercium1712, p. 49]. The same page explains his exponents. He writes $a^{1/2}$, $a^{3/2}$ and $a^{5/3}$ for $\sqrt{a}$, $\sqrt{a^3}$ and the cube root of $a^5$. He writes $a^{-1}$, $a^{-2}$ and $a^{-3}$ for $1/a$, $1/aa$ and $1/aaa$ [@commercium1712, p. 49]. He compares this with the usual $a^2$ and $a^3$ for $aa$ and $aaa$.

The letters $A, B, C, D$ are the terms of the result. "Nempe A pro primo termino P^{m/n}; B pro secundo (m/n)AQ; & sic deinceps." [@commercium1712, p. 50] Namely $A$ is the first term $P^{m/n}$, $B$ the second term $\frac{m}{n} AQ$, and so on. So each term is the term before it, times a number, times $Q$. Newton's first example is $\sqrt{cc + xx}$, with $P = cc$, $Q = xx/cc$, $m = 1$ and $n = 2$ [@commercium1712, p. 50]. The rule gives
$$ \sqrt{c^2 + x^2} = c + \frac{x^2}{2c} - \frac{x^4}{8c^3} + \frac{x^6}{16c^5} - \frac{5x^8}{128c^7} + \frac{7x^{10}}{256c^9} - \dots , $$
as on p. 50. Another example is the fifth root of $c^5 + c^4x - x^5$, which Newton works in two ways. "Prior modus eligendus est si x valde parvum fit; posterior, si valde magnum." [@commercium1712, p. 50] The first way is the one to choose if $x$ is small, the second if $x$ is large.

An editors' footnote on p. 49 adds a date. It says that Newton knew this series for the binomial in 1669, "ex Analysi supra impressa, pag. 19, lin. 19, 20" [@commercium1712, p. 49]. We did not open p. 19, so this is the claim of the editors of 1712. The two pages of the letter give the rule and examples, and no proof.

::: proposition prop:ancl-newton-rule (Newton's rule as the binomial series) {lean="none: a recurrence for the coefficients of the binomial series, proved here by induction"}
Let $m$ and $n \ge 1$ be integers, let $\alpha = m/n$, and let $P > 0$ and $\lvert Q \rvert < 1$ be real. Put $T_0 = P^{\alpha}$ and
$$ T_k = \frac{m - (k - 1)n}{kn}\, T_{k-1} Q \qquad (k \ge 1) . $$
Then $T_k = P^{\alpha} \binom{\alpha}{k} Q^k$ for every $k \ge 0$, and $\sum_{k=0}^{\infty} T_k = (P + PQ)^{\alpha}$.
:::

::: proof
The numbers $T_0, T_1, T_2, T_3$ are Newton's $A, B, C, D$. We first prove the formula for $T_k$ by induction on $k$. For $k = 0$ it says $T_0 = P^{\alpha}$, since $\binom{\alpha}{0} = 1$. Let $k \ge 1$, and assume $T_{k-1} = P^{\alpha} \binom{\alpha}{k-1} Q^{k-1}$. The factor of the rule is
$$ \frac{m - (k-1)n}{kn} = \frac{\alpha - k + 1}{k} , $$
and the binomial coefficients satisfy $\binom{\alpha}{k} = \binom{\alpha}{k-1} \frac{\alpha - k + 1}{k}$. So
$$ T_k = \frac{\alpha - k + 1}{k}\, P^{\alpha} \binom{\alpha}{k-1} Q^{k-1} \cdot Q = P^{\alpha} \binom{\alpha}{k} Q^k . $$
For the sum, the [[binomial-series|binomial series]] (@thm:binomial-series) holds for the rational exponent $\alpha = m/n$ and for $\lvert Q \rvert < 1$. It gives
$$ \sum_{k=0}^{\infty} T_k = P^{\alpha} \sum_{k=0}^{\infty} \binom{\alpha}{k} Q^k = P^{\alpha} (1 + Q)^{\alpha} . $$
Since $P > 0$ and $1 + Q > 0$, the rules for rational powers of positive numbers give $P^{\alpha}(1 + Q)^{\alpha} = (P(1 + Q))^{\alpha} = (P + PQ)^{\alpha}$.
:::

For $\sqrt{c^2 + x^2}$ with $\lvert x \rvert < c$, the proposition gives the series of p. 50. The factors $\frac12$, $-\frac14$, $-\frac36$, $-\frac58$ of the rule make the coefficients $1$, $\frac12$, $-\frac18$, $\frac1{16}$, $-\frac{5}{128}$. The package computes the coefficients $\binom{\alpha}{k}$ by the same recurrence. For $\alpha = \frac12$ its test gets $1, \frac12, -\frac18, \frac1{16}, -\frac{5}{128}$, and it checks that the square of the series is $1 + x$ up to $x^4$. In Newton's fourth example, the cube root of $(d + e)^4$, the rule gives $d^{4/3} + \frac43 e d^{1/3} + \frac{2e^2}{9d^{2/3}} - \frac{4e^3}{81d^{5/3}}$, as the letter prints it [@commercium1712, p. 50].

The proposition adds a condition that the letter does not state. The series converges only for $\lvert Q \rvert < 1$. Newton's remark on the fifth root of $c^5 + c^4x - x^5$ comes near to this. He chooses $P$ by the size of $x$, but he states no bound.

## Fluxions and the dotted letters

The preface of 1712 sets the words of the two men side by side. "Augmenta hæc appellat D. Newtonus Particulas & Momenta; D. Leibnitius autem Infinitesimales, Indivisibiles & Differentias." [@commercium1712] Newton calls these increments particles and moments, Leibniz infinitesimals, indivisibles and differences. "Quantitates augescentes appellat D. Newtonus Fluentes; D. Leibnitius autem Summas." [@commercium1712] Newton calls the growing quantities fluents, Leibniz sums. And "velocitates augmenti appellat D. Newtonus Fluxiones", Newton calls the speeds of growth fluxions [@commercium1712].

Newton's own words are in the Tractatus de quadratura curvarum, which was printed with the Opticks of 1704. "Quantitates indeterminatas ut motu perpetuo crescentes vel decrescentes, id est ut fluentes vel defluentes in sequentibus considero" [@newton1704quad, p. 170]. In what follows I take indeterminate quantities as growing or shrinking by a continual motion, that is, as flowing. He marks them "literis z, y, x, v", and their "fluxiones seu celeritates crescendi" by the same letters with dots [@newton1704quad, p. 170]. So the fluxions of $z, y, x, v$ are $\dot{z}, \dot{y}, \dot{x}, \dot{v}$. The same page writes the fluxion of a fluxion with two dots.

In our terms, a flowing quantity $x$ is a function of a time $t$. Its **fluxion** is the speed of its growth,
$$ \dot{x} = \frac{dx}{dt} . $$
If $y$ is a function of $x$ and $\dot{x} \ne 0$, the chain rule gives $\dot{y} = \frac{dy}{dx} \dot{x}$. So the ratio of two fluxions is the [[derivative]]: $\dot{y}/\dot{x} = dy/dx$. The ratio does not depend on the choice of the time.

On p. 169 Newton finds the fluxion of $x^n$. The quantity $x$ grows by $o$, and $x^n$ grows by $nox^{n-1} + \frac{nn - n}{2} oox^{n-2} + \dots$. The two increments are to each other as $1$ to $nx^{n-1} + \frac{nn-n}{2} ox^{n-2} + \dots$ [@newton1704quad, p. 169]. Then "Evanescant jam augmenta illa, & eorum ratio ultima erit 1 ad nx^{n−1}" [@newton1704quad, p. 169]. Now let the increments vanish, and their last ratio is $1$ to $nx^{n-1}$. So the fluxion of $x$ is to the fluxion of $x^n$ as $1$ to $nx^{n-1}$. In our terms, the derivative of $x^n$ is $nx^{n-1}$. We did not open p. 168, where the argument starts.

Newton says why he argues in this way. "volui ostendere quod in Methodo Fluxionum non opus sit figuras infinite parvas in Geometriam introducere" [@newton1704quad, p. 169]. I wanted to show that the method of fluxions does not need to bring infinitely small figures into geometry. He adds that the analysis can still be done "in figuris quibuscunq; seu finitis seu infinite parvis" [@newton1704quad, p. 169]. That is, in any figures, finite or infinitely small, "modo caute procedas", if you go with care [@newton1704quad, p. 169].

The restatement loses the motion. For Newton a fluent flows in time, and a fluxion is a speed. Our derivative needs no time, and $dx/dt$ is a limit of quotients of numbers. Newton's "ratio ultima" is the ratio of the increments at the moment when they vanish. He gives no $\varepsilon$ and no definition of the limit. The print of 1704 is the earliest place of the dotted letters that we opened, and we give no earlier date for them.

## The anagram

Newton's second letter for Leibniz is dated 24 October 1676 [@commercium1712, p. 67]. In it he describes his methods and then hides their base. "Fundamentum harum Operationum, satis obvium quidem, (quoniam jam non possum Explicationem ejus prosequi,) sic potius celavi 6accdæ13eff7i3l9n4o4qrr4s9t12vx." [@commercium1712, p. 72] In our English: the base of these operations is plain enough. Since I cannot now go on to explain it, I have rather hidden it thus.

The string counts letters. It says: 6 times a, twice c, one d, one æ, 13 times e, and so on to one x. A footnote of the editors of 1712 gives the sentence: "Hoc est, Data Æquatione quotcunque fluentes quantitates involvente, Fluxiones invenire; & vice versa." [@commercium1712, p. 72] That is: given an equation that involves any number of flowing quantities, to find the fluxions, and conversely. The edition of J.-B. Biot and F. Lefort prints the same string and refers it to p. 72, line 25, of the edition of 1712 [@biotlefort1856, p. 128].

The package counts the letters of the sentence. The print has one letter for u and v, and one for i and j, so the count joins them. It counts æ as one letter, and it skips spaces and signs.

```go file=examples/F12/calculus/calculus.go region=letters
count := map[rune]int{}
for _, r := range strings.ToLower(s) {
    switch {
    case r == 'u':
        r = 'v' // the print has one letter for u and v
    case r == 'j':
        r = 'i'
    case r != 'æ' && !unicode.IsLetter(r):
        continue
    }
    count[r]++
}
return count
```

The test takes the sentence "Data æquatione quotcunque fluentes quantitates involvente fluxiones invenire et vice versa", with "et" for the sign "&". It parses the string of p. 72 as well. Both give the same counts:

1. a 6, c 2, d 1, æ 1, e 13, f 2, i 7 and l 3;
2. n 9, o 4, q 4, r 2, s 4, t 9, v 12 and x 1.

That is 80 letters of 16 kinds. If we write "ae" for æ, the counts of a and e become 7 and 14, and the sentence no longer fits the string. So the string needs the letter æ, and the Latin "et" for "&".

The anagram hides the sentence, and the sentence does not state the method. It names the two problems of the calculus. The first is to find the fluxions from an equation between fluents. The second, "vice versa", is to find the fluents from the fluxions. @sec:ancl-leibniz turns to Leibniz, who printed his own rules in 1684.

::: check chk:ancl-newton

1. Put $y = 2 + p$ in $y^3 - 2y - 5$, and check that you get $p^3 + 6p^2 + 10p - 1$.
2. Use @eq:ancl-newton-rule with $P = 1$, $Q = x$, $m = 1$ and $n = 3$ to find $(1 + x)^{1/3}$ up to $x^3$. Compare with $1 + \frac{x}{3} - \frac{x^2}{9} + \frac{5x^3}{81}$.
3. Write "ae" for æ in the sentence of the anagram. Which counts change, and why does the string of p. 72 then not fit?
:::
