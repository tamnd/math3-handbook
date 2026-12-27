---
title: Solutions
---

## Check yourself

::: answer chk:div-integers
1. For the natural numbers rule 5 fails: there is no natural number $-1$. For the rational numbers rule 8 fails: the set of the positive rationals has no least element.
2. $(a + b)^2 = (a + b)a + (a + b)b$ by rule 3 (with rule 1 to put the factor on the left). By rules 1 and 3 again this is $a^2 + ba + ab + b^2$. Rule 1 gives $ba = ab$, and rule 2 lets us group $ab + ab$. Finally $ab + ab = ab \cdot 1 + ab \cdot 1 = ab(1 + 1) = 2ab$ by rules 4 and 3.
3. $(b + d) - (a + c) = (b - a) + (d - c)$ by rules 1, 2 and 5. Both $b - a$ and $d - c$ are positive or 0. If both are positive, the sum is positive by rule 6. If one of them is 0, the sum is the other one. So the sum is positive or 0, which means $a + c \leq b + d$.
:::

::: answer chk:div-divides
1. Yes, since $20 = (-4)(-5)$. No, since $-4 = 20k$ would need $0 < \lvert k \rvert < 1$. Yes, since $0 = 0 \cdot 0$.
2. 18: 1, 2, 3, 6, 9, 18. 30: 1, 2, 3, 5, 6, 10, 15, 30. In common: 1, 2, 3, 6.
3. If $b = ak$, then $b^2 = a^2 k^2$.
4. $a = 2$, $b = 1$, $c = 1$.
:::

::: answer chk:div-division
1. $100 = 14 \cdot 7 + 2$, so $q = 14$ and $r = 2$. $-100 = (-15) \cdot 7 + 5$, so $q = -15$ and $r = 5$.
2. The choice $q = -\lvert a \rvert$ makes $a - qb = a + \lvert a \rvert b$, and this is at least $a + \lvert a \rvert \geq 0$. For $a = -7$ and $b = 5$: $q = -7$ gives $-7 + 35 = 28 \geq 0$, so $28 \in S$.
3. If $n \bmod 2 = 0$, then $n = 2k$ and $n(n + 1) = 2k(n + 1)$. If $n \bmod 2 = 1$, then $n + 1 = 2k + 2 = 2(k + 1)$, and $n(n + 1) = 2n(k + 1)$. In both cases the product is a multiple of 2.
:::

::: answer chk:div-gcd
1. The divisors of 36 are 1, 2, 3, 4, 6, 9, 12, 18, 36, and the largest that divides 84 is 12. By the algorithm: $84 = 2 \cdot 36 + 12$ and $36 = 3 \cdot 12 + 0$, so the gcd is 12.
2. $13 = 0 \cdot 21 + 13$, so the first round turns $(13, 21)$ into $(21, 13)$. It swaps the numbers and costs one extra division.
3. Eight on $(55, 34)$: the remainders are 21, 13, 8, 5, 3, 2, 1, 0. Three on $(55, 33)$: the remainders are 22, 11, 0.
4. $n + 1 = 1 \cdot n + 1$, so $\gcd(n + 1, n) = \gcd(n, 1) = 1$ by @lem:gcd-step.
:::

::: answer chk:div-bezout
1. The divisions are $21 = 13 + 8$, $13 = 8 + 5$, $8 = 5 + 3$, $5 = 3 + 2$ and $3 = 2 + 1$. The extended algorithm gives $x = 5$ and $y = -8$: $105 - 104 = 1$.
2. $\gcd(6, 15) = 3$. Since $3 \mid 9$, the first has a solution, for example $x = -6$, $y = 3$. Since $3 \nmid 10$, the second has none (@prop:div-linear-solvable).
3. $\gcd(21, 6) = 3$, so $\operatorname{lcm}(21, 6) = 126 / 3 = 42$.
4. Let $d$ be a common divisor of $a$ and $a + b$. Then $d \mid (a + b) - a = b$, so $d$ is a common divisor of $a$ and $b$, and $d \mid 1$. So $\gcd(a, a + b) = 1$.
:::

