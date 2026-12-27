---
title: Solutions
---

## Check yourself

::: answer chk:mbch-opening
1. It sees 12. The first sum is 1 and the second one is 2. A 2 means that both sent 1 in the second step. So Anna's word is not 00, it is 11. Subtract it, and Ben's word 01 is left.
2. No. The pairs (00, 11) and (11, 00) both give the sum 11.
3. One bit. The sum is 1 or 2, and it shows Anna's bit.
:::

::: answer chk:mbch-mac
1. $R_2 = 0$. The receiver knows Ben's word, subtracts it and reads Anna's bit. So $R_1$ can be 1, and it cannot be more, because Anna has only $2^n$ words of the length $n$.
2. The bound $c \le a + b$. It uses $I(X_2; Y) \le I(X_2; Y \mid X_1)$. The other two bounds hold for all laws, by @eq:mbch-corner-chain.
3. $(0, 0)$, $(0.6, 0)$, $(0.6, 0.1)$, $(0.3, 0.4)$ and $(0, 0.4)$.
4. $a = b = 0$ and $c = 1$. So $c > a + b$. The inputs are not independent. Two senders that do not know each other's message cannot use this law.
:::

::: answer chk:mbch-mac-coding
1. A wrong word $X_1^n(m_1)$ is independent of the pair $\big( X_2^n(1), Y^n \big)$ only because the two codebooks are independent. The step $I(X_1; X_2, Y) = I(X_1; Y \mid X_2)$ uses the same fact for one letter.
2. At $(1, \frac12)$ the exponents are $1 - 1 = 0$, $1 - \frac12 = \frac12$ and $1.5 - 1.5 = 0$. So the first and the third are 0.
3. $\lfloor \frac{100}3 \rfloor = 33$ and $\lfloor \frac{200}3 \rfloor = 66$ places. One place is left.
4. The chance is at most $2^{-n (H(X) - 4 \varepsilon)}$. This is the chance that an independent word is equal to a given typical word $y^n$, up to the $\varepsilon$.
:::

::: answer chk:mbch-mac-converse
1. At $H(Y_i \mid Y^{i-1}, m_1, m_2) = H(Y_i \mid X_{1i}, X_{2i})$. Given its two input letters, an output does not depend on the earlier outputs.
2. $0.99 \cdot 2 \cdot 100 \, R_1 - 1 \le 100$, so $R_1 \le \frac{101}{198} < 0.511$.
3. "They are functions of $m_1$ and of $m_2$." With feedback both letters depend on $Y^{i-1}$, and so on both messages. They need not be independent.
4. The sums 0, 1, 2 have the chances 0.81, 0.18, 0.01, and $H(Y) = 0.758$. Here $r = 0.1$ and $s = 0.18$, so $2 h(r) - s = 0.938 - 0.18 = 0.758$. For $\alpha = \beta$ the two laws in Gibbs' inequality are the same, and there is equality.
:::

::: answer chk:mbch-gaussian-mac
1. $a = C(3) = 1$, $b = C(12) = 1.850$ and $c = C(15) = 2$. The corners are $(1, 1)$ and $(0.150, 1.850)$.
2. The limit is for the sum over the whole word. The phone sends 0 in the other half of the steps, so it has saved this power.
3. For fixed $m_2$ the message $m_1$ is still uniform, so @lem:gchn-product-bound applies with the average error $e(m_2)$. And the variance of the sum of the two signals is the sum of the variances.
4. $\lambda = \frac3{15} = 0.2$. The rates are $0.2 \cdot C(15) = 0.4$ and $0.8 \cdot C(15) = 1.6$.
:::

::: answer chk:mbch-broadcast
1. By the union bound. And $e \ge \max(e_1, e_2) \ge \frac12 (e_1 + e_2)$, so $e$ is at least half of the sum. It is equal to half of it if both receivers always fail at the same time.
2. Yes. $V$ is the channel that copies its letter.
3. $q = \frac{0.26 - 0.1}{0.8} = 0.2$.
4. $W_1(y \mid x)$ depends only on $x'$. So the right side of @eq:mbch-degraded does too. But $z = x''$ depends on $x''$.
:::

