---
title: Exercises
---

::: exercise exr:tlrn-and-two {level=1}
Let $\mathrm{AND}_2$ be $-1$ only at $(-1, -1)$. Find its four coefficients and its acceptance by the BLR test. Check the result by a count of the accepted pairs among the $16$ pairs $(x, y)$. Which parities are closest to $\mathrm{AND}_2$?
:::

::: exercise exr:tlrn-two-parities {level=1}
Let $S \ne T$. Show that $\operatorname{dist}(\chi_S, \chi_T) = \frac{1}{2}$. Deduce that a function $f$ is $\delta$-close to at most one parity when $\delta < \frac{1}{4}$.
:::

::: exercise exr:tlrn-acceptance-one {level=1}
Let $f \colon \{-1, 1\}^n \to \{-1, 1\}$ pass the BLR test with probability $1$. Show that $f$ is a parity in two ways: with @prop:wcub-homomorphisms, and with @lem:tlrn-blr-acceptance.
:::

::: exercise exr:tlrn-dictator-concentration {level=1}
Let $0 \le \varepsilon < 1$ and $1 \le k \le n$.

1. Up to which degrees is the dictator $x_i$ $\varepsilon$-concentrated?
2. Up to which degrees is $\chi_S$ with $\lvert S \rvert = k$ $\varepsilon$-concentrated?
3. Compare with the degree that @prop:tlrn-influence gives for $\chi_S$.
:::

::: exercise exr:tlrn-and-norm {level=1}
Let $n \ge 1$ and let $\mathrm{AND}_n$ be $-1$ only at $(-1, \dots, -1)$. Show that $\lVert \widehat{\mathrm{AND}_n} \rVert_1 = 3 - 2^{2-n}$. Compare with the bound of @prop:tlrn-one-norm for a decision tree of $\mathrm{AND}_n$.
:::

::: exercise exr:tlrn-always-rejected {level=2}
Find all $f \colon \{-1, 1\}^n \to \{-1, 1\}$ that the BLR test rejects with probability $1$.
:::

::: exercise exr:tlrn-random {level=2}
Choose $f$ uniformly among all functions $\{-1, 1\}^n \to \{-1, 1\}$, so that the $2^n$ values are independent fair signs. Let $A$ be the acceptance of $f$ by the BLR test, and let $T = 2A - 1 = \mathbb{E}_{x, y}[f(x) f(y) f(xy)]$.

1. Show that $\mathbb{E}[A] = \frac{1}{2}$. Hint: the three points $x$, $y$ and $xy$ are distinct unless $x = \mathbf{1}$, $y = \mathbf{1}$ or $x = y$, where $\mathbf{1} = (1, \dots, 1)$.
2. Show that $\mathbb{E}[T^2] = 16^{-n} c_n$, where $c_n$ counts the $4$-tuples $(x, y, x', y')$ such that each point appears an even number of times among $x, y, xy, x', y', x'y'$.
3. Show that $c_n = (3 \cdot 2^n - 2)^2 + 6 (2^n - 1)(2^n - 2)$. So $\operatorname{Var}(A) \le \frac{15}{4} \cdot 4^{-n}$.
4. Bound $\Pr[\lvert A - \frac{1}{2} \rvert \ge 0.01]$ for $n = 20$.
:::

::: exercise exr:tlrn-repeat {level=2}
Let $0 < \varepsilon < 1$ and $k = \lceil \ln 3 / \varepsilon \rceil$. Run the BLR test $k$ times with fresh $x$ and $y$, and accept when all $k$ runs accept. Show that this is a tester for the parities with distance $\varepsilon$, in the sense of @sec:tlrn-blr.
:::

::: exercise exr:tlrn-bent {level=2}
Let $k \ge 1$.

1. Show that $\mathrm{IP}_{2k}$ with $\theta = 2^{-k}$ reaches the bound $1/\theta^2$ of @prop:tlrn-large-coefficients.
2. Let $f$ be Boolean, and let exactly $1/\theta^2$ sets have $\lvert \hat{f}(S) \rvert \ge \theta$. Show that these coefficients are $\pm \theta$ and that all the other coefficients are $0$.
3. Find all Boolean $f$ on $2$ bits with four coefficients of absolute value at least $\frac{1}{2}$.
:::

::: exercise exr:tlrn-sign {level=2}
Let $f$ be Boolean and $h$ real, both on $\{-1, 1\}^n$. The proof of @thm:tlrn-low-degree shows that $\Pr[f \ne \operatorname{sgn} h] \le \mathbb{E}[(f - h)^2]$.

