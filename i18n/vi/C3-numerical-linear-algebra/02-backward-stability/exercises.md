---
title: Bài tập
source: content/C3-numerical-linear-algebra/02-backward-stability/exercises.md
source_hash: "442891b4"
translator: agent
reviewed_by: ""
---

::: exercise exr:bks-formats-by-hand {level=1}
Dùng bảng của @sec:bks-model.

1. Với độ chính xác nửa ($p = 11$, $e_{\min} = -14$, $e_{\max} = 15$), hãy tính $u$, số hữu hạn lớn nhất và số chuẩn dương nhỏ nhất.
2. Làm tương tự cho bfloat16 ($p = 8$, $e_{\min} = -126$, $e_{\max} = 127$).
3. Tìm số mà mỗi định dạng trong hai định dạng lưu cho $70000$ và cho $2047$.
:::

::: exercise exr:bks-tenth {level=1}
1. Viết $0.1$ ở dạng nhị phân, và tìm $\operatorname{fl}(0.1)$ trong độ chính xác nửa và trong bfloat16 dưới dạng phân số.
2. Tính sai số tương đối của hai số đó, và so sánh chúng với $u$ của mỗi định dạng.
3. Trong độ chính xác nửa, đẳng thức $\operatorname{fl}(0.1) + \operatorname{fl}(0.2) = \operatorname{fl}(0.3)$ có đúng sau khi làm tròn tổng không? Hãy giải thích bằng khoảng cách giữa các số gần $0.3$.
:::

::: exercise exr:bks-variance-decimal {level=1}
Làm việc trong số học thập phân với 4 chữ số có nghĩa, trong đó mọi phép toán làm tròn kết quả chính xác của nó về 4 chữ số. Cho dữ liệu là $101$, $102$ và $103$, với phương sai mẫu bằng 1.

1. Tính phương sai bằng công thức một lượt của @eq:bks-variance, với $n m^2$ được tính là $n \cdot \operatorname{fl}(m^2)$.
2. Tính nó bằng hai lượt và bằng phép cập nhật Welford @eq:bks-welford.
3. Tính $\kappa$ của @eq:bks-variance-kappa, và so sánh ba sai số với $\kappa u$ và $\kappa^2 u$ với $u = \frac12 10^{-3}$.
:::

::: exercise exr:bks-gamma-numbers {level=1}
1. Chứng minh rằng $\gamma_n \le 2nu$ khi $nu \le \frac12$, và $\gamma_n \le 1.01\,nu$ khi $nu \le 0.0099$.
2. Tìm $n$ lớn nhất với $\gamma_n < 0.1$ trong độ chính xác nửa và trong bfloat16.
3. Một tích trong độ dài $n = 10^4$ chạy trong độ chính xác nửa. @prop:bks-dot-order hứa hẹn điều gì? Nó hứa hẹn điều gì cho một tổng theo cặp?
:::

::: exercise exr:bks-gamma-sharp {level=2}
@lem:bks-gamma-rules chặn một tích của $n$ thừa số $1 + \delta_i$ bởi $\gamma_n$. Bài tập này cho thấy cận đó gần với thực tế.

1. Chứng minh rằng $(1 + u)^n - 1 > nu$ với $n \ge 2$ và $u > 0$, nên nói chung cận $nu$ là sai.
2. Chứng minh rằng $(1 - u)^{-n} - 1 \ge nu$, và $(1 + u)^n - 1 \le (1 - u)^{-n} - 1 \le \gamma_n$ với $nu < 1$.
3. Chứng minh rằng $\gamma_n - \bigl( (1 - u)^{-n} - 1 \bigr) = O(n^2 u^2)$, nên cận là sắc tới bậc nhất.
:::

::: exercise exr:bks-lean-gamma-two {level=2 lean=true}
Kiểm tra trường hợp $n = 2$ của @lem:bks-gamma-rules trong Lean trên $\mathbb{R}$. Phát biểu thứ nhất là cận cho tích lớn nhất $(1 + u)^2$. Phát biểu thứ hai áp dụng nó cho hai lần làm tròn với $\lvert \delta_1 \rvert, \lvert \delta_2 \rvert \le u$.

