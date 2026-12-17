---
title: Solutions
---

## Check yourself

::: answer chk:amz-ram
1. Each pass now costs 5 steps: the address, the read, the addition, the increase of $i$ and the test. With the 2 steps at the start, the sum costs $5n + 2$ steps, or $5n + 3$ if the loop tests $i \le n$ once more at the end. Both are $\Theta(n)$.
2. The item $a[i]$ comes after $i - 1$ items of 2 words each, so it starts at the address $b + 2(i - 1)$.
3. A word holds less than $2^w = n$. After $k$ squarings $x = 2^{2^k}$, which fits only while $2^k < w$, so for fewer than $\log_2 w = \log_2 \log_2 n$ steps. A larger product must be computed in pieces.
:::

::: answer chk:amz-invariants
1. The loop ends with R R R R W W W W W B B B after 12 passes and 7 swaps. There are 4 swaps for the red flags, one of them of a flag with itself, and 3 for the blue flags.
2. $V = j - i + 1$. Before a pass $i < j$, so $V \geq 2$, and after it $V \geq 0$. Each pass makes $V$ smaller by 2 or by 1. So the loop makes at most $n + 1$ passes.
3. The induction hypothesis holds only for smaller exponents, so the call must be on a smaller one. For $n = 0$, $\lfloor 0/2 \rfloor = 0$ is not smaller, and the algorithm returns 1 there without a call.
:::

::: answer chk:amz-analysis
1. With the probability $1/2$ the search makes $(n+1)/2$ comparisons on average, and otherwise it makes $n$. The mean is $(n+1)/4 + n/2 = (3n + 1)/4$.
2. $\sqrt{x}$ is increasing on $[0, n]$, and $\int_0^n \sqrt{x}\,dx = \frac{2}{3} n^{3/2}$. So $\frac{2}{3} n^{3/2} \le \sum_{k=1}^{n} \sqrt{k} \le \frac{2}{3} n^{3/2} + \sqrt{n}$, where the upper bound adds the last term $\sqrt{n}$ to the sum from 0 to $n - 1$.
3. Yes, since $2^n / 3^n = (2/3)^n \to 0$. No: $\log_2 n! / (n \log_2 n) \to 1$ by @prop:amz-log-factorial.
:::

::: answer chk:amz-aggregate
1. The increments from 0 to 100 are 100 increments, and $s(100) = 3$. So they flip $2 \cdot 100 - 3 = 197$ bits.
2. The cost is $6 + 4 + 3 + 5 = 18$, since the second multipop finds 5 items. There are 12 operations, and the bound is $2 \cdot 12 = 24$.
3. The capacity is 128, the least power of 2 that is at least 100. The copies are $1 + 2 + 4 + \dots + 64 = 127$ items.
:::

::: answer chk:amz-accounting
1. An append adds 1 to $n$, so $2n - c$ grows by 2 and the invariant needs 2 more credits. In other words, the $c/2$ appends since the last growth must pay for copying all $c$ items, the old ones too.
2. Write the stacks from the bottom to the top. After the enqueues, $\mathit{In} = 1, 2, 3$, at the cost 3. The first dequeue moves all three, so $\mathit{Out} = 3, 2, 1$, and pops 1, at the cost 7. The second pops 2, at the cost 1. Then $\mathit{In} = 4, 5$, at the cost 2. The next dequeue pops 3, at the cost 1. The next moves 4 and 5 and pops 4, at the cost 5, and the last pops 5, at the cost 1. The total is 20, which is $3e + d = 15 + 5$.
3. The newer items of $\mathit{In}$ land on top of the older items of $\mathit{Out}$. For example, enqueue 1 and 2, dequeue, which returns 1, and enqueue 3. A dequeue then moves 3 on top of 2 and returns 3 instead of 2.
:::