::: answer chk:mbch-superposition
1. Nothing. It finds only the cloud.
2. $\beta * p_1 = 0.32$ and $\beta * p_2 = 0.38$. The rates are $h(0.32) - h(0.05) = 0.618$ and $1 - h(0.38) = 0.042$.
3. The inequality $I(U; Y) \ge I(U; Z)$ in @eq:mbch-cloud-exponent. It lets the strong receiver find the right cloud.
4. $h(0.11) - 0 = 0.500$ for the strong receiver, and $1 - h(0.1958) = 0.287$ for the weak one.
:::

::: answer chk:mbch-degraded-converse
1. At $\log M_1 = H(m_1 \mid m_2)$.
2. More variables in front of the semicolon do not lower the information. So $I(m_2; Z_i \mid Z^{i-1}) \le I(m_2, Z^{i-1}; Z_i) \le I(m_2, Z^{i-1}, Y^{i-1}; Z_i)$, and the last number is $I(U_i; Z_i)$.
3. $f_{0.2}(0.469) = h(0.1 * 0.2) = h(0.26) = 0.827$.
4. The two bounds have the sum $1 - h(p_1)$ for each $\beta$. So the set is the triangle of @ex:mbch-same-receiver.
:::

::: answer chk:mbch-open
1. $C(5) = 1.292$ for the near receiver and $C(\frac5{10}) = 0.292$ for the far one.
2. $V$ has only finitely many values. So $V + B$ has a density that is a mean of finitely many shifted normal densities.
3. It knows both bits at each place with the sum 0 or 2. At the places with the sum 1 it knows that the bits differ. One bit is missing for each of these places.
4. No. It is stated with its source.
:::

## Exercises

::: solution exr:mbch-loud-adder
$a = H(Y \mid X_2) = h(0.9) = 0.469$, and $b$ is the same. The sums 0, 1, 2 have the chances 0.01, 0.18, 0.81, so $c = 0.758$. The corners are $(0.469, 0.289)$ and $(0.289, 0.469)$. All of this lies in the pentagon for fair bits, so it adds nothing.
:::

::: solution exr:mbch-both-letters
The output shows both letters. So $a = H(X_1)$, $b = H(X_2)$ and $c = H(X_1) + H(X_2)$. The two upper corners are both $(H(X_1), H(X_2))$. The largest values are 2 and 1, for uniform letters. The region is the rectangle $0 \le R_1 \le 2$, $0 \le R_2 \le 1$.
:::

::: solution exr:mbch-star
1. $0.1 \cdot 0.9 + 0.9 \cdot 0.1 = 0.18$. Then $0.05 \cdot 0.8 + 0.95 \cdot 0.2 = 0.23$. Then $0.25 \cdot 0.7 + 0.75 \cdot 0.3 = 0.4$.
2. By @eq:mutu-star $0.8 \, (1 - 2q) = 0.32$, so $q = 0.3$.
:::

::: solution exr:mbch-erasure-degraded
Yes. $V$ keeps the erased symbol, and it erases each other letter with the chance $v$. Then a letter arrives at $Z$ with the chance $0.7 \, (1 - v)$. This is 0.5 for $v = \frac27$.
:::

::: solution exr:mbch-xor
The output is a bit, so $c \le H(Y) \le 1$, and $r_1 + r_2 \le 1$ in each pentagon. For fair bits $a = H(X_1) = 1$, $b = 1$ and $c = H(Y) = 1$. This one pentagon is the whole triangle. So the region is $R_1 + R_2 \le 1$, and random codes reach it without time sharing.
:::

::: solution exr:mbch-equal-rates
The capacities are $C_1 = 0.7136$ and $C_2 = 0.2781$. With the share $\lambda$ for the strong receiver the rates are $\lambda C_1$ and $(1 - \lambda) C_2$. They are equal for $\lambda = \frac{C_2}{C_1 + C_2} = 0.280$, and the common rate is $\frac{C_1 C_2}{C_1 + C_2} = 0.200$.

