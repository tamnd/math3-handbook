---
title: "Một mô hình sai"
source: content/P7-mathematical-statistics/11-bernstein-von-mises/06-brvm-misspecified.md
source_hash: "949efa19"
translator: agent
reviewed_by: ""
---

Cho các $X_i$ có phân phối $P$ không thuộc mô hình, và cho $\theta^*$ là [[pseudo-true-parameter|tham số giả đúng]] của Mục 5.5: điểm mà tại đó $\theta \mapsto P \ln p_\theta$ đạt giá trị lớn nhất. Đặt $V = - P \dot s_{\theta^*}$ và $S = P s_{\theta^*} s_{\theta^*}^{\mathsf T}$ như ở đó.

::: example ex:brvm-wrong-variance (Phương sai không đúng)
Mô hình là $N(\theta, 1)$ với một tiên nghiệm phẳng, còn dữ liệu đến từ $N(\theta^*, 4)$. Phân phối hậu nghiệm là $N(\bar X, \frac1n)$, nhưng $\bar X$ có phương sai $\frac4n$. Vậy khoảng $\bar X \pm 1.96/\sqrt n$ chứa $\theta^*$ với xác suất $2 \Phi(\frac{1.96}{2}) - 1 = 0.6729$ với mỗi $n$ (@fig:brvm-wrong-model). Ở đây $V = 1$ và $S = 4$.
:::

::: figure fig:brvm-wrong-model {fig=p7-brvm-wrong-model width=0.98 panels=2}
Hai mươi mẫu, mỗi mẫu gồm $n = 25$ giá trị từ $N(0, 4)$. (a) Các khoảng tin cậy Bayes $95$ phần trăm $\bar X \pm 1.96/5$ của mô hình. (b) Các khoảng $\bar X \pm 2 \cdot 1.96/5$ với sai số chuẩn đúng. Các khoảng không chứa $0$ được vẽ bằng nét đứt.
:::

Định lý tổng quát cũng nói như vậy.

::: theorem thm:brvm-misspecified (Kleijn và van der Vaart, phát biểu mà không chứng minh) {lean="none: không có trong Mathlib"}
Giả sử điểm trong $\theta^*$ của $\Theta$ làm cho $D(P \Vert P_\theta)$ đạt giá trị nhỏ nhất, và giá trị nhỏ nhất này hữu hạn. Giả sử mật độ tiên nghiệm liên tục và dương ở gần $\theta^*$, và giả sử thêm:

1. hàm $\theta \mapsto \ln p_\theta(X_1)$ khả vi tại $\theta^*$ theo xác suất dưới $P$ với đạo hàm $s(X_1)$, và ở gần $\theta^*$ ta có $\lvert \ln p_{\theta_1} - \ln p_{\theta_2} \rvert \le m \lvert \theta_1 - \theta_2 \rvert$ với $P m^2 < \infty$;
2. ta có $P \ln \frac{p_{\theta^*}}{p_\theta} = \frac12 (\theta - \theta^*)^{\mathsf T} V (\theta - \theta^*) + o(\lvert \theta - \theta^* \rvert^2)$ khi $\theta \to \theta^*$, với một ma trận xác định dương $V$;
3. ta có $\Pi_n \{ \lvert \theta - \theta^* \rvert > M_n/\sqrt n \} \to 0$ theo xác suất dưới $P$ với mỗi dãy $M_n \to \infty$.

Khi đó khoảng cách biến phân toàn phần giữa phân phối của $\sqrt n \, (\theta - \theta^*)$ dưới $\Pi_n$ và $N(V^{-1} G_n s, V^{-1})$ tiến tới $0$ theo xác suất dưới $P$.
:::

Chứng minh có trong [@kleijnvandervaart2012, Theorem 2.1 and Lemma 2.1]. Tâm $V^{-1} G_n s$ có hiệp phương sai $V^{-1} S V^{-1}$, nhưng hiệp phương sai hậu nghiệm gần bằng $\frac1n V^{-1}$. Vậy các khoảng tin cậy Bayes có thể quá ngắn hoặc quá dài.

*Hai cách sửa.* Phân phối $N(\hat\theta_n, \frac1n \hat V^{-1} \hat S \hat V^{-1})$ với các ước lượng của @prop:mzes-sandwich-consistent có độ rộng đúng, nhưng nó không phải là phân phối hậu nghiệm của một tiên nghiệm và một mô hình. Cách khác là thay $L_n$ bằng một lũy thừa $L_n^\eta$. Cách này đổi $V$ thành $\eta V$ và không làm tâm dịch chuyển. Trong @ex:brvm-wrong-variance, $\eta = \frac14$ là giá trị đúng. Nhưng một con số $\eta$ sửa được $V^{-1}$ chỉ khi $S = \frac1\eta V$. Và nếu $\theta^*$ không phải là điều ta muốn biết thì không độ rộng nào giúp được.

::: check chk:brvm-misspecified
1. Trong @ex:brvm-wrong-variance, giả sử dữ liệu có phương sai $\frac14$. Xác suất phủ của khoảng là bao nhiêu?
2. Cho $k = 2$, $V = \mathbf{1}_2$, và cho $S$ là ma trận đường chéo với các phần tử $1$ và $4$. Các khoảng của hai tọa độ có xác suất phủ bao nhiêu với $\eta = 1$ và với $\eta = \frac14$?
:::
