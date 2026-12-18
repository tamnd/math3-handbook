---
title: Lời giải
source: content/C3-numerical-linear-algebra/02-backward-stability/solutions.md
source_hash: "6d8bbeed"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bks-opening
1. $m_1 = 4$ và $S_1 = 0$. Với $x_2 = 7$: $d_2 = 3$, $m_2 = 5.5$ và $S_2 = 3 \cdot 1.5 = 4.5$. Với $x_3 = 13$: $d_3 = 7.5$, $m_3 = 8$ và $S_3 = 4.5 + 7.5 \cdot 5 = 42$. Với $x_4 = 16$: $d_4 = 8$, $m_4 = 10$ và $S_4 = 42 + 8 \cdot 6 = 90$.
2. $S_4 = 90$ và $n m^2 = 4 (10^8 + 10)^2$, nên $\kappa = \sqrt{1 + 4 (10^8 + 10)^2 / 90} \approx 2.108 \cdot 10^7$.
3. Phương sai chỉ phụ thuộc vào các độ lệch $x_i - m$, và một phép dời không làm đổi chúng. Số điều kiện phụ thuộc vào trung bình qua $n m^2 / S_n$, và một phép dời làm đổi trung bình.
:::

::: answer chk:bks-model
1. $u = 2^{-4} = 0.0625$. Số lớn nhất là $(2 - 2^{-3}) \cdot 2^3 = 15$, và số chuẩn dương nhỏ nhất là $2^{-2} = 0.25$.
2. Giữa $2^{11}$ và $2^{12}$, khoảng cách là 2. Vậy $2049$ là một trường hợp hòa giữa $2048$ và $2050$, và nó được làm tròn thành $2048$, số có bit cuối bằng 0. $2050$ nằm trong định dạng. $2051$ là một trường hợp hòa giữa $2050$ và $2052$, và nó được làm tròn thành $2052$. Các trường hợp hòa là $2049$ và $2051$.
3. Phần 2 của @lem:bks-gamma-rules cho $(1 + \theta_2)(1 + \theta_3) = 1 + \theta_5$, rồi $(1 + \theta_5)/(1 + \theta_1) = 1 + \theta_6$. Vậy $\lvert \theta_6 \rvert \le \gamma_6 = 6/(2048 - 6) \approx 2.94 \cdot 10^{-3}$.
:::

::: answer chk:bks-products
1. Hai số hạng đầu đi qua cả 7 phép cộng, và số hạng $i \ge 2$ đi qua $9 - i$ phép cộng, nên các số đếm là $7, 7, 6, 5, 4, 3, 2, 1$. Trong một tích trong, số hạng cuối nhận hằng số $\gamma_2$, một thừa số cho tích của nó và một cho phép cộng của nó. Trong một tổng thông thường, nó nhận $\gamma_1$.
2. $\lvert A \rvert \, \lvert B \rvert = 2 - 10^{-8}$ và $AB = 10^{-8}$. Vậy @eq:bks-matmul cho phép sai số tương đối $\gamma_2 (2 - 10^{-8})/10^{-8} \approx 4 \cdot 10^8 u \approx 4.4 \cdot 10^{-8}$.
3. $(256/32)^{\log_2 12} = 12^3 = 1728$ và $32^2 + 5 \cdot 32 = 1184$, nên biểu thức trong ngoặc vuông bằng $1728 \cdot 1184 - 5 \cdot 256 = 2\,044\,672$. Phương pháp cổ điển có hằng số $256^2 = 65\,536$.
:::

::: answer chk:bks-stability
1. $J = \begin{bmatrix} 1 & -1 \end{bmatrix}$ có chuẩn toán tử 2 từ chuẩn $\infty$ vào $\mathbb{R}$. Với $\lVert x \rVert_\infty = 1$ và $f(x) = 10^{-6}$, ta được $\kappa = 2 \cdot 10^6$.
2. $\operatorname{fl}(x_1 + x_2) = x_1 (1 + \delta) + x_2 (1 + \delta) = f(x + \Delta x)$ với $\Delta x = \delta x$, nên $\varepsilon = u$ và $\Delta y = 0$. Vì $f$ tuyến tính, hằng số $C$ bằng 0, và định lý cho sai số tương đối $\kappa u$ với $\kappa = 2 \lVert x \rVert_\infty / \lvert x_1 + x_2 \rvert$. Sai số tương đối thật là $\lvert \delta \rvert \le u$. Vậy cận là bi quan khi $x_1$ và $x_2$ trái dấu.
3. Có: $\det \hat{A} = -2^{-104} \ne 0$. Khoảng cách từ $\hat{A}$ tới các ma trận có hạng nhiều nhất là một là $\sigma_2(\hat{A}) = \lvert \det \hat{A} \rvert / \sigma_1(\hat{A}) \approx 2^{-105}$, vì $\sigma_1(\hat{A}) \approx 2$. Vậy có một ma trận hạng một nằm trong khoảng $2^{-105}$ quanh $\hat{A}$, nhưng tính ổn định ngược đòi hỏi một đẳng thức chính xác, và không ma trận hạng một nào bằng $\hat{A}$.
:::

