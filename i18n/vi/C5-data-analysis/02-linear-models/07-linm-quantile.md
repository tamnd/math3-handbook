---
title: "Hồi quy phân vị"
source: content/C5-data-analysis/02-linear-models/07-linm-quantile.md
source_hash: "86e30d64"
translator: agent
reviewed_by: ""
---

Bình phương tối thiểu khớp trung bình của $y$ tại mỗi $x$. Một người mua sợ gặp phải một chiếc xe tồi muốn biết mức tiết kiệm nhiên liệu mà 90 phần trăm số xe có một khối lượng cho trước đạt được, một phân vị của $y$ tại mỗi $x$. Mục này khớp nó bằng một hàm tổn thất có điểm cực tiểu là một phân vị và bằng các quy hoạch tuyến tính của C4 Chương 5.

## Hàm tổn thất check

Trung vị cực tiểu hóa $\sum_i \lvert y_i - q \rvert$ (@prop:desc-median-minimizes). Để đạt tới các phân vị khác, ta làm nghiêng hàm giá trị tuyệt đối.

::: definition def:linm-check-loss (Hàm tổn thất check)
Cho $0 < \tau < 1$. **Hàm tổn thất check** tại mức $\tau$ là
$$ \rho_\tau(u) = u \bigl( \tau - \mathbf{1}[u < 0] \bigr) = \begin{cases} \tau u , & u \ge 0 , \\ (\tau - 1) u , & u < 0 . \end{cases} $$ {#eq:linm-check}
Nó còn được gọi là hàm tổn thất pinball.
:::

Với $\tau = 1/2$ nó bằng $\lvert u \rvert / 2$. Với $u^+ = \max(u, 0)$ và $u^- = \max(-u, 0)$, $\rho_\tau(u) = \tau u^+ + (1 - \tau) u^-$: một điểm nằm trên đường khớp tốn $\tau$ cho mỗi đơn vị và một điểm nằm dưới tốn $1 - \tau$.

::: theorem thm:linm-quantile-minimizer (Các phân vị cực tiểu hóa hàm tổn thất check)
Cho $y_1, \ldots, y_n$ là các số thực, với các thống kê thứ tự $y_{(1)} \le \cdots \le y_{(n)}$, cho $0 < \tau < 1$, và cho $f(q) = \sum_i \rho_\tau(y_i - q)$.
1. Một số $q$ cực tiểu hóa $f$ khi và chỉ khi $\#\{i : y_i < q\} \le n\tau \le \#\{i : y_i \le q\}$.
2. [[sample-quantile|Phân vị mẫu]] $y_{(\lceil n\tau \rceil)}$ (@def:desc-sample-quantile) cực tiểu hóa $f$. Nếu $n\tau$ không là số nguyên, nó là điểm cực tiểu duy nhất. Nếu $n\tau = k$ là một số nguyên, các điểm cực tiểu là khoảng $[y_{(k)}, y_{(k+1)}]$.
:::

::: proof
1. Mỗi số hạng $q \mapsto \rho_\tau(y_i - q)$ là lồi và tuyến tính từng khúc, với hệ số góc $-\tau$ khi $q < y_i$ và $1 - \tau$ khi $q > y_i$. Do đó $f$ lồi, và nó có đạo hàm một phía ở mọi nơi. Khi $q$ dịch sang phải, các số hạng với $y_i \le q$ tăng với tốc độ $1 - \tau$ và các số hạng với $y_i > q$ giảm với tốc độ $\tau$. Do đó
$$ f'_+(q) = (1 - \tau)\, \#\{y_i \le q\} - \tau\, \#\{y_i > q\} = \#\{y_i \le q\} - n\tau , $$
và tương tự $f'_-(q) = \#\{y_i < q\} - n\tau$. Một hàm lồi một biến đạt cực tiểu tại $q$ khi và chỉ khi $f'_-(q) \le 0 \le f'_+(q)$, đó chính là điều kiện của mục 1. Theo ngôn ngữ của C4 Chương 2, $0$ là một [[subgradient|dưới gradient]] của $f$ tại $q$.
2. Cho $k = \lceil n\tau \rceil$ và $q = y_{(k)}$. Có nhiều nhất $k - 1 < n\tau$ giá trị nhỏ hơn $q$, và có ít nhất $k \ge n\tau$ giá trị không vượt quá $q$, nên mục 1 đúng. Nếu hai điểm $q < q'$ đều là điểm cực tiểu, thì $f$ là hằng trên $[q, q']$, nên $f'_+(r) = 0$ với một $r$ nào đó nằm giữa chúng, và $n\tau = \#\{y_i \le r\}$ là một số nguyên. Nếu $n\tau = k$, mục 1 đúng chính xác với các $q$ có nhiều nhất $k$ giá trị nhỏ hơn và ít nhất $k$ giá trị không vượt quá $q$, tức là $[y_{(k)}, y_{(k+1)}]$.
:::

