---
title: Các công thức nội suy
source: content/C1-numerical-analysis/06-quadrature/02-qdr-interpolatory.md
source_hash: "5073933e"
translator: agent
reviewed_by: ""
---

N1 tìm ra công thức hình thang và công thức Simpson bằng cách lấy tích phân một đường thẳng và một parabol đi qua các giá trị của $f$. Ý tưởng này mở rộng cho số điểm bất kỳ: thay $f$ bởi đa thức nội suy của nó và lấy tích phân chính xác đa thức đó.

## Các công thức cầu phương và bậc của chúng

Cho $I(f) = \int_a^b f(x) \, dx$. Một công thức cầu phương với $n$ nút là một công thức
$$ Q_n(f) = \sum_{j = 1}^{n} w_j \, f(x_j) $$ {#eq:qdr-rule}
với các nút phân biệt $x_j \in [a, b]$ và các trọng số thực $w_j$. Sai số của nó là $E(f) = I(f) - Q_n(f)$. Cả $I$ và $Q_n$ đều tuyến tính theo $f$, nên $E$ tuyến tính.

::: definition def:qdr-degree-exactness (Bậc chính xác)
Một công thức $Q_n$ chính xác với $f$ nếu $Q_n(f) = I(f)$. **Bậc chính xác** của $Q_n$ là số $d$ lớn nhất sao cho $Q_n$ chính xác với mọi đa thức bậc không quá $d$.
:::

::: lean def:qdr-degree-exactness
:::

Nhờ tính tuyến tính, bậc ít nhất là $d$ khi và chỉ khi $Q_n$ chính xác với $1, x, \dots, x^{d}$. Công thức hình thang $\frac{b - a}{2}(f(a) + f(b))$ chính xác với $1$ và $x$ nhưng không với $x^{2}$, nên bậc của nó là 1. Công thức Simpson có bậc 3, như N1 đã chỉ ra (@eq:num-simpson-panel). Một phản ví dụ: công thức $f(0) + f(1)$ trên $[0, 1]$ cho $2$ với $f = 1$, nên nó không có bậc chính xác.

Khi đã cho các nút, các trọng số làm cho bậc lớn nhất có thể đến từ phép nội suy. Cho $\ell_j$ là các đa thức cơ sở Lagrange của các nút, với $\ell_j(x_i) = \delta_{ij}$, và cho $p = \sum_j f(x_j) \ell_j$ là đa thức nội suy bậc không quá $n - 1$. Khi đó
$$ \int_a^b p(x) \, dx = \sum_{j = 1}^{n} f(x_j) \int_a^b \ell_j(x) \, dx . $$
Công thức với các trọng số $w_j = \int_a^b \ell_j$ là công thức nội suy của các nút.

::: proposition prop:qdr-interpolatory (Các công thức nội suy)
Một công thức với $n$ nút phân biệt có bậc chính xác ít nhất $n - 1$ khi và chỉ khi các trọng số của nó là $w_j = \int_a^b \ell_j(x) \, dx$.
:::

::: proof
Nếu bậc ít nhất là $n - 1$, áp dụng công thức cho $\ell_j$, đa thức này có bậc $n - 1$: $\int_a^b \ell_j = Q_n(\ell_j) = \sum_i w_i \ell_j(x_i) = w_j$. Ngược lại, cho $w_j = \int \ell_j$ và cho $q$ có bậc không quá $n - 1$. Khi đó $q = \sum_j q(x_j) \ell_j$, vì cả hai vế đều nội suy $q$ tại $n$ nút, nên $Q_n(q) = \sum_j q(x_j) \int \ell_j = \int q$.
:::

::: lean prop:qdr-interpolatory
:::

Sai số của một công thức nội suy suy ra từ sai số của phép nội suy, @thm:itp-error: nếu $f \in C^{n}[a, b]$ và $\lvert f^{(n)} \rvert \le M_n$ thì
$$ \lvert E(f) \rvert = \Bigl\lvert \int_a^b (f - p) \Bigr\rvert \le \frac{M_n}{n!} \int_a^b \lvert \ell(x) \rvert \, dx , $$ {#eq:qdr-interpolatory-error}
với đa thức nút $\ell(x) = \prod_j (x - x_j)$ của @def:itp-node-polynomial. @sec:qdr-peano cho các hằng số sắc hơn.

## Các công thức Newton-Cotes

::: definition def:qdr-newton-cotes (Các công thức Newton-Cotes)
Cho $n \ge 1$ và $h = (b - a)/n$. **Công thức Newton-Cotes** đóng với $n + 1$ nút là công thức nội suy với các nút cách đều $a + jh$, $j = 0, \dots, n$. Công thức Newton-Cotes mở với $n - 1$ nút là công thức nội suy với các nút trong $a + jh$, $j = 1, \dots, n - 1$.
:::

::: lean def:qdr-newton-cotes
:::

Phép đổi biến $x = a + th$ cho thấy các trọng số đóng là $h \alpha_j$ với các số $\alpha_j$ chỉ phụ thuộc vào $n$. Chúng là nghiệm của các phương trình mômen $\sum_{j = 0}^{n} \alpha_j \, j^{k} = n^{k + 1}/(k + 1)$ với $k = 0, \dots, n$. Hàm Go lập các phương trình này trong số học hữu tỉ chính xác với `math/big` và giải chúng bằng phép khử, nên các trọng số ra dưới dạng phân số:

```go file=examples/C1/quad/quad.go region=newton-cotes
m := n + 1
A := make([][]*big.Rat, m) // the rows k = 0, ..., n of the system, with the right side in column m
for k := range A {
    A[k] = make([]*big.Rat, m+1)
    for j := 0; j < m; j++ {
        A[k][j] = new(big.Rat).SetInt(new(big.Int).Exp(big.NewInt(int64(j)), big.NewInt(int64(k)), nil))
    }
    nk := new(big.Int).Exp(big.NewInt(int64(n)), big.NewInt(int64(k+1)), nil)
    A[k][m] = new(big.Rat).SetFrac(nk, big.NewInt(int64(k+1)))
}
```

Các công thức đầu tiên là:

| $n$ | $\alpha_0, \dots, \alpha_n$ | tên | bậc |
| --- | --- | --- | --- |
| 1 | $\frac{1}{2}, \frac{1}{2}$ | hình thang | 1 |
| 2 | $\frac{1}{3}, \frac{4}{3}, \frac{1}{3}$ | Simpson | 3 |
| 3 | $\frac{3}{8}, \frac{9}{8}, \frac{9}{8}, \frac{3}{8}$ | Simpson $\frac{3}{8}$ | 3 |
| 4 | $\frac{14}{45}, \frac{64}{45}, \frac{8}{15}, \frac{64}{45}, \frac{14}{45}$ | Boole | 5 |

Bậc là $n$ với $n$ lẻ và $n + 1$ với $n$ chẵn. Công thức đối xứng qua trung điểm $c$ của $[a, b]$, nên với $n$ chẵn, nó cho 0 với hàm lẻ $(x - c)^{n + 1}$, giống như tích phân. Công thức Simpson với ba nút có cùng bậc với công thức $\frac{3}{8}$ với bốn nút, nên người ta dùng các công thức chẵn. Công thức mở đơn giản nhất là công thức trung điểm $(b - a) f(\frac{a + b}{2})$, với $n = 2$.

## Các trọng số âm

@fig:qdr-newton-cotes-weights cho thấy các trọng số với $n = 2, \dots, 12$. Đến $n = 7$, chúng đều dương. Với $n = 8$, ba trọng số âm, $\alpha_2 = \alpha_6 = -\frac{3712}{14175}$ và $\alpha_4 = -\frac{3632}{2835}$, và từ $n = 10$ trở đi, các trọng số đổi dấu xen kẽ và tăng.

::: figure fig:qdr-newton-cotes-weights {fig=c1-qdr-newton-cotes-weights width=0.95}
Các trọng số $\alpha_j/n$ của các công thức Newton-Cotes đóng trên $[0, 1]$ với $n = 2$ đến $12$, vẽ thành các cột tại các nút $j/n$; trên mỗi hàng, tổng của chúng là 1. Các trọng số âm có màu nhấn. Chúng xuất hiện lần đầu với $n = 8$, và với $n = 12$, các trọng số lớn nhất khoảng $\pm 1.4$, nên tổng các độ lớn của chúng là $7.5$.
:::

Vì sao các trọng số âm gây hại? Nếu mỗi giá trị $f(x_j)$ có một sai số $\varepsilon_j$ với $\lvert \varepsilon_j \rvert \le \varepsilon$, do làm tròn hoặc do đo đạc, thì công thức thay đổi một lượng $\sum_j w_j \varepsilon_j$, có thể lớn đến $\varepsilon \sum_j \lvert w_j \rvert$. Với các trọng số dương, $\sum_j \lvert w_j \rvert = \sum_j w_j = b - a$, giá trị nhỏ nhất có thể. Với $n = 12$, hệ số này là $7.5 (b - a)$, và nó tăng theo hàm mũ với $n$ [@davis1984]. Cùng tổng đó xuất hiện trong sai số với một $f$ trơn: nếu $q$ là một đa thức bất kỳ bậc không quá $d$, bậc của công thức, thì
$$ \lvert E(f) \rvert = \lvert E(f - q) \rvert \le \Bigl( b - a + \sum_j \lvert w_j \rvert \Bigr) \max_{[a, b]} \lvert f - q \rvert . $$ {#eq:qdr-lebesgue-bound}
Với các trọng số lớn, một xấp xỉ đa thức tốt không bảo đảm một sai số nhỏ. Với hàm Runge $1/(1 + 25 x^{2})$ trên $[-1, 1]$, các hiệu $Q - I$ của các công thức Newton-Cotes đóng với $n = 2, 4, 8, 12, 16, 20$ là $0.81$, $-0.075$, $-0.25$, $-0.61$, $-1.8$ và $-5.9$. Các công thức phân kỳ, giống như các đa thức nội suy trên điểm cách đều của Chương 3.

Cách chữa là giữ bậc thấp và dùng nhiều đoạn con. Các công thức ghép của N1, công thức hình thang $T_n$ và công thức Simpson $S_n$, áp dụng một công thức bậc cố định trên mỗi đoạn trong $n$ đoạn con nhỏ. Các trọng số của chúng dương, và sai số của chúng giảm như $h^{2}$ và $h^{4}$. @sec:qdr-euler-maclaurin chỉ ra cách nâng bậc của công thức hình thang mà không cần trọng số mới. @sec:qdr-gauss chỉ ra cách nâng bậc của một công thức đơn mà vẫn giữ mọi trọng số dương, bằng cách dịch chuyển các nút.

::: pitfall pit:qdr-high-order-newton-cotes
Một bảng các trọng số Newton-Cotes với $n = 10$ trông như một bước tiến so với công thức Simpson, vì bậc của nó là 11. Trong thực tế, công thức khuếch đại sai số làm tròn và sai số dữ liệu, và với các hàm như hàm Runge, nó không hội tụ. Hãy dùng các công thức ghép bậc thấp, hoặc các công thức Gauss hay Clenshaw-Curtis, với các trọng số đều dương.
:::

::: check chk:qdr-interpolatory
1. Dùng các phương trình mômen để tìm các trọng số $\alpha_0, \alpha_1, \alpha_2, \alpha_3$ của công thức đóng với $n = 3$.
2. Chứng minh rằng $\sum_j w_j = b - a$ với mọi công thức có bậc ít nhất 0.
3. Các giá trị của $f$ mang sai số không quá $10^{-10}$. Hãy chặn sai số gây ra của công thức đóng với $n = 12$ trên $[0, 1]$, và của công thức Simpson.
:::
