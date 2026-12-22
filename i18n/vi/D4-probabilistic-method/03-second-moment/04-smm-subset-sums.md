---
title: Tổng tập con phân biệt
source: content/D4-probabilistic-method/03-second-moment/04-smm-subset-sums.md
source_hash: "ead1ff2d"
translator: agent
reviewed_by: ""
---

Không có hai tập con nào của $\{1, 2, 4, \dots, 2^{k - 1}\}$ có cùng tổng, vì mỗi số nguyên có đúng một biểu diễn nhị phân. Phần tử lớn nhất của một tập như vậy có thể nhỏ đến mức nào? Mômen bậc hai cho một cận dưới.

::: definition def:smm-distinct-sums (Tổng tập con phân biệt)
Một tập $\{x_1, \dots, x_k\}$ gồm $k$ số nguyên dương là một **tập có tổng tập con phân biệt** khi $2^k$ tập con của nó có $2^k$ tổng khác nhau. Ở đây tập con rỗng có tổng 0.
:::

::: lean def:smm-distinct-sums
:::

Chẳng hạn, $\{3, 5, 6, 7\}$ có các tổng tập con phân biệt, còn $\{1, 2, 3\}$ thì không, vì $1 + 2 = 3$. Số $n$ nhỏ nhất sao cho $[n]$ chứa một tập gồm $k$ số nguyên có các tổng tập con phân biệt là bao nhiêu? Ta gọi nó là phần tử lớn nhất tối thiểu với $k$. Các lũy thừa của 2 cho thấy nó nhiều nhất là $2^{k - 1}$. @fig:smm-subset-sums cho thấy các tập có phần tử lớn nhất nhỏ hơn.

::: figure fig:smm-subset-sums {fig=d4-smm-subset-sums width=1}
(a) Các tập có tổng tập con phân biệt của Conway và Guy, với $k = 1, \dots, 6$ phần tử. Các phần tử lớn nhất 1, 2, 4, 7, 13 và 24 của chúng là các giá trị nhỏ nhất có thể. (b) 16 tổng tập con của $\{3, 5, 6, 7\}$ trên đường thẳng từ 0 đến 21. Chúng đều khác nhau, và 6 trong 22 số từ 0 đến 21 bị bỏ trống.
:::

## Phép đếm và mômen bậc hai

Cận đầu tiên đến từ phép đếm. Cả $2^k$ tổng của một tập trong $[n]$ đều nằm trong $\{0, 1, \dots, kn\}$, và chúng khác nhau, nên $2^k \le kn + 1$. Do đó $n \ge (2^k - 1)/k$, và lấy lôgarit ta được $k \le \log_2 n + \log_2 \log_2 n + O(1)$. Nhưng phần lớn các tổng nằm gần khoảng giữa. Tổng của một tập con ngẫu nhiên có trung bình $\frac12 \sum x_i$ và độ lệch chuẩn cỡ $n \sqrt{k}$, chứ không phải $nk$. Bất đẳng thức Chebyshev làm điều này trở nên chính xác.

