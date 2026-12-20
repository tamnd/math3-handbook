---
title: Short descriptions
---

A program that prints a string is a description of it. This section fixes the strings, the machines and the length of a shortest description, and shows that the choice of the machine matters only up to a constant.

## Strings and machines

A string is a finite word over $\{ 0, 1 \}$, and $|x|$ is its length. We list the strings by length and then in the order of binary numbers: $\varepsilon, 0, 1, 00, 01, \dots$. The string number $n$ is $\mathrm{str}(n)$, the binary digits of $n + 1$ without the leading $1$. So $\mathrm{str}(4) = 01$, since $5$ is $101$ in binary. The inverse is $\mathrm{num}(x)$, the binary number $1x$ minus $1$. There are $2^k$ strings of length $k$, and $|\mathrm{str}(n)| = \lfloor \log_2(n + 1) \rfloor$.

A program read from a tape needs to know where its parts end. For a string $s$ let $\hat{s} = 1^{|s|} \, 0 \, s$, of length $2|s| + 1$. A reader counts the $1$s up to the first $0$ and then reads that many bits. So no $\hat{s}$ is a proper prefix of another $\hat{t}$, and $\hat{s} \, p$ splits into $s$ and $p$ in only one way. For a number $e$ we write $\hat{e}$ for the code of $\mathrm{str}(e)$.

::: definition def:kolm-complexity (Machine, complexity)
A *machine* is a partial computable function $M$ from strings to strings, that is, $M(p) = \mathrm{str}(f(\mathrm{num}(p)))$ for a computable $f \colon \mathbb{N} \rightharpoonup \mathbb{N}$. When $M(p) = x$, the string $p$ is an *$M$-description* of $x$. The complexity of $x$ for $M$ is
$$ C_M(x) = \min \{ |p| : M(p) = x \}, $$
or $\infty$ when $x$ has no $M$-description. Let $M_e(p) = \mathrm{str}(\varphi_e(\mathrm{num}(p)))$, and let $U(\hat{e} \, p) = M_e(p)$, with $U$ undefined on strings not of this form. The **Kolmogorov complexity** of $x$ is $C(x) = C_U(x)$.
:::

Every machine is $M_e$ for some $e$, so $U$ runs every machine. $U$ is a machine, because the universal function is computable (@thm:halt-universal): on input $q$, read $\hat{e}$ from the front of $q$, then run program $e$ on the rest. Every string has a $U$-description, so $C(x)$ is a number.

## A small description language

The machine $D$ has two kinds of programs. The program $1u$ prints $u$. The program $0 \, \hat{s} \, u$ prints $u$ repeated $\mathrm{num}(s)$ times. Other programs have no output. In Go, `RunD` is the machine, and `DescribeD` finds a shortest $D$-description: the literal $1x$, or $u$ repeated, for each block $u$ with $x = u^k$.

::: algorithm alg:kolm-upper (Upper bounds on $C$)
Input: a string $x$ of length $n$.

1. Let $p = 1x$.
2. For each divisor $d$ of $n$ with $x = u^{n/d}$ for the first $d$ bits $u$ of $x$: if $q = 0 \, \widehat{n/d} \, u$ is shorter than $p$, set $p \leftarrow q$.
3. Return $p$, a shortest $D$-description of $x$. A second bound is $8$ times the number of bytes that `compress/flate` makes of $x$ (@sec:kolm-uses).
:::

```go file=examples/F5/kolm/kolm.go region=describe
best := "1" + x
n := len(x)
for d := 1; d <= n; d++ {
    if n%d != 0 || strings.Repeat(x[:d], n/d) != x {
        continue
    }
    p := "0" + Code(Str(n/d)) + x[:d]
    if len(p) < len(best) {
        best = p
    }
}
return best
```

For the pattern $(01)^{32}$ of @fig:kolm-opening the count is $k = 32$, $\mathrm{str}(32) = 00001$ and $\widehat{32} = 11111000001$, so the program $0 \, \widehat{32} \, 01$ has $1 + 11 + 2 = 14$ bits. The digits of $\pi$ and the flips have no period, and their shortest $D$-descriptions are the literals, of $65$ bits. So $C_D$ is computable, but it sees only one kind of pattern.

## The invariance theorem

A better machine finds more patterns. The machine $U$ is as good as every machine, up to a constant.

::: theorem thm:kolm-invariance (Invariance theorem)
For every machine $M$ there is a constant $c_M$ such that $C(x) \le C_M(x) + c_M$ for every string $x$. If $e$ is an index of $M$, one can take $c_M = |\hat{e}| = 2 \lfloor \log_2(e + 1) \rfloor + 1$.
:::

::: proof
Let $M = M_e$. If $M(p) = x$, then $U(\hat{e} \, p) = M_e(p) = x$, and $|\hat{e} \, p| = |\hat{e}| + |p|$. Take $p$ of length $C_M(x)$.
:::

This is the **invariance theorem**. The constant depends on $M$ and on the choice of $U$, not on $x$. Another machine $U'$ built in the same way from another numbering also satisfies the theorem. Then $C_U \le C_{U'} + c$ and $C_{U'} \le C_U + c'$, so $|C_U(x) - C_{U'}(x)| \le \max(c, c')$ for all $x$. Statements about $C$ "up to an additive constant" do not depend on the choice. @fig:kolm-invariance shows the proof.

::: figure fig:kolm-invariance {fig=f5-kolm-invariance width=0.9}
The proof of the invariance theorem. A description $p$ of $x$ for the machine $M_e$ becomes the description $\hat{e} \, p$ of $x$ for $U$. The cost is $|\hat{e}|$ bits, the same for every $x$.
:::

::: proposition prop:kolm-upper (Upper bounds)
1. There is a constant $c$ with $C(x) \le |x| + c$ for every $x$.
2. For every computable $f$ from strings to strings there is a constant $c_f$ with $C(f(x)) \le C(x) + c_f$ for every $x$.
:::

::: proof
1. Apply @thm:kolm-invariance to the machine $M(p) = p$, for which $C_M(x) = |x|$.
2. Let $M(p) = f(U(p))$. Then $M$ is a machine, and a $U$-description $p$ of $x$ is an $M$-description of $f(x)$. So $C_M(f(x)) \le C(x)$, and @thm:kolm-invariance gives the claim.
:::

By part 1 and @thm:kolm-invariance for $D$, $C(x) \le \min(|x|, C_D(x)) + c$. For $x = (01)^k$ this gives $C(x) \le 2 \log_2(k + 1) + c'$, far below $|x| = 2k$.

::: check chk:kolm-descriptions
1. Compute $\mathrm{str}(10)$, $\mathrm{num}(110)$ and the code $\hat{s}$ of $s = 110$.
2. What does $D$ print on $0 \, 100 \, 1$ and on $0 \, 10$?
3. Why does the invariance theorem not give $C(x) \le C_M(x)$, with no constant?
:::
