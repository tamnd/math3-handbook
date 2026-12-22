---
title: "Bài tập"
source: content/C5-data-analysis/08-mixture-models/exercises.md
source_hash: "50d33313"
translator: agent
reviewed_by: ""
---

::: exercise exr:gmm-resp-hand {level=1}
Hỗn hợp $\frac12 \mathcal{N}(0, 1) + \frac12 \mathcal{N}(2, 1)$ trên đường thẳng có một điểm tại $x = 1.5$. Hãy tìm hai độ trách nhiệm của điểm đó. Hãy chứng tỏ rằng với hỗn hợp này $\gamma_1(x) = 1 / (1 + e^{2x - 2})$.
:::

::: exercise exr:gmm-density-hand {level=1}
Hãy tìm giá trị tại $x = 1$ của mật độ của $0.3 \, \mathcal{N}(0, 1) + 0.7 \, \mathcal{N}(3, 4)$, trong đó 4 là phương sai. Thành phần nào có độ trách nhiệm lớn hơn đối với điểm này?
:::

::: exercise exr:gmm-params-hand {level=1}
Hãy đếm số tham số tự do của một hỗn hợp Gauss có $k$ thành phần trong $p$ chiều khi các ma trận hiệp phương sai (a) đầy đủ, (b) chéo, (c) có dạng $\sigma_j^2 I$, và (d) đầy đủ và bằng nhau cho mọi thành phần. Hãy tính mỗi số đếm với $k = 3$ và $p = 4$, trường hợp của dữ liệu chim cánh cụt.
:::

::: exercise exr:gmm-one-normal-bounded {level=2}
Khiếm khuyết của @thm:gmm-unbounded cần hai thành phần. Cho $x_1, \dots, x_n \in \mathbb{R}^p$ có trung bình $\bar x$ và ma trận hiệp phương sai $S$ với số chia $n$.

1. Hãy dùng @thm:gmm-m-step với $k = 1$ để chứng tỏ rằng khi $S$ xác định dương, log hợp lý của một phân phối chuẩn không vượt quá $-\frac{n}{2} \big( \log\det(2\pi S) + p \big)$.
2. Hãy chứng tỏ rằng khi các điểm nằm trong một siêu phẳng, log hợp lý này không bị chặn trên.
:::

::: exercise exr:gmm-elbo-kl {level=2}
Cho $Z$ có phân phối $q$ và đặt $Y = f(x, Z; \theta) / q(Z)$. Hãy chứng minh bất đẳng thức $F(q, \theta) \le \ell(\theta)$ của @prop:gmm-elbo bằng bất đẳng thức Jensen (@thm:jensen) áp dụng cho $\log Y$. Cách này cần thêm điều gì cho trường hợp đẳng thức?
:::

::: exercise exr:gmm-label-switching {level=2}
1. Trên đường thẳng, hãy chứng tỏ rằng các tham số $(\pi, \mu, \sigma^2)$ và $(1 - \pi, \mu, \sigma^2)$ cho cùng một mật độ với mọi $\pi$. Mô hình với $k = 2$ có khả định tại những tham số như vậy không?
2. Cho $\theta$ là một kết quả khớp với $k = 2$ và $\sigma$ là phép hoán đổi các nhãn. Hãy chứng tỏ rằng trung bình của $\theta$ và $\theta^\sigma$, lấy theo từng phần tử, cho một hỗn hợp của hai thành phần bằng nhau. Với kết quả khớp của các thời gian chờ trong @sec:gmm-opening, hãy tìm trung bình và phương sai của thành phần này, và giải thích vì sao việc lấy trung bình các kết quả khớp qua các lần chạy cần cẩn thận.
:::

::: exercise exr:gmm-weights-lagrange {level=2}
Hãy suy ra các trọng số của @eq:gmm-m-step bằng một [[lagrange-multiplier|nhân tử Lagrange]]. Hãy cực đại hóa $\sum_j N_j \log \pi_j$ với ràng buộc $\sum_j \pi_j = 1$, bỏ qua các ràng buộc $\pi_j \ge 0$, rồi kiểm tra rằng chúng được thỏa mãn. Vì sao chứng minh của @thm:gmm-m-step, vốn dùng $\log u \le u - 1$, không cần kiểm tra cấp hai?
:::

::: exercise exr:gmm-fisher {level=3}
Cho $\theta$ chạy trên một tập con mở của $\mathbb{R}^d$ và cho $f(x, z; \theta)$ khả vi theo $\theta$.

