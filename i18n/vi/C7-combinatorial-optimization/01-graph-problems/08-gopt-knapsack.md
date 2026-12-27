---
title: "Gần đến mức bạn muốn"
source: content/C7-combinatorial-optimization/01-graph-problems/08-gopt-knapsack.md
source_hash: "ffda3bb9"
translator: agent
reviewed_by: ""
---

## Năm đồ vật và một giới hạn

Bạn được mang 15 kilôgam, và có năm đồ vật.

| Đồ vật | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| giá trị | 36 | 23 | 29 | 14 | 41 |
| trọng lượng | 7 | 4 | 6 | 3 | 8 |

Những đồ vật nào cho giá trị lớn nhất? Đây là một [[knapsack-problem|bài toán cái túi]] nhỏ (@def:dyp-knapsack). Trong 32 tập con có 19 tập mang được. Đồ vật 1 và 5 có trọng lượng 15 và giá trị 77. Đồ vật 2, 4 và 5 có cùng trọng lượng và giá trị 78, và đó là lựa chọn tốt nhất.

Bài toán này là NP-khó (@cor:ckl-knapsack-partition). D12 giải nó bằng một bảng theo các trọng lượng $0, 1, \dots, W$ trong $O(nW)$ bước (@thm:dyp-knapsack). Cách này chỉ nhanh nếu giới hạn $W$ là một số nhỏ. Ở đây ta xoay cái bảng lại. Ta để các *giá trị* chạy dọc theo bảng, rồi làm cho các giá trị nhỏ đi.

## Một bảng theo giá trị

