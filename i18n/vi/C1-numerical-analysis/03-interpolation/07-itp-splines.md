---
title: Spline bậc ba
source: content/C1-numerical-analysis/03-interpolation/07-itp-splines.md
source_hash: "fd706b83"
translator: agent
reviewed_by: ""
---

Dữ liệu của @fig:itp-spline là một bậc thang: $0, 0, 0, 1, 1, 1, \frac{1}{2}, \frac{1}{2}$ tại $x = 0, 1, \dots, 7$. Đa thức bậc 7 đi qua dữ liệu này vọt lên $0.96$ giữa hai điểm đầu tiên, nơi dữ liệu nằm ngang. Đường gấp khúc qua các điểm không có các dao động như vậy, và theo @eq:itp-error, sai số của nó với $f$ trơn không quá $h^2 \lVert f'' \rVert_\infty/8$. Nhưng nó có các góc gãy. Một spline bậc ba giữ bậc thấp trên mỗi mảnh và xóa bỏ các góc gãy.

::: figure fig:itp-spline {fig=c1-itp-spline width=0.9}
Tám điểm dữ liệu tại $x = 0, \dots, 7$. Màu đen: đa thức nội suy bậc 7, dao động đến $0.96$, $-0.36$ và $-0.29$ ở những chỗ dữ liệu nằm ngang. Màu nhấn: spline bậc ba tự nhiên qua cùng các điểm đó, luôn nằm giữa $-0.2$ và $1.2$.
:::

## Định nghĩa

::: definition def:itp-spline (Spline bậc ba)
Cho $a = x_0 < x_1 < \dots < x_n = b$ là các nút. Một **spline bậc ba** trên các nút đó là một hàm $s \in C^2[a, b]$ là đa thức bậc không quá 3 trên mỗi $[x_i, x_{i + 1}]$. Một **spline bậc ba tự nhiên** còn thỏa mãn $s''(a) = s''(b) = 0$.
:::

::: lean def:itp-spline
:::

Tên gọi này đến từ chiếc thước gỗ mỏng, spline, mà những người vẽ kỹ thuật uốn qua các chốt; Schoenberg đưa ra định nghĩa toán học [@schoenberg1946]. Hãy đếm các điều kiện cho một spline nội suy: $n$ đa thức bậc ba có $4n$ hệ số, và các giá trị tại các nút cùng tính liên tục của $s'$ và $s''$ tại $n - 1$ nút trong cho $2n + 2(n - 1) = 4n - 2$ điều kiện. Còn lại hai điều kiện, mỗi đầu một điều kiện. Spline tự nhiên lấy $s'' = 0$ tại đó.

