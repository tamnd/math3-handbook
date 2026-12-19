---
title: Gödel numbering
---

A formula of $\mathcal{L}_A$ is a finite string of symbols, and a derivation is a finite tree of formulas. To let arithmetic speak about them, we give each one a number, from which it can be read back. Any coding with this property would do. We use the coding by powers of primes, because F1 proved that factorization into primes is unique (@thm:fundamental-theorem-arithmetic).

## Codes of sequences

Let $p_1 = 2$, $p_2 = 3$, $p_3 = 5$, and in general let $p_i$ be the $i$-th prime.

::: definition def:inc-godel-number (Gödel number)
1. The *code* of a finite sequence $(a_1, \dots, a_k)$ of natural numbers is
$$ \langle a_1, \dots, a_k \rangle = p_1^{a_1 + 1} \, p_2^{a_2 + 1} \cdots p_k^{a_k + 1} , $$
and the code of the empty sequence is $\langle \rangle = 1$.
2. Each symbol $s$ of the official strings of $\mathcal{L}_A$ gets the number $\# s$ of the table below. The variable $v_i$ gets $\# v_i = 17 + i$.
3. The **Gödel number** of a string $s_1 s_2 \cdots s_k$ of symbols is $\ulcorner s_1 \cdots s_k \urcorner = \langle \# s_1, \dots, \# s_k \rangle$. In particular each term and each formula has a Gödel number.
:::

::: lean def:inc-godel-number
:::

| Symbol | Number | Symbol | Number | Symbol | Number |
|---|---|---|---|---|---|
| $\bot$ | $1$ | $\forall$ | $7$ | $0$ | $12$ |
| $\neg$ | $2$ | $\exists$ | $8$ | $S$ | $13$ |
| $\wedge$ | $3$ | $=$ | $9$ | $+$ | $14$ |
| $\vee$ | $4$ | $($ | $10$ | $\cdot$ | $15$ |
| $\to$ | $5$ | $)$ | $11$ | $<$ | $16$ |
| $\leftrightarrow$ | $6$ | | | $v_i$ | $17 + i$ |

The assignment of numbers to symbols, and to formulas through them, is called a **Gödel numbering**. The exponent is $a_i + 1$ and not $a_i$ so that an entry $0$ still leaves its prime in the code. Then the length of the sequence can be read from the code.

::: example ex:inc-codes (Some Gödel numbers)
1. The formula $\bot$ has the number $\langle 1 \rangle = 2^2 = 4$, and $\neg \bot$ has the number $\langle 2, 1 \rangle = 2^3 \cdot 3^2 = 72$.
2. The formula $0 = 0$ is the official string $= 0 \, 0$. Its number is $\langle 9, 12, 12 \rangle = 2^{10} \cdot 3^{13} \cdot 5^{13} = 1\,992\,903\,750\,000\,000\,000$.
3. Write $x$ for $v_0$. The formula $\neg (S(x) = 0)$ is the official string $\neg = S v_0 \, 0$, so its number is $\langle 2, 9, 13, 17, 12 \rangle = 2^3 \cdot 3^{10} \cdot 5^{14} \cdot 7^{18} \cdot 11^{13}$, a number with $45$ digits. @fig:inc-coding shows the computation.
:::

::: figure fig:inc-coding {fig=f2-inc-coding width=0.95}
The Gödel number of $\neg (S(x) = 0)$. The official string has five symbols. Each symbol is looked up in the table of numbers, the $i$-th number $a_i$ becomes the exponent $a_i + 1$ of the $i$-th prime, and the product is the Gödel number.
:::

The numbers are large, but their size does not matter. We never compute with them by hand beyond small examples. What matters is that they determine what they code.

::: proposition prop:inc-coding-injective (The coding is injective)
1. If $\langle a_1, \dots, a_k \rangle = \langle b_1, \dots, b_m \rangle$, then $k = m$ and $a_i = b_i$ for each $i$.
2. A number $n$ is the code of a sequence if and only if $n \geq 1$ and each of $p_1, \dots, p_k$ divides $n$, where $p_k$ is the largest prime that divides $n$.
3. Different strings have different Gödel numbers. In particular, different formulas have different Gödel numbers.
:::

::: proof
1. The prime $p_i$ divides $\langle a_1, \dots, a_k \rangle$ exactly $a_i + 1$ times for $i \leq k$, and not at all for $i > k$. By unique factorization, the two codes have the same primes with the same exponents. So $k$, the number of primes that divide the code, equals $m$, and $a_i + 1 = b_i + 1$.
2. A code has the form stated, with $p_1, \dots, p_k$ dividing it. Conversely, if $n$ has this form, let $e_i \geq 1$ be the number of times that $p_i$ divides $n$. Then $n = \langle e_1 - 1, \dots, e_k - 1 \rangle$. For $n = 1$ the list of primes is empty, and $n$ codes the empty sequence.
3. Different symbols have different numbers in the table. Two strings with the same Gödel number have the same sequence of symbol numbers by part 1, so they are the same string. Formulas are strings (@def:fol-formula).
:::