::: answer chk:amz-potential
1. The proof of @thm:amz-potential-method uses $\Phi(D_0) = 0$ to drop $\Phi(D_0)$ from the sum. A counter that starts at $2^k - 1$ has $\Phi(D_0) = k$, and its first increment costs $k + 1$. Then $m$ increments cost $2m + k - \Phi(D_m)$, which can exceed $2m$.
2. The values are $\max(2, -1) = 2$, $\max(0, 0) = 0$, $\max(-2, 1) = 1$ and $\max(-4, 2) = 2$.
3. No. $\Phi = c - n$ is 0 at the start and at least 0 later. But an append to a full block of capacity $c$ costs $1 + c$ and raises $\Phi$ from 0 to $c - 1$, so its amortized cost is $2c$. A delete that halves the block is fine: its amortized cost is $2 + n' - c/2 < 2$.
:::

::: answer chk:amz-expected
1. The records are 2, 7 and 8. The count is 3.
2. $H_4 = 1 + 1/2 + 1/3 + 1/4 = 25/12$. Only 1 2 3 4 has 4 records. The orders with 1 record are the 6 orders that start with 4.
3. The firm that shuffles the list still has the expected cost $n c_i + c_h H_n$. The firm that interviews in the order of the agency hires all $n$ candidates, so its average-case bound does not apply.
:::

## Exercises

::: solution exr:amz-count-steps
1. The inner line runs $1 + 2 + \dots + n = n(n+1)/2$ times.
2. Each pass halves $i$, so the loop runs while $i \geq 2$, and $i$ is $\lfloor n/2^t \rfloor$ after $t$ passes. It makes $\lfloor \log_2 n \rfloor$ passes.
3. For each $i$ the inner loop runs $\lfloor n/i \rfloor$ times. The total $\sum_{i=1}^{n} \lfloor n/i \rfloor$ lies between $n H_n - n$ and $n H_n$, so it is $\Theta(n \log n)$ by @prop:harmonic-log. For $n = 10$ it is 27.
:::

::: solution exr:amz-find-invariant
1. Before the pass with $i$, $m = \max(a[1], \dots, a[i-1])$. At the end $m$ is the largest item of $a[1..n]$.
2. $p = 2^i$. When the loop stops, $i = n$, so $p = 2^n$.
3. $a = qb + r$ and $r \geq 0$. When the loop stops, also $r < b$, so $q = \lfloor a/b \rfloor$ and $r = a \bmod b$. The variant is $r$.
:::

::: solution exr:amz-increments-by-hand
1. The flips are 1, 2, 1, 3, 1, 2, 1, 4, and so on, with 6 at the last increment from 31 to 32. Bit $j$ flips $32/2^j$ times, so the total is $32 + 16 + 8 + 4 + 2 + 1 = 63 = 2 \cdot 32 - s(32)$.
2. From 11 to 16 the flips are 3, 1, 2, 1 and 5, in all 12. Here $\Phi(D_0) = s(11) = 3$ and $\Phi(D_5) = s(16) = 1$, so $2m + \Phi(D_0) - \Phi(D_m) = 10 + 3 - 1 = 12$. The two agree, as @thm:amz-potential-method says for the amortized cost 2.
:::

::: solution exr:amz-two-counters
The loop keeps $0 \le i \le j$, so $V \geq j - i \geq 0$, and $V$ has values in $\mathbb{N}$, since $j(j+3)$ is even. A pass with $i < j$ adds 1 to $i$ and makes $V$ smaller by 1. A pass with $i = j$ changes $V$ from $j(j+3)/2 - j = j(j+1)/2$ to $(j-1)(j+2)/2 = j(j+1)/2 - 1$. So $V$ falls by exactly 1 at each pass, and the loop stops at $V = 0$. It makes $n(n+3)/2$ passes.
:::

