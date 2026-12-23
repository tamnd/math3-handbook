---
title: "Khai triển cơ sở"
source: content/C5-data-analysis/02-linear-models/03-linm-basis.md
source_hash: "17fff7df"
translator: agent
reviewed_by: ""
---

Mức tiết kiệm nhiên liệu giảm nhanh theo mã lực với các động cơ nhỏ và giảm chậm với các động cơ lớn. Một đường thẳng không bám theo được điều này, nhưng nhiều đường cong là mô hình tuyến tính.

::: definition def:linm-basis-expansion (Khai triển cơ sở)
Cho $h_1, \ldots, h_M$ là các hàm cố định của các biến dự báo. Một **khai triển cơ sở** mô hình hóa biến đáp ứng bằng $f(x) = \sum_{j=1}^{M} \beta_j h_j(x)$. Ma trận thiết kế của nó có phần tử $h_j(x_i)$ ở hàng $i$ và cột $j$, và mô hình là một mô hình hồi quy tuyến tính theo $\beta$.
:::

::: lean def:linm-basis-expansion
:::

## Đa thức

Cơ sở đơn giản nhất là $1, x, x^2, \ldots, x^d$. Thiết kế của nó là [[vandermonde-matrix|ma trận Vandermonde]] của C1 (@def:itp-vandermonde), với $n$ hàng và $d + 1$ cột. @fig:linm-polynomial khớp mức tiết kiệm nhiên liệu theo mã lực bằng các đa thức bậc 1, 2, 5 và 10.

::: figure fig:linm-polynomial {fig=c5-linm-polynomial width=0.85}
Các đa thức khớp mức tiết kiệm nhiên liệu theo mã lực, bậc 1, 2, 5 và 10. Đường thẳng bỏ lỡ chỗ cong: nó nằm dưới các xe ở cả hai đầu và nằm trên chúng ở giữa. Ba đường cong còn lại cách nhau không quá 1.5 dặm trên một galông từ 80 đến 180 mã lực. Ở hai đầu, nơi có ít xe, chúng tách ra: ở 46 mã lực chúng cho 38.1, 35.0 và 32.7 dặm trên một galông.
:::

Bảng dưới đây cho mô hình khớp và số điều kiện của từng thiết kế. Cột thô dùng mã lực, từ 46 đến 230. Cột ánh xạ dùng $t = (2\,\text{hp} - 276)/184$, ánh xạ $[46, 230]$ lên $[-1, 1]$ và cho cùng các giá trị khớp.

| bậc | RSS | $R^2$ | $\kappa_2$, thô | $\kappa_2$, ánh xạ |
| --- | --- | --- | --- | --- |
| 1 | 9385.9 | 0.6059 | $3.22 \cdot 10^{2}$ | 2.77 |
| 2 | 7442.0 | 0.6876 | $1.29 \cdot 10^{5}$ | 5.60 |
| 3 | 7426.4 | 0.6882 | $5.53 \cdot 10^{7}$ | 10.9 |
| 4 | 7399.5 | 0.6893 | $2.73 \cdot 10^{10}$ | 27.4 |
| 5 | 7223.4 | 0.6967 | $1.32 \cdot 10^{13}$ | 56.7 |
| 6 | 7150.3 | 0.6998 | $6.86 \cdot 10^{15}$ | 140 |
| 7 | 7086.6 | 0.7025 | $3.88 \cdot 10^{18}$ | 311 |
| 8 | 7081.9 | 0.7027 | $2.30 \cdot 10^{21}$ | 783 |
| 9 | 7066.6 | 0.7033 | $1.26 \cdot 10^{24}$ | 1660 |
| 10 | 7059.7 | 0.7036 | $7.01 \cdot 10^{26}$ | 4098 |

Bước lên bậc 2 loại bỏ một phần năm tổng bình phương phần dư, và các bước sau loại bỏ rất ít. Vượt quá $1/u$, giá trị kỳ dị nhỏ nhất tính được chỉ là nhiễu, nên các số điều kiện thô được lấy từ ma trận Gram chính xác trong số học hữu tỉ (@fig:linm-condition).

::: figure fig:linm-condition {fig=c5-linm-condition width=0.85}
Số điều kiện của thiết kế đa thức theo bậc $d$, trên thang lũy thừa của mười. Các lũy thừa thô của mã lực tăng theo một đường thẳng, từ 322 ở $d = 1$ đến $7.0 \cdot 10^{26}$ ở $d = 10$, và vượt qua $1/u = 2^{53} \approx 9.0 \cdot 10^{15}$ (nét đứt) giữa $d = 6$ và $d = 7$. Với mã lực được ánh xạ lên $[-1, 1]$, số điều kiện tăng chậm, từ 2.77 đến khoảng 4100.
:::