For $\beta = 0.064$ we get $\beta * 0.05 = 0.1076$ and $\beta * 0.2 = 0.2384$. The rates are $h(0.1076) - h(0.05) = 0.206$ and $1 - h(0.2384) = 0.208$. So both receivers get at least 0.206, about 3 percent more than with turns.
:::

::: solution exr:mbch-three-senders
1. The first message is found while the two other signals are noise, the second one while the third is noise:
$$ C\Big( \frac{P_1}{P_2 + P_3 + N} \Big) , \qquad C\Big( \frac{P_2}{P_3 + N} \Big) , \qquad C\Big( \frac{P_3}N \Big) . $$
Since $1 + \frac s t = \frac{s + t}t$, the three factors under the logarithm are $\frac{P_1 + P_2 + P_3 + N}{P_2 + P_3 + N}$, $\frac{P_2 + P_3 + N}{P_3 + N}$ and $\frac{P_3 + N}N$. Their product is $1 + \frac{P_1 + P_2 + P_3}N$.
2. $C(\frac{10}{21}) = 0.281$, $C(\frac{10}{11}) = 0.466$ and $C(10) = 1.730$. The sum is $C(30) = 2.477$.
:::

::: solution exr:mbch-many-senders
1. Let $m_1, \ldots, m_k$ be the independent messages, and let $v_{ji}$ be the variance of the letter of the sender $j$ at the place $i$. Use @lem:gchn-product-bound for all $M_1 \cdots M_k$ sums of words, and let $Q_i$ be the normal law with the mean and the variance of $Y_i$. The variance is $N + \sum_j v_{ji}$, because the messages are independent. As in @eq:mbch-gaussian-sum
$$ (1 - e) \log(M_1 \cdots M_k) - 1 \le \sum_{i=1}^n C\Big( \frac1N \sum_{j=1}^k v_{ji} \Big) \le n \, C\Big( \frac{kP}N \Big) , $$
since $\sum_i \sum_j v_{ji} \le nkP$. With turns each sender has the part $\frac1k$ of the time and the power $kP$ in it. So each one can come close to the rate $\frac1k C(\frac{kP}N)$, and the sum is $C(\frac{kP}N)$.
2. For $k = 10$ the sum is $C(100) = 3.329$, and one sender has 0.333. For $k = 100$ the sum is $C(1000) = 4.984$, and one sender has 0.050. The sum has no bound, but it grows only like $\frac12 \log k$. The rate of one sender goes to 0.
:::

::: solution exr:mbch-erasure-receivers
The channel is degraded, as in @exr:mbch-erasure-degraded. Let $U \to X \to Y \to Z$. Let the bit $E$ tell whether $Z$ is erased. It is independent of $(U, X)$ and can be read off from $Z$. If nothing is erased, then $Z = X$. So
$$ I(U; Z) = I(U; E) + I(U; Z \mid E) = (1 - \alpha_2) \, I(U; X) . $$
In the same way $I(X; Y \mid U) = (1 - \alpha_1) \, H(X \mid U)$. Hence each pair in $\mathcal{D}$ satisfies
$$ \frac{r_1}{1 - \alpha_1} + \frac{r_2}{1 - \alpha_2} \le H(X \mid U) + I(U; X) = H(X) \le 1 . $$
The triangle is closed, so by @thm:mbch-degraded-converse the region lies in it. Turns between the two capacities $1 - \alpha_1$ and $1 - \alpha_2$ reach all of the triangle.
:::

::: solution exr:mbch-common-message
Let the triple be achievable. Take $(m_0, m_2)$ as the message for the receiver 2. It finds both. The receiver 1 finds $m_1$. The error is not larger, and the rates are $R_1$ and at least $R_0 + R_2$. So $(R_1, R_0 + R_2)$ is achievable. The step to the closures is a limit.