::: solution exr:amz-counter-reset
1. Do an increment and a Reset, again and again. Each pair costs $1 + k$, so $m$ operations cost about $m(k+1)/2$.
2. An increment that flips the bits $0, \dots, t$ sets $h$ to $\max(h, t + 1)$. Since the bits from $h$ on are 0, $t \le h$, and $h$ grows by at most 1. The increment costs $t + 1$, changes the number of ones by $1 - t$ and $h$ by at most 1, so its amortized cost is at most 3. Reset costs $1 + h$ and makes $\Phi$ fall from $(\text{ones}) + h$ to 0, so its amortized cost is at most 1. Now $\Phi \geq 0$ and $\Phi(D_0) = 0$, and @thm:amz-potential-method gives the bound $3m$.
:::

::: solution exr:amz-growth-three-halves
Take a general $g > 1$ and $\Phi = (gn - c)/(g - 1)$, so $\Phi = 3n - 2c$ for $g = 3/2$. At the start $\Phi = 0$. A growth from $c$ to $\lceil gc \rceil < gc + 1 \le g(c + 1)$ leaves $n = c + 1$ items, so $\Phi \geq 0$ after it, and appends without growth make $\Phi$ larger. An append without growth costs 1 and raises $\Phi$ by $g/(g-1)$, so its amortized cost is $(2g - 1)/(g - 1)$. An append to a full block with $n = c \geq 1$ costs $1 + c$. Before it $\Phi = c$, and after it $\Phi = (g(c+1) - \lceil gc \rceil)/(g - 1) \le g/(g - 1)$. So its amortized cost is at most $1 + g/(g-1) = (2g-1)/(g-1)$. The first append costs 1 and raises $\Phi$ to 1, so its amortized cost is 2. For $g = 3/2$ the bound is 4, so $n$ appends cost at most $4n$ steps.
:::

::: solution exr:amz-multipush
1. Alternate multipush($k$) and multipop($k$). Each operation costs $k$, so $m$ operations cost $mk$, more than $Cm$ when $k > C$.
2. Each item is popped at most once. So the cost is the number of items pushed plus the number popped, at most twice the number pushed. With $\Phi$ the size of the stack, push has the amortized cost 2, multipush($k$) has $2k$, and pop and multipop have 0.
:::

::: solution exr:amz-factorial-bounds
The function $\ln x$ is increasing and has the antiderivative $x \ln x - x$, so $\int_1^n \ln x\,dx = n \ln n - n + 1$. @prop:amz-sum-integral on $[1, n]$ gives $\sum_{k=2}^{n} \ln k \geq n \ln n - n + 1$, that is $n! \geq e (n/e)^n$. It also gives $\sum_{k=1}^{n-1} \ln k \le n \ln n - n + 1$, and adding $\ln n$ gives $n! \le e n (n/e)^n$. For $n = 10$ the bounds are $1{,}234{,}098 \le 3{,}628{,}800 \le 12{,}340{,}980$.
:::

::: solution exr:amz-hiring-changes
1. The changes are the records after the first, so their expected number is $H_n - 1$ by @thm:amz-records.
2. There is exactly one hire when the best candidate comes first, with the probability $1/n$. There are $n$ hires only for the order from the worst to the best, with the probability $1/n!$.
3. Write the candidates by rank, 3 the best. The order 1 2 3 has 3 hires; 1 3 2, 2 1 3 and 2 3 1 have 2; 3 1 2 and 3 2 1 have 1. The mean is $(3 + 6 + 2)/6 = 11/6 = H_3$.
:::

