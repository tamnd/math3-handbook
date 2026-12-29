---
title: "Khoảng tin cậy từ định lý giới hạn trung tâm"
source: content/C13-monte-carlo-methods/01-monte-carlo-integration/03-mcin-clt.md
source_hash: "4951edf0"
translator: agent
reviewed_by: ""
---

Một ước lượng không có thanh sai số thì ít có ích. Định lý giới hạn trung tâm cho thanh sai số, nhưng nó chứa $\sigma$ chưa biết. Ta thay $\sigma$ bằng ước lượng của nó và chứng minh rằng độ phủ vẫn tiến tới giá trị danh nghĩa. Sau đó ta chặn sai số của độ phủ với một $n$ hữu hạn.

Trong cả mục này, $Y_i = f(X_i)$, phương sai mẫu là $s_n^2 = \frac{1}{n-1} \sum_{i \le n} (Y_i - \hat{\theta}_n)^2$ với $n \ge 2$, và $\Phi$ là hàm phân phối của một biến chuẩn tắc $Z$. Với $0 < a < 1$, đặt $z = \Phi^{-1}(1 - a/2)$, để $\mathbb{P}(\lvert Z \rvert \le z) = 1 - a$. Với $a = 0.05$, $z = 1.959964$.

## Phần tư hình tròn với một thanh sai số

Lấy lần chạy của @sec:mcin-opening với $n = 10^4$. Nó cho $\hat{\theta}_n = 0.786000$ và $s_n = 0.410147$, nên sai số chuẩn là $s_n/\sqrt{n} = 0.004101$. Khoảng

$$ \hat{\theta}_n \pm 1.96 \, \frac{s_n}{\sqrt{n}} = [0.777961, \ 0.794039] $$

chứa diện tích đúng $p = 0.785398$. Định lý tiếp theo nói khoảng này có [[confidence-interval|độ phủ]] $0.95$ theo nghĩa nào.

::: theorem thm:mcin-clt-interval (Khoảng từ định lý giới hạn trung tâm) {lean="none: Mathlib has the central limit theorem as ProbabilityTheory.tendstoInDistribution_inv_sqrt_mul_sum, but not this interval"}
Cho $\pi(f^2) < \infty$ và $\sigma^2 = \operatorname{Var}_\pi f > 0$. Khi đó, khi $n \to \infty$:

1. $s_n^2 \to \sigma^2$ hầu chắc chắn;
2. $T_n = \sqrt{n} (\hat{\theta}_n - \theta)/s_n$, với $T_n = 0$ khi $s_n = 0$, [[convergence-in-distribution|hội tụ theo phân phối]] tới $Z$;
3. với mỗi $a \in (0, 1)$, $\mathbb{P}\big( \theta \in [\hat{\theta}_n - z s_n/\sqrt{n}, \ \hat{\theta}_n + z s_n/\sqrt{n}] \big) \to 1 - a$.
:::

::: proof
1. Khai triển bình phương: $\sum_{i \le n} (Y_i - \hat{\theta}_n)^2 = \sum_{i \le n} Y_i^2 - n \hat{\theta}_n^2$. Vậy

   $$ s_n^2 = \frac{n}{n-1} \Big( \frac{1}{n} \sum_{i \le n} Y_i^2 - \hat{\theta}_n^2 \Big) . $$

   Các $Y_i^2$ độc lập, có cùng một phân phối, và $\mathbb{E} Y_1^2 = \pi(f^2) < \infty$. Theo luật mạnh số lớn (@prop:slaw-iid-truncation), $\frac{1}{n} \sum Y_i^2 \to \pi(f^2)$ hầu chắc chắn. Theo @prop:mcin-consistency, $\hat{\theta}_n \to \theta$ hầu chắc chắn. Ngoài ra $n/(n-1) \to 1$. Vậy $s_n^2 \to \pi(f^2) - \theta^2 = \sigma^2$ [[almost-sure-convergence|hầu chắc chắn]].
