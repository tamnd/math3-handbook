---
title: Tốc độ tăng của các số phân hoạch
source: content/D2-combinatorics/11-coefficient-asymptotics/07-acf-partitions.md
source_hash: "7b5868e5"
translator: agent
reviewed_by: ""
---

Các số phân hoạch $p(n)$ của Chương 5 tăng nhanh hơn mọi lũy thừa của $n$ và chậm hơn mọi $K^n$ với $K > 1$. Hàm sinh $P(z) = \prod_m 1/(1 - z^m)$ của chúng có bán kính 1, nên tốc độ tăng là 1, và mọi điểm của đường tròn đơn vị nơi có một $z^m = 1$ đều là một điểm kỳ dị. Các phương pháp của @sec:acf-poles và @sec:acf-singularity không áp dụng được. Cận điểm yên ngựa của @sec:acf-saddle-bound đã cho chặn trên $\log p(n) \le \pi\sqrt{2n/3}$, và mục này chỉ ra rằng chặn đó có đúng bậc và đúng hằng số.

## Một chặn dưới

::: proposition prop:acf-partition-lower (Một chặn dưới cho các phân hoạch) {lean="none: an explicit lower bound for `p(n)`, long"}
Với mọi $n \ge 1$, $\log p(n) \ge 2\sqrt n - 2 \log n - 6$.
:::

::: proof
Với $n < 4$ vế phải âm, và $p(n) \ge 1$. Cho $n \ge 4$ và $k = \lfloor \sqrt n \rfloor \ge 2$. Một [[composition-of-integer|hợp thành]] của $n$ thành $k$ phần cho một phân hoạch có $k$ phần khi sắp xếp các phần của nó, và nhiều nhất $k!$ hợp thành cho cùng một phân hoạch. Có $\binom{n-1}{k-1}$ hợp thành như vậy, nên
$$ p(n) \ge \frac{1}{k!} \binom{n-1}{k-1} \ge \frac{(n - k)^{k-1}}{k! \, (k - 1)!} \ge \frac{(n - k)^{k-1}}{(k!)^2} . $$
So sánh tổng $\log 2 + \dots + \log(k - 1)$ với tích phân của $\log x$ từ 1 tới $k$: điều này cho $\log k! \le \log k + k \log k - k + 1$. Vì $n \ge k^2$, ta có $n - k \ge k^2 (1 - 1/k)$, và $\log(1 - u) \ge -2u$ với $0 \le u \le \tfrac12$ cho $\log(n - k) \ge 2 \log k - 2/k$. Vậy
$$ \log p(n) \ge (k - 1)(2\log k - 2/k) - 2 \bigl( (k + 1) \log k - k + 1 \bigr) \ge 2k - 4 \log k - 4 . $$
Với $k > \sqrt n - 1$ và $\log k \le \tfrac12 \log n$, số này ít nhất là $2\sqrt n - 2\log n - 6$.
:::

Vậy $\log p(n)$ nằm giữa $2\sqrt n - O(\log n)$ và $2.565\sqrt n$. Chặn dưới chỉ đếm các phân hoạch có khoảng $\sqrt n$ phần, trong khi một phân hoạch điển hình của $n$ có khoảng $\frac{\sqrt{6n}}{2\pi} \log n$ phần, và đó là lý do nó mất hằng số. Một cách đếm tinh hơn cho kết quả đầy đủ.

::: theorem thm:acf-partition-log (Logarit của p(n)) {lean="none: rests on the two bounds"}
$\log p(n) \sim \pi \sqrt{2n/3}$.
:::

Nửa trên là @prop:acf-partition-bound. P. Erdős đưa ra một chứng minh sơ cấp cho nửa dưới năm 1942 [@erdos1942]. Ông bắt đầu từ đồng nhất thức $n \, p(n) = \sum_{k=1}^{n} \sigma(k) \, p(n - k)$, trong đó $\sigma(k)$ là tổng các ước của $k$, và chứng minh $p(n) \ge e^{(c - \varepsilon)\sqrt n}$ với $c = \pi\sqrt{2/3}$ bằng quy nạp theo $n$. Ta không trình bày lại chứng minh. Sự hội tụ trong @thm:acf-partition-log chậm: thương $\log p(n) / \bigl(\pi\sqrt{2n/3}\bigr)$ bằng $0.74$ tại $n = 100$ và $0.89$ tại $n = 1000$. Lý do là thừa số $1/n$ trong định lý tiếp theo, mà logarit của nó không nhỏ so với $\sqrt n$ với các giá trị $n$ này.

## Công thức của Hardy và Ramanujan