::: solution exr:amz-shrink-potential
1. With $\Phi = \max(2n - c, 0)$, a delete that halves the block has $\Phi = 0$ before and after it. Its amortized cost is its actual cost $1 + n'$, which is about $c/4$. For example, after $2^k + 1$ appends the capacity is $2^{k+1}$. The $(2^{k-1} + 2)$-th delete leaves $2^{k-1} - 1$ items, halves the block and copies them all.
2. Take $n = 2^k + 1$ appends. The writes cost $n$ and the copies cost $1 + 2 + \dots + 2^k = 2^{k+1} - 1$. The total is $3 \cdot 2^k = 3n - 3$, so the mean tends to 3.
3. The two terms cannot both be negative, so $\Phi \geq 0$, and $\Phi(0, 0) = 0$. An append without growth has the amortized cost at most $1 + 2 = 3$. An append to a full block of capacity $c \geq 1$ costs $1 + c$ and changes $\Phi$ from $c$ to 2, so its amortized cost is 3. A delete without halving raises the second term by 3, so its amortized cost is at most 4. A delete that halves the block, with $n'$ items after it and $3n' < c$, costs $1 + n'$. The value before is at least $3(c/2 - n' - 1)$, and the value after is $\max(2n' - c/2, 3c/4 - 3n')$. If the first term is the larger, the amortized cost is at most $4 + 6n' - 2c < 4$. If the second is, it is at most $4 + n' - 3c/4 < 4$. For $c = 1$ it is 0.
:::

::: solution exr:amz-decrement
Choose $k$ with $2(k+1)/3 > C$. Do $2^k - 1$ increments, which cost less than $2^{k+1}$ and leave the counter at $2^k - 1$. Then do an increment and a decrement $2^k$ times. Each of them changes $2^k - 1$ into $2^k$ or back and flips $k + 1$ bits. In all there are $m = 2^k - 1 + 2^{k+1} < 3 \cdot 2^k$ operations, and they cost at least $2^{k+1}(k + 1) > \frac{2(k+1)}{3} m > Cm$.
:::

::: solution exr:amz-deque
Each stack holds its part with the end of the deque on top. A push or a pop at one end uses its own stack. A pop that finds its own stack empty pops the single item of the other stack if that stack holds one item, and returns "empty" if both are empty. If the other stack, say $R$, holds $n \geq 2$ items, let $h = \lfloor n/2 \rfloor$. Pop the top $n - h$ items of $R$ onto the third stack. Then pop the other $h$ items of $R$ and push them onto $L$, so that the left end of the deque is on top of $L$. Then move the third stack back onto $R$. This split costs $2n + 2(n - h) \le 3n + 1$ pushes and pops.

A push or a pop with no split costs 1 and changes $\Phi$ by at most 4, so its amortized cost is at most 5. A pop with a split starts with $\Phi = 4n$. After the split and the pop the sizes differ by at most 2, so $\Phi \le 8$, and the amortized cost is at most $3n + 2 + 8 - 4n \le 8$. Now $\Phi(D_0) = 0$ and $\Phi \geq 0$, so $m$ operations cost at most $8m$.
:::

::: solution exr:amz-random-search
The search looks at one place that holds $x$, and at each place without $x$ that comes before all $k$ places with $x$ in the random order. Look at one place without $x$ and the $k$ places with $x$. Each of these $k + 1$ places is equally likely to come first among them, so this place comes first with the probability $1/(k+1)$. By linearity of expectation, the mean is $1 + (n - k)/(k+1) = (n+1)/(k+1)$ for every list. Linear search from the left looks at $n - k + 1$ places in the worst case, when $x$ fills the last $k$ places. For $k = 1$ the randomized search has the mean $(n+1)/2$ on every list, and linear search has the worst case $n$.
:::

::: solution exr:amz-records-cycles
Given a permutation $\pi$, write each cycle with its largest element first, put the cycles in the increasing order of these elements, and remove the brackets. This gives a sequence $w$ of $1, \dots, n$. The first element of a cycle is a record of $w$: it is larger than the rest of its cycle and than all elements of the earlier cycles, whose largest elements are smaller. Any other element is not a record, since the first element of its cycle comes before it and is larger. To get $\pi$ back from $w$, open a new cycle at each record. So the map is a bijection that changes $k$ cycles into $k$ records. It maps the uniform law to the uniform law, and so the two numbers have the same law. By @thm:amz-records the mean number of cycles is $H_n$.
:::