```lean
import Mathlib

theorem gamma_two (u : ℝ) (h0 : 0 ≤ u) (h1 : 2 * u < 1) :
    (1 + u) ^ 2 - 1 ≤ 2 * u / (1 - 2 * u) := by
  sorry

theorem two_roundings (u d₁ d₂ : ℝ) (h0 : 0 ≤ u) (h1 : 2 * u < 1)
    (hd₁ : |d₁| ≤ u) (hd₂ : |d₂| ≤ u) :
    |(1 + d₁) * (1 + d₂) - 1| ≤ 2 * u / (1 - 2 * u) := by
  sorry
```
:::

::: lean exr:bks-lean-gamma-two
:::

::: exercise exr:bks-sum-order {level=2}
Cho $\hat{s}$ là tổng của $x_1, \dots, x_n$ từ trái sang phải theo mô hình chuẩn.

1. Chứng minh rằng $\lvert \hat{s} - s \rvert \le \gamma_{n - 1} \lvert x_1 \rvert + \sum_{i = 2}^{n} \gamma_{n + 1 - i} \lvert x_i \rvert$.
2. Suy ra rằng, với các số cùng dấu, thứ tự $\lvert x_i \rvert$ tăng dần cho cận nhỏ nhất.
3. Trong số học thập phân với 3 chữ số, hãy cộng $1$ và mười bản sao của $0.004$ theo cả hai thứ tự. So sánh hai kết quả với tổng chính xác.
:::

::: exercise exr:bks-running-sum {level=2}
1. Điều chỉnh chứng minh của @prop:bks-running-dot cho tổng của $n$ số của $F$ từ trái sang phải. Chứng minh rằng $\lvert \hat{s}_n - s \rvert \le u \sum_{i = 2}^{n} \lvert \hat{s}_i \rvert$.
2. Chứng minh rằng cận chạy cùng phép tính này không bao giờ lớn hơn khoảng $\gamma_{n - 1} \sum_i \lvert x_i \rvert$, tới bậc nhất theo $u$.
3. Cho $x_i = (-1)^i$ với $i = 1, \dots, n$ và $n$ chẵn. So sánh cận chạy cùng phép tính và cận tiên nghiệm.
:::

::: exercise exr:bks-mixed-example {level=2}
Cho $f(x) = (x, x + 1)$ ánh xạ $\mathbb{R}$ vào $\mathbb{R}^2$, và cho thuật toán trả về $\hat{y} = (x, \operatorname{fl}(x + 1))$.

1. Chứng minh rằng thuật toán là ổn định hỗn hợp thuận ngược theo nghĩa của @def:bks-mixed-stable, trong chuẩn $\infty$.
2. Chứng minh rằng nó không ổn định ngược: với $x = 2^{-60}$ trong độ chính xác kép, không có $\tilde{x}$ nào cho $f(\tilde{x}) = \hat{y}$.
3. Thuật toán có ổn định thuận không? Hãy tính $\kappa_f(x)$ của @eq:bks-kappa-jacobian trong chuẩn $\infty$.
:::

::: exercise exr:bks-stochastic-mean {level=2}
Cho $x$ nằm giữa hai số kề nhau $a < b$ của $F$, và cho $\operatorname{sr}(x)$ bằng $b$ với xác suất $(x - a)/(b - a)$ và bằng $a$ trong trường hợp còn lại, như trong @sec:bks-precision.

1. Chứng minh rằng $\operatorname{E}[\operatorname{sr}(x)] = x$, và phương sai của $\operatorname{sr}(x)$ là $(x - a)(b - x) \le (b - a)^2/4$.
2. Chứng minh rằng $\lvert \operatorname{sr}(x) - x \rvert \le 2u \lvert x \rvert$, nên làm tròn ngẫu nhiên thỏa mô hình chuẩn với $2u$ thay cho $u$.
3. Một tổng của các số một đã đạt $s = 2048$ trong độ chính xác nửa. Tìm xác suất để $\operatorname{sr}(2049) = 2050$, và kỳ vọng của số bước sau đó tổng vượt qua 2048 lần đầu tiên.
:::

::: exercise exr:bks-eta-by-hand {level=2}
Cho $A = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$, $b = (3, 2)$ và $y = (1.01, 0.99)$, sao cho nghiệm là $x = (1, 1)$.