2. Đặt $G_n = \sqrt{n}(\hat{\theta}_n - \theta)/\sigma$ và $R_n = s_n/\sigma$. Theo định lý giới hạn trung tâm (@thm:chf-clt), $G_n \Rightarrow Z$. Theo phần 1, $R_n \to 1$ hầu chắc chắn, nên cũng hội tụ theo xác suất. Bổ đề Slutsky (@thm:wconv-slutsky) cho $(G_n, R_n) \Rightarrow (Z, 1)$ trong $\mathbb{R}^2$. Cố định $x \in \mathbb{R}$ và đặt $B_x = \{(g, r) : r > 0, \ g \le x r\}$. Biên của nó nằm trong $\{r = 0\} \cup \{g = x r\}$, và phân phối của $(Z, 1)$ gán cho tập này khối lượng $\mathbb{P}(Z = x) = 0$. Vậy $B_x$ là một tập liên tục, và định lý portmanteau (@thm:wconv-portmanteau, dạng 5) cho $\mathbb{P}((G_n, R_n) \in B_x) \to \mathbb{P}(Z \le x)$. Mà $(G_n, R_n) \in B_x$ nghĩa là $s_n > 0$ và $T_n \le x$. Vì $\mathbb{P}(s_n = 0) \to 0$ theo phần 1, nên $\mathbb{P}(T_n \le x) \to \Phi(x)$ với mỗi $x$.
3. Khoảng chứa $\theta$ đúng khi $\lvert \sqrt{n}(\hat{\theta}_n - \theta) \rvert \le z s_n$, tức là khi $(G_n, R_n)$ nằm trong tập đóng $C = \{(g, r) : \lvert g \rvert \le z r\}$. Biên của $C$ nằm trong $\{\lvert g \rvert = z r\}$, tập này có khối lượng $\mathbb{P}(\lvert Z \rvert = z) = 0$ dưới phân phối của $(Z, 1)$. Theo định lý portmanteau, $\mathbb{P}((G_n, R_n) \in C) \to \mathbb{P}(\lvert Z \rvert \le z) = 1 - a$.
:::

Phần 3 không chia cho $s_n$, nên ở đó biến cố $s_n = 0$ không cần xử lý riêng. Với phần tư hình tròn, $s_n = 0$ xảy ra khi mọi điểm đều trúng hoặc mọi điểm đều trượt. Biến cố này có xác suất $p^n + (1 - p)^n$, và xác suất đó tiến tới 0.

## Độ phủ ổn định nhanh đến mức nào

Định lý là một giới hạn. Nó không nói gì về $n = 100$. Định lý Berry và Esseen cho một chặn với mỗi $n$, nhưng cho khoảng dùng $\sigma$ đúng.

::: proposition prop:mcin-berry-esseen (Sai số của độ phủ khi biết phương sai) {lean="none: the Berry-Esseen theorem is not in Mathlib"}
Cho $\sigma > 0$ và $\rho = \pi(\lvert f - \theta \rvert^3) < \infty$. Khi đó với mọi $z > 0$ và $n \ge 1$,