Now let $(R_1, R_0 + R_2)$ lie in the region. Then it lies in the closure of $\mathcal{D}$. So there are points $(r_1, r_2) \in \mathcal{D}$ as close to it as we like, and we may take $r_1, r_2 > 0$. Let $0 < t < 1$. Split $t r_2 = \rho_0 + \rho_2$ in the ratio of $R_0$ to $R_2$. Use the superposition code of @thm:mbch-degraded-coding with $\lceil 2^{n \rho_0} \rceil \cdot \lceil 2^{n \rho_2} \rceil$ clouds, one for each pair $(m_0, m_2)$. This is at most $4 \cdot 2^{n t r_2}$, and the factor 4 does not change the limits in the proof. Both receivers find the cloud, so both know $m_0$. Hence $(\rho_0, t r_1, \rho_2)$ is achievable. For $t \to 1$ and $(r_1, r_2) \to (R_1, R_0 + R_2)$ these triples tend to $(R_0, R_1, R_2)$.
:::

::: solution exr:mbch-feedback-degraded
1. By the chain rule $I(m_1; Y^n, Z^n \mid m_2) = \sum_i I(m_1; Y_i, Z_i \mid U_i)$. Given $X_i$, the pair $(Y_i, Z_i)$ does not depend on the messages and the earlier outputs. So each term is at most $I(X_i; Y_i, Z_i \mid U_i)$. This is $I(X_i; Y_i \mid U_i) + I(X_i; Z_i \mid U_i, Y_i)$, and the last term is 0, because $Z_i$ is made from $Y_i$ with a separate noise.
2. $I(m_2; Z_i \mid Z^{i-1}) \le I(m_2, Z^{i-1}, Y^{i-1}; Z_i) = I(U_i; Z_i)$. Add these for all $i$.
3. The receiver 1 has only $Y^n$, and $H(m_1 \mid Y^n, Z^n, m_2) \le H(m_1 \mid Y^n) \le 1 + e \log M_1$. So part 1 gives $(1 - e) \log M_1 - 1 \le \sum_i I(X_i; Y_i \mid U_i)$, and part 2 gives $(1 - e) \log M_2 - 1 \le \sum_i I(U_i; Z_i)$. Also $U_i \to X_i \to Y_i \to Z_i$. The rest of the proof of @thm:mbch-degraded-converse does not change. The rates with feedback lie in the closure of $\mathcal{D}$, which is the region without feedback.
:::

::: solution exr:mbch-adder-zero-error
1. For $n = 1$ a word is one bit. Without error the words of one sender must be different, so $M_1, M_2 \le 2$. For $M_1 = M_2 = 2$ both senders use both bits, and the pairs $(0, 1)$ and $(1, 0)$ have the same sum. So $M_1 M_2 \le 2$.
2. In $\frac n2$ rounds Anna has $2^{n/2}$ and Ben $3^{n/2}$ messages. So the pair is $(\frac12, \frac12 \log 3) = (0.5, 0.792)$, with the sum 1.292. It lies inside the pentagon, below the side $R_1 + R_2 = 1.5$.
:::

::: solution exr:mbch-power-target
$C(t) = \frac12$ for $t = 1$. So $10 (1 - \alpha) = 10 \alpha + 5$, that is $\alpha = \frac14$. The near phone gets $C(2.5) = 0.904$. With turns the far phone needs the part $0.5 / C(2) = 0.631$ of the time. The near phone gets $0.369 \cdot C(10) = 0.638$.
:::

::: solution exr:mbch-slepian-wolf
**1.** For a jointly typical pair
$$ p(u^n \mid v^n) = \frac{p(u^n, v^n)}{p(v^n)} \ge \frac{2^{-n (H(U, V) + \varepsilon)}}{2^{-n (H(V) - \varepsilon)}} = 2^{-n (H(U \mid V) + 2 \varepsilon)} . $$
For fixed $v^n$ these numbers have a sum of at most 1. This gives the bound.

**2.** The receiver takes the only jointly typical pair $(u^n, v^n)$ with the two given numbers. If there is no such pair or more than one, it gives up. The true pair is typical with a chance that goes to 1. There are three other causes of an error.