::: proposition prop:linm-vandermonde (Số điều kiện của một thiết kế Vandermonde) {lean="none: Mathlib has the Vandermonde determinant, but not the singular values or the condition number kappa_2 of a rectangular matrix"}
Cho $V \in \mathbb{R}^{n \times (d + 1)}$ có các phần tử $v_{ij} = x_i^{\,j}$ với $j = 0, \ldots, d$, tại $n \ge d + 1$ điểm phân biệt $x_i$.

1. Nếu $\lvert x_i \rvert \ge m \ge 1$ với mọi $i$, thì $\kappa_2(V) \ge m^d$.
2. Nếu $x_i \in [-1, 1]$ với mọi $i$ và $d \ge 1$, thì $\kappa_2(V) \ge 2^{d - 1}$.
:::

::: proof
Ma trận $V$ có hạng $d + 1$, và $\sigma_{\min} \le \lVert Vz \rVert/\lVert z \rVert \le \sigma_{\max}$ với mọi $z \ne 0$.

1. Cột cuối $V e_d$ có các phần tử $x_i^{\,d}$, nên $\sigma_{\max} \ge \lVert V e_d \rVert \ge \sqrt{n}\, m^d$. Cột đầu là $\mathbf{1}$, nên $\sigma_{\min} \le \lVert V e_0 \rVert = \sqrt{n}$. Chia hai bất đẳng thức cho nhau.
2. Cho $z$ chứa các hệ số của [[chebyshev-polynomial|đa thức Chebyshev]] $T_d(t) = \sum_j z_j t^j$. Hệ số cao nhất của nó là $z_d = 2^{d - 1}$, nên $\lVert z \rVert \ge 2^{d - 1}$, và $\lvert T_d(t) \rvert \le 1$ trên $[-1, 1]$. Vectơ $Vz$ có các phần tử $T_d(x_i)$, nên $\lVert V z \rVert \le \sqrt{n}$. Vậy $\sigma_{\min} \le \sqrt{n}/2^{d - 1}$, và $\sigma_{\max} \ge \lVert V e_0 \rVert = \sqrt{n}$. Chia hai bất đẳng thức cho nhau.
:::

Với các xe, $\kappa_2 \ge 46^d$, bằng $4.2 \cdot 10^{16}$ khi $d = 10$. Ánh xạ lên $[-1, 1]$ vừa quy tâm vừa co giãn, như @thm:linm-centring gợi ý, nhưng phần 2 nói rằng các đơn thức vẫn xấu đi theo $2^{d - 1}$.

Một đa thức cũng là một công thức duy nhất trên toàn miền, nên một xe ở một đầu làm thay đổi đường cong ở đầu kia. Chỉ có 20 xe có từ 60 mã lực trở xuống, và ở đó các đường cong của @fig:linm-polynomial chênh nhau đến 5.4 dặm trên một galông.

## Spline

Một cơ sở tốt hơn là cơ sở cục bộ. Một mô hình khớp tuyến tính từng khúc với một chỗ gãy tại mỗi nút $\xi_j$ dùng các hàm $1$, $x$ và các hàm bản lề $(x - \xi_j)_+$, trong đó $(t)_+ = \max(t, 0)$. Các khúc đa thức cho ta spline.

::: definition def:linm-regression-spline (Spline hồi quy)
Cho $a < \xi_1 < \cdots < \xi_K < b$ là các nút, đặt $\xi_0 = a$ và $\xi_{K+1} = b$, và cho $k \ge 1$. Một spline bậc $k$ với các nút này là một hàm trên $[a, b]$ là đa thức bậc không quá $k$ trên mỗi khoảng $[\xi_j, \xi_{j+1}]$ và có $k - 1$ đạo hàm liên tục tại mỗi nút. Một **spline hồi quy** là một spline được khớp với dữ liệu bằng bình phương tối thiểu, với các nút được cố định trước.
:::

::: lean def:linm-regression-spline
:::

Với $k = 3$, đây là các [[cubic-spline|spline bậc ba]] của C1 (@def:itp-spline), vốn đặt một nút tại mỗi điểm dữ liệu. Một spline hồi quy có ít nút.

