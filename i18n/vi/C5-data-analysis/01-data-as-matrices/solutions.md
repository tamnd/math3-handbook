---
title: "Lời giải"
source: content/C5-data-analysis/01-data-as-matrices/solutions.md
source_hash: "e226cd8c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dmx-opening
1. $n = 342$ và $p = 4$. Phần tử $x_{23}$ là chiều dài vây của con chim thứ hai trong ma trận, 186 mm.
2. Cột $j$ của $X_c$ có tổng $\sum_i x_{ij} - n \bar{x}_j = 0$, theo định nghĩa của $\bar{x}_j$.
3. Tính bằng gam bình phương, g², vì nó là trung bình của các bình phương độ lệch của khối lượng.
:::

::: answer chk:dmx-variables
1. Với các cột a, b, c, các hàng là $(1, 0, 0)$, $(0, 1, 0)$, $(1, 0, 0)$, $(0, 0, 1)$, $(0, 1, 0)$.
2. Ba cột đảo cộng lại bằng cột hệ số chặn, nên ma trận thiết kế có các cột phụ thuộc tuyến tính và $X^{\mathsf T} X$ suy biến (@prop:dmx-one-hot-rank).
3. Biến số nếu ta chờ đợi một xu hướng đều đặn qua các tháng; biến thứ bậc nếu chỉ thứ tự là quan trọng; biến phân loại nếu các tháng đóng vai trò mùa, vì khi đó tháng Mười Hai gần tháng Một cũng như gần tháng Mười Một.
:::

::: answer chk:dmx-scaling
1. $(2 - 10)/4 = -2$ và $(16 - 10)/4 = 1.5$.
2. Các phần tử đường chéo của nó là $s_{jj}/(s_j s_j) = 1$.
3. Hàng 3 và cột 3 của $S$ được chia cho 10, và $s_{33}$ được chia cho 100. $R$ không đổi, theo @prop:dmx-correlation-scaling. Hướng chính thứ nhất của $S$ thay đổi.
:::

::: answer chk:dmx-distances
1. $x - y = (-1, 2, 1)$, nên khoảng cách Euclid là $\sqrt 6$ và khoảng cách Manhattan là 4. Cosin là $4/(3\sqrt 5) \approx 0.596$.
2. $\sqrt{2^2/4 + 3^2/9} = \sqrt 2$.
3. $d_{12} = g_1 + g_2 - 2 g_{12} = 2$.
:::

::: answer chk:dmx-missing
1. Thiếu không ngẫu nhiên: khả năng có một lỗ hổng phụ thuộc vào chính thu nhập bị thiếu.
2. Trước: trung bình 4 và phương sai $8/2 = 4$. Sau khi điền hai số 4: các bình phương độ lệch vẫn có tổng 8, nên phương sai là $8/4 = 2 = \frac{2}{4} \cdot 4$.
3. Dưới MAR, các lỗ hổng phụ thuộc vào các giá trị quan sát được, nên các hàng đầy đủ đại diện quá mức cho một số giá trị của những cột đó. Trong Auto MPG, các xe nhẹ thiếu mã lực, nên các xe đầy đủ trung bình nặng hơn.
:::

::: answer chk:dmx-dimension
1. $\pi/4 \approx 0.785$.
2. $\xi - \xi'$ có trung bình 0 và phương sai $\sigma^2 + \sigma^2$, và trung bình của bình phương của nó bằng phương sai của nó.
3. Không. Các tọa độ không độc lập, và mọi khoảng cách đều bằng $10 \lvert \xi - \xi' \rvert$, nên tỷ số hành xử như trong số chiều 1.
:::

::: answer chk:dmx-plots
1. $6 \cdot 5/2 = 15$.
2. Mỗi trục được co giãn theo miền giá trị của nó, nên giá trị $t$ của một cột trở thành $1 - t$ trên trục kế tiếp. Mọi đường cắt nhau tại một điểm ở giữa hai trục.
3. Có. Đặt một đám mây gần mỗi đỉnh của $\{-1, 1\}^3$, một nhóm ở các đỉnh có $x y z = 1$ và nhóm kia ở các đỉnh có $x y z = -1$. Mỗi mặt phẳng tọa độ cho thấy cả hai nhóm ở cả bốn đỉnh của hình vuông, còn trong không gian, mỗi đỉnh của một nhóm cách nhóm kia ít nhất 2.
:::

