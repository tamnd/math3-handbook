---
title: "Bài tập"
source: content/P7-mathematical-statistics/08-minimax-bounds/exercises.md
source_hash: "ad8cf1ff"
translator: agent
reviewed_by: ""
---

::: exercise exr:mnlb-histogram {level=1}
Chia $\mathbb{R}$ thành các ô có độ dài $h$. Biểu đồ tần số ghép nhóm ước lượng $f(x)$ bằng số dữ liệu trong ô chứa $x$, chia cho $nh$. Tìm cận trên cho độ chệch và phương sai của ước lượng này với $f \in \mathcal{P}(1, L)$, và tìm tốc độ. Chỉ ra rằng tại đầu mút trái của một ô, độ chệch có cấp $h$ nếu $f$ khả vi tại đó với $f'(x) \ne 0$. Điều này nói gì về các mật độ trơn hơn?
:::

::: exercise exr:mnlb-two-normals {level=1}
Gọi $\varphi_v$ là mật độ của $N(0, v)$, và cho $c > 1$. Tìm các số $a$ và $b$ sao cho $a \varphi_1 + b \varphi_{c^2}$ là một hạch bậc $4$. Bạn được hạch nào với $c^2 = 2$?
:::

::: exercise exr:mnlb-uniform-kernel {level=1}
Tìm độ rộng băng tốt nhất @eq:mnlb-best-bandwidth cho hạch đều, bằng $\frac12$ trên $[-1, 1]$, và phân phối $N(\mu, \sigma^2)$.
:::

::: exercise exr:mnlb-die {level=1}
Một người bí mật gieo một con xúc xắc. Nếu được từ $1$ đến $5$, người đó đưa ra câu trả lời thật cho một câu hỏi, và nếu được $6$, người đó đưa ra câu trả lời ngược lại. Đây là mức riêng tư $\varepsilon$ nào? Trong một cuộc điều tra, $40$ phần trăm câu trả lời là “có”. Ước lượng tỉ lệ thật. Bao nhiêu câu trả lời như vậy có giá trị bằng $1000$ câu trả lời công khai khi tỉ lệ là $\frac12$?
:::

::: exercise exr:mnlb-uniform-end {level=2}
Mẫu gồm $n$ giá trị độc lập từ phân phối đều trên $[0, \theta]$. Tính chính xác $d_{TV}$ của các mẫu với $\theta = 1$ và $\theta = 1 + \delta$. Suy ra rằng rủi ro lớn nhất trên $\theta \in [1, 3]$ ít nhất là $\frac{0.067}{n^2}$. Ước lượng nào đạt tốc độ này?
:::

::: exercise exr:mnlb-derivative {level=2}
Cho $\beta > 1$. Chỉ ra rằng rủi ro minimax cho $f'(x_0)$ trên $\mathcal{P}(\beta, L)$ ít nhất là $c \, n^{-2(\beta - 1)/(2\beta + 1)}$. Sau đó tìm độ chệch và phương sai của $\hat f_h'(x_0)$ với một hạch khả vi liên tục, có giá bị chặn và có bậc ít nhất là $\beta$, và tìm một $h$ đạt tốc độ này.
:::

::: exercise exr:mnlb-many-dimensions {level=2}
Cho $0 < \beta \le 1$, và xét các mật độ trên $\mathbb{R}^d$ với $\lvert f(x) - f(y) \rvert \le L \lvert x - y \rvert^\beta$. Chỉ ra rằng tốc độ minimax tại một điểm là $n^{-2\beta/(2\beta + d)}$. Với $\beta = 1$ và $d = 10$, trong giới hạn, muốn giảm sai số một nửa thì cần số dữ liệu gấp bao nhiêu lần?
:::

::: exercise exr:mnlb-fano-normal {level=2}
Mẫu gồm $n$ giá trị độc lập từ $N(\theta, \mathbf{1}_d)$ với $\theta \in \mathbb{R}^d$ và $d \ge 32$. Dùng @lem:mnlb-fano và @lem:mnlb-varshamov-gilbert để chỉ ra rằng rủi ro minimax ứng với bình phương khoảng cách Euclid ít nhất là $c \, \frac dn$ với một số $c$.
:::

::: exercise exr:mnlb-assouad-normal {level=2}
Làm lại bài tập trước bằng @thm:mnlb-assouad với mọi $d \ge 1$. So sánh hằng số với rủi ro minimax thật sự (@prop:dcsn-mean-minimax).
:::

::: exercise exr:mnlb-finite-variance {level=2}
Cho $0 < \delta < \frac14$. Một ước lượng $T$ của kỳ vọng từ $n$ dữ liệu độc lập thỏa mãn $P(\lvert T - \mu \rvert \ge t) \le \delta$ với mọi phân phối có kỳ vọng $\mu$ và phương sai $\sigma^2$. Dùng hai phân phối chuẩn để chỉ ra rằng $t \ge \sigma \sqrt{\ln(\frac{1}{4\delta})/(2n)}$. So sánh với trung vị của các trung bình trong Mục 5.10.
:::

