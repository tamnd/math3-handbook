---
title: "Thiết kế"
source: content/D5-coding-theory/11-assmus-mattson/02-asm-designs.md
source_hash: "5a25b62c"
translator: agent
reviewed_by: ""
---

::: definition def:asm-design (Thiết kế)
Cho $0 \le t \le k \le v$ và $\lambda \ge 1$ là các số nguyên, và cho $X$ là một tập gồm $v$ phần tử, gọi là các điểm. Một tập các tập con $k$ phần tử của $X$, gọi là các khối, là một thiết kế $t$-$(v, k, \lambda)$ khi mỗi tập con $t$ phần tử của $X$ nằm trong đúng $\lambda$ khối. Ta cũng gọi nó là một **t-thiết kế**.
:::

::: lean def:asm-design
:::

Các khối tạo thành một tập, nên không có khối nào lặp lại. Chữ $b$ ký hiệu số khối. Với một mã, $X$ là tập gồm $n$ vị trí.

::: definition def:asm-steiner (Hệ Steiner)
Một **hệ Steiner** $S(t, k, v)$ là một thiết kế $t$-$(v, k, 1)$.
:::

::: lean def:asm-steiner
:::

::: example ex:asm-first (Các thiết kế đầu tiên)
1. Theo @prop:asm-fano, bảy đường thẳng tạo thành một thiết kế $2$-$(7, 3, 1)$, tức là một hệ Steiner $S(2, 3, 7)$.
2. Mọi tập con $k$ phần tử của $X$ tạo thành một thiết kế $t$-$(v, k, \lambda)$ với $\lambda = \binom{v-t}{k-t}$, với mỗi $t \le k$.
3. Các đường thẳng không tạo thành một 3-thiết kế: tập 123 nằm trong một đường thẳng, còn tập 124 không nằm trong đường thẳng nào.
:::

## Các tập nhỏ hơn