## Bài tập

::: solution exr:dmx-encode-three
Với các cột đỏ, lục, lam, các hàng của $E$ là $(1, 0, 0)$, $(0, 1, 0)$, $(0, 0, 1)$, $(0, 1, 0)$, $(1, 0, 0)$, $(1, 0, 0)$. Ma trận thiết kế cần hệ số chặn và hai biến chỉ thị, tức 3 cột. $[\mathbf{1} \ E]$ có hạng 3, theo @prop:dmx-one-hot-rank.
:::

::: solution exr:dmx-mahalanobis-2x2
$\det S = 8$ và $S^{-1} = \frac18 \begin{bmatrix} 3 & -2 \\ -2 & 4 \end{bmatrix}$. Khi đó $x^{\mathsf T} S^{-1} x = \frac18 (12 - 8 + 4) = 1$, nên $d_M(x, y) = 1$, so với $\lVert x \rVert_2 = \sqrt 5 \approx 2.24$. Các trị riêng của $S$ là $(7 \pm \sqrt{17})/2$, khoảng 5.56 và 1.44. Vectơ $x$ chỉ gần như dọc theo vectơ riêng ứng với 5.56, hướng mà dữ liệu trải rộng nhất, nên một bước có độ dài này không có gì bất thường.
:::

::: solution exr:dmx-rescaled-copy
Các cột đã quy tâm thỏa $v_c = a u_c$, nên $s_{uv} = a s_u^2$ và $s_v = \lvert a \rvert s_u$. Khi đó $r = a s_u^2/(s_u \cdot \lvert a \rvert s_u) = a/\lvert a \rvert$.
:::

::: solution exr:dmx-one-hot-rank
Cho $c_j \ge 1$ là số phần tử ở mức $j$. Khi đó $E^{\mathsf T} E = \operatorname{diag}(c)$, vì hai cột khác nhau của $E$ không bao giờ có số 1 trên cùng một hàng. Ma trận này khả nghịch, nên $E$ có hạng $k$. Ma trận Gram của $[\mathbf{1} \ E]$ là $\begin{bmatrix} n & c^{\mathsf T} \\ c & \operatorname{diag}(c) \end{bmatrix}$, và hàng đầu của nó là tổng các hàng còn lại vì $\sum_j c_j = n$. Vậy nó có hạng $k$, và một ma trận có cùng hạng với ma trận Gram của nó.

Với hai biến, $\mathbf{1} = E \mathbf{1}$, nên $[\mathbf{1} \ E \ F]$ và $[E \ F]$ có cùng hạng. Giả sử $E a + F b = 0$. Hàng của một phần tử có các mức $(i, j)$ cho $a_i + b_j = 0$. Mọi cặp đều xuất hiện, nên $a_i = -b_j$ với mọi $i$ và $j$, và $a = \alpha \mathbf{1}$, $b = -\alpha \mathbf{1}$. Không gian không của $[E \ F]$ có số chiều 1, nên hạng là $k + l - 1$.
:::

::: solution exr:dmx-mahalanobis-invariance
Các hàng thỏa $y_i - \bar{y} = A(x_i - \bar{x})$, nên $S_Y = A S_X A^{\mathsf T} = A L_X L_X^{\mathsf T} A^{\mathsf T}$. Khi đó
$$ Q Q^{\mathsf T} = L_Y^{-1} A L_X L_X^{\mathsf T} A^{\mathsf T} L_Y^{-\mathsf T} = L_Y^{-1} S_Y L_Y^{-\mathsf T} = I . $$
Với $x, x'$, hiệu của các ảnh là $A(x - x')$, và $L_Y^{-1} A (x - x') = Q L_X^{-1}(x - x')$. Theo @prop:dmx-whitening và tính trực giao của $Q$,
$$ d_{M,Y}(A x + b, A x' + b) = \lVert Q L_X^{-1}(x - x') \rVert_2 = \lVert L_X^{-1}(x - x') \rVert_2 = d_{M,X}(x, x') . $$
:::