::: lean prop:inc-coding-injective
:::

Part 2 gives a procedure: divide $n$ by $2, 3, 5, \dots$ in turn, count how often each prime divides, and stop when the quotient is $1$. The number $100 = 2^2 \cdot 5^2$ is not a code, because $5$ divides it and $3$ does not. The number $108 = 2^2 \cdot 3^3$ codes the sequence $(1, 2)$, which is the string $\bot \neg$. This string is not a formula, so $108$ is not the Gödel number of a formula.

## Encoding and decoding

The package examples/F2/godel codes the formulas of the package examples/F2/fol of Chapter 5. It writes $x, y, z, u, w$ for $v_0, \dots, v_4$, and v5, v6, and so on for the other variables.

::: algorithm alg:inc-encode (Gödel number of a formula)
Input: a formula $\varphi$ of $\mathcal{L}_A$. Output: $\ulcorner \varphi \urcorner$.

1. write $\varphi$ as its official string: terms and atomic formulas in Polish form, parentheses only around a binary connective
2. replace each symbol $s$ by its number $\# s$, to get $a_1, \dots, a_k$
3. return $p_1^{a_1 + 1} \cdots p_k^{a_k + 1}$, computed with numbers of any size
:::

```go file=examples/F2/godel/godel.go region=encode

// Encode is the Gödel number of f: the code of the sequence of the codes of the symbols of its official string.
func Encode(f *fol.Formula) (*big.Int, error) {
    syms, err := Symbols(f)
    if err != nil {
        return nil, err
    }
    codes := make([]int64, len(syms))
    for i, s := range syms {
        if c, ok := Code[s]; ok {
            codes[i] = c
        } else {
            v, _ := strconv.ParseInt(s[1:], 10, 64) // s is v0, v1, ...
            codes[i] = VarBase + v
        }
    }
    return Seq(codes), nil
}
```

::: algorithm alg:inc-decode (The formula of a number)
Input: a number $n$. Output: the formula $\varphi$ with $\ulcorner \varphi \urcorner = n$, or the answer that there is none.

1. divide $n$ by $p_1, p_2, \dots$ in turn as in part 2 of @prop:inc-coding-injective; if $n$ is not a code, stop with "none"
2. turn the exponents $e_1, \dots, e_k$ into the symbols with the numbers $e_1 - 1, \dots, e_k - 1$; if a number has no symbol, stop with "none"
3. read a formula from the string, from left to right, where the first symbol fixes the form, as in the proof of @prop:fol-formula-readability; if the reading fails or symbols are left over, stop with "none"
:::

Step 3 never needs to go back. A formula that starts with $=$ or $<$ is followed by two terms, and $\neg$ by a formula. A quantifier is followed by a variable and a formula, and $($ by a formula, a connective, a formula and $)$. A term that starts with $S$ is followed by one term, and $+$ or $\cdot$ by two. The listing gives this reader.