1. Hãy chứng minh đẳng thức Fisher: gradient của $\ell$ tại $\theta'$ bằng gradient của $Q(\cdot \mid \theta')$ tại $\theta'$.
2. Hãy suy ra rằng nếu $\theta'$ cực đại hóa $Q(\cdot \mid \theta')$ thì $\theta'$ là một điểm tới hạn của $\ell$.
3. Một bước EM tổng quát hóa thực hiện một bước gradient $\theta_{t+1} = \theta_t + s \nabla_\theta Q(\theta_t \mid \theta_t)$. Bước này là gì khi viết theo $\ell$?
:::

::: exercise exr:gmm-m-step-calculus {level=3}
1. Hãy suy ra @eq:gmm-m-step bằng cách cho gradient của @eq:gmm-q-mixture bằng 0. Hãy dùng $\partial \log\det\Sigma / \partial \Sigma = \Sigma^{-1}$ và viết số hạng vết như một hàm của $P = \Sigma^{-1}$.
2. Cho $S$ nửa xác định dương với các vectơ riêng $U$ và các trị riêng $\lambda_l$, và cho $\varepsilon > 0$. Hãy chứng tỏ rằng $\Sigma_\varepsilon = U \operatorname{diag}(\max(\lambda_l, \varepsilon)) U^{\mathsf T}$ cực tiểu hóa $g(\Sigma) = \log\det\Sigma + \operatorname{tr}(\Sigma^{-1} S)$ trên các $\Sigma$ có mọi trị riêng ít nhất bằng $\varepsilon$. Gợi ý: theo $P = \Sigma^{-1}$, $g$ là một hàm lồi, và ràng buộc là $P \preceq \varepsilon^{-1} I$.
:::

::: exercise exr:gmm-hard-unequal {level=3}
Xét hỗn hợp với $\Sigma_j = \sigma^2 I$ và các trọng số cố định $\pi_1, \dots, \pi_k > 0$, không phải tất cả bằng nhau.

1. Hãy chứng tỏ rằng phần 1 của @thm:gmm-hard-limit vẫn đúng: các trọng số không đóng vai trò gì trong giới hạn $\sigma \to 0$.
2. Với $k = 2$ và một $\sigma$ cố định, hãy chứng tỏ rằng $\gamma_1(x) = \frac12$ trên một siêu phẳng vuông góc với $\mu_2 - \mu_1$. Hãy tìm khoảng cách từ siêu phẳng đó đến trung điểm của hai trung bình, và cho biết nó dịch về phía trung bình nào.
:::

::: exercise exr:gmm-missing-factor {level=3}
Trong bối cảnh của @thm:gmm-missing-normal, hãy viết mật độ của dữ liệu quan sát được dưới dạng $\prod_{i} f(x_i) \prod_{i \in O} f(y_i \mid x_i)$, trong đó $f(x_i)$ là mật độ chuẩn của $x_i$ và $f(y_i \mid x_i)$ là mật độ có điều kiện. Hãy dùng các tham số $\mu_x$, $\sigma_{xx}$, $\alpha = \mu_y - \beta\mu_x$, $\beta$ và $\tau^2$.

1. Hãy chứng tỏ rằng hai tích có các tham số tách biệt, và cực đại hóa từng tích.
2. Hãy suy ra rằng giới hạn của EM trong @thm:gmm-missing-normal là ước lượng hợp lý cực đại.
3. Với Auto MPG, hãy cho $\hat\mu_y$ và hệ số tương quan của mã lực và khối lượng trong ước lượng này.
:::

::: exercise exr:gmm-dlr-rate {level=4 source=dempster1977}
Cho $M$ là ánh xạ EM, $\theta_{t+1} = M(\theta_t)$, với một điểm bất động $\theta^*$ ở phần trong, nơi mọi hàm đều khả vi hai lần. Cho $I_c = -\nabla^2_\theta Q(\theta^* \mid \theta^*)$ và $I_o = -\nabla^2 \ell(\theta^*)$, cả hai đều xác định dương. Hãy chứng tỏ rằng đạo hàm của $M$ tại $\theta^*$ là $J = I - I_c^{-1} I_o$, và các trị riêng của nó nằm trong $[0, 1)$. Hãy giải thích $I_c - I_o$ như lượng thông tin mà các biến ẩn che giấu.
:::