::: answer chk:div-bases
1. $45 = (101101)_2 = (140)_5$.
2. $(2101)_3$: $2 \to 2 \cdot 3 + 1 = 7 \to 7 \cdot 3 + 0 = 21 \to 21 \cdot 3 + 1 = 64$. $(777)_8$: $7 \to 63 \to 511$.
3. $2^{20} = (1 0 \dots 0)_2$ with twenty zeros, so 21 digits. $2^{20} = 4^{10}$, so 11 digits in base 4.
:::

## Exercises

::: solution exr:div-gcd-by-hand
1. $84 = 60 + 24$, $60 = 2 \cdot 24 + 12$, $24 = 2 \cdot 12$. So the gcd is 12, and $84 \cdot (-2) + 60 \cdot 3 = -168 + 180 = 12$.
2. $1001 = 4 \cdot 221 + 117$, $221 = 117 + 104$, $117 = 104 + 13$, $104 = 8 \cdot 13$. So the gcd is 13, and $1001 \cdot 2 + 221 \cdot (-9) = 2002 - 1989 = 13$.
3. All quotients but the last are 1, and the remainders run down the Fibonacci numbers 144, 89, 55, ..., 1, 0. The algorithm makes 12 divisions, the gcd is 1, and $377 \cdot 89 - 233 \cdot 144 = 33553 - 33552 = 1$.
:::

::: solution exr:div-division-practice
1. $47 = 7 \cdot 6 + 5$; $-47 = (-8) \cdot 6 + 1$; $0 = 0 \cdot 6 + 0$; $6 = 0 \cdot 47 + 6$.
2. Apply @thm:division-algorithm to $a$ and $\lvert b \rvert = -b > 0$: there are unique $q'$ and $r$ with $a = q' (-b) + r$ and $0 \leq r < \lvert b \rvert$. Put $q = -q'$. Then $a = qb + r$. If also $a = q_1 b + r_1$ with $0 \leq r_1 < \lvert b \rvert$, then $a = (-q_1)(-b) + r_1$, and the uniqueness in the theorem gives $-q_1 = q'$ and $r_1 = r$. For $a = 47$ and $b = -6$: $47 = (-7)(-6) + 5$, so $q = -7$ and $r = 5$.
:::

::: solution exr:div-true-false
1. True. If $b = ak$, then $bc = a(kc)$.
2. False: $2 \mid 1 + 1$, but $2 \nmid 1$.
3. True. If $b = ak$ and $d = cl$, then $bd = (ac)(kl)$.
4. False: $4 \mid 12$ and $6 \mid 12$, but $24 \nmid 12$. Compare @cor:div-coprime-product, which needs $\gcd(a, b) = 1$.
5. False: $a = 5$ and $b = 0$ give $25 \mid 0$, and $a = 2$, $b = -2$ give $4 \mid 4$. It is true for positive $a$ and $b$, by @prop:divides-rules part 4 and @prop:int-order-rules.
:::

::: solution exr:div-bases-convert
1. $100 = (1100100)_2 = (400)_5 = (64)_{16}$.
2. $(2101)_3 = 64$, $(777)_8 = 511$, $(BEEF)_{16} = 11 \cdot 4096 + 14 \cdot 256 + 14 \cdot 16 + 15 = 48879$.
3. $(1011)_2 + (111)_2 = (10010)_2$. In base 10: $11 + 7 = 18 = 16 + 2$.
:::

::: solution exr:int-order-proofs
*Part 1.* $c - a = (c - b) + (b - a)$, a sum of two positive integers, so it is positive by rule 6.

*Part 2.* $(b + c) - (a + c) = b - a$, which is positive.

*Part 4.* $b - a$ is positive, and $-c$ is positive by rule 7. By rule 6 their product $(b - a)(-c) = ac - bc$ is positive, so $bc < ac$.
:::

::: solution exr:div-gcd-scaling
1. Let $d = \gcd(a, b)$ and $e = \gcd(ka, kb)$. The number $kd$ divides $ka$ and $kb$, so $kd \leq e$. By @thm:bezout, $d = ax + by$, so $kd = (ka)x + (kb)y$. Since $e$ divides $ka$ and $kb$, it divides $kd$, so $e \leq kd$ by @prop:divides-rules part 4. Hence $e = kd$.
2. Write $a = d a'$ and $b = d b'$. Part 1 with $k = d$ gives $d = \gcd(a, b) = d \gcd(a', b')$, so $\gcd(a', b') = 1$.
3. $4200 = 600 \cdot 7$ and $3600 = 600 \cdot 6$, so the gcd is $600 \gcd(7, 6) = 600$.
:::

