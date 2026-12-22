---
title: Bài tập
source: content/P4-stochastic-processes/05-poisson-processes/exercises.md
source_hash: "01f2e53d"
translator: agent
reviewed_by: ""
---

::: exercise exr:ppp-clarke-three {level=1}
Hãy mô hình hóa $576$ số đếm của Clarke như các biến $\operatorname{Poisson}(0.9323)$ độc lập. Tìm số kỳ vọng các ô vuông có $3$ lần trúng, và độ lệch chuẩn của nó. Số quan sát được $35$ cách trung bình bao nhiêu độ lệch chuẩn?
:::

::: exercise exr:ppp-quake-month {level=1}
Giả sử các trận động đất lớn tạo thành một quá trình Poisson với cường độ $15.2$ trận mỗi năm. Hãy tìm xác suất không có trận nào trong một tháng, xác suất không có trận nào trong $90$ ngày, và khoảng cách trung bình tính bằng ngày.
:::

::: exercise exr:ppp-sum {level=1}
Cho $(N_t)$ và $(N'_t)$ là các quá trình Poisson độc lập trên đường thẳng với các cường độ $\lambda$ và $\lambda'$. Hãy chứng tỏ từ định nghĩa rằng $(N_t + N'_t)$ là một quá trình Poisson với cường độ $\lambda + \lambda'$. Khi biết $N_1 + N'_1 = n$, phân phối của $N_1$ là gì?
:::

::: exercise exr:ppp-conditional {level=2}
Một mệnh đề đảo của @prop:ppp-conditional. Cho $\kappa$ hữu hạn, và khi biết $\kappa$, cho $\kappa$ điểm độc lập với phân phối $\mu$. Đặt $0 < p = \mu(A) < 1$, $q = 1 - p$ và $H(x) = \mathbb{E}[(1 - x)^\kappa]$ với $x \in [0, 1]$.

1. Hãy chứng tỏ rằng $\mathbb{E}[(1 - x)^{N(A)} (1 - y)^{N(A^c)}] = H(px + qy)$.
2. Giả sử $N(A)$ và $N(A^c)$ độc lập. Hãy chứng tỏ rằng $H(u + v) = H(u) H(v)$ với $u \in [0, p]$ và $v \in [0, q]$. Từ đó suy ra $\kappa$ có phân phối Poisson.
:::

::: exercise exr:ppp-thinning {level=2}
Hãy chứng minh @prop:ppp-thinning từ các số đếm, cho quá trình được dựng trong chứng minh của @thm:ppp-existence. Trước hết giả sử $\Lambda(S) < \infty$, và chứng tỏ rằng các cặp $(X_i, \varepsilon_i)$ độc lập với cùng một phân phối trên $S \times \{0, 1\}$.
:::

::: exercise exr:ppp-polar {level=2}
Cho $N$ là quá trình thuần nhất cường độ $\lambda$ trên $\mathbb{R}^2$.

1. Hãy chứng tỏ rằng các khoảng cách tới gốc tọa độ có cường độ $2 \pi \lambda r \, dr$, và các góc là các dấu đều độc lập trên $[0, 2\pi)$.
2. Hãy dùng điều này để lấy mẫu các điểm trong một hình tròn theo thứ tự khoảng cách của chúng.
3. Trong $\mathbb{R}^3$, hãy tìm phân phối và trung bình của khoảng cách tới điểm gần nhất.
:::

::: exercise exr:ppp-time-change {level=2}
Hãy chứng minh phần 1 của @prop:ppp-time-change. Dùng $g(y) = \min\{t : m(t) \ge y\}$ với $0 < y < m(\infty)$. Sau đó tìm phân phối của điểm đầu tiên $T_1$.
:::

::: exercise exr:ppp-compound-sum {level=2}
Cho $(X_t)$ là một quá trình Poisson phức hợp với $\mathbb{E}[\xi_1^2] < \infty$.

1. Hãy dùng @thm:ppp-campbell để chứng tỏ rằng $\operatorname{Cov}(X_s, X_t) = \lambda \min(s, t) \, \mathbb{E}[\xi_1^2]$.
2. Hãy tìm lại trung bình và phương sai của $X_t$ bằng cách lấy điều kiện theo $N_t$.
3. Với các khoản bồi thường của @ex:ppp-ruin, hãy tìm trung bình và độ lệch chuẩn của tổng trong một năm, và hệ số tương quan của $X_6$ và $X_{12}$.
:::

::: exercise exr:ppp-largest {level=2}
Các khoản bồi thường với hàm phân phối $F$ tới với cường độ $\lambda$. Hãy chứng tỏ rằng khoản bồi thường lớn nhất tính đến thời điểm $t$ không vượt quá $y \ge 0$ với xác suất $\exp(-\lambda t (1 - F(y)))$. Với các khoản bồi thường của @ex:ppp-ruin, hãy tìm trung vị của khoản bồi thường lớn nhất trong một năm.
:::

::: exercise exr:ppp-gamma {level=2}
Với quá trình $(X_t)$ của @ex:ppp-gamma, đặt $\varphi_t(u) = \mathbb{E}[e^{iuX_t}]$, $t > 0$.

1. Hãy chứng tỏ rằng $\varphi_t'(u) = \frac{it}{1 - iu} \varphi_t(u)$ và $\varphi_t(0) = 1$.
2. Hãy chứng tỏ rằng hàm đặc trưng của $\operatorname{Gamma}(t, 1)$ là nghiệm của cùng phương trình đó. Từ đó suy ra phân phối của $X_t$.
:::

::: exercise exr:ppp-coal-year {level=2 compute=true}
Hãy khớp một cường độ hai mức với dữ liệu mỏ than, có thời điểm thay đổi tại đầu một năm trong các năm $1852, \ldots, 1962$. Dùng @eq:ppp-profile. Cho biết năm tốt nhất, hai cường độ và mức tăng so với một cường độ hằng, rồi so sánh với @ex:ppp-coal. Liệt kê các năm có mức tăng cách mức tốt nhất không quá $2$.
:::

::: exercise exr:ppp-existence {level=3}
Hãy dựng mỗi quá trình điểm Poisson trên $\mathbb{R}$ từ quá trình thuần nhất trên $[0, \infty)$: tìm một hàm đo được $g \colon [0, \Lambda(\mathbb{R})) \to \mathbb{R}$ đưa độ đo Lebesgue thành độ đo σ-hữu hạn $\Lambda$. Dùng các hàm phân vị (P1, @thm:quantile-transform) trên các mảnh có khối lượng hữu hạn.
:::

::: exercise exr:ppp-lines {level=3}
Với $p \in \mathbb{R}$ và $\theta \in [0, \pi)$, gọi $\ell(p, \theta)$ là đường thẳng $\{x : x_1 \cos\theta + x_2 \sin\theta = p\}$. Giả sử các cặp $(p, \theta)$ tạo thành một quá trình điểm Poisson với cường độ $\lambda \, dp \, d\theta$.

1. Hãy tìm phân phối của số đường thẳng cắt một hình tròn bán kính $r$ tâm tại gốc tọa độ.
2. Hãy dùng @thm:ppp-mapping để chứng tỏ rằng phân phối của các đường thẳng không đổi qua các phép tịnh tiến.
3. Hãy chứng tỏ rằng số đường thẳng cắt một đoạn thẳng có độ dài $L$ có phân phối $\operatorname{Poisson}(2 \lambda L)$.
:::

::: exercise exr:ppp-size-bias {level=3}
Cho $N$ là một quá trình điểm Poisson với $\Lambda(S) < \infty$, cho $B$ là một tập Borel và $g \colon S \times \mathbb{N} \to [0, \infty)$ là đo được.

1. Hãy mở rộng phần 1 của @thm:ppp-campbell thành $\mathbb{E}\big[\sum_i g(X_i, N(B))\big] = \int \mathbb{E}\big[g(x, N(B) + \mathbf{1}_B(x))\big] \, \Lambda(dx)$.
2. Chọn ngẫu nhiên một lần trúng ở London. Hãy chứng tỏ rằng mô hình dự đoán $1 + \lambda \approx 1.93$ lần trúng trong ô vuông của nó, theo nghĩa của tỉ số $\mathbb{E}[N(B)^2] / \mathbb{E}[N(B)]$. So sánh với bảng của Clarke. Lớp cuối cùng chỉ gồm một ô vuông, và tổng số $537$ lần trúng cho biết số đếm của ô đó.
:::

::: exercise exr:ppp-lundberg {level=3}
Giả sử các khoản bồi thường có một phân phối bất kỳ trên $(0, \infty)$ với trung bình $\mu$, và $c > \lambda \mu$. Giả sử $\lambda (\mathbb{E}[e^{R \xi_1}] - 1) = cR$ với một $R > 0$ nào đó.

1. Hãy chứng tỏ rằng có nhiều nhất một $R$ như vậy.
2. Hãy chứng tỏ rằng xác suất phá sản không vượt quá $e^{-Ru}$.
3. Hãy tìm $R$ cho các khoản bồi thường đều bằng $1$, với $\lambda = 1$ và $c = 1.25$. So sánh cận này khi $u = 5$ với @ex:ppp-ruin.
:::

::: exercise exr:ppp-kingman {level=4 source=kingman1993}
Cuốn sách của Kingman xét các quá trình Poisson trên những không gian tổng quát. Cho $(S, \mathcal{S})$ là một không gian đo được và $\Lambda$ là một độ đo σ-hữu hạn trên nó. Ta định nghĩa một quá trình Poisson bằng các số đếm @eq:ppp-counts và hai tính chất của @def:ppp-poisson, với $\mathcal{S}$ thay cho $\mathcal{B}(S)$.

1. Những bước nào của chứng minh @thm:ppp-existence vẫn đúng mà không cần thay đổi gì?
2. Giả sử đường chéo $\{(x, y) : x = y\}$ thuộc $\mathcal{S} \otimes \mathcal{S}$, và $\Lambda$ không có nguyên tử $\{x\}$ nào. Hãy chứng tỏ rằng các điểm của quá trình dựng ở Bước 1 và Bước 2 phân biệt hầu chắc chắn.
3. Giả sử $\mathcal{S}$ gồm các tập con đếm được của $\mathbb{R}$ và phần bù của chúng. Hãy chứng tỏ rằng đường chéo không thuộc $\mathcal{S} \otimes \mathcal{S}$.
:::

::: exercise exr:ppp-horse-kicks {level=4 source=bortkiewicz1898}
Bortkiewicz đưa ra số người chết do bị ngựa đá trong quân đội Phổ, theo quân đoàn và theo năm. Với mười quân đoàn trong $20$ năm, tức là $200$ quân đoàn-năm, số quân đoàn-năm có $0, 1, 2, 3, 4$ người chết là $109, 65, 22, 3, 1$.

1. Hãy so sánh với phân phối Poisson có cùng trung bình.
2. Giả sử quân đoàn $j$ có cường độ riêng $r_j$ mỗi năm, và một quân đoàn-năm được chọn ngẫu nhiên. Hãy chứng tỏ rằng phương sai của số đếm của nó bằng trung bình cộng với phương sai của các cường độ.
3. Phương sai mẫu nói gì về độ phân tán của các cường độ?
4. Hãy đọc nguồn và tìm tổng của từng quân đoàn. Định lý nào của chương này cho phân phối của các tổng đó, và chúng bổ sung gì cho câu 3?
:::

::: exercise exr:ppp-lean-sum {level=2 lean=true}
Mathlib có tích chập của hai phân phối Poisson dưới tên `ProbabilityTheory.poissonMeasure_conv_poissonMeasure`. Hãy chứng minh @lem:ppp-poisson-sum cho hai biến.

```lean
open MeasureTheory ProbabilityTheory

example {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω} [IsProbabilityMeasure P]
    {X Y : Ω → ℕ} (a b : NNReal) (hX : Measurable X) (hY : Measurable Y)
    (hXY : IndepFun X Y P) (ha : P.map X = poissonMeasure a)
    (hb : P.map Y = poissonMeasure b) :
    P.map (X + Y) = poissonMeasure (a + b) := by
  sorry
```
:::