```go file=examples/F2/godel/godel.go region=decode

// term reads a term in Polish form: a variable, 0, S t, + t u or · t u.
func (r *reader) term() (*fol.Term, error) {
    s, isVar, err := r.next()
    if err != nil {
        return nil, err
    }
    n, ok := Lang.Funcs[s]
    if isVar {
        return fol.V(s), nil
    } else if !ok {
        return nil, fmt.Errorf("godel: a term cannot start with %s", s)
    }
    args := make([]*fol.Term, n)
    for i := range args {
        if args[i], err = r.term(); err != nil {
            return nil, err
        }
    }
    return fol.F(s, args...), nil
}

// formula reads a formula: ⊥, = t u, < t u, ¬φ, (φ ∘ ψ), ∀v φ or ∃v φ. The first symbol fixes the form, so the
// reader never goes back.
func (r *reader) formula() (*fol.Formula, error) {
    s, isVar, err := r.next()
    if err != nil {
        return nil, err
    }
    switch {
    case isVar:
        return nil, fmt.Errorf("godel: a formula cannot start with the variable %s", s)
    case s == "⊥":
        return fol.Falsum(), nil
    case s == "=" || s == "<":
        t, err := r.term()
        if err != nil {
            return nil, err
        }
        u, err := r.term()
        if err != nil {
            return nil, err
        }
        if s == "=" {
            return fol.Equals(t, u), nil
        }
        return fol.R("<", t, u), nil
    case s == "¬":
        a, err := r.formula()
        if err != nil {
            return nil, err
        }
        return fol.Neg(a), nil
    case s == "∀" || s == "∃":
        x, isVar, err := r.next()
        if err != nil || !isVar {
            return nil, fmt.Errorf("godel: a quantifier must be followed by a variable")
        }
        a, err := r.formula()
        if err != nil {
            return nil, err
        }
        if s == "∀" {
            return fol.Forall(x, a), nil
        }
        return fol.Exists(x, a), nil
    case s == "(":
        a, err := r.formula()
        if err != nil {
            return nil, err
        }
        c, _, err := r.next()
        k, ok := map[string]fol.Kind{"∧": fol.And, "∨": fol.Or, "→": fol.Imp, "↔": fol.Iff}[c]
        if err != nil || !ok {
            return nil, fmt.Errorf("godel: a binary connective is missing")
        }
        b, err := r.formula()
        if err != nil {
            return nil, err
        }
        if c, _, err := r.next(); err != nil || c != ")" {
            return nil, fmt.Errorf("godel: a closing parenthesis is missing")
        }
        return fol.Binary(k, a, b), nil
    }
    return nil, fmt.Errorf("godel: a formula cannot start with %s", s)
}
```

The tests decode the number of each formula of arithmetic from Chapter 5 and of each axiom of $\mathsf{Q}$, and check that the result is the formula. They also check the numbers of @ex:inc-codes, and that $100$ and $108$ are refused.

## Codes of derivations

A derivation is a tree. Its root carries the conclusion, its leaves carry assumptions, and each other node is a step of a rule. Number the rules of Chapters 3 and 6 as $1, 2, \dots, r$ in a fixed order, and give the assumption leaf the number $0$. The code of a derivation $D$ is defined by recursion on the tree:

- if $D$ is an assumption $\varphi$ with the label $n$, then $\ulcorner D \urcorner = \langle 0, n, \ulcorner \varphi \urcorner \rangle$;
- if $D$ ends with a step of the rule numbered $j$, with the label $n$ ($n = 0$ when the rule discharges nothing), the conclusion $\varphi$ and the premises $D_1, \dots, D_m$, then $\ulcorner D \urcorner = \langle j, n, \ulcorner \varphi \urcorner, \ulcorner D_1 \urcorner, \dots, \ulcorner D_m \urcorner \rangle$.

So the code of a derivation is a code of codes. By part 1 of @prop:inc-coding-injective and induction on the tree, the code determines the derivation. Each entry of a code is smaller than the code, so the codes of the premises are smaller than $\ulcorner D \urcorner$.

::: proposition prop:inc-derivation-check (Checking derivations by numbers)
Let $T$ be a set of sentences of $\mathcal{L}_A$ such that a program decides, for each number, whether it is the Gödel number of a sentence of $T$. Then a program decides, for each pair of numbers $(n, m)$, whether $n$ is the code of a derivation whose conclusion has the Gödel number $m$ and whose open assumptions are all in $T$. Each loop of this program runs over numbers below a bound that is computed from $n$ and $m$ before the loop starts.
:::

::: proof
The program factors $n$ as in @alg:inc-decode, by trial division with the primes up to $n$. It reads off the rule number, the label and the number of the conclusion, and it decodes the conclusion. It treats the entries for the premises in the same way, by recursion, and these entries are smaller than $n$. If each step succeeds, it has the tree. It runs the checker of Chapter 6 (@alg:fnd-eigenvariable) on the tree, which visits each node a bounded number of times. Last, it tests each open assumption with the program for $T$, and it compares the number of the conclusion with $m$. Each search in this description runs over numbers below $n$ or below $m$, or over the nodes of the tree, which are fewer than $n$.
:::

The last sentence of the proposition matters in @sec:inc-representable. A program whose loops all have bounds fixed in advance cannot run forever. The program for $T$ must have the same property for the statement to hold as written. For $T = \mathsf{Q}$ the test is a comparison with eight numbers. For $T = \mathsf{PA}$ it also tests whether a sentence is an induction axiom $\mathrm{I}_\varphi$, which is a check of the shape of the string.

::: check chk:inc-numbering
1. Compute the Gödel numbers of the formulas $\neg \neg \bot$ and $0 < 0$, as products of prime powers.
2. Is $2^3 \cdot 3^2 \cdot 7^2$ the code of a sequence? Is $2 \cdot 3 \cdot 5$?
3. Why does @prop:inc-derivation-check need a program that decides membership in $T$, and not only a program that lists $T$?
:::