1. Tính $r = b - Ay$, $\eta(y)$ trong chuẩn $\infty$ và $\omega(y)$.
2. Tìm $\Delta A$ và $\Delta b$ với $(A + \Delta A) y = b + \Delta b$ đạt $\omega(y)$, như trong chứng minh của @thm:bks-oettli-prager.
3. Tính sai số thuận, và so sánh nó với các cận @eq:bks-eta-forward và @eq:bks-omega-forward.
:::

::: exercise exr:bks-triangular-two {level=2}
Cho $T = \begin{bmatrix} t_{11} & 0 \\ t_{21} & t_{22} \end{bmatrix}$ và giải $Tx = b$ bằng phép thế xuôi theo mô hình chuẩn.

1. Chứng minh rằng $(T + \Delta T) \hat{x} = b$ với $\lvert \Delta t_{11} \rvert \le \gamma_1 \lvert t_{11} \rvert$, $\lvert \Delta t_{21} \rvert \le \gamma_1 \lvert t_{21} \rvert$ và $\lvert \Delta t_{22} \rvert \le \gamma_2 \lvert t_{22} \rvert$.
2. Thừa số của $t_{21}$ đi đâu nếu máy tính dùng FMA cho $b_2 - t_{21} \hat{x}_1$?
3. Suy ra $\omega_{\lvert T \rvert, 0}(\hat{x}) \le \gamma_2$, và so sánh với @eq:bks-triangular-backward.
:::

::: exercise exr:bks-eigen-backward {level=3}
Cho $A$ cỡ $n \times n$, $y \ne 0$ là một vectơ và $\lambda$ là một số, và cho $r = \lambda y - Ay$. Dùng chuẩn 2.

1. Chứng minh rằng $\min \{ \lVert \Delta A \rVert_2 : (A + \Delta A) y = \lambda y \} = \lVert r \rVert_2 / \lVert y \rVert_2$, và tìm một $\Delta A$ hạng một đạt giá trị đó.
2. Với một $y$ cố định, chứng minh rằng $\lambda$ làm cho sai số ngược này nhỏ nhất là thương Rayleigh $y^* A y / y^* y$.
3. Liên hệ phần 1 với @thm:bks-rigal-gaches cho hệ $(A - \lambda I) y = 0$, với $f = 0$ và $\lVert E \rVert_2 = 1$.
:::

::: exercise exr:bks-blocked-dot {level=3}
Cho $n = kb$ và tính $x^{\mathsf T} y$ theo $k$ khối độ dài $b$. Mỗi tổng khối được cộng từ trái sang phải, và $k$ tổng khối được cộng từ trái sang phải.

1. Chứng minh rằng $\lvert \hat{s} - s \rvert \le \gamma_{b + k - 1} \lvert x \rvert^{\mathsf T} \lvert y \rvert$.
2. Chứng minh rằng $b \approx \sqrt n$ làm cho $b + k - 1$ nhỏ nhất, khoảng $2\sqrt n$.
3. So sánh các hằng số $n$, $2\sqrt n$ và $\lceil \log_2 n \rceil + 1$ với $n = 10^6$. @fig:bks-dot-error cho thấy hằng số nào đối với sai số thực sự xảy ra?
:::

::: exercise exr:bks-kahan-determinant {level=3}
Thuật toán Kahan tính $x = ad - bc$ bằng FMA: $w = \operatorname{fl}(bc)$, $e = \operatorname{fma}(-b, c, w)$, $f = \operatorname{fma}(a, d, -w)$ và $\hat{x} = \operatorname{fl}(f + e)$.

1. Giả sử sai số $w - bc$ của một tích nằm trong $F$, điều này đúng khi không có tràn dưới. Chứng minh rằng $e = w - bc$ một cách chính xác.
2. Chứng minh rằng $\lvert \hat{x} - x \rvert \le (2u + u^2) \lvert x \rvert + u^2 (1 + u) \lvert bc \rvert$.
3. Trong độ chính xác kép, cho $a = 1 + 2^{-30}$, $d = 1 - 2^{-30}$ và $b = c = 1$. Tính kết quả ngây thơ $\operatorname{fl}(\operatorname{fl}(ad) - \operatorname{fl}(bc))$ và kết quả của thuật toán Kahan.
:::

::: exercise exr:bks-chebyshev-bound {level=3}
Cho $\delta_1, \dots, \delta_n$ độc lập với kỳ vọng 0 và $\lvert \delta_i \rvert \le u$.