::: solution exr:div-fibonacci-coprime
1. For $n = 1$: $\gcd(F_2, F_1) = \gcd(1, 1) = 1$. Step: $F_{n+2} = 1 \cdot F_{n+1} + F_n$, so $\gcd(F_{n+2}, F_{n+1}) = \gcd(F_{n+1}, F_n) = 1$ by @lem:gcd-step and the induction hypothesis.
2. For $n = 1$ the pair is $(2, 1)$, and $2 = 2 \cdot 1 + 0$ is one division. Let $n \geq 2$. Then $0 < F_n < F_{n+1}$, so the first division is $F_{n+2} = 1 \cdot F_{n+1} + F_n$, and it leaves the pair $(F_{n+1}, F_n)$. By the induction hypothesis for $n - 1$, this pair takes $n - 1$ more divisions. The total is $n$.
:::

::: solution exr:div-remainders
1. Write $n = 2k + 1$. Then $n^2 = 4k(k + 1) + 1$. One of $k$ and $k + 1$ is even, so $8 \mid 4k(k + 1)$.
2. $n^3 - n = (n - 1)n(n + 1)$. One of two consecutive integers is even, so 2 divides the product. By the division algorithm $n = 3q + r$ with $r \in \{0, 1, 2\}$, and then $3$ divides $n$, $n - 1$ or $n + 1$. So 3 divides the product. Since $\gcd(2, 3) = 1$, @cor:div-coprime-product gives $6 \mid n^3 - n$.
3. With $n = 8q + r$, the remainder of $n^2$ is that of $r^2$, and $r^2$ for $r = 0, \dots, 7$ gives the remainders 0, 1, 4, 1, 0, 1, 4, 1. A sum of three numbers from $\{0, 1, 4\}$ is one of 0, 1, 2, 3, 4, 5, 6, 8, 9 or 12. On division by 8 these leave the remainders 0, 1, 2, 3, 4, 5, 6, 0, 1 and 4. The remainder 7 never appears.
:::

::: solution exr:div-gcd-sum
If $d \mid a$ and $d \mid b$, then $d \mid b + ka$. If $d \mid a$ and $d \mid b + ka$, then $d \mid (b + ka) - ka = b$. So the two pairs have the same common divisors, and the same gcd. Then $\gcd(n, 2n + 1) = \gcd(n, 1) = 1$, and $\gcd(2n + 1, 3n + 1) = \gcd(2n + 1, n) = \gcd(1, n) = 1$.
:::

::: solution exr:div-lean-division
```lean
theorem div_alg (a b : ℤ) (hb : 0 < b) :
    ∃ q r : ℤ, a = q * b + r ∧ 0 ≤ r ∧ r < b := by
  refine ⟨a / b, a % b, ?_, ?_, ?_⟩
  · have h := Int.mul_ediv_add_emod a b
    linear_combination -h
  · exact Int.emod_nonneg a hb.ne'
  · exact Int.emod_lt_of_pos a hb
```

The first goal is $a = (a / b) b + a \bmod b$. It differs from `h` only in the order of a product and the sides, and `linear_combination -h` checks that the difference of the two equations is 0 by ring arithmetic. The second goal needs $b \neq 0$, which `hb.ne'` gives.
:::

::: solution exr:div-steps-compute
1. The largest count rises by one at $a = 2, 3, 5, 8, 13, 21, 34, 55, 89$, and reaches 9 for $a \leq 100$, as in @fig:gcd-steps-cost.
2. About 3.5 for $N = 100$, 5.4 for $N = 1000$ and 7.3 for $N = 10000$. The average grows by about 1.9 for each factor of 10, so it grows like a constant times $\log N$.
3. A good $b$ lies near $a / \varphi$, where $\varphi = (1 + \sqrt{5})/2$, because then the quotients are 1 for many rounds. A search near $b = 618033988749894848$ finds $b = 618033988749894611$ with 67 divisions. @prop:div-euclid-halving bounds the count by about $2 \log_2 10^{18} \approx 120$, and Lamé's theorem (@exr:div-lame) by $5 \cdot 18 = 90$. The pair of Fibonacci numbers $(F_{87}, F_{86})$, both below $10^{18}$, takes 85 divisions.
:::