::: theorem thm:asm-lambda-s (Các khối qua một tập nhỏ hơn)
Cho một thiết kế $t$-$(v, k, \lambda)$, và cho $0 \le s \le t$. Mỗi tập con gồm $s$ điểm nằm trong đúng
$$ \lambda_s = \lambda \binom{v - s}{t - s} \Big/ \binom{k - s}{t - s} $$ {#eq:asm-lambda-s}
khối. Vậy thiết kế này cũng là một thiết kế $s$-$(v, k, \lambda_s)$.
:::

::: proof
Cho $S$ là một tập gồm $s$ điểm nằm trong $m$ khối. Ta đếm bằng hai cách (@thm:double-counting) các cặp $(T, B)$ gồm một tập con $t$ phần tử $T$ và một khối $B$ với $S \subseteq T \subseteq B$. Có $\binom{v-s}{t-s}$ tập $T$ chứa $S$, và mỗi tập nằm trong $\lambda$ khối. Mỗi khối trong $m$ khối qua $S$ chứa $\binom{k-s}{t-s}$ tập $T$ với $S \subseteq T$. Vậy
$$ m \binom{k - s}{t - s} = \lambda \binom{v - s}{t - s} . $$ {#eq:asm-double}
Vì $s \le t \le k$ nên hệ số nhị thức ở vế trái khác 0. Vậy $m = \lambda_s$, với mọi $S$.
:::

::: lean thm:asm-lambda-s
:::

Đặc biệt $b = \lambda_0$, và mỗi điểm nằm trong $\lambda_1 = bk/v$ khối. Chứng minh không dùng giả thiết các khối khác nhau. Vậy định lý cũng đúng cho một danh sách các tập con $k$ phần tử có phần tử lặp lại, và cho $\lambda = 0$. Ta cần điều này ở Mục 11.4.

::: example ex:asm-octad-numbers (Các số của S(5, 8, 24))
Giả sử tồn tại một hệ Steiner $S(5, 8, 24)$. Khi đó $\lambda_s = \binom{24-s}{5-s} / \binom{8-s}{5-s}$. Với $s = 0$, số này là $42504/56 = 759$. @fig:asm-lambda cho cả sáu số.
:::

::: figure fig:asm-lambda {fig=d5-asm-lambda width=1}
Số $\lambda_s$ các khối của một $S(5, 8, 24)$ chứa $s$ điểm cho trước, được vẽ bằng các hình tròn tô đậm. Từ một số sang số tiếp theo, thừa số là $(8 - s)/(24 - s)$.
:::

::: proposition prop:asm-divisibility (Các điều kiện chia hết)
Nếu tồn tại một thiết kế $t$-$(v, k, \lambda)$ thì $\lambda \binom{v-s}{t-s}$ chia hết cho $\binom{k-s}{t-s}$ với $0 \le s \le t$.
:::

::: proof
Theo @thm:asm-lambda-s, thương này là $\lambda_s$, một số đếm khối, nên nó là một số nguyên.
:::

::: lean prop:asm-divisibility
:::

Với một $S(2, 3, v)$ có $v \ge 3$, các số $\lambda_1 = (v - 1)/2$ và $b = v(v - 1)/6$ phải là số nguyên. Vậy $v$ lẻ. Nếu $v$ có số dư 5 khi chia cho 6 thì $v(v - 1)$ không chia hết cho 3. Vậy $v$ có số dư 1 hoặc 3. Năm 1847, T. P. Kirkman chứng minh rằng các điều kiện này cũng là đủ [@havlicek2001]. Trong trường hợp tổng quát thì không phải vậy, như Mục 11.7 cho thấy.

## Các khối tránh một số điểm

::: proposition prop:asm-avoid (Các khối với các điểm cho trước)
Cho một thiết kế $t$-$(v, k, \lambda)$. Cho $I$ và $J$ là hai tập rời nhau gồm $i$ và $j$ điểm, với $i + j \le t$. Số khối chứa $I$ và không chứa điểm nào của $J$ là
$$ \sum_{m=0}^{j} (-1)^m \binom{j}{m} \lambda_{i+m} . $$ {#eq:asm-avoid}
Nếu $v - k \ge t$ thì phần bù của các khối tạo thành một $t$-thiết kế với kích thước khối $v - k$.
:::

::: proof
Với một tập con $A \subseteq J$ có $m$ phần tử, có $\lambda_{i+m}$ khối chứa $I \cup A$. Vậy nguyên lý bao hàm và loại trừ trên các điểm của $J$ (@thm:inclusion-exclusion) cho công thức trên.

Bây giờ lấy $i = 0$ và $j = t$. Phần bù của một khối $B$ chứa $J$ khi và chỉ khi $B$ không chứa điểm nào của $J$. Vậy mỗi tập con $t$ phần tử nằm trong cùng một số $\lambda'$ phần bù. Một phần bù có ít nhất $t$ điểm, nên nó chứa một tập con $t$ phần tử nào đó, và $\lambda' \ge 1$.
:::

::: lean prop:asm-avoid
:::

Với bảy đường thẳng, $\lambda' = 7 - 2 \cdot 3 + 1 = 2$. Điều này giải thích các từ trọng số 4: chúng tạo thành một thiết kế $2$-$(7, 4, 2)$. Công thức cũng đúng cho các danh sách tập con $k$ phần tử có phần tử lặp lại, vì @thm:asm-lambda-s đúng cho chúng.

## Số khối không ít hơn số điểm

Đánh số các điểm là $x_1, \dots, x_v$ và các khối là $B_1, \dots, B_b$. Ma trận liên thuộc của thiết kế là ma trận $M$ cỡ $v \times b$ với $M_{ij} = 1$ nếu $x_i \in B_j$, và $M_{ij} = 0$ trong trường hợp ngược lại. Phần tử của $M M^{\mathsf T}$ ứng với hai điểm đếm số khối chứa cả hai điểm đó (@fig:asm-incidence).

::: figure fig:asm-incidence {fig=d5-asm-incidence width=0.95}
Ma trận liên thuộc $M$ của bảy đường thẳng, với các ô đen cho các phần tử 1, và tích $M M^{\mathsf T}$. Mỗi điểm nằm trên 3 đường thẳng, và mỗi hai điểm nằm trên một đường thẳng.
:::

::: theorem thm:asm-fisher (Bất đẳng thức Fisher)
Một thiết kế $2$-$(v, k, \lambda)$ với $2 \le k < v$ có ít nhất $v$ khối.
:::

::: proof
Theo @thm:asm-lambda-s, mỗi điểm nằm trong $\lambda_1 = \lambda (v - 1)/(k - 1)$ khối, và $\lambda_1 > \lambda$ vì $k < v$. Các phần tử trên đường chéo của $M M^{\mathsf T}$ bằng $\lambda_1$ và các phần tử khác bằng $\lambda$. Cho $x \in \mathbb{R}^v$ với $M^{\mathsf T} x = 0$. Khi đó
$$ 0 = x^{\mathsf T} M M^{\mathsf T} x = (\lambda_1 - \lambda) \sum_i x_i^2 + \lambda \Bigl( \sum_i x_i \Bigr)^2 . $$ {#eq:asm-fisher}
Cả hai số hạng đều không âm và $\lambda_1 - \lambda > 0$, nên $x = 0$. Vậy ánh xạ tuyến tính $x \mapsto M^{\mathsf T} x$ từ $\mathbb{R}^v$ vào $\mathbb{R}^b$ có không gian null $\{0\}$. Theo @thm:rank-nullity-maps, hạng của nó là $v$, và hạng không vượt quá $b$.
:::

::: lean thm:asm-fisher
:::

**Bất đẳng thức Fisher** [@fisher1940] không đúng khi $k = v$, vì một khối chứa mọi điểm là một thiết kế. Bảy đường thẳng có $b = v$, nên cận này là chặt.

::: algorithm alg:asm-check-design (Kiểm tra một thiết kế)
1. đầu vào: một tập các tập con $k$ phần tử của $\{1, \dots, v\}$, và $t \le k$
2. với mỗi tập con $t$ phần tử $T$: đếm các khối chứa $T$
3. nếu mọi số đếm đều bằng cùng một số $\lambda \ge 1$ thì xuất $\lambda$; nếu không, báo rằng các khối không tạo thành một $t$-thiết kế
:::

::: lean alg:asm-check-design
:::

```go file=examples/D5/designs/designs.go region=lambda
lambda = -1
for s := range linear.WordsOfWeight(v, t) { // all t-subsets s
    count := 0
    for _, b := range blocks {
        if s&^b == 0 { // s lies in b
            count++
        }
    }
    if lambda >= 0 && count != lambda {
        return 0, false
    }
    lambda = count
}
return lambda, lambda > 0
```

Phép kiểm tra thực hiện $b \binom{v}{t}$ phép so sánh. Với $S(5, 8, 24)$, số này là $759 \cdot 42504$, khoảng 32 triệu.

::: check chk:asm-designs
1. Một $S(2, 3, 9)$ có bao nhiêu khối, và bao nhiêu khối trong số đó chứa một điểm cho trước?
2. Một thiết kế $2$-$(16, 6, 1)$ sẽ có $\lambda_1 = 3$ và $b = 8$. Nó có tồn tại không? Hãy kiểm tra giả thiết của định lý mà bạn dùng.
3. Trong một $S(5, 8, 24)$, có bao nhiêu khối chứa một điểm cho trước và không chứa một điểm cho trước khác?
:::
