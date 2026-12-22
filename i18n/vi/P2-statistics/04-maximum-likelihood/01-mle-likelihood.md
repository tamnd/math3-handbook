---
title: Hàm hợp lý
source: content/P2-statistics/04-maximum-likelihood/01-mle-likelihood.md
source_hash: "e2718afa"
translator: agent
reviewed_by: ""
---

Một [[statistical-model|mô hình thống kê]] cho một phân phối $P_\theta$ của dữ liệu, ứng với mỗi giá trị của tham số $\theta \in \Theta$ (@def:pest-model). Trước khi thấy dữ liệu, ta cố định $\theta$ và hỏi mỗi kết quả có xác suất bao nhiêu. Sau khi thấy dữ liệu, vai trò đổi chỗ: kết quả $x$ đã cố định, và $\theta$ là ẩn số. Hàm hợp lý là cùng công thức đó, đọc theo chiều ngược lại.

## Định nghĩa

::: definition def:mle-likelihood (Hàm hợp lý)
Cho $\{f(\cdot\,; \theta) : \theta \in \Theta\}$ là một mô hình cho bởi các hàm khối xác suất hoặc các hàm mật độ, và cho $x$ là dữ liệu quan sát được. **Hàm hợp lý** của $\theta$ là hàm
$$ L(\theta) = L(\theta; x) = f(x; \theta) , \qquad \theta \in \Theta . $$
Với một mẫu $x = (x_1, \dots, x_n)$ gồm các [[iid-sample|quan sát độc lập]] với hàm khối xác suất hoặc hàm mật độ chung $f(\cdot\,; \theta)$, hàm hợp lý là tích
$$ L_n(\theta) = \prod_{i=1}^n f(x_i; \theta) . $$
Tại những nơi $L_n(\theta) > 0$, **hàm log hợp lý** là $\ell_n(\theta) = \ln L_n(\theta) = \sum_{i=1}^n \ln f(x_i; \theta)$, và ta đặt $\ell_n(\theta) = -\infty$ tại những nơi $L_n(\theta) = 0$.
:::

::: lean def:mle-likelihood
:::

Tích đến từ tính độc lập: hàm khối xác suất hay hàm mật độ đồng thời của một mẫu i.i.d. là tích của các hàm biên (@def:desc-iid-sample). Lôgarit biến tích thành tổng, dễ lấy đạo hàm hơn và dễ nghiên cứu bằng các luật số lớn hơn. Lôgarit là hàm tăng, nên $L_n$ và $\ell_n$ đạt cực đại tại cùng những điểm.

::: example ex:mle-seeds
Trong bài toán mở đầu, $X$ có phân phối $\operatorname{Bin}(20, p)$ và $x = 7$. Hàm hợp lý là $L(p) = \binom{20}{7} p^7 (1-p)^{13}$ trên $[0, 1]$, và hàm log hợp lý trên $(0, 1)$ là
$$ \ell(p) = \ln \binom{20}{7} + 7 \ln p + 13 \ln(1 - p) . $$
Giả sử Minh đã ghi lại từng hạt thay vì chỉ số đếm, như 20 quan sát Bernoulli $x_i \in \{0, 1\}$ với $\sum x_i = 7$. Khi đó $L_{20}(p) = \prod_i p^{x_i} (1-p)^{1-x_i} = p^7 (1-p)^{13}$. Hai hàm hợp lý khác nhau một nhân tử $\binom{20}{7}$, không phụ thuộc vào $p$.
:::

Ví dụ vừa rồi cho thấy một quy tắc chung. Một nhân tử không phụ thuộc vào $\theta$ không mang thông tin nào về $\theta$. Hai hàm hợp lý khác nhau một nhân tử như vậy dẫn tới cùng những kết luận, nên ta thường bỏ hằng số và viết $L(p) \propto p^7 (1-p)^{13}$. Điều có ý nghĩa là tỉ số $\frac{L(\theta_1)}{L(\theta_2)}$. Nó cho biết dữ liệu quan sát được có xác suất cao gấp bao nhiêu lần dưới $\theta_1$ so với dưới $\theta_2$. Trong ví dụ hạt giống, $\frac{L(0.35)}{L(0.5)} = 0.7^7 \cdot 1.3^{13} \approx 2.5$.

## Dữ liệu liên tục

Với một hàm mật độ, $f(x; \theta)$ không phải là một xác suất. Một dụng cụ đo chỉ ghi một giá trị tới một độ chính xác $\delta$ nào đó, nên biến cố quan sát được là $X$ nằm trong một khoảng nhỏ quanh $x$. Xác suất của nó xấp xỉ $f(x; \theta) \, \delta$ khi $f$ liên tục tại $x$. Nhân tử $\delta$ không phụ thuộc vào $\theta$, nên tỉ số của các xác suất này là tỉ số của các hàm mật độ. Đó là lý do hàm mật độ đóng vai trò của hàm khối xác suất trong định nghĩa.