::: answer chk:bks-backward-error
1. $r = (0.01, 0.01)$, $E \lvert y \rvert + f = (5.99, 13.99)$ và $D_2 = I$. Vậy $D_1 = \operatorname{diag}(0.01/5.99, 0.01/13.99)$, $\Delta A$ có các hàng $(1, 2) \cdot 0.01/5.99$ và $(3, 4) \cdot 0.01/13.99$, và $\Delta b = -(3 \cdot 0.01/5.99, 7 \cdot 0.01/13.99)$. Ở hàng 1, $(b + \Delta b)_1 - ((A + \Delta A) y)_1 = 0.01 - 0.01 (3 + 2.99)/5.99 = 0$. Hàng 2 tương tự với $13.99 = 7 + 6.99$.
2. Các mẫu số thỏa $\lVert A \rVert \, \lVert y \rVert \le \lVert A \rVert \, \lVert y \rVert + \lVert b \rVert$, điều này cho bất đẳng thức thứ nhất. Với bất đẳng thức thứ hai, $(\lvert A \rvert \, \lvert y \rvert + \lvert b \rvert)_i \le \lVert A \rVert_\infty \lVert y \rVert_\infty + \lVert b \rVert_\infty$ với mỗi $i$. Lấy hàng $i$ với $\lvert r_i \rvert = \lVert r \rVert_\infty$. Khi đó $\omega(y) \ge \lvert r_i \rvert / (\lvert A \rvert \, \lvert y \rvert + \lvert b \rvert)_i \ge \eta(y)$. $\omega(y) = \infty$ khi $r_i \ne 0$ ở một hàng có $b_i = 0$ và $a_{ij} y_j = 0$ với mọi $j$.
3. $\operatorname{cond}(A) \le \kappa_\infty(A) = 10^{12}$, nên $\omega(y) \operatorname{cond}(A) \le 2.2 \cdot 10^{-4}$. Khi đó @eq:bks-omega-forward cho sai số tương đối không quá $400 u / (1 - 2.2 \cdot 10^{-4}) \approx 4.4 \cdot 10^{-14}$. Một sai số ngược theo chuẩn $2u$ chỉ cho khoảng $4 \cdot 10^{12} u \approx 4.4 \cdot 10^{-4}$.
:::

::: answer chk:bks-triangular
1. $T^{-1}$ có các hàng $(1, 0)$ và $(-10^6, 1)$, nên $\kappa_\infty(T) = (10^6 + 1)^2 \approx 10^{12}$. $\lvert T^{-1} \rvert \, \lvert T \rvert$ có các hàng $(1, 0)$ và $(2 \cdot 10^6, 1)$, nên $\operatorname{cond}(T) = 2 \cdot 10^6 + 1$. Với $x = (1, -10^6)$, $\lvert T \rvert \, \lvert x \rvert = (1, 2 \cdot 10^6)$ và $\lvert T^{-1} \rvert (1, 2 \cdot 10^6) = (1, 3 \cdot 10^6)$, nên $\operatorname{cond}(T, x) = 3$.
2. Trong @eq:bks-triangular-backward, vế phải không thay đổi. Thừa số 2 trong @eq:cond-componentwise-bound đến từ hai nhiễu của $A$ và của $b$, còn ở đây chỉ $T$ thay đổi.
3. Cận cần $\gamma_n \operatorname{cond}(T) < 1$. Điều này đúng với $n = 10$, $20$ và $40$, và các sai số $2.46u$, $2.86u$ và $24.9u$ nằm dưới $\gamma_n \operatorname{cond}(T, x)$. Với $n = 60$, $\gamma_{60} \operatorname{cond}(T) \approx 1.7 \cdot 10^4$, nên mệnh đề không cho cận nào.
:::

::: answer chk:bks-precision
1. Các tích là $\hat{z} = (1, 2, 3)$ và các tổng riêng phần là $\hat{s} = (1, 3, 6)$. Cận chạy cùng phép tính là $u (1 + 3 + 6 + 1 + 2 + 3) = 16 u$. Sai số thật bằng 0, vì mọi phép toán đều chính xác.
2. $2049 = 2^{11} + 1$ cần 12 bit, nên nó là số nguyên đầu tiên mà độ chính xác nửa không có. Trong một định dạng với $p$ bit, $2^p + 1$ là một trường hợp hòa giữa $2^p$ và $2^p + 2$, và nó được làm tròn thành $2^p$. Vậy một tổng của các số một dừng ở $2^p$.
3. Hai số kề là $2048$ và $2050$, và $2049$ nằm chính giữa. Vậy mỗi số có xác suất $\frac12$, và trung bình là $\frac12 (2048 + 2050) = 2049$.
:::