::: solution exr:dmx-gram-distance
$X^{\mathsf T} e_i = x_i$, nên $(e_i - e_j)^{\mathsf T} X X^{\mathsf T} (e_i - e_j) = \lVert x_i - x_j \rVert_2^2 = d_{ij}$. Khai triển vế trái cho $g_{ii} + g_{jj} - 2 g_{ij}$.

$J \mathbf{1} = \mathbf{1} - \frac1n \mathbf{1} (\mathbf{1}^{\mathsf T} \mathbf{1}) = 0$, và $J$ đối xứng, nên $\mathbf{1}^{\mathsf T} J = 0$. Khi đó $J g \mathbf{1}^{\mathsf T} J = 0$ và $J \mathbf{1} g^{\mathsf T} J = 0$, nên $J D J = -2 J G J$. Cuối cùng $J X = X - \mathbf{1} \bar{x}^{\mathsf T} = X_c$, nên $J G J = J X (J X)^{\mathsf T} = X_c X_c^{\mathsf T}$.
:::

::: solution exr:dmx-mean-imputation
Đặt $\Delta = \bar{x}_m - c$. Cột đã điền có trung bình $\mu = (m \bar{x}_m + (n - m) c)/n$, nên $\bar{x}_m - \mu = (n - m)\Delta/n$ và $c - \mu = -m \Delta/n$. Các giá trị quan sát được cho $\sum_{i \le m}(x_i - \mu)^2 = (m - 1) s_m^2 + m (\bar{x}_m - \mu)^2$. Cộng thêm $n - m$ giá trị đã điền,
$$ (m - 1) s_m^2 + \frac{m (n - m)^2 + (n - m) m^2}{n^2} \Delta^2 = (m - 1) s_m^2 + \frac{m (n - m)}{n} \Delta^2 . $$
Giá trị nhỏ nhất đạt tại $c = \bar{x}_m$, tức điền khuyết bằng trung bình.
:::

::: solution exr:dmx-distance-concentration
Chứng minh của @thm:dmx-distance-concentration chặn xác suất của biến cố xấu bởi $n_d \tau^2/(d \delta^2)$, đại lượng này dần tới 0 khi $n_d/d \to 0$. Nếu $a \le \xi \le b$ thì $0 \le y_k \le (b - a)^2$, và bất đẳng thức Hoeffding cho
$$ P\Big( \Big\lvert \frac1d \sum_k y_k - 2\sigma^2 \Big\rvert \ge \delta \Big) \le 2 \exp\Big( -\frac{2 d \delta^2}{(b - a)^4} \Big) . $$
Cận hợp trên $n_d$ điểm cho $2 \exp(\log n_d - 2 d \delta^2/(b - a)^4)$, đại lượng này dần tới 0 khi $\log(n_d)/d \to 0$.
:::

::: solution exr:dmx-whitening
Trung bình của các $w_i$ là $L^{-1}(\frac1n \sum_i x_i - \bar{x}) = 0$. Ma trận hiệp phương sai của chúng là
$$ \frac{1}{n - 1} \sum_i L^{-1} (x_i - \bar{x})(x_i - \bar{x})^{\mathsf T} L^{-\mathsf T} = L^{-1} S L^{-\mathsf T} = L^{-1} L L^{\mathsf T} L^{-\mathsf T} = I . $$
Vì $w_i - w_j = L^{-1}(x_i - x_j)$, ta được $\lVert w_i - w_j \rVert_2^2 = (x_i - x_j)^{\mathsf T} L^{-\mathsf T} L^{-1} (x_i - x_j) = (x_i - x_j)^{\mathsf T} S^{-1} (x_i - x_j)$. Một ma trận trực giao $Q$ giữ trung bình bằng 0, biến ma trận hiệp phương sai $I$ thành $Q I Q^{\mathsf T} = I$ và giữ nguyên độ dài.

Đặt $P = \Lambda^{-1/2} V^{\mathsf T}$, sao cho $P S P^{\mathsf T} = \Lambda^{-1/2} \Lambda \Lambda^{-1/2} = I$. Đặt $Q = P L$. Khi đó $Q Q^{\mathsf T} = P L L^{\mathsf T} P^{\mathsf T} = P S P^{\mathsf T} = I$, và $P(x_i - \bar{x}) = Q L^{-1}(x_i - \bar{x}) = Q w_i$.
:::