Với 392 xe, các phân vị mẫu của mức tiết kiệm nhiên liệu tại các mức 0.1, 0.5 và 0.9 là 14.0, 22.5 và 34.2 dặm trên một galông. Với $\tau = 1/2$, $n\tau = 196$, nên mọi $q$ từ $y_{(196)} = 22.5$ đến $y_{(197)} = 23.0$ đều là điểm cực tiểu.

## Phân vị hồi quy

Thay hằng số $q$ bằng một hàm tuyến tính $x_i^{\mathsf T} \beta$. Điểm cực tiểu của
$$ F_\tau(\beta) = \sum_{i=1}^{n} \rho_\tau(y_i - x_i^{\mathsf T} \beta) $$ {#eq:linm-quantile-objective}
là phân vị hồi quy tại mức $\tau$, và việc khớp nó là **hồi quy phân vị** [@koenker1978]. Với $\tau = 1/2$ nó là độ lệch tuyệt đối nhỏ nhất. Hàm mục tiêu lồi và tuyến tính từng khúc, điều này làm nó thành một quy hoạch tuyến tính.

::: theorem thm:linm-quantile-lp (Hồi quy phân vị là một quy hoạch tuyến tính)
Cho $X$ là ma trận $n \times p$ có hạng $p$, cho $y \in \mathbb{R}^n$, và cho $0 < \tau < 1$.
1. Giá trị nhỏ nhất của $F_\tau$ bằng giá trị nhỏ nhất của [[linear-program|quy hoạch tuyến tính]]
$$ \min_{\beta, u, v}\ \tau\, \mathbf{1}^{\mathsf T} u + (1 - \tau)\, \mathbf{1}^{\mathsf T} v \quad \text{subject to} \quad X\beta + u - v = y ,\ u \ge 0 ,\ v \ge 0 , $$ {#eq:linm-quantile-lp}
với $\beta$ tự do. Một vectơ $\beta$ cực tiểu hóa $F_\tau$ khi và chỉ khi $(\beta, r^+, r^-)$ là nghiệm của @eq:linm-quantile-lp, trong đó $r = y - X\beta$ và các phần được lấy theo từng phần tử.
2. $F_\tau$ có một điểm cực tiểu $\beta$ sao cho $y_i = x_i^{\mathsf T} \beta$ đúng với $p$ chỉ số $i$ mà các hàng $x_i$ của chúng độc lập tuyến tính.
:::

::: proof
1. Cho $(\beta, u, v)$ chấp nhận được và $r = y - X\beta$. Khi đó $u = r + v \ge r$ và $u \ge 0$, nên $u \ge r^+$. Tương tự $v \ge r^-$. Do đó hàm mục tiêu ít nhất bằng $\tau \mathbf{1}^{\mathsf T} r^+ + (1 - \tau) \mathbf{1}^{\mathsf T} r^- = F_\tau(\beta)$, với dấu bằng khi $u = r^+$ và $v = r^-$, là chấp nhận được. Do đó quy hoạch có giá trị tối ưu $\min_\beta F_\tau(\beta)$, và các nghiệm của nó là các bộ ba $(\beta, r^+, r^-)$ với $\beta$ là một điểm cực tiểu của $F_\tau$.
2. Tồn tại một điểm cực tiểu: với $m = \min(\tau, 1 - \tau)$, $F_\tau(\beta) \ge m (\lVert X\beta \rVert_1 - \lVert y \rVert_1)$, đại lượng này tiến tới $\infty$ cùng với $\lVert \beta \rVert$ vì $X$ có hạng $p$.

Cho $\beta$ là một điểm cực tiểu, $r = y - X\beta$ và $Z = \{i : r_i = 0\}$. Giả sử các hàng $x_i$ với $i \in Z$ không sinh ra $\mathbb{R}^p$. Lấy $\delta \ne 0$ trực giao với tất cả các hàng đó. Vì $X\delta \ne 0$, có một $i \notin Z$ với $x_i^{\mathsf T} \delta \ne 0$. Dọc theo $\beta + t\delta$ các phần dư là $r_i - t\, x_i^{\mathsf T} \delta$. Các phần dư trong $Z$ vẫn bằng 0, và các phần dư khác giữ nguyên dấu cho tới khi một phần dư đạt 0, tại $t^*$ có độ lớn nhỏ nhất. Giữa một bội âm nhỏ của $t^*$ và $t^*$, $F_\tau(\beta + t\delta)$ là affine theo $t$ với cực tiểu tại điểm trong 0, nên nó là hằng. Do đó $\beta + t^*\delta$ là một điểm cực tiểu có thêm một phần dư bằng 0, tại một hàng nằm ngoài không gian sinh bởi các hàng cũ. Sau nhiều nhất $p$ bước như vậy, các hàng trong $Z$ sinh ra $\mathbb{R}^p$.
:::

Vậy một mô hình khớp tối ưu đi qua $p$ điểm dữ liệu, giống như một trung vị đi qua một giá trị dữ liệu. Với một đường thẳng, một trong $\binom{n}{2}$ đường thẳng qua hai điểm là tối ưu, một phép kiểm tra chậm nhưng chính xác. Trong dạng chuẩn của @def:lpsx-standard-form, các nghiệm cơ sở chấp nhận được, sai khác hiện tượng suy biến, chính là các mô hình khớp này, và @thm:lpsx-fundamental nói rằng một trong số chúng là tối ưu.

Nếu $X$ có một cột toàn số một, hãy dịch hệ số chặn của một $\beta$ tối ưu lên và xuống. Như trong chứng minh của @thm:linm-quantile-minimizer, các đạo hàm một phía $\#\{r_i \le 0\} - n\tau \ge 0$ và $\#\{r_i < 0\} - n\tau \le 0$ cho
$$ \#\{i : y_i < x_i^{\mathsf T} \beta\} \ \le\ n\tau\ \le\ \#\{i : y_i \le x_i^{\mathsf T} \beta\} . $$ {#eq:linm-quantile-count}
Khoảng một tỉ lệ $\tau$ các điểm nằm dưới đường khớp.

Theo [[lp-duality-theorem|định lý đối ngẫu]] (@thm:lpsx-duality), @eq:linm-quantile-lp có một bài toán đối ngẫu với cùng giá trị tối ưu, mà @exr:linm-quantile-dual suy ra từ @def:lpsx-dual:
$$ \max_{d}\ y^{\mathsf T} d \quad \text{subject to} \quad X^{\mathsf T} d = 0 ,\quad \tau - 1 \le d_i \le \tau . $$ {#eq:linm-quantile-dual}
Với $a = d + (1 - \tau) \mathbf{1}$, các ràng buộc trở thành $X^{\mathsf T} a = (1 - \tau) X^{\mathsf T} \mathbf{1}$ và $0 \le a_i \le 1$. Theo điều kiện bù (@prop:lpsx-complementary-slackness), $a_i$ bằng 1 với một điểm nằm trên đường khớp và bằng 0 với một điểm nằm dưới. Xem như các hàm của $\tau$, đây là các điểm hạng hồi quy, và với $X = \mathbf{1}$ chúng mang các hạng của các $y_i$.

::: algorithm alg:linm-quantile (Hồi quy phân vị bằng phương pháp đơn hình)
**Đầu vào:** $X$ có hạng $p$, $y$, và một mức $\tau$ trong $(0, 1)$.

1. Viết $\beta = \beta^+ - \beta^-$ với $\beta^\pm \ge 0$. Khi đó @eq:linm-quantile-lp ở dạng chuẩn với các biến $(\beta^+, \beta^-, u, v) \ge 0$, ma trận $n \times (2p + 2n)$ $A = [X, -X, I, -I]$, vế phải $y$ và chi phí $(0, 0, \tau \mathbf{1}, (1 - \tau) \mathbf{1})$.
2. Khớp bình phương tối thiểu và dịch các phần dư của nó đi một lượng bằng phân vị mức $\tau$ của chúng. Lấy các hàng theo thứ tự tăng dần độ lớn của các phần dư đã dịch. Giữ một hàng nếu phần của nó trực giao với các hàng đã giữ lớn hơn $0.1$ độ dài của nó, cho tới khi giữ được $p$ hàng.
3. Cho $\beta$ là mô hình khớp đi qua các hàng đã giữ. Cơ sở đầu tiên có cột của $\beta_j^+$ hoặc $\beta_j^-$ với mỗi $j$, theo dấu của $\beta_j$, và với mỗi hàng còn lại có cột của $u_i$ hoặc $v_i$, theo dấu của $y_i - x_i^{\mathsf T} \beta$. Nó chấp nhận được, và ma trận của nó khả nghịch vì các hàng đã giữ độc lập.
4. Chạy phương pháp đơn hình hiệu chỉnh (@alg:lpsx-revised) với quy tắc Dantzig từ cơ sở này.

**Đầu ra:** $\beta = \beta^+ - \beta^-$, các hàng nằm trên đường khớp, nghiệm đối ngẫu $a = d + (1 - \tau) \mathbf{1}$ và số phép xoay.
:::

Cơ sở đầu tiên tốn một lần khớp bình phương tối thiểu và bắt đầu gần điểm tối ưu. Mã Go dựng quy hoạch của bước 1 rồi gọi `simplex.Revised` từ `examples/C4/simplex`.

```go file=examples/C5/linmodel/linmodel.go region=quantile-lp
A := make([][]float64, n) // [X  -X  I  -I]
for i := range A {
    A[i] = make([]float64, 2*p+2*n)
    for j := 0; j < p; j++ {
        A[i][j], A[i][p+j] = X.At(i, j), -X.At(i, j)
    }
    A[i][2*p+i], A[i][2*p+n+i] = 1, -1
}
cost := make([]float64, 2*p+2*n)
for i := 0; i < n; i++ {
    cost[2*p+i], cost[2*p+n+i] = tau, 1-tau
}
```

Mỗi phép xoay của cài đặt dùng ma trận đầy tốn công với một cơ sở $n \times n$, chấp nhận được với 392 xe. Với $n$ lớn, các phương pháp điểm trong nhanh hơn.

## Các xe

Với mức tiết kiệm nhiên liệu theo khối lượng tính bằng 1000 pound, ba mức cho các mô hình khớp sau, được vẽ trong @fig:linm-quantile.

| $\tau$ | đường thẳng | $F_\tau$ | phép xoay | xe trên đường thẳng | nằm dưới |
| --- | --- | --- | --- | --- | --- |
| 0.1 | $35.951 - 5.825\, x$ | 244.273 | 26 | Ford Pinto (sw), Plymouth Volare Premier V8 | 38 |
| 0.5 | $44.103 - 7.105\, x$ | 636.552 | 23 | Plymouth Fury Gran Sedan, Subaru DL | 195 |
| 0.9 | $55.456 - 8.858\, x$ | 328.227 | 19 | Ford Country, Peugeot 504 | 352 |

Phép tìm kiếm trên tất cả 76636 cặp xe tìm ra đúng ba đường thẳng này, mỗi đường là cặp tối ưu duy nhất. Các số đếm thỏa mãn @eq:linm-quantile-count: $38 \le 39.2 \le 40$, $195 \le 196 \le 197$ và $352 \le 352.8 \le 354$. Phép kiểm thử `TestQuantile` kiểm tra các ràng buộc đối ngẫu và rằng giá trị đối ngẫu bằng $F_\tau$, và `TestQuantileConstant` kiểm tra rằng $X = \mathbf{1}$ cho phân vị mẫu.

::: figure fig:linm-quantile {fig=c5-linm-quantile width=0.85}
Các đường phân vị hồi quy của mức tiết kiệm nhiên liệu theo khối lượng với $\tau = 0.1$, $0.5$ và $0.9$, với 38, 195 và 352 trong 392 xe nằm dưới chúng. Các đường thẳng tách xa nhau ở bên trái và xích lại gần nhau ở bên phải. Đường trên cùng cao hơn đường thấp nhất 13.4 dặm trên một galông tại 2000 pound và cao hơn 4.3 tại 5000 pound.
:::

Các đường thẳng không song song. Đây là độ phân tán tăng dần của @sec:linm-diagnostics, được thấy mà không cần một mô hình cho phương sai: các xe nhẹ khác nhau về mức tiết kiệm nhiên liệu nhiều hơn hẳn các xe nặng.

Đường trung vị ít dốc hơn đường bình phương tối thiểu $46.217 - 7.647\, x$: tại 2000 pound nó cho 29.89 dặm trên một galông so với 30.92. Các xe nhẹ có phần dư dương lớn kéo trung bình lên, và 209 xe nằm dưới đường bình phương tối thiểu.

Chương này đã bỏ qua các mô hình tuyến tính tổng quát hóa, như mô hình logistic của Chương 5, và các spline làm trơn. Nó cũng bỏ qua các mô hình cộng tính, các mô hình hỗn hợp, các sai số chuẩn cho phép độ phân tán thay đổi, và các đường phân vị cắt nhau.

::: check chk:linm-quantile
1. Tính $\rho_{0.9}(2)$ và $\rho_{0.9}(-2)$.
2. Với dữ liệu 1, 2, 3, 4, 5 và $\tau = 0.3$, tìm mọi điểm cực tiểu của $\sum_i \rho_\tau(y_i - q)$.
3. Một đường phân vị qua 100 điểm với $\tau = 0.25$ có 3 điểm nằm trên nó. Có thể có bao nhiêu điểm nằm dưới nó?
:::