1. Give $f$ and $h$ with $0 < \Pr[f \ne \operatorname{sgn} h] = \mathbb{E}[(f - h)^2] < 1$.
2. Let $h$ have values in $[-1, 1]$. At each $x$, let $H(x)$ be a random sign with mean $h(x)$, independent of the other points. Show that $\Pr[f \ne H] = \frac{1}{2} \mathbb{E}\lvert f - h \rvert \le \frac{1}{2} \sqrt{\mathbb{E}[(f - h)^2]}$.
3. For which values of $\mathbb{E}[(f - h)^2]$ is the second bound better than the first?
:::

::: exercise exr:tlrn-dnf-size {level=2}
Let $f$ have a DNF of size $s$, and let $0 < \varepsilon \le 1$.

1. Remove all terms with more than $\log_2(s/\varepsilon)$ literals. Show that the new formula computes a $g$ with $\operatorname{dist}(f, g) \le \varepsilon$.
2. Show that $W^{>d}[f] \le 2 W^{>d}[g] + 8 \operatorname{dist}(f, g)$ for each $d$.
3. Deduce that $f$ is $10\varepsilon$-concentrated up to degree $2 \log_2(s/\varepsilon)/\varepsilon$.
:::

::: exercise exr:tlrn-majority-five {level=2 compute=true}
Let $f(x) = \mathrm{Maj}_5(x_1, \dots, x_5)$ on $15$ bits.

1. Find $W^1[f]$ and $W^{>1}[f]$. Show that the sign of the degree-1 part of $f$ is $f$.
2. Use `Examples` and `LowDegree` of examples/D9/learn with $d = 1$, $2000$ examples and the seed $(15, 2000)$. Report the estimates and the error of $\operatorname{sgn} g$.
3. @thm:tlrn-low-degree promises only a distance less than $2 W^{>1}[f]$. Explain the error you found with the margin $\lvert \sum_{i \le 5} x_i \rvert \ge 1$.
:::

::: exercise exr:tlrn-halfspaces {level=2}
Let $h_1, \dots, h_k$ be linear threshold functions on $n$ bits, let $G \colon \{-1, 1\}^k \to \{-1, 1\}$, and let $f(x) = G(h_1(x), \dots, h_k(x))$.

1. Show that $\operatorname{NS}_\delta[f] \le \sum_j \operatorname{NS}_\delta[h_j]$.
2. Let $0 < \varepsilon \le 1$. Show that $f$ is $\varepsilon$-concentrated up to degree $27k^2/(2\varepsilon^2)$.
3. Give this degree for the intersection of two halfspaces and $\varepsilon = 0.1$.
:::

::: exercise exr:tlrn-pairwise {level=3}
Let $f$ have distance $\eta$ from $\chi_S$.

1. Let $E$ be the set where $f \ne \chi_S$. Show that the BLR test rejects exactly when an odd number of the points $x$, $y$ and $xy$ lie in $E$.
2. Show that any two of the three points are independent and uniform.
3. Show that $\Pr[\text{reject}] \ge 3\eta - 6\eta^2$. Hint: for numbers $a, b, c \in \{0, 1\}$, check that $[a + b + c \text{ odd}] \ge a + b + c - 2(ab + bc + ca)$.
4. For which $\eta$ is this better than @thm:tlrn-blr?
:::

::: exercise exr:tlrn-constant {level=3}
Let $k \ge 3$.

1. Show that $\operatorname{NS}_\delta[\chi_{[k]}] = \frac{1}{2}(1 - (1 - 2\delta)^k)$.
2. Let $C$ be a constant with $W^{\ge 1/\delta}[f] \le C \operatorname{NS}_\delta[f]$ for all $n$, all Boolean $f$ and all $0 < \delta \le \frac{1}{2}$. Show that $C \ge \frac{2}{1 - e^{-2}}$.
3. Show the same for the form $W^{> 1/\delta}[f] \le C \operatorname{NS}_\delta[f]$ of @prop:tlrn-noise. Hint: take $\delta = 2/(2k - 1)$.
:::

::: exercise exr:tlrn-one-way {level=3}
A map $g$ on $n$-bit strings is *one-way* if a fast program computes it, but no fast program finds a preimage of $g(x)$ for a fair part of the $x$. Write $S(x) = \{i : x_i = -1\}$. Let a program $P$ that makes no random choices get $g(x)$ and a uniform $r \in \{-1, 1\}^n$, output a sign, and satisfy

$$ \Pr_{x, r}[P(g(x), r) = \chi_{S(x)}(r)] \ge \frac{1}{2} + \gamma , \qquad 0 < \gamma \le \frac{1}{2} . $$

