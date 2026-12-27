---
title: "Khi định lý không còn đúng"
source: content/P7-mathematical-statistics/11-bernstein-von-mises/08-brvm-failures.md
source_hash: "09060e67"
translator: agent
reviewed_by: ""
---

Để dùng @thm:brvm-main, ta cần một mô hình trơn, một điểm trong và một số chiều hữu hạn cố định.

## Một mật độ có bước nhảy

::: proposition prop:brvm-uniform (Đầu mút của một phân phối đều) {lean="none: không có trong Mathlib"}
Cho $P_\theta$ là phân phối đều trên $(0, \theta)$, $\Theta = (0, \infty)$, và giả sử ở gần $\theta_0$, tiên nghiệm có một mật độ liên tục tại $\theta_0$ với $\pi(\theta_0) > 0$. Đặt $M_n = \max(X_1, \ldots, X_n)$, và gọi $\mathcal{E}_0$ là phân phối mũ với kỳ vọng $\theta_0$. Khi $\theta$ có phân phối $\Pi_n$, khoảng cách $d_{TV}$ giữa phân phối của $t = n (\theta - M_n)$ và $\mathcal{E}_0$ tiến tới $0$ với xác suất $1$ dưới $P_{\theta_0}$.
:::

::: proof
Hàm hợp lý là $L_n(\theta) = \theta^{-n}$ với $\theta > M_n$ và bằng $0$ với $\theta < M_n$. Vì $P(M_n \le \theta_0 - \varepsilon) = (1 - \frac{\varepsilon}{\theta_0})^n$ với $0 < \varepsilon < \theta_0$, ta có $M_n \to \theta_0$ với xác suất $1$ (@thm:borel-cantelli-first). Cố định dữ liệu như vậy sao cho $M_n < \theta_0$ với mọi $n$. Chọn $\varrho > 0$ sao cho $\pi(\theta) \le 2 \pi(\theta_0)$ khi $\lvert \theta - \theta_0 \rvert \le \varrho$, và lấy $n$ đủ lớn để $M_n > \theta_0 - \varrho$.

*Ở gần $M_n$.* Với $M_n < \theta < M_n + \varrho$, mật độ của $t$ tỉ lệ với
$$ w_n(t) = \frac{\pi(M_n + t/n)}{\pi(\theta_0)} \Big( 1 + \frac{t}{n M_n} \Big)^{-n} , \qquad 0 < t < n \varrho , $$
và ta đặt $w_n(t) = 0$ với $t \ge n \varrho$. Khi đó $w_n(t) \to v(t) = e^{-t/\theta_0}$. Với $x \ge 0$, các số $(1 + \frac xn)^n$ tăng theo $n$, và $M_n < \theta_0$. Vậy $w_n(t) \le 2 (1 + \frac{t}{2 \theta_0})^{-2}$ với $n \ge 2$, và hàm này có tích phân hữu hạn. Theo định lý hội tụ trội, $\int_0^\infty \lvert w_n - v \rvert \, dt \to 0$, và $W_n = \int_0^\infty w_n \, dt \to \theta_0$. Theo @eq:brvm-weights, phân phối hậu nghiệm của $t$, thu hẹp trên $\theta < M_n + \varrho$ và chuẩn hóa, có khoảng cách đến $\mathcal{E}_0$ tiến tới $0$.

*Ở xa $M_n$.* Theo cùng đơn vị đó, phần còn lại của tích phân của hàm hợp lý là
$$ r_n = \frac{n}{\pi(\theta_0)} \int_{\{\theta \ge M_n + \varrho\}} \Big( \frac{M_n}{\theta} \Big)^n \pi(d\theta) \le \frac{n}{\pi(\theta_0)} \Big( \frac{\theta_0}{\theta_0 + \varrho} \Big)^n \to 0 . $$
Vậy $\Pi_n \{ \theta \ge M_n + \varrho \} = \frac{r_n}{W_n + r_n} \to 0$. Theo @eq:brvm-condition, việc thu hẹp làm phân phối hậu nghiệm thay đổi một khoảng cách đúng bằng xác suất này.
:::

Độ rộng là $\frac1n$, và giới hạn không phải là phân phối chuẩn (@fig:brvm-uniform). Vì ta cũng có $n (\theta_0 - M_n) \Rightarrow \mathcal{E}_0$, khoảng từ $M_n$ đến phân vị $(1 - \alpha)$ của $\theta$ chứa $\theta_0$ với xác suất tiến tới $1 - \alpha$.