## Bài tập

::: solution exr:bks-formats-by-hand
1. $u = 2^{-11} \approx 4.88 \cdot 10^{-4}$. Số lớn nhất là $(2 - 2^{-10}) \cdot 2^{15} = 65504$, và số chuẩn dương nhỏ nhất là $2^{-14} \approx 6.10 \cdot 10^{-5}$.
2. $u = 2^{-8} \approx 3.91 \cdot 10^{-3}$. Số lớn nhất là $(2 - 2^{-7}) \cdot 2^{127} \approx 3.39 \cdot 10^{38}$, và số chuẩn dương nhỏ nhất là $2^{-126} \approx 1.18 \cdot 10^{-38}$.
3. Trong độ chính xác nửa, $70000$ nằm trên $65504 + 16$, tức là trên số lớn nhất nửa khoảng cách, nên nó tràn thành $\infty$. $2047 < 2^{11}$ là một số nguyên 11 bit, nên độ chính xác nửa lưu nó chính xác. Trong bfloat16, khoảng cách giữa $2^{16}$ và $2^{17}$ là $2^9 = 512$, và $70000/512 \approx 136.7$, nên bfloat16 lưu $137 \cdot 512 = 70144$. Khoảng cách giữa $2^{10}$ và $2^{11}$ là 8, nên $2047$ trở thành $2048$. Phép thử `TestExerciseNumbers` kiểm tra các miền giá trị.
:::

::: solution exr:bks-tenth
1. $0.1 = 1.100110011001100\ldots_2 \cdot 2^{-4}$, với chu kỳ $1100$. Độ chính xác nửa giữ 10 bit sau dấu chấm, $1.1001100110$, và bit tiếp theo là 0, nên nó được làm tròn xuống thành $819/8192$. Bfloat16 giữ 7 bit, $1.1001100$, và các bit tiếp theo là $11\ldots$, nên nó được làm tròn lên thành $1.1001101_2 \cdot 2^{-4} = 205/2048$.
2. Trong độ chính xác nửa, $(819/8192 - 1/10)/(1/10) = -1/4096 = -u/2$. Trong bfloat16, sai số tương đối là $1/1024 = u/4$.
3. $\operatorname{fl}(0.2) = 819/4096$, nên tổng chính xác là $2457/8192$. Giữa $\frac14$ và $\frac12$, khoảng cách là $2^{-12} = 2/8192$, nên tổng là một trường hợp hòa giữa $2456/8192$ và $2458/8192$. Trường hợp hòa đi về phần định trị chẵn, $1228 \cdot 2^{-12} = 307/1024$. Nhưng $\operatorname{fl}(0.3) = 1229/4096$, nên đẳng thức sai một đơn vị ở vị trí cuối.
:::

::: solution exr:bks-variance-decimal
1. Các bình phương $10201$, $10404$ và $10609$ được làm tròn thành $1.020 \cdot 10^4$, $1.040 \cdot 10^4$ và $1.061 \cdot 10^4$. Tổng của chúng là $3.121 \cdot 10^4$. Trung bình là $306/3 = 102$, và $3 \cdot \operatorname{fl}(102^2) = 3.120 \cdot 10^4$. Vậy công thức một lượt cho $10/2 = 5$.
2. Hai lượt: các độ lệch $-1$, $0$ và $1$ là chính xác, và $(1 + 0 + 1)/2 = 1$. Welford: $m_1 = 101$, $S_1 = 0$; rồi $d_2 = 1$, $m_2 = 101.5$, $S_2 = 0.5$; rồi $d_3 = 1.5$, $m_3 = 102.0$, $S_3 = 0.5 + 1.5 \cdot 1 = 2.0$. Vậy $s^2 = 1$.
3. $\kappa = \sqrt{1 + 3 \cdot 102^2/2} = \sqrt{15607} \approx 124.9$, nên $\kappa u \approx 0.062$ và $\kappa^2 u \approx 7.8$. Sai số 4 của một lượt có cỡ $\kappa^2 u$. Hai thuật toán còn lại là chính xác ở đây, nằm trong các cận của chúng.
:::