::: theorem thm:smm-subset-sums (Erdős và Moser) {lean="none: a second moment bound with real estimates; the proof is long"}
Nếu $\{x_1, \dots, x_k\} \subseteq [n]$ có các tổng tập con phân biệt thì
$$ n \ge \frac{2^{k + 1} - 3}{3 \sqrt{3k}} . $$ {#eq:smm-subset-bound}
Vậy $k \le \log_2 n + \frac12 \log_2 \log_2 n + O(1)$.
:::

::: proof
Cho $\varepsilon_1, \dots, \varepsilon_k$ độc lập, mỗi biến bằng 0 hoặc 1 với xác suất $1/2$, và đặt $X = \sum_i \varepsilon_i x_i$ là tổng của một tập con ngẫu nhiên đều. Trung bình của nó là $m = \frac12 \sum_i x_i$. Các số hạng độc lập và $\operatorname{Var}(\varepsilon_i x_i) = x_i^2/4$, nên $\sigma^2 = \operatorname{Var} X = \frac14 \sum_{i = 1}^{k} x_i^2 \le k n^2 / 4$. Cho $\lambda > 1$. Theo bất đẳng thức Chebyshev, $\mathbb{P}(\lvert X - m \rvert < \lambda \sigma) \ge 1 - 1/\lambda^2$. Bây giờ ta đếm. Các tổng khác nhau, nên $X$ nhận mỗi giá trị nguyên với xác suất $2^{-k}$ hoặc 0. Khoảng mở có độ dài $2 \lambda \sigma$ quanh $m$ chứa nhiều nhất $2 \lambda \sigma + 1$ số nguyên. Vậy
$$ 1 - \frac{1}{\lambda^2} \le \mathbb{P}(\lvert X - m \rvert < \lambda \sigma) \le \frac{2 \lambda \sigma + 1}{2^k} \le \frac{\lambda n \sqrt{k} + 1}{2^k} . $$
Lấy $\lambda = \sqrt{3}$, để $1 - 1/\lambda^2 = 2/3$. Khi đó $2^{k + 1}/3 \le \sqrt{3k} \, n + 1$, chính là @eq:smm-subset-bound.

Với khẳng định thứ hai, lấy lôgarit trong $2^{k + 1} \le 3 \sqrt{3k} \, n + 3 \le 6 \sqrt{3k} \, n$. Điều này cho $k \le \log_2 n + \frac12 \log_2 k + O(1)$. Cận từ phép đếm cho $k \le 2 \log_2 n$ với mọi $n$ đủ lớn, nên $\frac12 \log_2 k \le \frac12 \log_2 \log_2 n + \frac12$.
:::

Với $k = 1, \dots, 7$, cận @eq:smm-subset-bound cho phần tử lớn nhất tối thiểu là $0.19$, $0.68$, $1.44$, $2.79$, $5.25$, $9.82$ và $18.40$. Các giá trị thật là 1, 2, 4, 7, 13, 24 và 44. Cận tăng như $2^k / \sqrt{k}$, trong khi tỉ số giữa giá trị thật và $2^k$ giảm chậm, từ $1/2$ xuống $0.34$.

Erdős phỏng đoán rằng phần tử lớn nhất tối thiểu ít nhất là $c \, 2^k$ với một hằng số $c > 0$ nào đó, và giả thuyết này vẫn còn mở. Các tập của Conway và Guy có các phần tử lớn nhất 1, 2, 4, 7, 13, 24, 44, 84, 161, 309, và cứ thế, nhỏ hơn $2^k/3$ khi $8 \le k \le 14$.

## Tìm kiếm phần tử lớn nhất tối thiểu

Một phép tìm kiếm tìm ra phần tử lớn nhất tối thiểu với $k$ nhỏ.

::: algorithm alg:smm-subset-sums (Phần tử lớn nhất tối thiểu)
1. với $n = k, k + 1, \dots$: đặt $n$ vào tập $S$, và lưu tập $\Sigma$ các tổng tập con của $S$
2. thêm các phần tử $x$ nhỏ hơn phần tử vừa thêm, theo thứ tự giảm dần; bỏ qua $x$ nếu $x + \Sigma$ giao $\Sigma$, vì khi đó hai tập con có cùng tổng
3. rời một nhánh nếu $r$ phần tử còn phải thêm, mỗi phần tử nhiều nhất là $x$, không thể đưa tổng của $S$ lên tới $2^k - 1$
4. trả về $n$ đầu tiên và tập $S$ đầu tiên có $k$ phần tử
:::

Bước 3 đúng vì $2^k$ tổng khác nhau nằm giữa 0 và tổng của tập. Chương trình `MinLargest` lưu $\Sigma$ dưới dạng một tập bit, và việc thêm $x$ dịch tập này đi $x$ vị trí.

```go file=examples/D4/secondmoment/secondmoment.go region=subset-sums
if total+r*x-r*(r-1)/2 < 1<<k-1 {
    return nil
}
moved := shift(sums, x)
if count(and(moved, sums)) > 0 {
    continue
}
```

Phép thử kiểm tra `MinLargest` với $k \le 7$, và kiểm tra rằng `DistinctSums` chấp nhận $\{3, 5, 6, 7\}$ và bác bỏ $\{1, 2, 3\}$.

::: check chk:smm-subset-sums
1. $\{2, 3, 4\}$ có các tổng tập con phân biệt không? Còn $\{2, 3, 5\}$ thì sao?
2. Trong chứng minh của @thm:smm-subset-sums, vì sao $X$ nhận mỗi giá trị với xác suất $2^{-k}$ hoặc 0?
3. Tính cận của @eq:smm-subset-bound với $k = 10$, và so sánh nó với $(2^{10} - 1)/10$.
:::