1. Call $x$ good if $\Pr_r[P(g(x), r) = \chi_{S(x)}(r)] \ge \frac{1}{2} + \frac{\gamma}{2}$. Show that $\Pr_x[x \text{ good}] \ge \gamma$.
2. For good $x$, let $F(r) = P(g(x), r)$. Show that $\hat{F}(S(x)) \ge \gamma$.
3. With $g(x)$ given but not $x$, describe an algorithm that finds a preimage of $g(x)$ with probability at least $\gamma(1 - \eta)$. Count its calls of $P$ and of $g$.
4. Explain in words why the bit $\chi_{S(x)}(r)$ is hard to guess from $(g(x), r)$ when $g$ is one-way.
:::

::: exercise exr:tlrn-amano {level=4 source=odonnell2014}
You prove that $\mathbf{I}[f] \le w$ for every $f$ with a DNF of width $w$. A *clause* is an OR of literals on distinct coordinates, and a *CNF* of width $w$ is an AND of clauses with at most $w$ literals each. The negation of a DNF of width $w$ is a CNF of width $w$, and $\mathbf{I}[-f] = \mathbf{I}[f]$. So let $C$ be a CNF of width $w$, let $A$ be the set of points where $C$ is true, and let $\operatorname{piv}(y)$ count the $j$ with $y^{\oplus j} \notin A$.

The algorithm $R(\pi, r)$ gets an order $\pi$ of $[n]$ and a point $r$. It sets the coordinates $z_i$ in the order $\pi$. At step $i$, if the clauses that are not yet true have the one-literal clauses $x_i$ and $\neg x_i$, it stops. If they have only $x_i$, or only $\neg x_i$, then $z_i$ is *forced* to make that literal true. Otherwise $z_i = r_i$. Then it removes the clauses that are now true and the literals that are now false. Let $F_j(\pi, r) = 1$ if $j$ is forced, and $0$ otherwise.

1. Show that if $R(\pi, r)$ does not stop, its output $z$ lies in $A$.
2. Let $y \in A$ and $p(y) = \Pr_{\pi, r}[R(\pi, r) = y]$, for uniform $\pi$ and $r$. Show that $p(y) = \mathbb{E}_\pi\big[\prod_j 2^{F_j(\pi, y) - 1}\big]$.
3. Deduce that $2^n p(y) \ge 2 \sum_j \mathbb{E}_\pi[F_j(\pi, y)]$.
4. Let $y \in A$ and $y^{\oplus j} \notin A$. Show that $\mathbb{E}_\pi[F_j(\pi, y)] \ge 1/w$.
5. Deduce that $\mathbf{I}[f] \le w$, and give a function with equality.
:::

::: exercise exr:tlrn-lean-two-bits {level=2 lean=true}
In Lean, write a point of $\{-1, 1\}^2$ as a pair of booleans, with `true` for $-1$. Prove @lem:tlrn-blr-acceptance on two bits in the integer form $8A = 64 + \sum_S c_S^3$. Here $A$ is the number of accepted pairs and $c_S = \sum_x f(x) \chi_S(x) = 4 \hat{f}(S)$.

```lean
def sgnB (b : Bool) : ℤ := if b then -1 else 1

def tab (a b c d : Bool) : Bool × Bool → Bool
  | (false, false) => a
  | (false, true) => b
  | (true, false) => c
  | (true, true) => d

def mulPt (x y : Bool × Bool) : Bool × Bool := (xor x.1 y.1, xor x.2 y.2)

def coef (f : Bool × Bool → Bool) (S : Bool × Bool) : ℤ :=
  ∑ x : Bool × Bool, sgnB (f x) * sgnB (S.1 && x.1) * sgnB (S.2 && x.2)

def acc (f : Bool × Bool → Bool) : ℕ :=
  (Finset.univ.filter (fun p : (Bool × Bool) × (Bool × Bool) =>
    sgnB (f p.1) * sgnB (f p.2) * sgnB (f (mulPt p.1 p.2)) = 1)).card

example : ∀ a b c d : Bool,
    8 * (acc (tab a b c d) : ℤ) = 64 + ∑ S : Bool × Bool, coef (tab a b c d) S ^ 3 := by
  sorry
```
:::

## Talk about it

- Explain to a friend how three values of a table with $2^{100}$ entries can say something about the whole table. What can a table that is wrong at $10^{-6}$ of its points hide from the test?
- The low-degree algorithm uses random examples, and the search of Goldreich and Levin chooses its own inputs. Name a real setting where a learner may choose the inputs, and one where it may not.
- Project: change the seed and the error rate of `TestBLRSampled` in examples/D9/learn. Plot the sampled rejection against $\eta$ for $\eta$ from $0.01$ to $0.3$, with the curves $\eta$ and $3\eta - 6\eta^2$.