::: solution exr:bks-gamma-numbers
1. $\gamma_n = nu/(1 - nu) \le 2nu$ đúng khi $1 - nu \ge \frac12$. $\gamma_n \le 1.01\,nu$ đúng khi $1/(1 - nu) \le 1.01$, tức là $nu \le 1/101 \approx 0.0099$.
2. Trong độ chính xác nửa, $\gamma_{186} = 186/(2048 - 186) \approx 0.0999$ và $\gamma_{187} \approx 0.1005$, nên $n = 186$. Trong bfloat16, $\gamma_{23} = 23/233 \approx 0.0987$ và $\gamma_{24} = 24/232 \approx 0.1034$, nên $n = 23$. Phép thử `TestExerciseNumbers` kiểm tra cả hai.
3. $nu = 10^4/2048 \approx 4.9 > 1$, nên $\gamma_n$ không xác định và @prop:bks-dot-order không hứa hẹn gì. Một tổng theo cặp có hằng số $\gamma_{15} \approx 7.4 \cdot 10^{-3}$, vì $\lceil \log_2 10^4 \rceil + 1 = 15$.
:::

::: solution exr:bks-gamma-sharp
1. Theo định lý nhị thức, $(1 + u)^n = 1 + nu + \binom{n}{2} u^2 + \ldots > 1 + nu$ với $n \ge 2$.
2. $(1 - u)^{-1} \ge 1 + u$, nên $(1 - u)^{-n} \ge (1 + u)^n \ge 1 + nu$. Bất đẳng thức Bernoulli $(1 - u)^n \ge 1 - nu$ cho $(1 - u)^{-n} \le 1/(1 - nu) = 1 + \gamma_n$.
3. Với $nu \le \frac12$, $(1 - u)^{-n} = 1 + nu + \frac{n(n + 1)}{2} u^2 + O(n^3 u^3)$ và $\gamma_n = nu + n^2 u^2 + O(n^3 u^3)$. Hiệu bằng $\frac{n(n - 1)}{2} u^2 + O(n^3 u^3) = O(n^2 u^2)$.
:::

::: solution exr:bks-lean-gamma-two
```lean
import Mathlib

theorem gamma_two (u : ℝ) (h0 : 0 ≤ u) (h1 : 2 * u < 1) :
    (1 + u) ^ 2 - 1 ≤ 2 * u / (1 - 2 * u) := by
  rw [le_div_iff₀ (by linarith)]
  nlinarith [sq_nonneg u, mul_nonneg h0 (sq_nonneg u)]

theorem two_roundings (u d₁ d₂ : ℝ) (h0 : 0 ≤ u) (h1 : 2 * u < 1)
    (hd₁ : |d₁| ≤ u) (hd₂ : |d₂| ≤ u) :
    |(1 + d₁) * (1 + d₂) - 1| ≤ 2 * u / (1 - 2 * u) := by
  have e : (1 + d₁) * (1 + d₂) - 1 = d₁ + d₂ + d₁ * d₂ := by ring
  have h : |d₁ + d₂ + d₁ * d₂| ≤ (1 + u) ^ 2 - 1 := by
    calc |d₁ + d₂ + d₁ * d₂| ≤ |d₁| + |d₂| + |d₁ * d₂| := abs_add_three _ _ _
      _ = |d₁| + |d₂| + |d₁| * |d₂| := by rw [abs_mul]
      _ ≤ u + u + u * u := add_le_add (add_le_add hd₁ hd₂) (mul_le_mul hd₁ hd₂ (abs_nonneg _) h0)
      _ = (1 + u) ^ 2 - 1 := by ring
  rw [e]
  exact h.trans (gamma_two u h0 h1)
```
Chứng minh thứ nhất nhân với $1 - 2u > 0$ bằng `le_div_iff₀`. Khi đó bất đẳng thức là $(2u + u^2)(1 - 2u) \le 2u$, tức là $-3u^2 - 2u^3 \le 0$, và `nlinarith` chứng minh nó từ $u^2 \ge 0$ và $u \cdot u^2 \ge 0$. Chứng minh thứ hai khai triển tích, chặn ba số hạng bằng bất đẳng thức tam giác, và như vậy đưa về tích lớn nhất $(1 + u)^2$, tích mà định lý thứ nhất chặn.
:::

::: solution exr:bks-sum-order
1. Tổng riêng phần $\hat{s}_k$ được nhân với một thừa số $1 + \delta_k$ với $k = 2, \dots, n$. Các số hạng $x_1$ và $x_2$ đi qua cả $n - 1$ phép cộng, và $x_i$ với $i \ge 2$ đi qua $n + 1 - i$ phép cộng. Theo @lem:bks-gamma-rules, $\hat{s} = \sum_i x_i (1 + \theta^{(i)})$ với $\lvert \theta^{(i)} \rvert \le \gamma_{n - 1}$ khi $i = 1$ và $\gamma_{n + 1 - i}$ khi $i \ge 2$. Bất đẳng thức tam giác cho cận.
2. Các trọng số $\gamma_{n - 1}, \gamma_{n - 1}, \gamma_{n - 2}, \dots, \gamma_1$ giảm dần. Theo bất đẳng thức sắp xếp lại, tổng các tích của các trọng số với các $\lvert x_i \rvert$ nhỏ nhất khi các trọng số lớn nhất gặp các $\lvert x_i \rvert$ nhỏ nhất, tức là theo thứ tự $\lvert x_i \rvert$ tăng dần.
3. Từ đầu nhỏ: $0.004 + 0.004 = 0.008$, và cứ thế tới $0.040$, tất cả đều chính xác. Rồi $1 + 0.04 = 1.04$, tổng chính xác. Từ đầu lớn: $1 + 0.004 = 1.004$ được làm tròn thành $1.00$, và điều này xảy ra mười lần, nên kết quả là $1.00$, với sai số $0.04$.
:::