::: exercise exr:mnlb-square-integral {level=3}
Cho $f$ là một mật độ bị chặn trên $[0, 1]$, và cho $X$ có mật độ $f$. Giả sử $V = \operatorname{Var} f(X) > 0$. Ta ước lượng $\Psi(f) = \int_0^1 f^2 \, dx$. Dùng $f$ và các mật độ $f_t = f \cdot (1 + t (f - \Psi(f)))$ để chỉ ra rằng với $n$ lớn, rủi ro lớn nhất trên các mật độ này ít nhất là $\frac{V}{8n}$. Khi nào $V = 0$, và vì sao khi đó chứng minh không còn đúng?
:::

::: exercise exr:mnlb-hard-threshold {level=3}
Ngưỡng cứng giữ $y$ nếu $\lvert y \rvert > \lambda$, và lấy $0$ nếu không. Cho $\lambda = \sqrt{2 \ln d}$ và $d \ge 2$. Chỉ ra rằng trong mô hình của @thm:mnlb-oracle, rủi ro của ngưỡng cứng không vượt quá $(4 \ln d + 2) \big( 1 + \sum_j \min(\theta_j^2, 1) \big)$.
:::

::: exercise exr:mnlb-unbiased-risk {level=3}
Xét mô hình @eq:mnlb-sequence với $\sum_j \theta_j^2 < \infty$. Gọi $R_N = N \varepsilon^2 + \sum_{j > N} \theta_j^2$ là rủi ro của phép chiếu lên $N$ hệ số đầu tiên. Gọi $\hat N$ là số $N \in \{0, \ldots, m\}$ có giá trị $C_N = \sum_{j \le N} (2 \varepsilon^2 - y_j^2)$ nhỏ nhất.

1. Chỉ ra rằng $C_N + \sum_j \theta_j^2$ là một ước lượng không chệch của $R_N$.
2. Chỉ ra rằng $P \big( \sum_{j \le N} (\xi_j^2 - 1) \ge aN + t \big) \le e^{-a^2 N/8 - at/4}$ với $0 < a \le 1$ và $t \ge 0$.
3. Chỉ ra rằng phép chiếu lên $\hat N$ hệ số đầu tiên có rủi ro không vượt quá $2 \min_{N \le m} R_N + C \varepsilon^2$, với một số $C$ không phụ thuộc vào gì cả. Kết quả này cho ta điều gì với các ellipsoid $\Theta(\beta, Q)$?
:::

::: exercise exr:mnlb-pinsker {level=4}
Đặt $a_j = j^\beta$, và cho $r$ như trong @thm:mnlb-projection.

1. Chỉ ra rằng khi $\varepsilon \to 0$, rủi ro @eq:mnlb-linear-risk là $(1 + o(1)) P_\beta \, r$ với $P_\beta$ trong @eq:mnlb-pinsker-constant.
2. Cho $\beta = 1$. Chỉ ra rằng phép chiếu tốt nhất có rủi ro lớn nhất $(1 + o(1)) \, 3 \cdot 2^{-2/3} \, r$.
3. Cho $\beta = Q = 1$. Tìm một công thức cho @eq:mnlb-linear-risk khi $\frac1\mu$ là một số nguyên $t$. Với $\varepsilon$ nào thì $t = 40$, và rủi ro cách giới hạn bao xa?
:::

::: exercise exr:mnlb-jump {level=2 compute=true}
Lấy phân phối đều trên $[0, 1]$ và hạch đều, bằng $\frac12$ trên $[-1, 1]$. Với $h \le \frac12$, sai số bình phương tích phân trung bình là $\frac h3 + \frac{1}{2nh} - \frac1n \big( 1 - \frac{2h}{3} \big)$. Chứng minh điều này. Tính sai số nhỏ nhất với $n = 10^2, \ldots, 10^6$ và các hệ số góc trên các trục lôgarit. Giới hạn là hệ số góc nào, và vì sao nó không phải là $-\frac45$?
:::

::: exercise exr:mnlb-lean {level=2 lean=true}
Chứng minh trong Lean bất đẳng thức cho tổng của hai rủi ro dẫn đến @eq:mnlb-direct, với một không gian mẫu hữu hạn và các số thực. Các tên hữu ích là `Finset.sum_le_sum`, `min_le_left` và `nlinarith`.

```lean
example {X : Type*} [Fintype X] (p₀ p₁ T : X → ℝ) (a b : ℝ)
    (h₀ : ∀ x, 0 ≤ p₀ x) (h₁ : ∀ x, 0 ≤ p₁ x) :
    (b - a) ^ 2 / 2 * ∑ x, min (p₀ x) (p₁ x) ≤
      ∑ x, p₀ x * (T x - a) ^ 2 + ∑ x, p₁ x * (T x - b) ^ 2 := by
  sorry
```
:::

## Cùng trao đổi

- **Dạy một bạn cùng lớp.** Dùng @fig:mnlb-two-points để giải thích vì sao không phương pháp nào có thể tìm một mật độ tại một điểm với sai số cấp $\frac1n$.
- **Thảo luận.** Một cuộc điều tra hứa bảo đảm sự riêng tư ở mức $\varepsilon = 8$. Lời hứa này có nghĩa gì đối với một người?
- **Dự án.** Lấy dữ liệu mà bạn biết rõ. So sánh độ rộng băng từ kiểm định chéo với quy tắc $1.06 \, S \, n^{-1/5}$, và xem cả hai ước lượng.