::: solution exr:dmx-ball-volume
Lát cắt của quả cầu đơn vị tại một $(x_1, x_2)$ cố định với $r^2 = x_1^2 + x_2^2 \le 1$ là một quả cầu trong $\mathbb{R}^{d-2}$ bán kính $\sqrt{1 - r^2}$, có thể tích $V_{d-2}(1 - r^2)^{(d-2)/2}$. Trong tọa độ cực,
$$ V_d = V_{d-2} \int_0^{2\pi} \!\! \int_0^1 (1 - r^2)^{(d-2)/2} \, r \, dr \, d\theta = V_{d-2} \cdot 2\pi \cdot \frac1d . $$
Công thức cho $V_d / V_{d-2} = \pi \, \Gamma(d/2)/\Gamma(d/2 + 1) = 2\pi/d$, cùng tỷ số đó. Nó đúng với $d = 1$, vì $\pi^{1/2}/\Gamma(3/2) = 2$, và với $d = 2$, vì $\pi/\Gamma(2) = \pi$. Quy nạp theo từng bước 2 chứng minh nó với mọi $d$.

Công thức Stirling cho $\Gamma(d/2 + 1) \ge (d/(2e))^{d/2}$ với $d$ lớn, nên $V_d \le (2\pi e/d)^{d/2} \to 0$ và $V_d/2^d \le (\pi e/(2d))^{d/2} \to 0$. Về tính giảm, đặt $f_d = V_d/2^d$. Vì $\log \Gamma$ lồi, $\Gamma(x + \frac12) \le \Gamma(x)^{1/2} \Gamma(x + 1)^{1/2} = \Gamma(x + 1) x^{-1/2}$. Với $x = d/2$, điều này cho $f_d / f_{d-1} = \frac{\sqrt\pi}{2} \Gamma(\frac{d+1}{2})/\Gamma(\frac d2 + 1) \le \sqrt{\pi/(2d)} < 1$ với $d \ge 2$.
:::

::: solution exr:dmx-star
Các tam giác có hai loại. Với tâm và hai lá, các cạnh là 1, 1 và 2, và $2 \le 1 + 1$. Với ba lá, các cạnh là 2, 2 và 2. Vậy bất đẳng thức tam giác được thỏa.

Giả sử các điểm $c, a_1, a_2, a_3$ trong $\mathbb{R}^k$ có các khoảng cách này. Khi đó $\lVert a_1 - a_2 \rVert = 2 = \lVert a_1 - c \rVert + \lVert c - a_2 \rVert$. Đẳng thức trong bất đẳng thức tam giác của chuẩn Euclid chỉ xảy ra khi $a_1 - c$ và $c - a_2$ cùng hướng. Vậy $c$ nằm trên đoạn thẳng từ $a_1$ đến $a_2$ và cách cả hai một khoảng 1, nên $c = \frac12(a_1 + a_2)$. Tương tự $c = \frac12(a_1 + a_3)$. Do đó $a_2 = a_3$, mâu thuẫn với $\lVert a_2 - a_3 \rVert = 2$.
:::

::: hint exr:dmx-schoenberg
Với một chiều, hãy dùng @exr:dmx-gram-distance. Với chiều kia, hãy phân tích $-\frac12 J D J = Y Y^{\mathsf T}$ với $Y \in \mathbb{R}^{n \times k}$, và chứng minh rằng các hàng của $Y$ có các bình phương khoảng cách $d_{ij}$, dùng $d_{ii} = 0$.
:::

::: hint exr:dmx-rubin
Hãy viết mật độ đồng thời dưới dạng $f(X_{\mathrm{obs}}, X_{\mathrm{mis}} \mid \theta) \, g(R \mid X_{\mathrm{obs}}, X_{\mathrm{mis}}, \phi)$ và lấy tích phân theo $X_{\mathrm{mis}}$. Dưới MAR, nhân tử $g$ ra khỏi tích phân. Với MNAR, hãy cho một giá trị bị thiếu đúng khi nó vượt quá một ngưỡng.
:::

::: solution exr:dmx-compute-shares
Hãy nạp dữ liệu chim cánh cụt bằng `examples/C5/dataset` và giữ 342 con chim đầy đủ. Gọi `Shares` và `FirstDirection` của `examples/C5/describe` trên ma trận hiệp phương sai của từng phiên bản dữ liệu. Các phiên bản là $X$, $X$ với cột khối lượng chia cho 1000, và đầu ra của `Standardize`. Phép kiểm thử `TestFirstDirections` kiểm tra các số dưới đây.