::: proposition prop:linm-spline-dimension (Số chiều của một không gian spline) {lean="none: Mathlib has no splines, the piecewise polynomials with k - 1 continuous derivatives at the knots, and no truncated power basis"}
Các spline bậc $k$ với các nút $\xi_1 < \cdots < \xi_K$ trong $(a, b)$ tạo thành một không gian vectơ có số chiều $k + 1 + K$. Các hàm
$$ 1, \ x, \ \ldots, \ x^k, \ (x - \xi_1)_+^k, \ \ldots, \ (x - \xi_K)_+^k $$ {#eq:linm-truncated-power}
tạo thành một cơ sở, gọi là cơ sở lũy thừa cắt cụt.
:::

::: proof
Mỗi hàm của @eq:linm-truncated-power là một spline: cả hai khúc của $(x - \xi_j)_+^k$ đều có các đạo hàm cấp $0, \ldots, k - 1$ bằng $0$ tại $\xi_j$.

Cho $s$ là một spline, và cho $p_j$ là đa thức của nó trên $[\xi_j, \xi_{j+1}]$. Đa thức $q = p_j - p_{j-1}$ có bậc không quá $k$, và $q$ cùng $k - 1$ đạo hàm đầu tiên của nó triệt tiêu tại $\xi_j$. Theo công thức Taylor tại $\xi_j$, $q = c_j (x - \xi_j)^k$ với $c_j = q^{(k)}(\xi_j)/k!$. Trên $[\xi_j, \xi_{j+1}]$, hàm $p_0 + \sum_{l=1}^{K} c_l (x - \xi_l)_+^k$ bằng $p_0 + \sum_{l \le j} (p_l - p_{l-1}) = p_j$. Vậy $s$ nằm trong bao tuyến tính.

Nếu $\sum_{i=0}^{k} a_i x^i + \sum_{j=1}^{K} c_j (x - \xi_j)_+^k = 0$ trên $[a, b]$, thì trên $[a, \xi_1]$ mọi $a_i = 0$, trên $[\xi_1, \xi_2]$ cũng có $c_1 = 0$, và cứ thế từ nút này sang nút khác.
:::

Nhưng cơ sở lũy thừa cắt cụt có số điều kiện xấu như các đơn thức.

## Cơ sở B-spline

**Cơ sở B-spline** sinh ra cùng không gian đó bằng các hàm cục bộ, không âm và có số điều kiện tốt. Lặp lại mỗi đầu mút $k + 1$ lần để được dãy nút
$$ t_0 = \cdots = t_k = a < t_{k+1} = \xi_1 < \cdots < t_{k+K} = \xi_K < b = t_{k+K+1} = \cdots = t_{2k+K+1} . $$
Các B-spline bậc 0 là các hàm chỉ thị $B_{j,0}(x) = 1$ khi $t_j \le x < t_{j+1}$ và $0$ trong trường hợp khác. Sau đó với $d = 1, \ldots, k$,
$$ B_{j,d}(x) = \frac{x - t_j}{t_{j+d} - t_j}\, B_{j,d-1}(x) + \frac{t_{j+d+1} - x}{t_{j+d+1} - t_{j+1}}\, B_{j+1,d-1}(x) , $$ {#eq:linm-cox-de-boor}
trong đó số hạng nào có mẫu số bằng không thì bỏ đi. Công thức truy hồi này của Cox và de Boor cho $K + k + 1$ hàm $B_{0,k}, \ldots, B_{K+k,k}$ với các tính chất sau [@deboor1978]:

- mỗi $B_{j,k}$ là một spline bậc $k$ với các nút $\xi_1, \ldots, \xi_K$;
- $B_{j,k} \ge 0$, và $B_{j,k}$ triệt tiêu bên ngoài $[t_j, t_{j+k+1}]$, tức là trên nhiều nhất $k + 1$ khoảng giữa các nút;
- $\sum_j B_{j,k}(x) = 1$ với mọi $x$ trong $[a, b]$.

Vậy chúng nằm trong không gian của @prop:linm-spline-dimension, có cùng số chiều, và @exr:linm-bases-same chỉ ra rằng chúng là một cơ sở. @fig:linm-spline-basis cho thấy các B-spline bậc ba cho các xe.

::: figure fig:linm-spline-basis {fig=c5-linm-spline-basis width=0.85}
Bảy B-spline bậc ba trên $[46, 230]$ với các nút trong 75, 93 và 125, là các tứ phân vị mẫu của mã lực. Các đường nét đứt đánh dấu năm nút phân biệt. Hàm đầu tiên bằng 1 ở đầu trái và hàm cuối cùng bằng 1 ở đầu phải. Mỗi hàm còn lại tăng từ 0 rồi giảm về 0 trên nhiều nhất bốn khoảng giữa các nút. Tại mọi điểm, bảy giá trị cộng lại bằng 1.
:::

::: algorithm alg:linm-bspline (B-spline bằng công thức truy hồi Cox và de Boor)
**Đầu vào:** bậc $k$, một dãy nút $t_0 \le \cdots \le t_N$ với mỗi đầu mút được lặp lại $k + 1$ lần, và một điểm $x$ trong $[t_0, t_N]$.

1. Với mỗi $j < N$, đặt $B_j = 1$ nếu $t_j \le x < t_{j+1}$ và $B_j = 0$ trong trường hợp khác. Nếu $x = t_N$, thay vào đó đặt $B_j = 1$ cho khoảng cuối cùng có độ dài dương.
2. Với $d = 1, \ldots, k$ và $j = 0, \ldots, N - d - 1$, thay $B_j$ bằng vế phải của @eq:linm-cox-de-boor.
3. Trả về $B_0, \ldots, B_{N-k-1}$.

**Đầu ra:** các giá trị $B_{j,k}(x)$ của $N - k$ B-spline. Chi phí là $O(Nk)$.
:::

```go file=examples/C5/linmodel/linmodel.go region=bspline
for d := 1; d <= k; d++ { // B_(j,d) = w_(j,d) B_(j,d-1) + (1 - w_(j+1,d)) B_(j+1,d-1)
    for j := 0; j < nb-d; j++ {
        v := 0.0
        if t[j+d] > t[j] {
            v += (x - t[j]) / (t[j+d] - t[j]) * B[j]
        }
        if t[j+d+1] > t[j+1] {
            v += (t[j+d+1] - x) / (t[j+d+1] - t[j+1]) * B[j+1]
        }
        B[j] = v
    }
}
```

## Một spline cho các xe

Đặt các nút trong tại các tứ phân vị mẫu 75, 93 và 125 của mã lực (@def:desc-sample-quantile), với $a = 46$ và $b = 230$. Thiết kế gồm bảy B-spline bậc ba có $\kappa_2 = 9.16$, so với $1.0 \cdot 10^{9}$ của cơ sở lũy thừa cắt cụt. Trong chương trình Go hai mô hình khớp trùng nhau đến $3.5 \cdot 10^{-13}$. @fig:linm-spline-fit cho thấy mô hình khớp.

::: figure fig:linm-spline-fit {fig=c5-linm-spline-fit width=0.85}
Spline hồi quy bậc ba của mức tiết kiệm nhiên liệu theo mã lực, với các nút 75, 93 và 125 (nét đứt). Nó có đỉnh 35.2 dặm trên một galông gần 55 mã lực và giảm nhanh xuống 21.8 ở 100. Sau đó nó giảm chậm đến đáy 12.3 gần 198, và kết thúc ở 14.4 tại 230. Đường thẳng nét đứt nằm trên đường cong từ 80 đến 165 mã lực và nằm dưới nó từ 47 đến 80 và từ 165 đến 230.
:::

Spline có $\mathrm{RSS} = 7096.9$ và $R^2 = 0.702$, so với 7150.3 của đa thức bậc 6 có cùng số hệ số. Kiểm định F của P2 (@thm:nlm-f-test) so sánh nó với đường thẳng:
$$ F = \frac{(9385.9 - 7096.9)/5}{7096.9/385} = 24.8 $$
với $(5, 385)$ bậc tự do, vượt xa điểm 5 phần trăm là 2.24. Với đa thức bậc hai, $F = 4.68$ với $(4, 385)$ bậc tự do, so với 2.40. Vậy dữ liệu đòi hỏi nhiều hơn một parabol. Nhưng đoạn đi lên sau 198 mã lực chỉ dựa trên 11 xe.

::: check chk:linm-basis
1. Một spline hồi quy bậc ba với 4 nút trong có bao nhiêu hệ số?
2. Vì sao một spline hồi quy là một mô hình tuyến tính, dù đường cong của nó không phải đường thẳng?
3. Những B-spline bậc 3 nào có thể khác không tại một điểm $x$ với $t_5 < x < t_6$?
:::