::: solution exr:bks-running-sum
1. Theo dạng thứ hai của mô hình, $\hat{s}_i (1 + \eta_i) = \hat{s}_{i - 1} + x_i$, nên $\hat{s}_i = \hat{s}_{i - 1} + x_i - \eta_i \hat{s}_i$ với $i \ge 2$, và $\hat{s}_1 = x_1$. Cộng các đẳng thức này cho $\hat{s}_n = s - \sum_{i = 2}^{n} \eta_i \hat{s}_i$, và $\lvert \eta_i \rvert \le u$ cho cận.
2. $\lvert \hat{s}_i \rvert \le (1 + \gamma_{i - 1}) \sum_{j \le i} \lvert x_j \rvert$, và $\sum_{i = 2}^{n} \sum_{j \le i} \lvert x_j \rvert \le (n - 1) \sum_j \lvert x_j \rvert$. Vậy cận chạy cùng phép tính không quá $(n - 1) u (1 + \gamma_{n - 1}) \sum_j \lvert x_j \rvert = \gamma_{n - 1} \sum_j \lvert x_j \rvert$, vì $(n - 1) u (1 + \gamma_{n - 1}) = \gamma_{n - 1}$.
3. Các tổng riêng phần là $-1, 0, -1, 0, \dots$, tất cả đều chính xác. Cận chạy cùng phép tính là $u (n/2 - 1)$, từ các $i$ lẻ từ 3 tới $n - 1$. Cận tiên nghiệm là $\gamma_{n - 1} n \approx n^2 u$. Cả hai đều nằm trên sai số thật bằng 0, nhưng cận chạy cùng phép tính nhỏ hơn khoảng $2n$ lần.
:::

::: solution exr:bks-mixed-example
1. Lấy $\Delta x = 0$ và $\Delta y = (0, (x + 1) - \operatorname{fl}(x + 1))$. Khi đó $\hat{y} + \Delta y = f(x)$. Theo mô hình, $\lvert (x + 1) - \operatorname{fl}(x + 1) \rvert \le u \lvert x + 1 \rvert \le u \lVert y \rVert_\infty$. Đây là @eq:bks-mixed với $c = 1$.
2. $\hat{y} = (2^{-60}, 1)$, vì $1 + 2^{-60}$ được làm tròn thành 1. Phần tử thứ nhất buộc $\tilde{x} = 2^{-60}$, và khi đó phần tử thứ hai của $f(\tilde{x})$ là $1 + 2^{-60} \ne 1$.
3. $J = (1, 1)^{\mathsf T}$ có chuẩn 1, nên $\kappa_f(x) = \lvert x \rvert / \max(\lvert x \rvert, \lvert x + 1 \rvert)$. Tại $x = 2^{-60}$, $\kappa_f(x) \approx 2^{-60}$, nhưng sai số tương đối vào khoảng $2^{-60}$. Khi đó @def:bks-mixed-stable cần $c \ge 1/u$, nên thuật toán không ổn định thuận. Sai số của một thuật toán ổn định hỗn hợp chứa số hạng $\varepsilon'$ của @eq:bks-forward-from-backward, số hạng mà $\kappa$ không nhân vào.
:::

::: solution exr:bks-stochastic-mean
1. $\operatorname{E}[\operatorname{sr}(x)] = \bigl( b (x - a) + a (b - x) \bigr)/(b - a) = x$. Khi đó $\operatorname{E}[\operatorname{sr}(x)^2] - x^2 = \bigl( b^2 (x - a) + a^2 (b - x) \bigr)/(b - a) - x^2 = (x - a)(b - x)$. Tích của hai số có tổng $b - a$ lớn nhất khi cả hai bằng $(b - a)/2$.
2. Với $x$ trong miền chuẩn và $2^e \le \lvert x \rvert < 2^{e + 1}$, khoảng cách là $b - a = 2^{e - p + 1} = 2u \cdot 2^e \le 2u \lvert x \rvert$. Sai số là $x - a$ hoặc $b - x$, và cả hai đều không quá $b - a$.
3. $2049$ nằm chính giữa $2048$ và $2050$, nên xác suất là $\frac12$. Mỗi bước vượt qua 2048 với xác suất $\frac12$, độc lập với nhau, nên số bước có phân phối hình học với kỳ vọng 2.
:::