1. Chứng minh rằng $\operatorname{E}\bigl[ (\sum_i \delta_i)^2 \bigr] \le n u^2$.
2. Dùng bất đẳng thức Chebyshev để chứng minh rằng $\lvert \sum_i \delta_i \rvert \le \lambda \sqrt n \, u$ với xác suất ít nhất $1 - 1/\lambda^2$.
3. So sánh các xác suất thất bại với $\lambda = 10$ ở đây và trong @prop:bks-probabilistic. Vì sao cận thứ hai cần nhiều hơn phương sai?
:::

::: exercise exr:bks-chan-variance {level=4 source=chan1983}
Cho lượt thứ nhất trả về trung bình $\hat{m} = m (1 + \varepsilon)$. Chứng minh rằng thuật toán hai lượt trả về $\hat{S}$ với
$$ \frac{\lvert \hat{S} - S_n \rvert}{S_n} \le \gamma_{n + 2} + \frac{n m^2 \varepsilon^2}{S_n} (1 + \gamma_{n + 2}) . $$
Với dữ liệu cùng dấu, $\lvert \varepsilon \rvert \le \gamma_n$, và số hạng cuối không quá khoảng $n^2 \kappa^2 u^2$ với $\kappa$ của @eq:bks-variance-kappa. Sau đó hãy đọc cách Chan, Golub và LeVeque chặn công thức một lượt bởi khoảng $\kappa^2 u$ và phép cập nhật Welford bởi khoảng $\kappa u$, và cách một số hạng hiệu chỉnh cải thiện thuật toán hai lượt.
:::

::: exercise exr:bks-strassen-error {level=4 source=higham2002}
Chứng minh @prop:bks-strassen. Theo dõi một tầng của phương pháp Strassen và chặn sai số của bảy tích và mười tám phép cộng trong chuẩn max. Sau đó giải hệ thức truy hồi cho hằng số, như trong Chương 23 của sách Higham. Chứng minh rằng phương pháp cổ điển cho hằng số $n^2$ trong chuẩn này, và giải thích vì sao phương pháp Strassen không có cận nào dạng $\lvert C - \hat{C} \rvert \le c_n u \lvert A \rvert \, \lvert B \rvert$.
:::

::: exercise exr:bks-harmonic-compute {level=2 compute=true}
Dùng `Round` và `RoundStochastic` của gói `examples/C3/fpa`.

1. Cộng $1/k$ với $k = 1, \dots, 10^4$ trong độ chính xác nửa, làm tròn mỗi số hạng và mỗi tổng riêng phần đến số gần nhất. Tìm $k$ đầu tiên mà tại đó tổng ngừng thay đổi, và tổng cuối cùng.
2. Làm tương tự với làm tròn ngẫu nhiên cho năm hạt giống. So sánh các kết quả với $H_{10^4} \approx 9.7876$.
3. Giải thích chỗ mà tổng làm tròn đến số gần nhất dừng lại, bằng khoảng cách giữa các số của độ chính xác nửa gần tổng đó.
:::

## Cùng trao đổi

- Một đồng nghiệp nói: “Phần dư của nghiệm của tôi là $10^{-15}$, nên nghiệm đúng tới 15 chữ số.” Hãy thảo luận với @thm:bks-rigal-gaches, @eq:bks-eta-forward và họ $\varepsilon$ của @fig:bks-oettli-prager.
- Phân tích sai số ngược quy lỗi cho dữ liệu về các sai số của thuật toán. Khi nào đó là một cách nhìn công bằng, và khi nào dữ liệu không có sai số nào để chia sẻ lỗi? Hãy thảo luận với @fig:bks-backward-forward và @prop:bks-outer-product.
- Cận trường hợp xấu nhất $\gamma_n$ tăng như $n$, nhưng các sai số của @fig:bks-dot-error tăng như $\sqrt n$. Một thư viện nên báo cáo cận trường hợp xấu nhất, một cận chạy cùng phép tính hay một cận xác suất?
- Dự án nhỏ: viết một chương trình Go giải $Ax = b$ bằng LU trong độ chính xác đơn và tinh chỉnh kết quả trong độ chính xác kép, như Chương 3 sẽ làm. Đo $\eta$ và $\omega$ của mỗi bước lặp bằng các hàm của `examples/C3/fpa`, và tìm cỡ của $\kappa_\infty(A)$ mà tại đó phép tinh chỉnh ngừng hiệu quả.