*Only $u^n$ is wrong.* A word $u^n \ne U^n$ gets the same number as $U^n$ with the chance $\frac1{M_1}$, independently of $(U^n, V^n)$. By part 1 all wrong words together add at most $2^{n (H(U \mid V) + 2 \varepsilon)} / M_1$. *Only $v^n$ is wrong.* This adds at most $2^{n (H(V \mid U) + 2 \varepsilon)} / M_2$. *Both are wrong.* There are at most $2^{n (H(U, V) + \varepsilon)}$ typical pairs, since each has at least the chance $2^{-n (H(U, V) + \varepsilon)}$. Each of them has the two right numbers with the chance $\frac1{M_1 M_2}$.

For small $\varepsilon$ all three bounds go to 0. So for each $n$ there are functions $f_1$ and $f_2$ whose error is not above the mean, and it goes to 0.

**3.** Let $F_1 = f_1(U^n)$ and $F_2 = f_2(V^n)$, and let $e$ be the error. By Fano's inequality $H(U^n, V^n \mid F_1, F_2) \le n \delta_n$ with $\delta_n = \frac1n + e \log(|\mathcal{U}| |\mathcal{V}|) \to 0$. Now $F_1$ is a function of $U^n$, and $F_2$ is a function of $V^n$. So
$$ \log M_1 \ge H(F_1 \mid V^n) = H(U^n \mid V^n) - H(U^n \mid F_1, V^n) \ge n H(U \mid V) - n \delta_n . $$
The bound for $M_2$ is the same. And
$$ \log(M_1 M_2) \ge H(F_1, F_2) = H(U^n, V^n) - H(U^n, V^n \mid F_1, F_2) \ge n H(U, V) - n \delta_n . $$
Divide by $n$. Since $\log M_j \le n R_j + 1$, the three bounds follow for $n \to \infty$.

**4.** If $V = 0$, then $U = 0$. If $V = 1$, which has the chance $\frac23$, then $U$ is a fair bit. So $H(U \mid V) = \frac23$, and $H(V \mid U) = \frac23$ in the same way. The bounds are $R_1, R_2 \ge 0.667$ and $R_1 + R_2 \ge \log 3 = 1.585$.
:::

::: solution exr:mbch-source-pair
1. Both send their bits as they are. The sum is 0 for $(0, 0)$, 1 for $(0, 1)$ and 2 for $(1, 1)$. The pair $(1, 0)$ does not occur, so the sum shows the pair.
2. The numbers need $R_1 + R_2 \ge 1.585$ by part 3 of @exr:mbch-slepian-wolf. In the region of the adder $R_1 + R_2 \le 1.5$ by @ex:mbch-adder-region.
3. The theorem is about independent messages. Here $U^n$ and $V^n$ are dependent, and so are the two input letters. The law of the sum can be uniform on 0, 1, 2. For independent inputs the sum has at most 1.5 bits. This example is due to Cover, El Gamal and Salehi [@covergamalsalehi1980].
:::

::: solution exr:mbch-gerber-words
1. More conditions lower the entropy, so $H(Z_i \mid Z^{i-1}, U) \ge H(Z_i \mid Y^{i-1}, Z^{i-1}, U)$. Given $(Y^{i-1}, U)$, the word $Z^{i-1}$ depends only on $B^{i-1}$, and these bits are independent of $(U, Y^n, B_i)$. So the right side is $H(Z_i \mid Y^{i-1}, U)$.
2. Use part 2 of @lem:mbch-gerber for the bit $Y_i$, with $(Y^{i-1}, U)$ in place of $U$. The noise $B_i$ is independent of all these variables. Together with part 1 this gives
$$ H(Z^n \mid U) \ge \sum_{i=1}^n H(Z_i \mid Y^{i-1}, U) \ge \sum_{i=1}^n f_q\big( H(Y_i \mid Y^{i-1}, U) \big) . $$
The function $f_q$ is convex. By @prop:jensen-finite the sum is at least $n f_q$ of the mean of its arguments, and by the chain rule this mean is $\frac1n H(Y^n \mid U)$.
3. Let the $Y_i$ be independent with $\mathbb{P}(Y_i = 1) = w \le \frac12$. Then $\frac1n H(Y^n) = h(w)$, and the $Z_i$ are independent with $\frac1n H(Z^n) = h(w * q) = f_q(h(w))$. For $w$ from 0 to $\frac12$ the value $h(w)$ runs through $[0, 1]$.
:::