Cho các đồ vật có trọng lượng $w_i \ge 0$ và giá trị nguyên $v_i \ge 0$, và đặt $s = v_1 + \dots + v_n$. Với $0 \le i \le n$ và $0 \le p \le s$, gọi $L(i, p)$ là trọng lượng nhỏ nhất của một tập lấy từ $i$ đồ vật đầu tiên và có giá trị đúng bằng $p$. Nếu không có tập nào như vậy, đặt $L(i, p) = \infty$. Khi đó $L(0, 0) = 0$, $L(0, p) = \infty$ với $p > 0$, và với $i \ge 1$
$$
L(i, p) = \min \bigl( L(i - 1, p),\ w_i + L(i - 1, p - v_i) \bigr) ,
$$ {#eq:gopt-value-table}
trong đó số hạng thứ hai chỉ được tính nếu $p \ge v_i$. Lý do là lý do quen thuộc của [[dynamic-programming|quy hoạch động]]. Một tập lấy từ $i$ đồ vật đầu tiên có giá trị $p$ hoặc bỏ qua đồ vật $i$, hoặc gồm đồ vật $i$ và một tập lấy từ $i - 1$ đồ vật đầu tiên có giá trị $p - v_i$. Giá trị tốt nhất với giới hạn $W$ là $p$ lớn nhất có $L(n, p) \le W$. Đi ngược lại qua bảng thì tìm được các đồ vật: đồ vật $i$ nằm trong tập nếu $L(i, p) \ne L(i - 1, p)$, và khi đó $p$ giảm đi $v_i$.

```go file=examples/C7/bruteforce/knapsack.go region=value-table
least := make([][]int, n+1) // least[i][p]: the least weight of value p from the first i things
for i := range least {
    least[i] = make([]int, sum+1)
    for p := range least[i] {
        least[i][p] = None
    }
    least[i][0] = 0
}
for i, t := range things {
    for p := range least[i] {
        least[i+1][p] = least[i][p]
        if p >= t.Value {
            least[i+1][p] = min(least[i][p], least[i][p-t.Value]+t.Weight)
        }
    }
}
best := sum
for least[n][best] > limit {
    best--
}
```

Bảng có $(n + 1)(s + 1)$ ô, và mỗi ô cần nhiều nhất một phép cộng và một phép so sánh. Vậy nó cần $O(n(s + 1))$ bước. Số bước này nhỏ nếu mọi giá trị là những số nguyên nhỏ, và trọng lượng lớn hay nhỏ thì không quan trọng.

## Làm tròn các giá trị

Năm giá trị có tổng 143, nên bảng có 144 cột. Bây giờ hãy chia mỗi giá trị cho 4.1 rồi làm tròn xuống. Ta được 8, 5, 7, 3 và 10 với tổng 33, và 34 cột là đủ. Các giá trị đã làm tròn không nói hết sự thật. Theo chúng, đồ vật 1 và 5 có giá trị 18, và đồ vật 2, 4 và 5 cũng có giá trị 18. Bảng tìm ra một trong hai tập đó. Tính theo giá trị thật, việc này làm mất nhiều nhất 1 trong 78.

Số 4.1 từ đâu ra? Làm tròn với đơn vị $K$ làm mất ít hơn $K$ cho mỗi đồ vật, nên cả thảy mất ít hơn $nK$. Ta muốn mất nhiều nhất $\varepsilon \operatorname{opt}$. Đồ vật có giá trị lớn nhất trong các đồ vật mang được, một mình nó là một tập chấp nhận được, nên giá trị $v_{\max}$ của nó nhiều nhất là $\operatorname{opt}$. Do đó $nK = \varepsilon v_{\max}$ là một lựa chọn tốt. Với $\varepsilon = \frac12$, ta được $K = \frac12 \cdot \frac{41}{5} = 4.1$.

::: algorithm alg:gopt-knapsack-scheme (Bài toán cái túi với giá trị làm tròn)
Đầu vào: $n$ đồ vật với giá trị hữu tỉ $v_i \ge 0$ và trọng lượng $w_i \ge 0$, một giới hạn $W \ge 0$, và một số hữu tỉ $\varepsilon$ với $0 < \varepsilon \le 1$.

1. xóa mỗi đồ vật có $w_i > W$; nếu không còn đồ vật nào hoặc mọi giá trị đều bằng 0, trả về tập rỗng
2. gọi $n$ là số đồ vật còn lại, $v_{\max}$ là giá trị lớn nhất của chúng, và đặt $K = \varepsilon v_{\max} / n$
3. tính $v'_i = \lfloor v_i / K \rfloor$ cho mỗi đồ vật
4. điền bảng @eq:gopt-value-table cho các giá trị $v'_i$ và các trọng lượng thật
5. trả về một tập $S$ có giá trị làm tròn lớn nhất trong các tập có trọng lượng nhiều nhất $W$
:::

::: definition def:gopt-fptas (Sơ đồ xấp xỉ hoàn toàn đa thức) {lean="none: Mathlib không có thuật toán xấp xỉ"}
Xét một bài toán cực đại hóa với các chi phí không âm. Một **sơ đồ xấp xỉ hoàn toàn đa thức** là một thuật toán nhận một thể hiện có tập chấp nhận được và một số hữu tỉ $\varepsilon$ với $0 < \varepsilon \le 1$. Nó trả về một tập chấp nhận được có chi phí ít nhất $(1 - \varepsilon) \operatorname{opt}$, và số bước của nó không vượt quá một đa thức theo kích thước của đầu vào, gồm thể hiện và $\varepsilon$, và theo $1 / \varepsilon$. Với một bài toán cực tiểu hóa, chi phí nhiều nhất là $(1 + \varepsilon) \operatorname{opt}$.
:::

Vậy bạn chọn số phần trăm và trả bằng thời gian. Một sơ đồ $n^{1/\varepsilon}$ bước là đa thức với mỗi $\varepsilon$ cố định, nhưng nó không phải là *hoàn toàn* đa thức.

::: theorem thm:gopt-knapsack-fptas (Một sơ đồ cho bài toán cái túi) {lean="none: Mathlib không có bài toán cái túi và không có sơ đồ xấp xỉ"}
@alg:gopt-knapsack-scheme trả về một tập $S$ có trọng lượng nhiều nhất $W$ và giá trị ít nhất $(1 - \varepsilon) \operatorname{opt}$. Nó cần $O(n^3 / \varepsilon)$ bước số học. Vậy bài toán cái túi có một sơ đồ xấp xỉ hoàn toàn đa thức.
:::

::: proof
*Phần 1: giá trị.* Một đồ vật có $w_i > W$ không nằm trong tập chấp nhận được nào, nên bước 1 không làm thay đổi bài toán. Nếu không còn đồ vật nào hoặc mọi giá trị đều bằng 0, thì $\operatorname{opt} = 0$ và tập rỗng là tối ưu. Nếu không, $v_{\max} > 0$ và $K > 0$. Theo cách chọn $v'_i$,
$$
K v'_i \le v_i < K v'_i + K .
$$
Cho $O$ là một tập tối ưu. Tập $S$ có giá trị làm tròn lớn nhất trong mọi tập chấp nhận được, và $O$ là một trong số đó. Vậy
$$
v(S) \ge K v'(S) \ge K v'(O) \ge v(O) - \lvert O \rvert K \ge \operatorname{opt} - nK = \operatorname{opt} - \varepsilon v_{\max} .
$$
Ở đây $v(S)$ là tổng giá trị của các đồ vật trong $S$, và $v'(S)$ là tổng các giá trị làm tròn. Đồ vật có giá trị lớn nhất thì mang được, nên $v_{\max} \le \operatorname{opt}$. Do đó $v(S) \ge (1 - \varepsilon) \operatorname{opt}$.

*Phần 2: số bước.* Mỗi giá trị làm tròn nhiều nhất là $v_{\max} / K = n / \varepsilon$. Vậy tổng $s$ của các giá trị làm tròn nhiều nhất là $n^2 / \varepsilon$, và bảng cần $O(n (s + 1)) = O(n^3 / \varepsilon)$ bước. Việc tìm cột tốt nhất và đi ngược lại cần thêm $O(s + n)$ bước. Phép tìm kiếm nhị phân tìm ra số nguyên $v'_i$ nằm giữa 0 và $n / \varepsilon$ bằng $O(\log(n / \varepsilon) + 1)$ phép so sánh $v_i$ với các bội của $K$. Tính chung cho mọi đồ vật, việc này cần ít thời gian hơn bảng, sai khác một hằng số nhân.

Các số trong bảng là tổng các trọng lượng, nên chúng ngắn. Các số $K$ và $v'_i$ cũng ngắn. Do đó thời gian chạy là một đa thức theo kích thước của đầu vào và $1 / \varepsilon$.
:::

@fig:gopt-knapsack cho thấy ví dụ này. Định lý bảo đảm ít nhất một nửa giá trị tốt nhất, tức là ít nhất 39, còn cả hai tập mà bảng có thể trả về đều đạt hơn 98 phần trăm giá trị đó. Cận tính một khoản mất gần bằng $K$ cho cả năm đồ vật, trong khi các tập tốt nhất chỉ có hai hoặc ba đồ vật. Với $\varepsilon = \frac{1}{100}$, đơn vị là $K = 0.082$, và các giá trị làm tròn lớn hơn các giá trị thật. Khi đó bạn nên dùng các giá trị thật.

::: figure fig:gopt-knapsack {fig=c7-gopt-knapsack width=0.95}
Bên trái: các giá trị của năm đồ vật (cột rỗng) và các giá trị làm tròn của chúng nhân với $K = 4.1$ (cột đặc). Với mỗi đồ vật, hiệu nhỏ hơn 4.1. Bên phải: trọng lượng nhỏ nhất cho mỗi giá trị làm tròn xuất hiện, lấy từ hàng cuối của bảng. Đường nét đứt là giới hạn 15. Giá trị làm tròn lớn nhất có điểm không nằm cao hơn đường này là 18, đánh dấu bằng một hình vuông.
:::

Vì sao ta làm tròn các giá trị mà không làm tròn các trọng lượng? Một trọng lượng làm tròn có thể biến một tập quá nặng thành một tập trông như mang được. Một giá trị làm tròn chỉ có thể dẫn tới việc chọn một tập chấp nhận được kém hơn một chút.

Thuật toán đầu tiên thuộc loại này cho bài toán cái túi là của Ibarra và Kim [@ibarrakim1975]. Nếu P khác NP, thì có những bài toán NP-khó không có sơ đồ nào như vậy. Trong @exr:gopt-small-values, bạn chứng minh: nếu các giá trị tối ưu của một bài toán là những số nguyên nhỏ, thì một sơ đồ hoàn toàn đa thức sẽ giải đúng bài toán đó. Bài toán tìm tập độc lập lớn nhất thuộc loại này.

::: check chk:gopt-knapsack
1. Hãy tính các giá trị làm tròn của năm đồ vật với $\varepsilon = 1$. Bảng có bao nhiêu cột?
2. Một đồ vật thứ sáu có giá trị 1000 và trọng lượng 16. Điều gì hỏng nếu bước 1 của @alg:gopt-knapsack-scheme không xóa nó?
3. Vì sao các trọng lượng có thể là những số hữu tỉ tùy ý, trong khi bảng cần các giá trị nguyên?
:::
