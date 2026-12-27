---
title: "Bổ đề thứ ba của Le Cam"
source: content/P7-mathematical-statistics/10-contiguity/04-cgla-third-lemma.md
source_hash: "a0954b02"
translator: agent
reviewed_by: ""
---

Ta biết phân phối giới hạn của một thống kê dưới $P_n$. Phân phối giới hạn của nó dưới $Q_n$ là gì?

## Công thức tổng quát

Với hai phân phối cố định thỏa mãn $Q(p = 0) = 0$, câu trả lời là @eq:cgla-split: ta có $Q(X \in B) = E_P [ \mathbf{1}_B(X) \frac{dQ}{dP} ]$. **Bổ đề thứ ba của Le Cam** nói rằng chính công thức đó cũng đúng trong giới hạn.

::: theorem thm:cgla-third-lemma (Bổ đề thứ ba của Le Cam) {lean="none: không có trong Mathlib"}
Cho $Q_n$ liền kề với $P_n$. Cho $X_n$ là các thống kê nhận giá trị trong $\mathbb{R}^m$, và cho $(X_n, \frac{dQ_n}{dP_n}) \Rightarrow (X, V)$ dưới $P_n$. Khi đó
$$ R(B) = E \big[ \mathbf{1}_B(X) \, V \big] , \qquad B \subseteq \mathbb{R}^m \text{ Borel} , $$ {#eq:cgla-third}
là một phân phối xác suất, và $X_n \Rightarrow R$ dưới $Q_n$.
:::

::: proof
Theo @thm:cgla-first-lemma, $E V = 1$, và $V \ge 0$. Vậy $R$ là một phân phối xác suất, theo định lý hội tụ đơn điệu. Với mọi hàm Borel bị chặn $f$, ta có $\int f \, dR = E [f(X) V]$. Đẳng thức này đúng với các hàm chỉ thị, rồi với các hàm đơn giản và các giới hạn đều của chúng.

Cho $f$ bị chặn và liên tục với $\lvert f \rvert \le C$, và đặt $L_n = dQ_n/dP_n$, với mật độ $p_n$ của $P_n$. Theo @eq:cgla-split,
$$ E_{Q_n} f(X_n) = E_{P_n} \big[ f(X_n) L_n \big] + E_{Q_n} \big[ f(X_n) \, \mathbf{1} \{ p_n = 0 \} \big] . $$
Các tập $\{p_n = 0\}$ có xác suất $0$ dưới $P_n$. Do tính liền kề, xác suất của chúng dưới $Q_n$ tiến tới $0$, nên số hạng cuối cũng tiến tới $0$.

Hàm $(x, v) \mapsto f(x) v$ liên tục. Vậy $f(X_n) L_n \Rightarrow f(X) V$ dưới $P_n$. Các biến này khả tích đều. Để thấy điều đó, cho $\varepsilon > 0$ và lấy $\delta$ và $n_0$ từ @lem:cgla-epsilon. Theo @eq:cgla-tight, $P_n(L_n > K) < \delta$ với $K > \frac1\delta$. Do đó
$$ E_{P_n} \big[ L_n \, \mathbf{1} \{ L_n > K \} \big] \le Q_n(L_n > K) < \varepsilon \qquad \text{với } n \ge n_0 , $$
trong đó ta cho $L_n$ giá trị $0$ trên $\{p_n = 0\}$. Hữu hạn các $L_n$ còn lại đều khả tích, và $\lvert f(X_n) L_n \rvert \le C L_n$. Theo @prop:wconv-ui-means, $E_{P_n} [f(X_n) L_n] \to E[f(X) V] = \int f \, dR$.
:::

Định lý cũng đúng dọc theo một dãy con: ta áp dụng nó cho các phân phối trong dãy con.

## Trường hợp chuẩn

::: corollary cor:cgla-shift (Kỳ vọng dịch chuyển một lượng bằng hiệp phương sai) {lean="none: dựa trên thm:cgla-third-lemma"}
Cho $X_n$ là các thống kê nhận giá trị trong $\mathbb{R}^m$, và giả sử dưới $P_n$
$$ \begin{pmatrix} X_n \\ \ln \frac{dQ_n}{dP_n} \end{pmatrix} \Rightarrow N \bigg( \begin{pmatrix} \mu \\ -\frac12 \sigma^2 \end{pmatrix} , \begin{pmatrix} \Sigma & \tau \\ \tau^{\mathsf T} & \sigma^2 \end{pmatrix} \bigg) . $$ {#eq:cgla-joint}
Khi đó hai dãy liền kề lẫn nhau, và dưới $Q_n$
$$ X_n \Rightarrow N(\mu + \tau, \Sigma) . $$ {#eq:cgla-shift}
Phân phối chuẩn đồng thời có thể suy biến.
:::

::: proof
Theo @cor:cgla-log-normal, hai dãy liền kề lẫn nhau. Gọi $(X, W)$ là một cặp có phân phối giới hạn trong @eq:cgla-joint. Theo định lý ánh xạ, $(X_n, \frac{dQ_n}{dP_n}) \Rightarrow (X, e^W)$. Vậy dưới $Q_n$, phân phối giới hạn là $R(B) = E[\mathbf{1}_B(X) e^W]$.

Nếu $\sigma = 0$ thì $W = 0$ và $\tau = 0$, và $R$ là phân phối của $X$. Cho $\sigma > 0$. Khi đó
$$ X = \mu + \frac{\tau}{\sigma^2} \big( W + \tfrac12 \sigma^2 \big) + Y , \qquad Y \sim N \Big( 0, \, \Sigma - \frac{\tau \tau^{\mathsf T}}{\sigma^2} \Big) , $$
trong đó $Y$ độc lập với $W$, vì $Y$ và $W$ có phân phối chuẩn đồng thời với hiệp phương sai $0$. Trọng số $e^W$ có kỳ vọng $1$ và chỉ phụ thuộc vào $W$. Vì vậy nó không làm thay đổi phân phối của $Y$, và $Y$ và $W$ vẫn độc lập. Vì $w - (w + \frac12 \sigma^2)^2/(2 \sigma^2) = - (w - \frac12 \sigma^2)^2/(2 \sigma^2)$, trọng số này đổi phân phối của $W$ thành $N(\frac12 \sigma^2, \sigma^2)$. Vậy với trọng số $e^W$, phần thứ nhất của tổng có kỳ vọng $\mu + \tau$ và ma trận hiệp phương sai $\tau \tau^{\mathsf T}/\sigma^2$. Cộng thêm $Y$, ta được $N(\mu + \tau, \Sigma)$.
:::

Chỉ có kỳ vọng dịch chuyển. Độ dịch chuyển $\tau$ là hiệp phương sai của thống kê với lôgarit của tỉ số. Nếu $\tau = 0$ thì thống kê có cùng một phân phối giới hạn dưới cả hai dãy. Với chính thống kê $\ln \frac{dQ_n}{dP_n}$, độ dịch chuyển là $\sigma^2$, nên dưới $Q_n$ nó hội tụ tới $N(+\frac12 \sigma^2, \sigma^2)$.

::: example ex:cgla-coin-shift (Trở lại với đồng xu)
Trong @ex:cgla-coin, đặt $X_n = Z_n$. Dưới $P_n$, cặp $(Z_n, \ln \frac{dQ_n}{dP_n})$ hội tụ tới $(Z, 2hZ - 2h^2)$. Phân phối này suy biến, với $\Sigma = 1$, $\sigma^2 = 4h^2$ và $\tau = 2h$. Vậy $Z_n \Rightarrow N(2h, 1)$ dưới $Q_n$. Đây là phân phối giới hạn của @sec:cgla-opening, nhưng bây giờ ta không cần một định lý giới hạn trung tâm mới.
:::

::: example ex:cgla-sign (Dấu của dữ liệu chuẩn)
Cho $P_n$ và $Q_n$ là các phân phối của $n$ giá trị từ $N(0, 1)$ và từ $N(h/\sqrt n, 1)$. Đặt $X_n = \sqrt n \, (\hat p - \frac12)$, trong đó $\hat p$ là tỉ lệ các giá trị dương. Theo @eq:cgla-normal-ratio,
$$ \Big( X_n , \, \ln \frac{dQ_n}{dP_n} \Big) = \frac{1}{\sqrt n} \sum_{i=1}^n \big( \mathbf{1} \{ X_i > 0 \} - \tfrac12 , \; h X_i \big) - \big( 0 , \tfrac12 h^2 \big) . $$
Theo định lý giới hạn trung tâm cho vectơ (@thm:lind-multivariate), cặp này hội tụ tới một phân phối chuẩn với $\Sigma = \frac14$, $\sigma^2 = h^2$ và
$$ \tau = h \, E \big[ X_1 \mathbf{1} \{ X_1 > 0 \} \big] = h \, \varphi_0(0) = 0.3989 \, h . $$
Vậy dưới $Q_n$, ta có $\sqrt n \, (\hat p - \frac12) \Rightarrow N(0.3989 \, h, \frac14)$. Tính theo đơn vị là độ lệch chuẩn $\frac12$, kỳ vọng là $0.7979 \, h$, so với $h$ của $\sqrt n \, \bar X$. @fig:cgla-third-lemma minh họa bổ đề như một phép đổi trọng số.
:::

::: figure fig:cgla-third-lemma {fig=p7-cgla-third-lemma width=0.98 panels=2}
Các cặp của @ex:cgla-sign với $300$ mẫu, mỗi mẫu gồm $100$ giá trị từ $N(0, 1)$, với $h = 1$. Trục ngang là $\sqrt n \, (\hat p - \frac12)$, trục dọc là $\ln (dQ_n/dP_n)$. (a) Mọi mẫu có cùng trọng số. (b) Diện tích của mỗi điểm tỉ lệ với tỉ số hợp lý. Dấu chữ thập đặt tại trung bình của các điểm trong (a) và tại trung bình có trọng số trong (b). Tọa độ ngang của nó chuyển từ gần $0$ đến gần độ dịch chuyển $\tau = 0.399$.
:::

::: check chk:cgla-third-lemma
1. Dưới $P_n$, cho $(X_n, \ln \frac{dQ_n}{dP_n})$ hội tụ tới một phân phối chuẩn có các kỳ vọng $0$ và $-2$, các phương sai $1$ và $4$ và hệ số tương quan $\frac12$. Tìm phân phối giới hạn của $X_n$ dưới $Q_n$.
2. Trong @ex:cgla-sign, giới hạn của xác suất dưới $Q_n$ để $\hat p$ lớn hơn $\frac12$ là bao nhiêu?
3. Vì sao @thm:cgla-third-lemma sai nếu không có tính liền kề?
:::