::: solution exr:mbch-z-search
**1.** Let $V$ give the output 1 with the chances $v_0$ and $v_1$ for the letters 0 and 1. The input 0 always gives $Y = 0$, so $v_0 = 0.1$. The input 1 must give $e \cdot 0.1 + (1 - e) v_1 = 0.9$. For $e = 1$ this is impossible. For $e < 1$ it means $v_1 = \frac{0.9 - 0.1 e}{1 - e}$. This is not negative, and it is at most 1 if and only if $0.9 - 0.1 e \le 1 - e$, that is $e \le \frac19$.

**2.** Let the letter 1 have the chance $x$ in a cloud. Then $I(X; Y)$ inside this cloud is $h(x (1 - e)) - x h(e)$. The function below adds the parts of two clouds.

```go file=examples/P5/networks/networks.go region=search
// Search returns the hull of the rates of superposition codes with two
// clouds. The strong channel loses a 1 with the chance e, and the weak one is
// binary symmetric with the noise p. In the two clouds the letter 1 has the
// chances s and t, and the second cloud has the weight u/m.
func Search(e, p float64, m int) []Point {
    strong := make([]float64, m+1) // I(X;Y) if 1 has the chance i/m
    for i := range strong {
        x := float64(i) / float64(m)
        strong[i] = H(x*(1-e)) - x*H(e)
    }
    all := []Point{{0, 0}}
    for i := range m + 1 {
        for j := i; j <= m; j++ {
            s, t := float64(i)/float64(m), float64(j)/float64(m)
            for k := range m + 1 {
                u := float64(k) / float64(m)
                r1 := (1-u)*strong[i] + u*strong[j]
                r2 := H(Star((1-u)*s+u*t, p)) - (1-u)*H(Star(s, p)) - u*H(Star(t, p))
                all = append(all, Point{r1, r2}, Point{0, r2})
            }
        }
    }
    return Hull(all)
}
```

**3.** With $m = 100$ the search gives these rates for the strong receiver:

| $R_2$ | $R_1$ from clouds | $R_1$ from turns |
| --- | --- | --- |
| 0.1 | 0.6379 | 0.6192 |
| 0.2 | 0.5102 | 0.4755 |
| 0.3 | 0.3781 | 0.3319 |
| 0.4 | 0.2375 | 0.1882 |

The turns use the capacities 0.7628 and 0.5310. All pairs of the search lie in the region by @thm:mbch-degraded-coding, and the region is convex. So the hull is a lower bound for the region, up to the rounding of the computer. It does not prove that nothing more is possible. The search has only a grid and only two values of $U$, and the stated bound allows up to three.
:::

::: solution exr:mbch-lean-star
Both sides of the first claim are polynomials, and `ring` compares them. For the second claim use $a * b - a = b (1 - 2a)$, $a * b - b = a (1 - 2b)$ and $\frac12 - a * b = \frac12 (1 - 2a)(1 - 2b)$. All three are products of numbers that are not negative.

```lean
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic

def bstar (a b : ℝ) : ℝ := a * (1 - b) + (1 - a) * b

theorem bstar_assoc (a b p : ℝ) : bstar a (bstar b p) = bstar (bstar a b) p := by
  unfold bstar
  ring

theorem bstar_bounds (a b : ℝ) (ha₀ : 0 ≤ a) (ha : a ≤ 1 / 2)
    (hb₀ : 0 ≤ b) (hb : b ≤ 1 / 2) :
    max a b ≤ bstar a b ∧ bstar a b ≤ 1 / 2 := by
  have h₁ : 0 ≤ b * (1 - 2 * a) := mul_nonneg hb₀ (by linarith)
  have h₂ : 0 ≤ a * (1 - 2 * b) := mul_nonneg ha₀ (by linarith)
  have h₃ : 0 ≤ (1 - 2 * a) * (1 - 2 * b) :=
    mul_nonneg (by linarith) (by linarith)
  unfold bstar
  exact ⟨max_le (by nlinarith) (by nlinarith), by nlinarith⟩
```
:::
