---
title: Hàm Möbius
source: content/D2-combinatorics/09-mobius-inversion/04-mob-mobius-function.md
source_hash: "a71ed931"
translator: agent
reviewed_by: ""
---

Hàm zeta có giá trị 1 trên đường chéo, nên @thm:mob-incidence-inverse cho nó một nghịch đảo. Nghịch đảo này là hàm Möbius. Nó nghịch đảo các tổng trên các phần tử nằm dưới một điểm, và nó nhân lên qua các tích của tập sắp thứ tự. Với quy tắc tích, ta tìm được nó trên dàn Boole, và nguyên lý bao hàm và loại trừ được suy ra.

## Hệ thức truy hồi

::: definition def:mob-mobius (Hàm Möbius)
Cho $P$ là một tập sắp thứ tự hữu hạn địa phương. **Hàm Möbius của tập sắp thứ tự** $P$ là nghịch đảo $\mu = \zeta^{-1}$ của hàm zeta của nó trong $I(P)$.
:::

::: lean def:mob-mobius
:::

::: proposition prop:mob-recursion (Hệ thức truy hồi cho $\mu$)
Cho $P$ là một tập sắp thứ tự hữu hạn địa phương. Khi đó $\mu(s, s) = 1$ với mọi $s$, và với $s < t$,
$$ \mu(s, t) = -\sum_{s \le u < t} \mu(s, u) = -\sum_{s < u \le t} \mu(u, t) . $$ {#eq:mob-recursion}
Đặc biệt $\mu(s, t) = -1$ khi $t$ phủ $s$.
:::

::: proof
Phương trình $\mu \zeta = \delta$ nói rằng $\sum_{s \le u \le t} \mu(s, u)$ bằng 1 khi $s = t$ và bằng 0 khi $s < t$. Chuyển số hạng $u = t$ sang vế kia để được dạng thứ nhất. Phương trình $\zeta \mu = \delta$ cho dạng thứ hai theo cùng cách. Nếu $t$ phủ $s$, tổng thứ nhất chỉ có một số hạng $\mu(s, s) = 1$.
:::

::: lean prop:mob-recursion
:::

Dạng thứ nhất cố định $s$ và leo lên qua các phần tử nằm trên nó. Mỗi giá trị $\mu(s, t)$ bằng trừ tổng các giá trị đã tìm được nằm dưới $t$, như trong @fig:mob-recursion. Các giá trị $\mu(s, t)$ chỉ phụ thuộc vào đoạn $[s, t]$ như một tập sắp thứ tự, vì hệ thức truy hồi không bao giờ rời khỏi nó. Vậy hai đoạn đẳng cấu có cùng giá trị $\mu$ tại hai đầu mút.

::: figure fig:mob-recursion {fig=d2-mob-recursion width=0.8}
Các giá trị $\mu(\hat{0}, t)$ trên một tập sắp thứ tự sáu phần tử, tìm từ dưới lên trong ba bước. Mỗi giá trị bằng trừ tổng các giá trị trong vùng tô màu nằm dưới $t$. Các nguyên tử $a, b, c$ nhận $-1$, phần tử $d$ nằm trên $a$ và $b$ nhận $-(1 - 1 - 1) = 1$, và đỉnh nhận $-(1 - 3 + 1) = 1$.
:::

Trên xích $C_n$, đoạn $[i, j]$ là một xích có $j - i + 1$ phần tử. Hệ thức truy hồi cho $\mu(i, i) = 1$, $\mu(i, i + 1) = -1$ và sau đó $\mu(i, j) = -(1 - 1) = 0$ với $j \ge i + 2$. Vậy trên các số $0, 1, 2, \dots$, nghịch đảo của $\zeta$ là phép lấy hiệu: nếu $g(n) = \sum_{k \le n} f(k)$, thì $f(n) = g(n) - g(n - 1)$.

Với một tập sắp thứ tự hữu hạn, hệ thức truy hồi là một thuật toán. Vòng lặp theo $u$ của nó chỉ duyệt các phần tử đứng trước $t$ trong một danh sách đặt mỗi phần tử sau các phần tử nằm dưới nó.

::: algorithm alg:mob-mobius (Hàm Möbius của một tập sắp thứ tự hữu hạn)
1. đầu vào: một tập sắp thứ tự trên $s_1, \dots, s_N$, liệt kê sao cho $s_i < s_j$ kéo theo $i < j$
2. với $i = 1, \dots, N$:
3. | $\mu(s_i, s_i) \gets 1$
4. | với $j = i + 1, \dots, N$ mà $s_i < s_j$:
5. | | $\mu(s_i, s_j) \gets -\sum \mu(s_i, s_k)$ trên các $k$ với $i \le k < j$ và $s_i \le s_k \le s_j$
6. trả về các giá trị $\mu(s_i, s_j)$
:::

Thuật toán dùng nhiều nhất $N^3$ phép so sánh và phép cộng. Trong `examples/D2/poset`, một tập sắp thứ tự là một ma trận của quan hệ $s \le t$, với các phần tử theo một danh sách như vậy, và vòng lặp như sau:

```go file=examples/D2/poset/poset.go region=mobius
for s := 0; s < p.N; s++ {
    mu[s][s] = 1
    for t := s + 1; t < p.N; t++ {
        if !p.Leq[s][t] {
            continue
        }
        var sum int64
        for u := s; u < t; u++ {
            if p.Leq[s][u] && p.Leq[u][t] {
                sum += mu[s][u]
            }
        }
        mu[s][t] = -sum
    }
}
```

## Nghịch đảo Möbius

Một hàm $f$ trên các phần tử của một tập sắp thứ tự cho một hàm mới $g$ bằng cách lấy tổng $f$ trên các phần tử nằm dưới mỗi điểm. Nếu bạn biết $g$, hàm Möbius trả lại $f$.

::: theorem thm:mob-inversion-below (Nghịch đảo Möbius từ dưới lên) {lean="none: thư viện này chỉ có một chiều, cho các tập thứ tự có phần tử nhỏ nhất"}
Cho $P$ là một tập sắp thứ tự trong đó mỗi tập $\{s : s \le t\}$ là hữu hạn, và cho $f, g : P \to \mathbb{Q}$. Khi đó
$$ g(t) = \sum_{s \le t} f(s) \text{ với mọi } t \in P \quad \text{khi và chỉ khi} \quad f(t) = \sum_{s \le t} g(s) \, \mu(s, t) \text{ với mọi } t \in P . $$ {#eq:mob-inversion-below}
:::

::: proof
Với một hàm $h : P \to \mathbb{Q}$ và $\alpha \in I(P)$, gọi $h \alpha$ là hàm $t \mapsto \sum_{s \le t} h(s) \, \alpha(s, t)$. Tổng này hữu hạn. Với $\alpha, \beta \in I(P)$, cả $(h \alpha) \beta$ và $h (\alpha \beta)$ đều cho tại $t$ tổng các $h(s) \, \alpha(s, u) \, \beta(u, t)$ trên $s \le u \le t$, nên chúng bằng nhau. Ngoài ra $h \delta = h$.

Vế trái của @eq:mob-inversion-below nói rằng $g = f \zeta$, và vế phải nói rằng $f = g \mu$. Nếu $g = f \zeta$, thì $g \mu = f (\zeta \mu) = f \delta = f$. Nếu $f = g \mu$, thì $f \zeta = g (\mu \zeta) = g$.
:::

::: theorem thm:mob-inversion-above (Nghịch đảo Möbius từ trên xuống) {lean="none: thư viện này chỉ có một chiều, cho các tập thứ tự có phần tử lớn nhất"}
Cho $P$ là một tập sắp thứ tự trong đó mỗi tập $\{t : t \ge s\}$ là hữu hạn, và cho $f, g : P \to \mathbb{Q}$. Khi đó
$$ g(s) = \sum_{t \ge s} f(t) \text{ với mọi } s \in P \quad \text{khi và chỉ khi} \quad f(s) = \sum_{t \ge s} \mu(s, t) \, g(t) \text{ với mọi } s \in P . $$ {#eq:mob-inversion-above}
:::

::: proof
Gọi $\alpha h$ là hàm $s \mapsto \sum_{t \ge s} \alpha(s, t) \, h(t)$. Như trên, $\beta (\alpha h) = (\beta \alpha) h$. Vế trái nói rằng $g = \zeta f$, vế phải nói rằng $f = \mu g$, và mỗi điều suy ra từ điều kia nhờ $\mu \zeta = \zeta \mu = \delta$.
:::

Hai định lý này hợp lại là **nghịch đảo Möbius trên tập sắp thứ tự**. Trong một tập sắp thứ tự hữu hạn, cả hai điều kiện hữu hạn đều thỏa mãn. Trên các số $0, 1, 2, \dots$ với $\mu$ của xích, @eq:mob-inversion-below là quy tắc nói rằng một tổng $g(n) = f(0) + \dots + f(n)$ có các hiệu $f(n) = g(n) - g(n - 1)$.

## Tích

::: theorem thm:mob-product (Định lý tích)
Cho $P$ và $Q$ là các tập sắp thứ tự hữu hạn địa phương. Hàm Möbius của $P \times Q$ là
$$ \mu_{P \times Q}\bigl( (s, s'), (t, t') \bigr) = \mu_P(s, t) \, \mu_Q(s', t') . $$
:::

::: proof
Gọi $\nu$ là hàm ở vế phải. Theo dạng thứ nhất của @eq:mob-recursion, chỉ cần chứng tỏ rằng tổng các $\nu((s, s'), (u, u'))$ trên $(u, u') \in [(s, s'), (t, t')]$ bằng 1 khi $(s, s') = (t, t')$ và bằng 0 trong trường hợp còn lại. Đoạn này là $[s, t] \times [s', t']$, nên tổng bằng
$$ \Bigl( \sum_{s \le u \le t} \mu_P(s, u) \Bigr) \Bigl( \sum_{s' \le u' \le t'} \mu_Q(s', u') \Bigr) = \delta(s, t) \, \delta(s', t') , $$
bằng 1 khi và chỉ khi $s = t$ và $s' = t'$.
:::

::: lean thm:mob-product
:::

Bằng quy nạp, định lý đúng cho tích của nhiều hơn hai tập sắp thứ tự. Cùng với các giá trị của $\mu$ trên một xích, nó cho $\mu$ trên mọi tích các xích. @fig:mob-product cho thấy các giá trị trên $C_3 \times C_2$.

::: figure fig:mob-product {fig=d2-mob-product width=0.55}
Tích $C_3 \times C_2$ vẽ thành một lưới, với các giá trị $\mu((0, 0), (i, j)) = \mu(0, i) \, \mu(0, j)$. Chỉ bốn điểm tô màu của hình vuông $[(0, 0), (1, 1)]$ có giá trị khác 0, với các dấu như bàn cờ. Lưới này cũng là dàn ước $D_{72}$, với $72 = 2^3 \cdot 3^2$.
:::

## Dàn Boole và nguyên lý bao hàm và loại trừ

::: theorem thm:mob-boolean (Hàm Möbius của $B_n$)
Với các tập con $S \subseteq T$ của một tập hữu hạn, $\mu(S, T) = (-1)^{\lvert T \setminus S \rvert}$.
:::

::: proof
Theo @ex:mob-divisors-product, dàn Boole $B_n$ là tích của $n$ bản sao của $C_1$, và $S$ là vectơ các số không và số một của nó. Ở mỗi tọa độ, $\mu_{C_1}$ bằng 1 nếu hai tập trùng nhau ở đó và bằng $-1$ nếu $T$ có phần tử đó còn $S$ thì không. Theo @thm:mob-product, $\mu(S, T)$ là tích của $n$ số này.
:::

::: lean thm:mob-boolean
:::

::: proposition prop:mob-inclusion-exclusion (Bao hàm và loại trừ bằng nghịch đảo Möbius)
Cho $A_1, \dots, A_n$ là các tập con của một tập hữu hạn $U$. Với $J \subseteq [n]$, gọi $A_J$ là giao của các $A_i$ với $i \in J$, với $A_\varnothing = U$. Khi đó
$$ \Bigl\lvert U \setminus \bigcup_{i=1}^{n} A_i \Bigr\rvert = \sum_{J \subseteq [n]} (-1)^{\lvert J \rvert} \, \lvert A_J \rvert . $$
:::

::: proof
Với $x \in U$, gọi $M(x)$ là tập các $i$ với $x \in A_i$. Với $J \subseteq [n]$, gọi $f(J)$ là số các $x$ với $M(x) = J$. Một phần tử $x$ nằm trong $A_J$ khi và chỉ khi $J \subseteq M(x)$, nên $g(J) = \lvert A_J \rvert$ là tổng các $f(K)$ trên $K \supseteq J$. Theo @thm:mob-inversion-above trong $B_n$ và @thm:mob-boolean,
$$ f(J) = \sum_{K \supseteq J} (-1)^{\lvert K \setminus J \rvert} \, \lvert A_K \rvert . $$
Với $J = \varnothing$, vế trái đếm các phần tử không nằm trong $A_i$ nào.
:::

::: lean prop:mob-inclusion-exclusion
:::

Đây là @thm:inclusion-exclusion của D1, và chứng minh cho nhiều hơn thế: số các phần tử có đúng các tính chất trong $J$. Lấy dạng từ dưới lên trong $B_N$, $g(T) = \sum_{S \subseteq T} f(S)$, với $f(S) = a_{\lvert S \rvert}$ và $g(T) = b_{\lvert T \rvert}$. Khi đó @thm:mob-inversion-below và @thm:mob-boolean cho phép nghịch đảo nhị thức của Chương 1: nếu $b_n = \sum_k \binom{n}{k} a_k$ với $n \le N$, thì $a_n = \sum_k (-1)^{n-k} \binom{n}{k} b_k$ với $n \le N$.

::: check chk:mob-mobius
1. Tính $\mu(\hat{0}, \hat{1})$ cho tập sắp thứ tự gồm $\hat{0}$, ba nguyên tử và $\hat{1}$, bằng @eq:mob-recursion.
2. Dùng @thm:mob-product để tìm $\mu((0, 0, 0), (1, 1, 1))$ trong $C_1 \times C_1 \times C_1$, và so sánh với @thm:mob-boolean.
3. Một hàm trên các tập con của $[3]$ có $g(J) = \sum_{K \subseteq J} f(K)$ với $g(J) = 2^{\lvert J \rvert}$. Tìm $f(\{1, 2, 3\})$ bằng @thm:mob-inversion-below.
:::