::: solution exr:bks-eta-by-hand
1. $Ay = (3.01, 2)$, nên $r = (-0.01, 0)$. Với $\lVert A \rVert_\infty = 3$, $\eta(y) = 0.01/(3 \cdot 1.01 + 3) = 1/603 \approx 1.658 \cdot 10^{-3}$. Vectơ $\lvert A \rvert \, \lvert y \rvert + \lvert b \rvert$ là $(6.01, 4)$, nên $\omega(y) = 0.01/6.01 = 1/601 \approx 1.664 \cdot 10^{-3}$. Phép thử `TestExerciseNumbers` kiểm tra cả hai.
2. $D_1 = \operatorname{diag}(-1/601, 0)$ và $D_2 = I$, nên $\Delta A$ có các hàng $-(2, 1)/601$ và $(0, 0)$, và $\Delta b = (3/601, 0)$. Ở hàng 1, $(A + \Delta A) y = 3.01 - 3.01/601$ và $b + \Delta b = 3 + 3/601$, hai số này bằng nhau vì $6.01/601 = 0.01$.
3. Sai số thuận là $0.01$. $A^{-1}$ có các hàng $(1, -1)$ và $(-1, 2)$, nên $\kappa_\infty(A) = 9$, và @eq:bks-eta-forward cho $(18/603)/(1 - 9/603) = 18/594 \approx 0.030$. Ngoài ra $\lvert A^{-1} \rvert \, \lvert A \rvert$ có các hàng $(3, 2)$ và $(4, 3)$, nên $\operatorname{cond}(A) = 7$ và $\operatorname{cond}(A, x) = 7$. Khi đó @eq:bks-omega-forward cho $14/594 \approx 0.024$, sắc hơn một chút.
:::

::: solution exr:bks-triangular-two
1. $\hat{x}_1 = (b_1/t_{11})(1 + \delta_1)$, nên $t_{11} (1 + \delta_1)^{-1} \hat{x}_1 = b_1$, và $(1 + \delta_1)^{-1} = 1 + \theta_1$. Tiếp theo $\hat{x}_2 = \bigl( b_2 - t_{21} \hat{x}_1 (1 + \delta_2) \bigr)(1 + \delta_3)(1 + \delta_4)/t_{22}$, nên $t_{22} (1 + \delta_3)^{-1} (1 + \delta_4)^{-1} \hat{x}_2 + t_{21} (1 + \delta_2) \hat{x}_1 = b_2$. Điều này cho $\Delta t_{21} = \delta_2 t_{21}$ và $\Delta t_{22} = \theta_2 t_{22}$.
2. Với FMA, $\operatorname{fl}(b_2 - t_{21} \hat{x}_1) = (b_2 - t_{21} \hat{x}_1)(1 + \delta_3)$ chỉ có một lần làm tròn. Vậy $\Delta t_{21} = 0$, và $t_{22}$ vẫn nhận thừa số $\theta_2$.
3. Cả ba cận đều không quá $\gamma_2 \lvert t_{ij} \rvert$, nên $\lvert \Delta T \rvert \le \gamma_2 \lvert T \rvert$ với $\Delta b = 0$. Theo @eq:bks-omega-def, đây là $\omega_{\lvert T \rvert, 0}(\hat{x}) \le \gamma_2$, trường hợp $n = 2$ của @eq:bks-triangular-backward.
:::

::: solution exr:bks-eigen-backward
1. Điều kiện là $\Delta A \, y = \lambda y - Ay = r$. Khi đó $\lVert r \rVert_2 \le \lVert \Delta A \rVert_2 \lVert y \rVert_2$, nên $\lVert \Delta A \rVert_2 \ge \lVert r \rVert_2 / \lVert y \rVert_2$. Ma trận $\Delta A = r y^* / (y^* y)$ cho $\Delta A \, y = r$, và theo @lem:cond-rank-one chuẩn của nó là $\lVert r \rVert_2 \lVert y \rVert_2 / \lVert y \rVert_2^2 = \lVert r \rVert_2 / \lVert y \rVert_2$.
2. $\lVert \lambda y - Ay \rVert_2$ nhỏ nhất khi $\lambda y$ là hình chiếu trực giao của $Ay$ lên đường thẳng qua $y$, tức là khi $y^* (\lambda y - Ay) = 0$. Vậy $\lambda = y^* A y / y^* y$.
3. Cặp này giải $(A - \lambda I) y = 0$ khi $(A - \lambda I + \Delta A) y = 0$. Đây là @thm:bks-rigal-gaches với ma trận $A - \lambda I$, $b = 0$, $f = 0$ và $\lVert E \rVert_2 = 1$. Phần dư của nó là $0 - (A - \lambda I) y = r$, và định lý cho $\lVert r \rVert_2 / \lVert y \rVert_2$.
:::