::: exercise exr:gmm-wu {level=4 source=wu1983}
Hãy chứng minh @thm:gmm-wu. Trước hết hãy chứng tỏ rằng ánh xạ của bước M là đóng: nếu $\theta_t \to \bar\theta$ và $\theta_{t+1} \to \tilde\theta$ dọc theo một dãy con, thì $\tilde\theta$ cực đại hóa $Q(\cdot \mid \bar\theta)$. Sau đó hãy dùng @thm:gmm-em-ascent và @exr:gmm-fisher.
:::

::: exercise exr:gmm-bic-faithful {level=2 compute=true}
Hãy khớp các hỗn hợp Gauss với $k = 1, \dots, 5$ cho 221 lần phun được đo của Old Faithful, mỗi lần lấy kết quả tốt nhất trong 20 lần chạy từ `NewRng(1)` của gói `cluster`, với ngưỡng sàn $10^{-6}$. Hãy in ra $\ell_k$ và BIC, cùng các trọng số và các trung bình với $k = 3$ và $k = 4$. Thành phần nào của kết quả khớp với $k = 2$ tách ra khi $k$ tăng lên 3?
:::

::: exercise exr:gmm-waits-bic {level=2 compute=true}
Hãy làm lại @exr:gmm-bic-faithful cho 299 thời gian chờ trên đường thẳng, với $k = 1, \dots, 4$ và quy tắc của @alg:gmm-bic. Giá trị $k$ nào có BIC nhỏ nhất? Hãy in ra các trọng số, trung bình và phương sai của các lần chạy mà quy tắc loại bỏ tại $k = 4$, và giải thích chúng bằng @thm:gmm-unbounded. Sau đó hãy chạy lại EM từ một lần chạy như vậy với ngưỡng sàn $10^{-7}$, và so sánh BIC của nó với BIC nhỏ nhất.
:::

::: exercise exr:gmm-penguins-doubt {level=2 compute=true}
Hãy khớp hỗn hợp với $k = 3$ cho dữ liệu chim cánh cụt đã chuẩn hóa như trong @sec:gmm-hard, lấy kết quả tốt nhất trong 20 lần chạy với `NewRng(1)`. Hãy in ra 8 con chim có độ trách nhiệm lớn nhất dưới 0.9, cùng loài và các độ trách nhiệm của chúng. Sau đó hãy chạy k-means với $k = 3$ như trong Chương 7 và in ra chỉ số Rand hiệu chỉnh của hai cách phân cụm.
:::

::: exercise exr:gmm-auto-rate {level=3 compute=true}
Với Auto MPG, trong đó $x$ là khối lượng và $y$ là mã lực, hãy lập các ma trận $A$ và $C$ trong chứng minh của @thm:gmm-missing-normal. Hãy in ra $J = A^{-1} C$ và các trị riêng của nó, và so sánh chúng với $m / n$. Hãy chạy @alg:gmm-em-missing từ cách điền khuyết bằng trung bình và in ra sai số của $\beta$ sau mỗi bước cùng các tỉ số của các sai số liên tiếp.
:::

::: exercise exr:gmm-lean-log {level=2 lean=true}
Trong Lean với Mathlib, hãy chứng minh $\log x \le x - 1$ với $x > 0$, bất đẳng thức đứng sau bất đẳng thức Gibbs và bước M. Mathlib có nó dưới tên `Real.log_le_sub_one_of_pos`. Hãy cho thêm một chứng minh từ $y + 1 \le e^y$, tức là `Real.add_one_le_exp`, tại $y = \log x$.

```lean
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith

theorem gmm_log_le_sub_one (x : ℝ) (hx : 0 < x) : Real.log x ≤ x - 1 := by
  sorry
```
:::

::: lean exr:gmm-lean-log
:::

## Cùng trao đổi

- BIC chọn bốn thành phần cho Old Faithful. Bạn có báo cáo với một nhà địa chất rằng có bốn kiểu phun không?
- Hàm hợp lý của một hỗn hợp Gauss không bị chặn, vậy mà EM vẫn cho các kết quả khớp có ý nghĩa. Lỗi nằm ở nguyên lý hợp lý cực đại, hay ở mô hình của dữ liệu đã làm tròn?
- Một cuộc khảo sát bị thiếu 30 phần trăm câu trả lời cho một câu hỏi. Khi nào bạn sẽ tin ước lượng EM?
