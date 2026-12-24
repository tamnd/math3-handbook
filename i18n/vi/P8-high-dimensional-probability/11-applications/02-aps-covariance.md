---
title: "Ma trận hiệp phương sai của một vectơ dưới Gauss"
source: content/P8-high-dimensional-probability/11-applications/02-aps-covariance.md
source_hash: "f97af941"
translator: agent
reviewed_by: ""
---

Ta so sánh đuôi của mỗi hình chiếu của $X$ với chính độ lớn của hình chiếu đó. Giả sử với một số $K \ge 1$, ta có
$$ \big\lVert \langle X, x \rangle \big\rVert_{\psi_2} \le K \, \big( \mathbb{E} \langle X, x \rangle^2 \big)^{1/2} \qquad \text{với mọi } x \in \mathbb{R}^n . $$ {#eq:aps-relative}
Điều kiện này không thay đổi nếu ta thay $X$ bằng $BX$ với một ma trận $B$. Một vectơ Gauss có kỳ vọng $0$ có $K = \sqrt{8/3}$ với mọi $\Sigma$. Nếu $X$ đẳng hướng thì @eq:aps-relative có nghĩa là $\lVert X \rVert_{\psi_2} \le K$. Theo @prop:sgv-norm, không thể có số $K < 1$ nào với $X \ne 0$.

::: theorem thm:aps-covariance (Ma trận hiệp phương sai của một vectơ dưới Gauss) {lean="none: không có trong Mathlib"}
Cho $X$ thỏa mãn @eq:aps-relative, và cho $\Sigma_N$ là ma trận @eq:aps-sample. Với mỗi $t \ge 0$, với xác suất ít nhất là $1 - 2e^{-t^2}$, ta có
$$ \lVert \Sigma_N - \Sigma \rVert \le 8 K^2 \max\big( \sqrt a, a \big) \, \lVert \Sigma \rVert , \qquad a = \frac{n \log 9 + t^2}{N} . $$ {#eq:aps-covariance-tail}
Có một hằng số $C$ thỏa mãn
$$ \mathbb{E} \lVert \Sigma_N - \Sigma \rVert \le C K^2 \Big( \sqrt{\frac nN} + \frac nN \Big) \lVert \Sigma \rVert . $$ {#eq:aps-covariance}
:::

::: proof
Nếu $\Sigma = 0$ thì $X = 0$ hầu chắc chắn, và không có gì cần chứng minh. Giả sử $\Sigma \ne 0$, và cho $E$ là ảnh của $\Sigma$, có số chiều $k \le n$.

*Bước 1: một vectơ đẳng hướng.* Với $x$ trong một cơ sở của $E^\perp$, ta có $\mathbb{E} \langle X, x \rangle^2 = \langle \Sigma x, x \rangle = 0$. Vậy $X \in E$ hầu chắc chắn. Trên $E$, ma trận $\Sigma$ chỉ có các giá trị riêng dương (@thm:spectral-real). Đặt $Z = \Sigma^{-1/2} X$ và $Z_i = \Sigma^{-1/2} X_i$ trong $E$, và $S_N = \frac1N \sum_i Z_i Z_i^{\mathsf T}$. Khi đó $\mathbb{E} \langle Z, x \rangle^2 = 1$ và $\lVert \langle Z, x \rangle \rVert_{\psi_2} \le K$ với các vectơ đơn vị $x \in E$. Vì $\Sigma_N - \Sigma = \Sigma^{1/2} (S_N - I) \Sigma^{1/2}$ trên $E$, ta có
$$ \lVert \Sigma_N - \Sigma \rVert \le \lVert \Sigma \rVert \, \lVert S_N - I \rVert . $$ {#eq:aps-reduction}

*Bước 2: một hướng.* Cố định một vectơ đơn vị $x \in E$. Các biến $\langle Z_i, x \rangle^2$ có chuẩn $\psi_1$ không vượt quá $K^2$ (@lem:sgv-product) và có kỳ vọng $1$. Các biến đã quy tâm có chuẩn $\psi_1$ không vượt quá $2K^2$ (@sec:sgv-psi1). Theo @eq:sgv-bernstein-weights với các trọng số $\frac1N$, ta có
$$ \mathbb{P}\big( \lvert \langle (S_N - I) x, x \rangle \rvert \ge u \big) \le 2 \exp\Big( - N \min\Big( \frac{u^2}{16 K^4} , \frac{u}{4 K^2} \Big) \Big) . $$
Với $u = 4K^2 \max(\sqrt a, a)$, cả hai số trong giá trị nhỏ nhất này đều không nhỏ hơn $a$, nên cận không vượt quá $2e^{-Na}$.

*Bước 3: mọi hướng.* Cho $\mathcal{N}$ là một $\frac14$-lưới của mặt cầu đơn vị của $E$ có nhiều nhất $9^k \le 9^n$ điểm (@prop:rmn-volume). Theo @eq:rmn-net-symmetric, ta có $\lVert S_N - I \rVert \le 2 \max_{x \in \mathcal{N}} \lvert \langle (S_N - I) x, x \rangle \rvert$. Cận hợp cho
$$ \mathbb{P}\big( \lVert S_N - I \rVert \ge 2u \big) \le 9^n \cdot 2 e^{-Na} = 2 e^{-t^2} , $$
và cùng với @eq:aps-reduction, đây là @eq:aps-covariance-tail.

*Bước 4: kỳ vọng.* Vì $\max(\sqrt a, a) \le \sqrt a + a$, biến $Y = \lVert S_N - I \rVert / (8K^2)$ thỏa mãn $\mathbb{P}(Y > f(t)) \le 2e^{-t^2}$ với
$$ f(t) = \sqrt{\frac{n \log 9}{N}} + \frac{t}{\sqrt N} + \frac{n \log 9 + t^2}{N} . $$
Vậy $\mathbb{E} Y \le f(0) + \int_0^\infty 2e^{-t^2} f'(t) \, dt = f(0) + \sqrt{\frac{\pi}{N}} + \frac2N$. Vế phải không vượt quá $3.26 \sqrt{n/N} + 4.2 \, n/N$, và $C = 34$ là đủ.
:::

Với một độ chính xác cố định $\eta \le 1$, một mẫu có cỡ $K^4 n / \eta^2$ là đủ. Một vectơ Gauss cần đến cỡ này theo $n$ và $\eta$.

::: proposition prop:aps-covariance-lower (Cỡ mẫu này là đúng) {lean="none: không có trong Mathlib"}
Cho $X$ là một vectơ Gauss chuẩn tắc trong $\mathbb{R}^n$. Có một hằng số tuyệt đối $c > 0$ sao cho với mọi $n \ge 1$ và $N \ge 1$
$$ \mathbb{E} \lVert \Sigma_N - I \rVert \ge c \, \Big( \sqrt{\frac nN} + \frac nN \Big) . $$ {#eq:aps-covariance-lower}
:::

Chứng minh là @exr:aps-lower. Với các ma trận $\Sigma$ khác, số $n$ có thể lớn hơn mức cần thiết rất nhiều, xem @sec:aps-components.

::: example ex:aps-gaussian (Một vectơ Gauss trong $\mathbb{R}^{100}$)
Cho $n = 100$. Với $N = 1000$, cận @eq:aps-covariance với $C = 34$ là $37.7$, và cận này không cho ta biết gì. Với các vectơ Gauss, @thm:gcp-gaussian-matrix chặt hơn nhiều. Ma trận có các hàng $X_i$ có mọi giá trị kỳ dị nằm giữa $\sqrt N - \sqrt n - \tau$ và $\sqrt N + \sqrt n + \tau$ với xác suất ít nhất là $1 - 2e^{-\tau^2/2}$. Vậy với $\delta = \sqrt{n/N} + \tau/\sqrt N \le 1$, ta có
$$ \lVert \Sigma_N - I \rVert \le 2\delta + \delta^2 $$ {#eq:aps-gaussian}
với xác suất này. Với $\tau = 0$, vế phải sẽ là $0.73$ khi $N = 1000$ và $0.21$ khi $N = 10000$. Với mỗi cỡ này, chương trình lấy một mẫu, và các sai số lần lượt là $0.68$ và $0.20$.
:::

Trong @fig:aps-covariance, sai số trung bình với ba số chiều nằm giữa $0.65$ lần và $1$ lần số $2\sqrt{n/N} + n/N$. Trên hai thang lôgarit, các đường có độ dốc gần bằng $-\frac12$ khi $N$ lớn: để có thêm một chữ số, ta cần số mẫu gấp một trăm lần.

::: figure fig:aps-covariance {fig=p8-aps-covariance width=0.75}
Sai số $\lVert \Sigma_N - I \rVert$ với các vectơ Gauss chuẩn tắc trong các số chiều $n = 10$, $40$ và $160$, từ dưới lên trên, theo $N$. Cả hai trục có thang lôgarit. Các chấm là trung bình của $10$ mẫu. Các đường là $2\sqrt{n/N} + n/N$.
:::

::: check chk:aps-covariance
1. Số nào trong định lý phụ thuộc vào việc chọn một $\frac14$-lưới?
2. Cho $X$ có phân phối đều trên $\{-1, 1\}^n$. Bạn có thể dùng $K$ nào?
3. Giả sử ta chỉ biết $\lVert X \rVert_{\psi_2} \le K$, chứ không biết @eq:aps-relative. Các Bước 2 đến 4 cho cận nào của $\mathbb{E} \lVert \Sigma_N - \Sigma \rVert$?
:::