::: solution exr:bks-blocked-dot
1. Số hạng $x_i y_i$ nhận một thừa số từ tích của nó, nhiều nhất $b - 1$ thừa số từ các phép cộng trong khối của nó và nhiều nhất $k - 1$ thừa số từ các phép cộng của các tổng khối. Vậy nó mang nhiều nhất $b + k - 1$ thừa số, và @lem:bks-gamma-rules cho $\lvert \theta^{(i)} \rvert \le \gamma_{b + k - 1}$. Bất đẳng thức tam giác cho cận.
2. $b + n/b - 1$ nhỏ nhất khi $b = n/b$, theo bất đẳng thức giữa trung bình cộng và trung bình nhân. Khi đó $b = \sqrt n$ và hằng số là $2\sqrt n - 1$.
3. Với $n = 10^6$, các hằng số là $10^6$, $1999$ và $21$. Không hằng số nào mô tả @fig:bks-dot-error. Tổng từ trái sang phải có sai số $3\sqrt n \, u \approx 3000u$ tại $n = 10^6$, và tổng theo cặp luôn nhỏ hơn $2u$. Đây là dữ liệu ngẫu nhiên khác với dữ liệu của `TestDotError`, nên hằng số khác với $2.44$ của @sec:bks-products. Các cận bao trùm trường hợp xấu nhất, còn các sai số thực sự xảy ra hành xử như $\sqrt n \, u$, như @prop:bks-probabilistic giải thích.
:::

::: solution exr:bks-kahan-determinant
1. FMA tính $\operatorname{fl}(-bc + w)$ với một lần làm tròn giá trị chính xác $w - bc$. Giá trị đó nằm trong $F$, nên phép làm tròn không làm đổi nó.
2. $f = (ad - w)(1 + \varepsilon_1)$. Vì $ad - w + e = ad - bc = x$, ta có $f + e = x + (ad - w) \varepsilon_1$, và $\hat{x} = (f + e)(1 + \varepsilon_2)$. Vậy $\hat{x} - x = x \varepsilon_2 + (ad - w) \varepsilon_1 (1 + \varepsilon_2)$. Ở đây $ad - w = x - e$ và $\lvert e \rvert \le u \lvert bc \rvert$, nên $\lvert \hat{x} - x \rvert \le u \lvert x \rvert + u (1 + u)(\lvert x \rvert + u \lvert bc \rvert)$. Đây là cận cần tìm.
3. $ad = 1 - 2^{-60}$ được làm tròn thành 1, vì khoảng cách ngay dưới 1 là $2^{-53}$. Vậy kết quả ngây thơ là $1 - 1 = 0$, với sai số tương đối 1. Thuật toán Kahan cho $w = 1$, $e = 0$ và $f = \operatorname{fl}(ad - 1) = -2^{-60}$, số này chính xác, nên $\hat{x} = -2^{-60} = x$. Phép thử `TestExerciseNumbers` kiểm tra cả hai kết quả bằng `math.FMA`.
:::

::: solution exr:bks-chebyshev-bound
1. $\operatorname{E}\bigl[ (\sum_i \delta_i)^2 \bigr] = \sum_i \operatorname{E}[\delta_i^2] + \sum_{i \ne j} \operatorname{E}[\delta_i] \operatorname{E}[\delta_j] = \sum_i \operatorname{E}[\delta_i^2] \le n u^2$, do tính độc lập và kỳ vọng bằng 0.
2. Bất đẳng thức Chebyshev cho $\operatorname{P}\bigl( \lvert \sum_i \delta_i \rvert > \lambda \sqrt n \, u \bigr) \le n u^2 / (\lambda^2 n u^2) = 1/\lambda^2$.
3. Với $\lambda = 10$, xác suất thất bại là $10^{-2}$ ở đây và khoảng $2 e^{-50} \approx 3.9 \cdot 10^{-22}$ trong @prop:bks-probabilistic. Một cận cho phương sai cho phép các đuôi nặng. Bất đẳng thức Hoeffding dùng việc mỗi $\delta_i$ bị chặn, và điều đó cho các đuôi giảm như $e^{-\lambda^2/2}$.
:::