::: hint exr:div-lame
1. For $n = 1$: $b \geq 1 = F_2$ and $a > b$, so $a \geq 2 = F_3$. For the step, the first division $a = qb + r$ leaves the pair $(b, r)$, which takes $n - 1$ divisions. So $b \geq F_{n+1}$ and $r \geq F_n$, and $a \geq b + r$ since $q \geq 1$.
2. If $b$ has $k$ digits, then $F_{n+1} \leq b < 10^k$. Apply $F_{m+5} > 10 F_m$ again and again, starting from $F_7 = 13 > 10$, to show $F_{5k+2} > 10^k$. So $n + 1 < 5k + 2$.
:::

::: hint exr:div-all-solutions
1. If $(x, y)$ is a solution, then $a(x - x_0) = -b(y - y_0)$. Divide by $d$, and use $\gcd(a/d, b/d) = 1$ with @lem:div-coprime-divides to get $(b/d) \mid x - x_0$.
2. For $3x + 5y = 1$: $x = 2 + 5t$, $y = -1 - 3t$. For the second, multiply $252 \cdot 4 - 198 \cdot 5 = 18$ by 2.
3. One solution is $x = 8$, $y = 4$. The general one is $x = 8 + 11t$, $y = 4 - 7t$, and only $t = 0$ gives $x, y \geq 0$.
:::

::: hint exr:div-gcd-of-powers
1. $2^m - 1 = 2^r (2^{qn} - 1) + (2^r - 1)$, and $2^n - 1$ divides $2^{qn} - 1 = (2^n)^q - 1$ by the geometric sum of @prop:finite-geometric-sum.
2. By part 1 and @lem:gcd-step, which holds for each $q$ and $r$ with $a = qb + r$, $\gcd(2^m - 1, 2^n - 1) = \gcd(2^n - 1, 2^r - 1)$. These are the same steps as Euclid's algorithm on $(m, n)$. Use strong induction on $n$.
3. $2^{12} - 1 = 4095$.
:::

::: hint exr:div-balanced-ternary
Each integer $n$ has the form $n = 3q + d$ with $d \in \{-1, 0, 1\}$, in exactly one way. Prove existence by strong induction on $\lvert n \rvert$, since $\lvert q \rvert < \lvert n \rvert$ when $\lvert n \rvert \geq 2$. $10 = 9 + 1$ has the digits $1, 0, 1$, and $-10$ has the digits $-1, 0, -1$. On a balance, a digit 1 is a weight in the other pan, and a digit $-1$ is a weight in the pan with the object. With 1, 3, 9 and 27 grams you can weigh each whole number of grams from 1 to 40.
:::

::: hint exr:div-lean-gcd
```lean
theorem euclidGcd_eq_gcd (a b : ℕ) : euclidGcd a b = Nat.gcd a b := by
  induction a, b using euclidGcd.induct with
  | case1 a => simp [euclidGcd]
  | case2 a b hb ih =>
    rw [euclidGcd]
    simp only [hb, ↓reduceDIte]
    rw [ih, Nat.gcd_comm a b, Nat.gcd_rec b a, Nat.gcd_comm]
```

The `decreasing_by` line proves that the algorithm stops: the second number goes down at each call, which is the first half of @thm:euclid-algorithm.
:::

::: hint exr:div-frobenius
1. Suppose $ab - a - b = ax + by$ with $x, y \geq 0$. Then $ab = a(x + 1) + b(y + 1)$. So $a \mid b(y + 1)$, and @lem:div-coprime-divides gives $a \mid y + 1$, so $y + 1 \geq a$. In the same way $x + 1 \geq b$. Then $ab \geq ab + ab$, which is false.
2. Choose the solution with $0 \leq x \leq b - 1$. Then $by = n - ax > (ab - a - b) - a(b - 1) = -b$, so $y > -1$.
3. For $0 \leq n \leq ab - a - b$, show that exactly one of $n$ and $ab - a - b - n$ is payable. With @ex:ind-stamps, $a = 4$ and $b = 5$, the unpayable numbers are 1, 2, 3, 6, 7 and 11: six of them, and $3 \cdot 4 / 2 = 6$.
:::