::: solution exr:amz-splay-path
1. Given charges $\hat{c}_i$ and credits that never become negative, let $\Phi_i$ be the number of credits stored after $i$ operations. Then $\Phi_0 = 0$, $\Phi_i \geq 0$ and $\hat{c}_i = c_i + \Phi_i - \Phi_{i-1}$. This $\Phi_i$ may depend on the history and not only on the state, but the telescoping proof of @thm:amz-potential-method uses only the numbers $\Phi_i$. Conversely, given a potential, charge $\hat{c}_i = c_i + \Phi(D_i) - \Phi(D_{i-1})$ and keep $\Phi(D_i)$ credits in one common store. The store never becomes negative. So both views prove the same bounds.
2. A rotation moves the number up by one place, so a search costs the depth of the number in rotations. The first search moves 1 up from the depth $n - 1$. After it, 1 is the root, and its right child is the path $n, n-1, \dots, 2$, each with its left child. By induction, before the search for $k \geq 2$ the root is $k - 1$, with the left path $k - 2, \dots, 1$ and the right child $n$, the top of the left path $n, n-1, \dots, k$. The number $k$ has the depth $n - k + 1$. Moving it up the path makes it the root of that subtree, with the right path $n, \dots, k + 1$, and one more rotation lifts it over $k - 1$. So the claim holds for $k + 1$. The total is $(n - 1) + \sum_{k=2}^{n} (n - k + 1) = (n - 1) + n(n - 1)/2 = (n - 1)(n + 2)/2$ rotations. After the search for $n$, the root is $n$ with the left path $n - 1, \dots, 1$, the tree of the start.
3. Repeat the round. Each round of $n$ searches costs $(n-1)(n+2)/2$ rotations, about $n/2$ for each search. So $m$ searches cost $\Theta(mn)$, and no amortized cost $O(\log n)$ exists.
:::

::: solution exr:amz-knuth-omega
1. For even $n$, $f(n) = n^2 \geq n$, so $f(n) \geq n$ for infinitely many $n$, and $f(n) = \Omega(n)$ in the sense of Hardy and Littlewood. For odd $n$, $f(n) = 1$, and $1 \geq Cn$ fails for every $C > 0$ and every odd $n > 1/C$. So $f$ is not $\Omega(n)$ in Knuth's sense. It is not $O(n)$, since $n^2 \le Cn$ fails for even $n > C$.
2. $f(n) = o(g(n))$ means that for every $C > 0$, $f(n) < C g(n)$ for all large $n$. Its negation is that for some $C > 0$, $f(n) \geq C g(n)$ for infinitely many $n$. That is the Hardy and Littlewood $\Omega$.
3. In the sense of Hardy and Littlewood, $T(n) \geq C n \log n$ only for infinitely many $n$, for example only for powers of 2, and the bound says nothing about the other sizes. In Knuth's sense it holds for every $n \geq n_0$. Only this sense gives a lower bound for every large size, and so it is the one that matches the upper bounds of $O$.
:::

::: solution exr:amz-growth-compute
A program in any language keeps $n$, $c$ and the total cost. At each append it adds $n$ to the cost and sets $c = \max(1, \lceil gc \rceil)$ if $n = c$, and then it adds 1 and increases $n$. For $n = 10^6$ the means are 5.489, 3.100, 2.049 and 1.797 for $g = 1.25$, $1.5$, $2$ and $3$, against the bounds 6, 4, 3 and 2.5. The mean is closest to the bound right after a growth, when all items have been copied once and few new ones have come. For $g = 2$ and $n = 2^{19} + 1 = 524{,}289$ the mean is $(524{,}289 + 2^{20} - 1)/524{,}289 \approx 2.99999$. Larger $g$ makes fewer copies but wastes more memory, up to a fraction $1 - 1/g$ of the block.
:::