$$ \Big\lvert \mathbb{P}\Big( \lvert \hat{\theta}_n - \theta \rvert \le z \frac{\sigma}{\sqrt{n}} \Big) - (2\Phi(z) - 1) \Big\rvert \le \frac{6 \rho}{\sigma^3 \sqrt{n}} . $$ {#eq:mcin-berry-esseen}
:::

::: proof
Các $Y_i$ độc lập, có cùng một phân phối, kỳ vọng $\theta$, phương sai $\sigma^2 > 0$, và $\mathbb{E} \lvert Y_1 - \theta \rvert^3 = \rho < \infty$. Gọi $F_n$ là hàm phân phối của $G_n = \sqrt{n}(\hat{\theta}_n - \theta)/\sigma$, và đặt $\delta_n = 3\rho/(\sigma^3 \sqrt{n})$. Định lý Berry-Esseen (@thm:lind-berry-esseen) cho $\lvert F_n(x) - \Phi(x) \rvert \le \delta_n$ với mọi $x$.

Biến cố trong @eq:mcin-berry-esseen là $\{-z \le G_n \le z\}$, nên xác suất của nó là $F_n(z) - \mathbb{P}(G_n < -z)$. Với đuôi trái, $\mathbb{P}(G_n < -z) = \lim_{x \uparrow -z} F_n(x)$. Mỗi $F_n(x)$ cách $\Phi(x)$ không quá $\delta_n$, và $\Phi$ liên tục, nên $\lvert \mathbb{P}(G_n < -z) - \Phi(-z) \rvert \le \delta_n$. Gộp hai đuôi lại, ta được

$$ \big\lvert \mathbb{P}(\lvert G_n \rvert \le z) - (\Phi(z) - \Phi(-z)) \big\rvert \le 2 \delta_n . $$

Cuối cùng $\Phi(z) - \Phi(-z) = 2\Phi(z) - 1$, và $2\delta_n = 6\rho/(\sigma^3 \sqrt{n})$.
:::

Với $f(u) = e^u$ trên $[0, 1]$, chương trình tìm được $\sigma^2 = 0.242036$ và $\rho = 0.158480$, nên $6\rho/\sigma^3 = 7.99$. Chặn bằng $0.080$ tại $n = 10^4$, và nó chỉ xuống tới $0.01$ tại $n = 637\,696$. Với phần tư hình tròn, $\rho = p(1 - p)^3 + (1 - p)p^3 = 0.111731$ và $6\rho/\sigma^3 = 9.69$. Các chặn này an toàn nhưng bi quan. P1 phát biểu định lý với hằng số $0.4748$ thay cho 3 (@prop:berry-esseen), và điều đó làm chặn nhỏ đi hơn 6 lần.

Khi $f$ có đuôi nhẹ, độ phủ thật của khoảng dùng $s_n$ gần $0.95$ hơn mức mà chặn gợi ý. Chương trình chạy 10000 khoảng cho mỗi $n$, với các hạt giống $(77, r)$. Mỗi độ phủ dưới đây có sai số chuẩn khoảng $\sqrt{0.95 \cdot 0.05/10^4} = 0.0022$.

| $f(U)$ | $n = 10$ | $n = 10^2$ | $n = 10^3$ | $n = 10^4$ |
| --- | --- | --- | --- | --- |
| $e^U$ | $0.910$ | $0.945$ | $0.952$ | $0.952$ |
| $U^{-0.45}$ | $0.735$ | $0.861$ | $0.915$ | $0.939$ |

Hàm dưới dấu tích phân thứ hai có $\pi(f^2) = \int_0^1 u^{-0.9} \, du = 10$, nên @thm:mcin-clt-interval áp dụng được. Nhưng $\pi(f^3) = \int_0^1 u^{-1.35} \, du = \infty$, nên @prop:mcin-berry-esseen không áp dụng được, và độ phủ ổn định chậm. @fig:mcin-clt-coverage vẽ cùng phép so sánh này.

::: figure fig:mcin-clt-coverage {fig=c13-mcin-clt-coverage width=0.85}
Độ phủ của khoảng $\hat{\theta}_n \pm 1.96 s_n/\sqrt{n}$ theo $n$, trên thang lôgarit cho $n$, ước lượng từ 4000 lần chạy có hạt giống cho mỗi điểm. Hàm dưới dấu tích phân $e^U$ có đuôi nhẹ, và độ phủ của nó gần $0.95$ từ $n = 30$ trở đi. Hàm dưới dấu tích phân $U^{-0.45}$ có phương sai hữu hạn nhưng mômen bậc ba vô hạn, và độ phủ của nó vẫn dưới $0.95$ tại $n = 10^4$. Đường nét đứt là $0.95$.
:::

::: pitfall pit:mcin-coverage-one-run (Độ phủ là một tính chất của phương pháp)
“Khoảng có độ phủ $0.95$” là một phát biểu về nhiều lần chạy. Sau một lần chạy, khoảng $[0.777961, 0.794039]$ hoặc chứa $p$ hoặc không. Số $0.95$ là tỉ lệ các lần chạy mà phương pháp thành công.
:::

::: check chk:mcin-clt

1. Một lần chạy với $n = 400$ cho $\hat{\theta}_n = 2.31$ và $s_n = 1.2$. Hãy cho khoảng 95%.
2. Vì sao chứng minh phần 3 dùng tập $C$ mà không dùng biến $T_n$?
3. Với phần tư hình tròn, $n$ nào làm chặn của @prop:mcin-berry-esseen không quá $0.01$?
:::