::: solution exr:bks-chan-variance
Cho $d_i = \operatorname{fl}(x_i - \hat{m}) = (x_i - \hat{m})(1 + \alpha_i)$. Mỗi số hạng $\operatorname{fl}(d_i^2)$ mang ba thừa số, và tổng thêm vào nhiều nhất $n - 1$ thừa số nữa. Vậy $\hat{S} = \sum_i (x_i - \hat{m})^2 (1 + \theta^{(i)})$ với $\lvert \theta^{(i)} \rvert \le \gamma_{n + 2}$. Số hạng chéo triệt tiêu như trong chứng minh của @prop:bks-welford, nên $\sum_i (x_i - \hat{m})^2 = S_n + n (m - \hat{m})^2 = S_n + n m^2 \varepsilon^2$. Do đó $\lvert \hat{S} - S_n \rvert \le \gamma_{n + 2} (S_n + n m^2 \varepsilon^2) + n m^2 \varepsilon^2$, và chia cho $S_n$ cho cận. Với dữ liệu cùng dấu, $\operatorname{fl}(\sum x_i)/n$ có sai số tương đối không quá $\gamma_n$. Vì $n m^2 / S_n \le \kappa^2$, số hạng cuối không quá $\gamma_n^2 \kappa^2 (1 + \gamma_{n + 2}) \approx n^2 \kappa^2 u^2$. Chan, Golub và LeVeque thêm số hạng hiệu chỉnh $-\bigl( \sum_i d_i \bigr)^2 / n$, số hạng này loại bỏ phần lớn sai số của $\hat{m}$, và họ đưa ra các cận cho công thức một lượt và cho các phép cập nhật [@chan1983].
:::

::: solution exr:bks-strassen-error
Cho $e(m)$ là hằng số của cận với cấp $m$, sao cho $\lVert C - \hat{C} \rVert_{\max} \le e(m) u \lVert A \rVert_{\max} \lVert B \rVert_{\max} + O(u^2)$. Với $m = n_0$, phương pháp cổ điển cho $\lvert C - \hat{C} \rvert \le \gamma_{n_0} \lvert A \rvert \, \lvert B \rvert$ theo @thm:bks-matmul, và mỗi phần tử của $\lvert A \rvert \, \lvert B \rvert$ không quá $n_0 \lVert A \rVert_{\max} \lVert B \rVert_{\max}$, nên $e(n_0) = n_0^2$. Ở một tầng cấp $2m$, mỗi khối của $C$ là một tổng của hai hoặc bốn trong bảy tích, và mỗi tích có các nhân tử là tổng của nhiều nhất hai khối. Trong $C_{11} = M_1 + M_4 - M_5 + M_7$, bốn tích mang các thừa số $4$, $2$, $2$ và $4$ từ cỡ của các nhân tử của chúng, điều này cho $12 e(m)$. Các phép cộng thêm vào các sai số có cỡ $c \, m u \lVert A \rVert_{\max} \lVert B \rVert_{\max}$. Vậy $e(2m) \le 12 e(m) + c m$. Phép thế cho thấy biểu thức trong ngoặc vuông của @eq:bks-strassen là nghiệm của hệ thức truy hồi này với $c = 50$ và $e(n_0) = n_0^2$, và sách của Higham đếm các phép cộng một cách chi tiết [@higham2002].

Với phần cuối, lấy các khối $1 \times 1$, $a_{11} = 1$, $a_{12} = 2^{-60}$, $b_{12} = 0$ và $b_{22} = 1$ trong độ chính xác kép. Khi đó $c_{12} = a_{12} b_{22} = 2^{-60}$ và $(\lvert A \rvert \, \lvert B \rvert)_{12} = 2^{-60}$. Phương pháp Strassen tạo $c_{12} = M_3 + M_5$ với $M_3 = a_{11} (b_{12} - b_{22}) = -1$ và $M_5 = \operatorname{fl}(a_{11} + a_{12}) b_{22} = 1$, nên $\hat{c}_{12} = 0$. Sai số $2^{-60}$ bằng $(\lvert A \rvert \, \lvert B \rvert)_{12}$, nên không có cận $c_n u \lvert A \rvert \, \lvert B \rvert$ nào với $c_n u < 1$ đúng.
:::

::: solution exr:bks-harmonic-compute
Hàm `harmonic` của phép thử `TestExerciseNumbers` làm cả hai phần.

1. Tổng làm tròn đến số gần nhất ngừng thay đổi tại $k = 513$, ở giá trị $7.0859375$. Mọi số hạng về sau đều bị mất, và sai số là $9.7876 - 7.0859 \approx 2.70$.
2. Với làm tròn ngẫu nhiên, năm hạt giống cho $9.680$, $9.719$, $9.844$, $9.797$ và $9.695$, với các sai số có độ lớn từ $0.009$ tới $0.108$.
3. Giữa 4 và 8, khoảng cách của độ chính xác nửa là $2^{2 - 10} = 2^{-8}$. Một số hạng nhỏ hơn nửa khoảng cách, $2^{-9} = 1/512$, bị mất khi nó được cộng vào tổng với phép làm tròn đến số gần nhất. Vậy tổng dừng tại $k = 513$. Làm tròn ngẫu nhiên vẫn cộng thêm trung bình $1/k$, nên tổng tiếp tục tăng.
:::