::: example ex:brvm-uniform-ten (Mười giá trị với giá trị lớn nhất $0.9$)
Lấy mật độ tiên nghiệm $\frac1\theta$. Mật độ này không có tích phân hữu hạn, nhưng phân phối hậu nghiệm là một phân phối xác suất: $\Pi_n \{ \theta > x \} = (M_n/x)^n$ với $x \ge M_n$. Ở đây $\Pi_n \{ \theta > 1 \} = 0.9^{10} = 0.3487$, còn phân phối mũ với kỳ vọng $0.9$ cho $e^{-1/0.9} = 0.3292$. Khoảng có khối lượng hậu nghiệm $0.95$ là $(0.9, 1.214)$, và theo phân phối mũ là $(0.9, 1.170)$.
:::

::: figure fig:brvm-uniform {fig=p7-brvm-uniform width=0.98 panels=2}
Mật độ hậu nghiệm của $t = n (\theta - M_n)$ với $M_n = 0.9$: với mật độ tiên nghiệm $\frac1\theta$ (nét liền) và với một tiên nghiệm gamma có kỳ vọng $2$ và phương sai $0.2$ (nét chấm). Mật độ mũ với kỳ vọng $0.9$ được vẽ bằng nét đứt. (a) $n = 10$. (b) $n = 100$.
:::

## Biên, và nhiều tham số hơn

*Một điểm biên.* Cho $P_\theta = N(\theta, 1)$ với $\Theta = [0, \infty)$ và $\theta_0 = 0$. Với $n$ lớn, phân phối của $\sqrt n \, \theta$ gần với $N(\sqrt n \, \bar X, 1)$ thu hẹp trên $[0, \infty)$. Khoảng giữa hai phân vị không bao giờ chứa $0$, nên xác suất phủ của nó tại giá trị đúng là $0$ (@exr:brvm-boundary).

*Vô hạn tham số.* Khi đó các tập có khối lượng hậu nghiệm $1 - \alpha$ không nhất thiết là tập tin cậy. Ta phát biểu hai kết quả mà không chứng minh.

- Dennis Cox nghiên cứu một hàm chưa biết với một tiên nghiệm chuẩn. Với xác suất tiên nghiệm $1$, xác suất phủ của nhiều miền như vậy nhỏ hơn mọi $\varepsilon > 0$ cho trước vô hạn lần khi $n \to \infty$ [@cox1993].
- David Freedman nghiên cứu $X_i = \theta_i + n^{-1/2} e_i$ với $i \ge 1$, trong đó các $e_i$ và $\theta_i$ độc lập và có phân phối chuẩn, và phương sai của $\theta_i$ giảm như $i^{-\alpha}$ với $\alpha > 1$. Lấy hầu như bất kỳ giá trị đúng nào từ tiên nghiệm. Với $n$ lớn, bình phương khoảng cách giữa giá trị đúng và kỳ vọng hậu nghiệm có phương sai dưới giá trị đúng cố định nhỏ hơn phương sai dưới hậu nghiệm. Ngoài ra, dọc theo một dãy các giá trị $n$, hiệu của hai tâm, tính theo đơn vị độ lệch chuẩn, tiến ra vô hạn [@freedman1999]. Một trường hợp đơn giản hơn là @exr:brvm-sequence.

*Số chiều tăng.* Cho $k$ tăng theo $n$. Anya Katsevich đã chỉ ra rằng, sai khác một hệ số phụ thuộc vào mô hình, $n \gg k^2$ là đủ để định lý đúng trong các mô hình tuyến tính tổng quát và cho dữ liệu có phân phối đa thức [@katsevich2024]. Một bài báo thứ hai nghiên cứu phân phối chuẩn của phương pháp Laplace, và ở đó $n \gg k^2$ nói chung là cần thiết (phiên bản tháng 11 năm 2026, [@katsevich2023]).

::: check chk:brvm-failures
1. Họ phân phối đều vi phạm điều kiện nào của @thm:brvm-main?
2. Trong @ex:brvm-uniform-ten, cho $n = 20$ và $M_n = 0.9$. Tìm xác suất hậu nghiệm chính xác của $\theta > 1$.
:::