Đặt $h_i = x_{i + 1} - x_i$, cho $d_i = (y_{i + 1} - y_i)/h_i$ là hệ số góc của dây cung, và cho $M_i = s''(x_i)$ là các đạo hàm cấp hai chưa biết. Trên $[x_i, x_{i + 1}]$, hàm $s''$ là tuyến tính, đi từ $M_i$ đến $M_{i + 1}$. Lấy tích phân hai lần và khớp các giá trị $y_i, y_{i + 1}$ cho
$$ s(x) = M_i \frac{(x_{i + 1} - x)^3}{6 h_i} + M_{i + 1} \frac{(x - x_i)^3}{6 h_i} + \Bigl( \frac{y_i}{h_i} - \frac{M_i h_i}{6} \Bigr) (x_{i + 1} - x) + \Bigl( \frac{y_{i + 1}}{h_i} - \frac{M_{i + 1} h_i}{6} \Bigr) (x - x_i) . $$ {#eq:itp-spline-piece}
Hàm $s$ này liên tục và có $s''$ liên tục với mọi $M_i$. Hệ số góc tại $x_i$ từ bên phải là $d_i - h_i (2 M_i + M_{i + 1})/6$ và từ bên trái là $d_{i - 1} + h_{i - 1} (M_{i - 1} + 2 M_i)/6$. Chúng bằng nhau khi
$$ h_{i - 1} M_{i - 1} + 2 (h_{i - 1} + h_i) M_i + h_i M_{i + 1} = 6 (d_i - d_{i - 1}), \qquad i = 1, \dots, n - 1 . $$ {#eq:itp-spline-system}

::: proposition prop:itp-spline-system (Hệ phương trình spline) {lean="none: Mathlib không có spline, các đa thức bậc ba từng khúc có hai đạo hàm liên tục"}
Với mọi tập nút và giá trị, có đúng một spline bậc ba tự nhiên $s$ với $s(x_i) = y_i$. Các đạo hàm cấp hai $M_1, \dots, M_{n - 1}$ của nó là nghiệm của @eq:itp-spline-system với $M_0 = M_n = 0$.
:::

::: proof
Theo phép suy ra ở trên, $s$ là một spline nội suy tự nhiên khi và chỉ khi các $M_i$ của nó là nghiệm của hệ. Ma trận của hệ là ma trận ba đường chéo, và trong mỗi hàng, phần tử đường chéo $2(h_{i - 1} + h_i)$ lớn hơn tổng $h_{i - 1} + h_i$ của các phần tử khác. Giả sử $A M = 0$, và cho $\lvert M_i \rvert$ là lớn nhất. Hàng $i$ cho $2 (h_{i - 1} + h_i) \lvert M_i \rvert \le h_{i - 1} \lvert M_{i - 1} \rvert + h_i \lvert M_{i + 1} \rvert \le (h_{i - 1} + h_i) \lvert M_i \rvert$, nên $M_i = 0$ và $M = 0$. Vậy $A$ không suy biến.
:::

Chương 7 chỉ ra rằng phép khử Gauss không cần đổi chỗ hàng với một ma trận như vậy và vẫn ổn định. Với một ma trận ba đường chéo, nó tốn $O(n)$ phép toán. Chương trình lập các hàng của @eq:itp-spline-system và các hàng đầu mút tự nhiên $M_0 = M_n = 0$:

```go file=examples/C1/interp/spline.go region=spline-natural
for i := 1; i < n; i++ { // row i: the slopes of the two pieces agree at x_i
    sub[i], dia[i], sup[i] = h[i-1], 2*(h[i-1]+h[i]), h[i]
    r[i] = 6 * ((y[i+1]-y[i])/h[i] - (y[i]-y[i-1])/h[i-1])
}
dia[0], dia[n] = 1, 1 // natural ends: M_0 = M_n = 0
```

Với các nút $0, 1, 2, 3, 4$ và các giá trị $0, 1, 0, 1, 0$, ví dụ in ra các $M_i$ và $s(0.5)$:

```text
[0 -4.285714285714286 5.142857142857142 -4.285714285714286 0]
0.7679
```

Ở đây $d_i = \pm 1$, và các hàng $4 M_1 + M_2 = -12$, $M_1 + 4 M_2 + M_3 = 12$, $M_2 + 4 M_3 = -12$ cho $M_1 = M_3 = -\frac{30}{7}$ và $M_2 = \frac{36}{7}$.

## Các điều kiện đầu mút khác

Nếu biết các hệ số góc $s'(a) = f'(a)$ và $s'(b) = f'(b)$, spline có ràng buộc đầu mút dùng chúng. Các công thức hệ số góc ở trên cho các hàng đầu mút
$$ 2 h_0 M_0 + h_0 M_1 = 6 (d_0 - f'(a)), \qquad h_{n - 1} M_{n - 1} + 2 h_{n - 1} M_n = 6 (f'(b) - d_{n - 1}) , $$
và hệ vẫn trội đường chéo. Hàm `Spline` nhận một cờ cho trường hợp này. Khi không có hệ số góc, điều kiện không nút (not-a-knot) đòi hỏi $s'''$ liên tục tại $x_1$ và $x_{n - 1}$, để hai mảnh đầu và hai mảnh cuối mỗi cặp là một đa thức bậc ba. Cả hai điều kiện đều tái tạo mọi đa thức bậc ba, điều mà điều kiện tự nhiên không làm được.

## Độ cong nhỏ nhất

Spline tự nhiên có một tính chất giải thích tên gọi của nó.

::: theorem thm:itp-holladay (Định lý Holladay) {lean="none: Mathlib không có spline, các đa thức bậc ba từng khúc có hai đạo hàm liên tục"}
Cho $s$ là spline bậc ba tự nhiên với $s(x_i) = y_i$, $i = 0, \dots, n$, $n \ge 1$. Với mọi $g \in C^2[a, b]$ thỏa mãn $g(x_i) = y_i$,
$$ \int_a^b s''(x)^2 \, dx \le \int_a^b g''(x)^2 \, dx , $$
với dấu bằng chỉ khi $g = s$ [@holladay1957].
:::

::: proof
Đặt $e = g - s$. Khi đó $\int g''^2 = \int s''^2 + 2 \int s'' e'' + \int e''^2$, và chỉ cần chứng minh $\int_a^b s'' e'' = 0$. Lấy tích phân từng phần: $\int_a^b s'' e'' = \bigl[ s'' e' \bigr]_a^b - \int_a^b s''' e'$. Số hạng thứ nhất bằng $0$ vì $s''(a) = s''(b) = 0$. Trên $(x_i, x_{i + 1})$, hàm $s'''$ là một hằng số $c_i$, nên số hạng thứ hai là $\sum_i c_i \bigl( e(x_{i + 1}) - e(x_i) \bigr) = 0$, vì $e$ triệt tiêu tại các nút. Dấu bằng buộc $\int e''^2 = 0$, nên $e$ là tuyến tính với $n + 1 \ge 2$ không điểm, và $e = 0$.
:::

Với một thanh dầm mỏng, $\int s''^2$ gần với năng lượng uốn, nên spline tự nhiên là hình dạng có năng lượng nhỏ nhất đi qua các chốt. Đó là lý do đường cong của @fig:itp-spline êm dịu.

## Sai số và một phản ví dụ

Với $f \in C^4[a, b]$, spline có ràng buộc đầu mút thỏa mãn
$$ \lVert f - s \rVert_\infty \le \frac{5}{384} h^4 \lVert f^{(4)} \rVert_\infty , \qquad h = \max_i h_i , $$
và điều tương tự đúng với spline không nút với một hằng số khác [@deboor2001]. Các phép kiểm thử của gói kiểm tra cận này với $\sin$ trên $[0, \pi]$. Bậc $h^4$ bằng bậc của nội suy Hermite bậc ba, nhưng spline chỉ cần các giá trị.

Một phản ví dụ: nội suy Hermite bậc ba từng mảnh cho một hàm $C^1$ nhưng không phải lúc nào cũng là một spline. Lấy các giá trị $0, 1, 1$ và các hệ số góc $0, 0, 0$ tại $0, 1, 2$. Trên $[0, 1]$, đa thức bậc ba là $3x^2 - 2x^3$, với đạo hàm cấp hai $-6$ tại $x = 1$; trên $[1, 2]$, nó là hằng số $1$, với đạo hàm cấp hai $0$. Độ cong nhảy tại $x = 1$.

::: pitfall pit:itp-natural-ends
Điều kiện tự nhiên $s''(a) = s''(b) = 0$ chỉ là một phỏng đoán. Nếu $f''(a) \ne 0$, spline tự nhiên có sai số cỡ $h^2$ gần hai đầu, và chỉ cỡ $h^4$ ở giữa. Hãy dùng đầu mút có ràng buộc hoặc đầu mút không nút khi $f$ trơn và không phẳng ở hai đầu.
:::

::: check chk:itp-splines
1. Tìm spline bậc ba tự nhiên qua $(0, 0)$, $(1, 1)$, $(2, 2)$.
2. Hàm bằng $x^3$ trên $[0, 1]$ và bằng $3x^2 - 3x + 1$ trên $[1, 2]$ có phải là một spline bậc ba không? Kiểm tra $s$, $s'$ và $s''$ tại $x = 1$.
3. Vì sao spline tự nhiên của một đa thức bậc ba $f$ với $f''(a) \ne 0$ khác $f$?
:::