::: example ex:mle-exponential-likelihood
Lan đo thời gian giữa năm cuộc gọi tới một bàn hỗ trợ, tính bằng phút: 1.2, 0.4, 2.3, 0.9 và 1.7. Trong mô hình mũ với cường độ $\lambda > 0$ (@def:exponential-law), hàm mật độ là $\lambda e^{-\lambda t}$ với $t \ge 0$. Tổng các thời gian là $6.5$, nên
$$ L_5(\lambda) = \prod_{i=1}^5 \lambda e^{-\lambda t_i} = \lambda^5 e^{-6.5 \lambda} , \qquad \ell_5(\lambda) = 5 \ln \lambda - 6.5 \lambda . $$
Hàm hợp lý chỉ phụ thuộc vào dữ liệu qua số 5 và tổng 6.5.
:::

Việc hàm hợp lý chỉ phụ thuộc vào dữ liệu qua một vài con số không phải là tình cờ. Theo định lý phân tích nhân tử (@thm:pest-factorization), một thống kê $T$ là [[sufficient-statistic|đủ]] đúng khi $f(x; \theta) = g(T(x); \theta) \, h(x)$. Vậy hàm hợp lý, sai khác nhân tử hằng $h(x)$, là một hàm của thống kê đủ. Mọi phương pháp chỉ dùng hàm hợp lý đều chỉ dùng thống kê đủ.

## Nhiều dữ liệu hơn, hàm hợp lý nhọn hơn

@fig:mle-likelihood-n biểu diễn các hàm hợp lý nhị thức với cùng tỉ lệ thành công $0.3$ và ba cỡ mẫu. Mỗi đường cong được chia cho giá trị lớn nhất của nó, nên mỗi đường đạt đỉnh 1 tại $p = 0.3$. Với 3 lần thành công trong 10 lần thử, giá trị $p = 0.5$ có hàm hợp lý tương đối $\big(\frac{0.5}{0.3}\big)^3 \big(\frac{0.5}{0.7}\big)^7 \approx 0.44$, và nó là một giá trị khả dĩ. Với 12 trong 40, tỉ số là lũy thừa bậc bốn, $0.44^4 \approx 0.037$. Với 48 trong 160, nó khoảng $2 \cdot 10^{-6}$. Hàm log hợp lý là tổng của $n$ số hạng, nên độ cong của nó tại cực đại tăng như $n$, và độ rộng của đường cong co lại như $\frac{1}{\sqrt n}$. @sec:mle-information đo độ cong này, và @sec:mle-asymptotic biến nó thành một sai số chuẩn.

::: figure fig:mle-likelihood-n {fig=p2-mle-likelihood-n width=1}
Các hàm hợp lý nhị thức với 30% thành công trong $n = 10$, 40 và 160 lần thử, mỗi hàm được chia cho giá trị lớn nhất của nó. Đường cong hẹp đi khoảng một nửa mỗi khi $n$ tăng bốn lần.
:::

::: pitfall pit:mle-not-probability (Hàm hợp lý không phải là một hàm mật độ của $\theta$)
Hàm hợp lý là một hàm của $\theta$, nhưng nó không phải là một phân phối xác suất trên $\Theta$. Tích phân của nó không nhất thiết bằng 1. Với 7 lần thành công trong 20 lần thử, $\int_0^1 \binom{20}{7} p^7 (1-p)^{13} \, dp = \frac{1}{21}$, theo tích phân beta. Một phép đổi tham số làm rõ sự khác biệt. Nếu ta viết mô hình theo $q = p^2$ thì hàm hợp lý tại mỗi điểm $q$ là hàm hợp lý tại $p = \sqrt q$. Một hàm mật độ của $p$ sẽ nhận thêm nhân tử $\frac{dp}{dq} = \frac{1}{2\sqrt q}$, còn hàm hợp lý thì không. Những phát biểu như “$\theta$ nằm trong khoảng này với xác suất 0.95” cần hoặc phép lấy mẫu lặp lại của Chương 5, hoặc một phân phối tiên nghiệm, như trong Chương 7.
:::

::: check chk:mle-likelihood
1. Kenji đếm được 2, 0, 3 và 1 ô tô trong bốn phút, trong một mô hình Poisson với trung bình $\lambda$. Viết $L_4(\lambda)$ và bỏ các nhân tử không phụ thuộc vào $\lambda$.
2. Với phân phối đều trên $(0, \theta)$ và dữ liệu 2 và 5, tìm $L_2(3)$ và $L_2(6)$.
3. Trong ví dụ hạt giống, giá trị nào có khả năng hơn, $p = 0.2$ hay $p = 0.5$? Tính tỉ số của các hàm hợp lý.
:::