::: theorem thm:acf-hardy-ramanujan (Hardy và Ramanujan) {lean="none: the circle method, long"}
$$ p(n) \sim \frac{1}{4\sqrt3 \, n} \, e^{\pi \sqrt{2n/3}} . $$ {#eq:acf-hardy-ramanujan}
:::

G. H. Hardy và S. Ramanujan chứng minh điều này năm 1918 [@hardyramanujan1918], và ta phát biểu nó mà không chứng minh. Phương pháp của họ là một phương pháp điểm yên ngựa trên đường tròn, với một nét mới. Hàm $P(r e^{i\theta})$ lớn không chỉ gần $\theta = 0$ mà còn gần mỗi góc $2\pi h/k$, vì $P$ có điểm kỳ dị tại mọi căn của đơn vị. Đóng góp lớn nhất đến từ $\theta = 0$, và nó cho @eq:acf-hardy-ramanujan. Đóng góp của các căn khác của đơn vị nhỏ hơn theo cấp mũ, và Hardy và Ramanujan cộng chúng lại thành một chuỗi. Mỗi số hạng đến từ một phương trình hàm của $P$ dưới các ánh xạ $z \mapsto e^{2\pi i h/k} z$, thuộc về lý thuyết dạng modular. Bảng sau so sánh công thức với các giá trị chính xác, mà hệ thức truy hồi của @thm:ptid-euler-recurrence tính được.

| $n$ | $p(n)$ | @eq:acf-hardy-ramanujan | tỉ số |
| --- | --- | --- | --- |
| 10 | 42 | 48.10 | 1.145 |
| 50 | 204226 | $2.176 \cdot 10^{5}$ | 1.065 |
| 100 | 190569292 | $1.993 \cdot 10^{8}$ | 1.046 |
| 200 | 3972999029388 | $4.100 \cdot 10^{12}$ | 1.032 |
| 1000 | $2.406 \cdot 10^{31}$ | $2.440 \cdot 10^{31}$ | 1.014 |

Tỉ số tiến tới 1 như $1 + c/\sqrt n$, với $c \approx 0.44$. @fig:acf-partitions cho thấy các logarit. Chặn $\pi\sqrt{2n/3}$ của @prop:acf-partition-bound nằm trên $\log p(n)$ khoảng $\log(4\sqrt3 \, n)$, và logarit của @eq:acf-hardy-ramanujan khó phân biệt với $\log p(n)$.

::: figure fig:acf-partitions {fig=d2-acf-partitions width=0.9}
Logarit của $p(n)$, vẽ bằng các điểm, với $n$ tới 1000, so với ba đường cong: chặn trên $\pi\sqrt{2n/3}$, logarit của công thức Hardy và Ramanujan, được tô màu, và chặn dưới $2\sqrt n - 2\log n - 6$, vẽ nét đứt. Công thức Hardy và Ramanujan nằm trên các điểm.
:::

Các bước tương tự dùng được cho nhiều tích. Các phân hoạch thành các phần phân biệt có hàm sinh $\prod_m (1 + z^m)$, và việc so sánh $\sum_m \log(1 + e^{-mt})$ với một tích phân cho $\log q(n) \le \pi\sqrt{n/3}$ với số lượng $q(n)$ của chúng, trong @exr:acf-distinct-parts.

Hàm `Compare` trong `examples/D2/asymptotics` in các số đếm chính xác của chương này cạnh các dạng tiệm cận của chúng. Nó tính các giá trị chính xác bằng các chuỗi của `examples/D2/series` và các phân hoạch của `examples/D2/partitions`, và tính các dạng tiệm cận bằng `float64` với logarit:

::: algorithm alg:acf-compare (Giá trị chính xác so với dạng tiệm cận)
1. đầu vào: một dãy $a_n$ các số nguyên chính xác và một hàm $\ell(n)$, logarit của dạng tiệm cận của dãy
2. với mỗi $n$ trong một danh sách các cỡ:
3. | $\lambda \gets \log a_n$, từ các bit của số nguyên $a_n$
4. | in $n$ và $\exp\bigl(\ell(n) - \lambda\bigr)$, tỉ số của dạng tiệm cận với $a_n$
:::

```go file=examples/D2/asymptotics/compare.go region=compare
for _, n := range ns {
    lambda := LogBig(a[n])
    ratio := Ratio(a[n], logForm(n))
    fmt.Fprintf(w, "%5d  log a_n = %10.4f  form/a_n = %.6f\n", n, lambda, ratio)
}
```

::: check chk:acf-partitions
1. Kiểm tra @prop:acf-partition-bound và @prop:acf-partition-lower với $n = 10$, với $p(10) = 42$.
2. Tính tỉ số của @eq:acf-hardy-ramanujan với $p(n)$ khi $n = 5$, với $p(5) = 7$.
3. Theo @eq:acf-hardy-ramanujan, $p(1000)$ có bao nhiêu chữ số thập phân?
:::