| dữ liệu | tỷ phần theo phần trăm | hướng thứ nhất |
| --- | --- | --- |
| thô | 99.989, 0.008, 0.0025, 0.0004 | $(0.004, -0.001, 0.015, 1.000)$ |
| khối lượng tính bằng kg | 91.97, 6.94, 1.02, 0.07 | $(0.265, -0.078, 0.960, 0.048)$ |
| chuẩn hóa | 68.84, 19.31, 9.13, 2.71 | $(0.455, -0.400, 0.576, 0.548)$ |

Tính bằng gam, khối lượng có phương sai lớn hơn hẳn, và hướng thứ nhất là trục khối lượng. Tính bằng kilôgam, vây có phương sai lớn nhất, 197.7 mm², và chiếm chỗ. Sau khi chuẩn hóa, mọi biến đều được tính đến, và hướng thứ nhất là kích thước của con chim.
:::

::: solution exr:dmx-lean
Với ma trận thực, chuyển vị liên hợp $X^{\mathsf H}$ chính là chuyển vị, và `simpa` thực hiện phép viết lại này. Bổ đề cần số thực là một vành có thứ tự sao, và lệnh import thứ hai cho instance này.

```lean
import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.Algebra.Order.Star.Real

open Matrix

example {n p : ℕ} (X : Matrix (Fin n) (Fin p) ℝ) : (Xᵀ * X).PosSemidef := by
  simpa using Matrix.posSemidef_conjTranspose_mul_self X
```
:::

::: solution exr:dmx-iris-correlation
Hệ số tương quan lớn nhất là giữa chiều dài cánh hoa và chiều rộng cánh hoa, 0.963, tiếp theo là chiều dài đài hoa và chiều dài cánh hoa, 0.872. Trong từng loài, hệ số tương quan của cánh hoa là 0.332 với setosa, 0.787 với versicolor và 0.322 với virginica. Phần lớn hệ số tương quan chung đến từ khác biệt giữa các loài: hoa nhỏ của setosa so với hoa lớn của virginica.
:::

::: solution exr:dmx-penguin-mahalanobis
Những con chim ở xa nhất là như sau.

| loài | số chim | $d_M$ lớn nhất | mỏ, độ sâu, vây, khối lượng |
| --- | --- | --- | --- |
| Adelie | 151 | 3.92 | 34.6, 21.1, 198, 4400 |
| Chinstrap | 68 | 5.06 | 58.0, 17.8, 181, 3700 |
| Gentoo | 123 | 4.16 | 44.4, 17.3, 219, 5250 |

Con chim Chinstrap có mỏ dài nhất trong loài của nó, 58.0 mm, và vây dài 181 mm, gần mức ngắn nhất. Trong loài này, hai cột đó có hệ số tương quan 0.47, nên cặp giá trị này hiếm gặp, dù không giá trị nào là không thể. Chỉ ghi chép thực địa mới cho biết đó có phải là lỗi hay không, còn khoảng cách Mahalanobis cho ta biết nên kiểm tra con chim nào.
:::

::: solution exr:dmx-digits-ratio
Ba mẫu ngẫu nhiên cho mỗi $d$ cho các trung vị sau.

| $d$ | 8 | 9 | 10 | 11 |
| --- | --- | --- | --- | --- |
| tỷ số trung vị | 5.06 đến 5.09 | 4.49 đến 4.51 | 4.03 đến 4.08 | 3.70 đến 3.73 |

Giá trị $d$ nhỏ nhất là 10. Theo nghĩa này, các ảnh chữ số có độ trải của khoảng cách như khoảng 10 tọa độ độc lập, chứ không phải 64. Các điểm ảnh của chúng phụ thuộc mạnh vào nhau, và các ảnh nằm gần một tập có số chiều thấp. Vì vậy phương pháp láng giềng gần nhất vẫn hoạt động trên chúng. Với 64 tọa độ độc lập, trung vị gần 1.61, và tỷ số tiến về 1 như @thm:dmx-distance-concentration dự đoán.
:::
