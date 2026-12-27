---
title: "Định lý tích chập"
source: content/P7-mathematical-statistics/12-convolution-theorem/03-cvlm-convolution.md
source_hash: "11a99d4d"
translator: agent
reviewed_by: ""
---

Phân phối giới hạn của một ước lượng chính quy là phân phối của tổng hai biến độc lập. Một trong hai biến luôn là cùng một biến chuẩn.

## Định lý

Từ đây trở đi, $I$ khả nghịch. Ma trận
$$ \Sigma = \dot\psi \, I^{-1} \dot\psi^{\mathsf T} $$ {#eq:cvlm-sigma}
là cận của Chương 3 cho các ước lượng không chệch của $\psi$ từ một quan sát. Với hai phân phối $L_1, L_2$ trên $\mathbb{R}^m$, gọi $L_1 * L_2$ là phân phối của tổng hai vectơ độc lập có các phân phối này. Kết quả tiếp theo là **định lý tích chập Hájek-Le Cam**.

::: theorem thm:cvlm-convolution (Hájek và Le Cam) {lean="none: không có trong Mathlib"}
Cho mô hình có tính chuẩn tiệm cận địa phương tại điểm trong $\theta_0$ của $\Theta \subseteq \mathbb{R}^k$, với $I$ khả nghịch. Cho $\psi \colon \Theta \to \mathbb{R}^m$ khả vi tại $\theta_0$, và cho $T_n$ là ước lượng chính quy của $\psi$ tại $\theta_0$ với phân phối giới hạn $L$. Khi đó có đúng một phân phối $M$ trên $\mathbb{R}^m$ thỏa mãn
$$ L = N(0, \Sigma) * M , \qquad \Sigma = \dot\psi \, I^{-1} \dot\psi^{\mathsf T} . $$ {#eq:cvlm-convolution}
Hơn nữa, dưới $\theta_0$
$$ \big( \sqrt n \, (T_n - \psi(\theta_0)) - \dot\psi I^{-1} \Delta_n , \; \Delta_n \big) \Rightarrow (R, \Delta) , $$ {#eq:cvlm-split}
trong đó $R \sim M$ và $\Delta \sim N(0, I)$ độc lập với nhau.
:::

*Kế hoạch của chứng minh.*

1. Lấy một dãy con mà dọc theo đó $S_n = \sqrt n \, (T_n - \psi(\theta_0))$ và $\Delta_n$ có một phân phối giới hạn đồng thời dưới $\theta_0$.
2. Với mỗi $h$, bổ đề thứ ba cho ta giới hạn của $S_n$ dưới $\theta_0 + h/\sqrt n$. Tính chính quy cho ta giới hạn này một lần nữa. Từ đó ta được một đẳng thức đúng với mọi $h$ thực.
3. Cả hai vế là các chuỗi lũy thừa theo $h$, nên đẳng thức đúng với $h$ phức.
4. Với những $h$ phức thích hợp, đẳng thức này nói rằng $R$ và $\Delta$ độc lập.

::: proof
*Bước 1.* Dưới $\theta_0$, ta có $S_n \Rightarrow L$ (lấy $h = 0$) và $\Delta_n \Rightarrow N(0, I)$. Vậy các phân phối của $S_n$ là chặt, các phân phối của $\Delta_n$ cũng vậy, và do đó các phân phối của các cặp cũng là chặt (@thm:wconv-prokhorov). Lấy một dãy con bất kỳ. Theo cùng định lý đó, có một dãy con nữa mà dọc theo đó $(S_n, \Delta_n) \Rightarrow (S, \Delta)$ dưới $\theta_0$, với $S \sim L$ và $\Delta \sim N(0, I)$. Ta làm việc dọc theo dãy con này.

*Bước 2.* Cố định $h \in \mathbb{R}^k$. Theo @eq:cgla-lan, @thm:wconv-slutsky và định lý ánh xạ (@thm:wconv-mapping), dưới $\theta_0$,
$$ \Big( S_n, \frac{dP^n_{\theta_0 + h/\sqrt n}}{dP^n_{\theta_0}} \Big) \Rightarrow (S, V) , \qquad V = e^{h^{\mathsf T} \Delta - \frac12 h^{\mathsf T} I h} . $$
Các phân phối liền kề (@cor:cgla-linear). Vậy theo @thm:cgla-third-lemma, dưới $\theta_0 + h/\sqrt n$, biến $S_n$ có phân phối giới hạn $B \mapsto E [\mathbf{1}_B(S) V]$. Theo @eq:cvlm-shift, đây là phân phối của $S' + \dot\psi h$ với $S' \sim L$. Gọi $\varphi_L$ là hàm đặc trưng của $L$, và cho $u \in \mathbb{R}^m$. Các kỳ vọng của $e^{i u^{\mathsf T} x}$ dưới hai phân phối bằng nhau, nên
$$ E \, e^{i u^{\mathsf T} S + h^{\mathsf T} \Delta} = e^{\frac12 h^{\mathsf T} I h + i u^{\mathsf T} \dot\psi h} \, \varphi_L(u) . $$ {#eq:cvlm-identity}

*Bước 3.* Cố định $u$. Cả hai vế của @eq:cvlm-identity đều có nghĩa với $h \in \mathbb{C}^k$, vì $E e^{r \lvert \Delta \rvert} < \infty$ với mọi $r$. Ta khẳng định rằng hai vế bằng nhau với các $h$ này. Cố định mọi tọa độ của $h$ trừ $h_j$. Ở vế trái, ta khai triển $e^{h_j \Delta_j}$. Tổng các giá trị tuyệt đối của mọi số hạng không vượt quá $e^{r \lvert \Delta \rvert}$ với một $r$ nào đó. Vậy theo định lý hội tụ trội, vế trái là một chuỗi lũy thừa theo $h_j$, hội tụ với mỗi $h_j \in \mathbb{C}$. Vế phải là hàm mũ của một đa thức bậc 2 theo $h_j$, nên cũng là một chuỗi như thế. Giả sử đẳng thức đúng với $h_1, \ldots, h_{j-1}$ phức và $h_j, \ldots, h_k$ thực. Khi đó hai chuỗi lũy thừa theo $h_j$ bằng nhau với $h_j$ thực, nên chúng có cùng các hệ số (@cor:ps-uniqueness, cho phần thực và phần ảo), và do đó bằng nhau với $h_j$ phức. Sau $k$ bước như vậy, khẳng định được chứng minh.

*Bước 4.* Cho $v \in \mathbb{R}^k$, và đặt $w = I^{-1} \dot\psi^{\mathsf T} u$ và $h = i (v - w)$. Đặt $R = S - \dot\psi I^{-1} \Delta$. Vì $w^{\mathsf T} \Delta = u^{\mathsf T} \dot\psi I^{-1} \Delta$, vế trái của @eq:cvlm-identity là $E \, e^{i u^{\mathsf T} R + i v^{\mathsf T} \Delta}$. Vì $u^{\mathsf T} \dot\psi = w^{\mathsf T} I$, số mũ ở vế phải là
$$ - \tfrac12 (v - w)^{\mathsf T} I (v - w) - w^{\mathsf T} I (v - w) = - \tfrac12 v^{\mathsf T} I v + \tfrac12 w^{\mathsf T} I w , $$
và $w^{\mathsf T} I w = u^{\mathsf T} \Sigma u$. Vậy với mọi $u$ và $v$
$$ E \, e^{i u^{\mathsf T} R + i v^{\mathsf T} \Delta} = e^{\frac12 u^{\mathsf T} \Sigma u} \varphi_L(u) \cdot e^{-\frac12 v^{\mathsf T} I v} . $$ {#eq:cvlm-product}
Với $v = 0$, ta được $\varphi_R(u) = e^{\frac12 u^{\mathsf T} \Sigma u} \varphi_L(u)$. Vậy vế phải là $\varphi_R(u) \varphi_\Delta(v)$, và $R$ độc lập với $\Delta$ theo @prop:chf-vector-uniqueness.

*Kết thúc.* Gọi $M$ là phân phối của $R$. Bây giờ $S = \dot\psi I^{-1} \Delta + R$ là tổng của hai vectơ độc lập, và $\dot\psi I^{-1} \Delta \sim N(0, \Sigma)$. Đây là @eq:cvlm-convolution. Đẳng thức này cho $\varphi_L(u) = e^{-\frac12 u^{\mathsf T} \Sigma u} \varphi_M(u)$, nên $M$ là duy nhất và không phụ thuộc vào dãy con. Mọi dãy con đều có một dãy con nữa với giới hạn @eq:cvlm-split, nên cả dãy có giới hạn này.
:::

Chứng minh chỉ dùng @eq:cgla-delta và @eq:cgla-lan. Vậy định lý đúng với mọi dãy thí nghiệm có hai tính chất này. Ma trận $\dot\psi$ có thể có hạng bất kỳ.

@fig:cvlm-independence cho thấy hai phần này đối với trung vị.

::: figure fig:cvlm-independence {fig=p7-cvlm-independence width=0.98 panels=2}
Có $400$ mẫu, mỗi mẫu gồm $n = 100$ giá trị từ $N(0, 1)$, và $T_n$ là trung vị. (a) Sai số $S_n = \sqrt n \, T_n$ theo $\Delta_n = \sqrt n \bar X$, cùng với đường thẳng $S_n = \Delta_n$. (b) Phần còn lại $S_n - \Delta_n$ theo $\Delta_n$: không còn sự phụ thuộc nào.
:::

## Ví dụ

::: example ex:cvlm-convolution (Trung bình mẫu cộng một sai số, và trung vị)
Cho $P_\theta = N(\theta, 1)$ và $\psi(\theta) = \theta$, nên $\Sigma = 1$ tại mỗi $\theta_0$.

*Một sai số được cộng thêm.* Cho $W$ có phân phối $M$ tùy ý và độc lập với dữ liệu. Ước lượng $\bar X + W/\sqrt n$ chính quy với $L = N(0, 1) * M$. Vậy mọi $M$ đều xuất hiện trong @eq:cvlm-convolution.

*Trung vị* chính quy với $L = N(0, \frac\pi2)$. Phương sai của tổng các biến chuẩn độc lập bằng tổng các phương sai, nên
$$ N \big( 0, \tfrac\pi2 \big) = N(0, 1) * N \big( 0, \tfrac\pi2 - 1 \big) , \qquad \tfrac\pi2 - 1 = 0.571 . $$
Vì $M$ là duy nhất, phân phối này là $N(0, \frac\pi2 - 1)$ (@fig:cvlm-convolution). Trung vị giống như trung bình mẫu cộng với một sai số độc lập.
:::

::: figure fig:cvlm-convolution {fig=p7-cvlm-convolution width=0.8}
Phân phối giới hạn $N(0, 1)$ của trung bình mẫu (nét liền), phân phối $M = N(0, 0.571)$ của sai số được cộng thêm (nét chấm), và tích chập $N(0, \frac\pi2)$ của hai phân phối này (đường đậm có màu), tức phân phối giới hạn của trung vị.
:::

::: corollary cor:cvlm-covariance (Cận cho hiệp phương sai) {lean="none: dựa trên thm:cvlm-convolution"}
Cho $T_n$, $L$, $M$ và $\Sigma$ như trong @thm:cvlm-convolution.

1. Nếu $L$ có các mômen bậc hai hữu hạn, thì $M$ cũng vậy, và
$$ \operatorname{Cov} L = \Sigma + \operatorname{Cov} M \ge \Sigma . $$ {#eq:cvlm-covariance}
Ở đây $\operatorname{Cov} L = \Sigma$ khi và chỉ khi $M$ là một khối lượng điểm.
2. Với mọi $u \in \mathbb{R}^m$
$$ \liminf_{n \to \infty} \, n E_{\theta_0} \big( u^{\mathsf T} (T_n - \psi(\theta_0)) \big)^2 \ge u^{\mathsf T} \Sigma \, u . $$ {#eq:cvlm-mse}
:::

::: proof
*Phần 1.* Cho $Y \sim N(0, \Sigma)$ và $R \sim M$ độc lập, nên $Y + R \sim L$. Nếu $E \lvert Y + R \rvert^2 < \infty$, thì $E \lvert y + R \rvert^2 < \infty$ với hầu hết mọi giá trị $y$ của $Y$ (@thm:fub-tonelli), nên $E \lvert R \rvert^2 < \infty$. Ma trận hiệp phương sai của tổng hai vectơ độc lập bằng tổng hai ma trận hiệp phương sai. Ngoài ra, $\operatorname{Cov} M = 0$ có nghĩa là $R$ là hằng.

*Phần 2.* Cho $S \sim L$. Với mỗi $K$, hàm $\min \{(u^{\mathsf T} x)^2, K\}$ bị chặn và liên tục, nên giới hạn dưới ít nhất bằng $E \min \{(u^{\mathsf T} S)^2, K\}$. Cho $K \to \infty$. Giới hạn dưới ít nhất bằng $E (u^{\mathsf T} S)^2$ (có thể là $\infty$). Với $S = Y + R$ và $E Y = 0$, số này là $u^{\mathsf T} \Sigma u + E (u^{\mathsf T} R)^2$.
:::

Hai phần là hai khẳng định khác nhau. Phương sai của một phân phối giới hạn có thể nhỏ hơn giới hạn của các phương sai, vì các sai số lớn hiếm gặp chỉ được tính đến trong giới hạn của các phương sai.

Có một cách nhìn thứ hai. Theo @thm:cgla-representation, các phân phối giới hạn của $S_n$ với mọi $h$ là các phân phối của một quy tắc ngẫu nhiên hóa chung cho một quan sát $X \sim N(h, I^{-1})$. Với $T_n$ chính quy, ứng với mỗi $h$, quy tắc này có phân phối của $\dot\psi X$ cộng với nhiễu độc lập.

## Khi không có tính chính quy

Ước lượng Hodges chỉ siêu hiệu quả tại một điểm. Định lý tiếp theo cho thấy đây không phải là điều tình cờ. Ta phát biểu định lý mà không chứng minh [@vandervaart1997, Mục 27.3; @vandervaart1998, Mục 8.6], và @exr:cvlm-almost-all chứng minh định lý cho trường hợp một tham số.

::: theorem thm:cvlm-almost-all (Hầu hết mọi tham số) {lean="none: không có trong Mathlib"}
Cho $\Theta \subseteq \mathbb{R}^k$ mở, cho các mật độ $p_\theta(x)$ đo được đồng thời theo hai biến, và cho mô hình khả vi theo trung bình bình phương tại mọi $\theta$ với $I(\theta)$ khả nghịch. Cho $\psi$ khả vi trên $\Theta$. Giả sử với mọi $\theta \in \Theta$, ta có $\sqrt n \, (T_n - \psi(\theta)) \Rightarrow L_\theta$ dưới $\theta$. Khi đó với hầu hết mọi $\theta$, có một phân phối $M_\theta$ thỏa mãn $L_\theta = N(0, \Sigma_\theta) * M_\theta$, trong đó $\Sigma_\theta$ là ma trận @eq:cvlm-sigma tại $\theta$.
:::

::: check chk:cvlm-convolution
1. Trong mô hình $N(\theta, 1)$, một ước lượng chính quy có phân phối giới hạn $L$ với mật độ $\frac12 e^{-\lvert x \rvert}$. Điều này có thể xảy ra không? Hãy xét $e^{u^2/2} \varphi_L(u)$ với $\varphi_L(u) = \frac{1}{1 + u^2}$.
2. Với những ước lượng chính quy nào thì $\Delta_n$ độc lập với $S_n$ trong giới hạn?
3. Chứng minh dùng tính chính quy với các vectơ $h \ne 0$ ở chỗ nào?
:::
