---
title: "Cận cho các kiểm định"
source: content/P7-mathematical-statistics/10-contiguity/09-cgla-test-bounds.md
source_hash: "0b454ce7"
translator: agent
reviewed_by: ""
---

Với một quan sát chuẩn, bổ đề Neyman-Pearson cho ta lực lớn nhất. Điều này nói gì về các mẫu lớn?

Cho $\psi$ là một hàm thực trên $\Theta$ có đạo hàm tại $\theta_0$ là vectơ hàng $\dot\psi \ne 0$, và giả sử $\psi(\theta_0) = 0$. Ta kiểm định $\psi(\theta) \le 0$ với giả thuyết đối $\psi(\theta) > 0$. Chẳng hạn $\psi(\theta) = \theta_1$, và các tham số khác chưa biết.

::: theorem thm:cgla-power-bound (Cận cho lực tiệm cận) {lean="none: dựa trên thm:cgla-third-lemma"}
Cho mô hình có tính chuẩn tiệm cận địa phương tại $\theta_0$, một điểm trong của $\Theta \subseteq \mathbb{R}^k$, với $I$ khả nghịch. Cho $0 < \alpha < 1$, và cho $\phi_n$ là các kiểm định nhận giá trị trong $[0, 1]$ thỏa mãn
$$ \limsup_n E_{\theta_0 + h/\sqrt n} \, \phi_n \le \alpha \quad \text{với mọi } h \text{ có } \dot\psi h < 0 . $$ {#eq:cgla-level}
Khi đó với mọi $h$ có $\dot\psi h > 0$,
$$ \limsup_n E_{\theta_0 + h/\sqrt n} \, \phi_n \le \Phi \Big( \frac{\dot\psi h}{\sqrt{\dot\psi I^{-1} \dot\psi^{\mathsf T}}} - z_\alpha \Big) . $$ {#eq:cgla-bound}
:::

Nếu $\dot\psi h < 0$ thì $\psi(\theta_0 + h/\sqrt n) < 0$ với mọi $n$ đủ lớn. Vậy @eq:cgla-level đúng với mọi kiểm định có mức $\alpha$ của giả thuyết $\psi(\theta) \le 0$.

::: proof
*Một kiểm định giới hạn.* Cố định $h$ có $\dot\psi h > 0$, và lấy một dãy con mà dọc theo đó lực tại $\theta_0 + h/\sqrt n$ tiến tới giới hạn trên $\bar\beta$ của nó. Như trong chứng minh của @thm:cgla-representation, có một dãy con nữa mà dọc theo đó $(\phi_n, \Delta_n) \Rightarrow (S, \Delta)$ dưới $\theta_0$. Các giá trị của $\phi_n$ và $S$ thuộc $[0, 1]$. Đặt $X = I^{-1} \Delta$, và gọi $\phi(x) \in [0, 1]$ là kỳ vọng của phân phối có điều kiện chính quy của $S$ khi biết $X = x$. Theo @thm:cgla-third-lemma, với mọi $u \in \mathbb{R}^k$, dọc theo dãy con này lực tại $\theta_0 + u/\sqrt n$ tiến tới
$$ \pi(u) = E \big[ S \, e^{u^{\mathsf T} I X - \frac12 u^{\mathsf T} I u} \big] = \int \phi \, dN(u, I^{-1}) . $$ {#eq:cgla-limit-test}
Vậy $\pi(h) = \bar\beta$, và $\pi(u) \le \alpha$ nếu $\dot\psi u < 0$. Các phân phối $N(u, I^{-1})$ liên tục theo $u$ đối với biến phân toàn phần. Do đó $\pi$ liên tục, và ta cũng có $\pi(u) \le \alpha$ nếu $\dot\psi u = 0$.

*Điểm so sánh.* Đặt $v = \dot\psi I^{-1} \dot\psi^{\mathsf T} > 0$ và $h_0 = h - \frac{\dot\psi h}{v} \, I^{-1} \dot\psi^{\mathsf T}$. Khi đó $\dot\psi h_0 = 0$, nên $\pi(h_0) \le \alpha$. Theo @eq:cgla-gauss-ratio, lôgarit của tỉ số của $N(h, I^{-1})$ đối với $N(h_0, I^{-1})$ tại $x$ là $(h - h_0)^{\mathsf T} I x = \frac{\dot\psi h}{v} \, \dot\psi x$ cộng với một hằng số. Vậy kiểm định mạnh nhất của $h_0$ với giả thuyết đối $h$ bác bỏ khi $\dot\psi X$ lớn (@thm:hyt-neyman-pearson). Biến này có phân phối $N(0, v)$ dưới $h_0$ và $N(\dot\psi h, v)$ dưới $h$. Kiểm định có kích thước $\alpha$ bác bỏ khi $\dot\psi X > \sqrt v \, z_\alpha$, và lực của nó là $\Phi(\dot\psi h/\sqrt v - z_\alpha)$. Kích thước của kiểm định $\phi$ không vượt quá $\alpha$, nên $\bar\beta = \pi(h)$ không lớn hơn lực đó.
:::

*Có kiểm định đạt cận này.* Cho mô hình thỏa mãn các giả thiết của @prop:cgla-noncentral với một điều kiện $\gamma = \psi$. Theo @eq:cgla-one-sided, kiểm định Wald một phía có lực giới hạn bằng cận @eq:cgla-bound với mọi $h$.

Với một tham số thực và $\psi(\theta) = \theta - \theta_0$, cận này là $\Phi(\sqrt I \, h - z_\alpha)$. Theo @thm:cgla-slope, một kiểm định có hệ số góc $c$ đạt cận khi và chỉ khi $c = \sqrt I$.

::: example ex:cgla-logistic (Kiểm định Wilcoxon với dữ liệu logistic)
Cho $F(x) = 1/(1 + e^{-x})$ với $f = F (1 - F)$, và dịch chuyển phân phối này một đoạn $\theta$. Hàm điểm tại $0$ là $-f'/f = 2F - 1$. Dưới $f$, biến $F(X_1)$ có phân phối đều trên $(0, 1)$, nên $I = E(2 F(X_1) - 1)^2 = \frac13$. Ngoài ra, $\int f^2 = \int_0^1 u (1 - u) \, du = \frac16$. Hệ số góc của kiểm định hạng có dấu Wilcoxon là $\sqrt{12} \int f^2 = 1/\sqrt3 = \sqrt I$. Vậy với dữ liệu logistic, kiểm định Wilcoxon đạt cận.
:::

Trong @fig:cgla-envelope, không kiểm định nào trong ba kiểm định đạt cận.

::: figure fig:cgla-envelope {fig=p7-cgla-envelope width=0.85}
Các độ dịch chuyển $h/\sqrt n$ của dữ liệu từ phân phối $t$ với $3$ bậc tự do, ở mức $5$ phần trăm. Đường dày là cận @eq:cgla-bound với $\sqrt I = 0.816$. Bên dưới nó là các hàm lực tiệm cận của kiểm định hạng có dấu Wilcoxon (đường nét đứt, hệ số góc $0.796$), của kiểm định dấu (đường chấm, hệ số góc $0.735$) và của kiểm định t (đường mảnh, hệ số góc $0.577$).
:::

## Một mô hình không có giới hạn chuẩn

::: proposition prop:cgla-uniform (Đầu mút của một phân phối đều) {lean="none: dựa trên def:cgla-contiguous"}
Cho $P_\theta$ là phân phối đều trên $(0, \theta)$, cho $\theta_0 > 0$ và $\theta_n = \theta_0 - h/n$ với $h \ge 0$. Gọi $M_n$ là giá trị lớn nhất trong $n$ dữ liệu, và đặt $Z_n = n (\theta_0 - M_n)$. Cho $Z$ có phân phối mũ với kỳ vọng $\theta_0$.

1. Dưới $\theta_0$ ta có $Z_n \Rightarrow Z$, và dưới $\theta_n$ ta có $Z_n \Rightarrow h + Z$.
2. Dưới $\theta_0$, với xác suất $1$ cho mỗi $n > h/\theta_0$,
$$ \frac{dP^n_{\theta_n}}{dP^n_{\theta_0}} = \Big( 1 - \frac{h}{n \theta_0} \Big)^{-n} \mathbf{1} \{ Z_n > h \} \Rightarrow e^{h/\theta_0} \, \mathbf{1} \{ Z > h \} , $$ {#eq:cgla-uniform-ratio}
và sự hội tụ là đồng thời đối với một số hữu hạn giá trị $h$ bất kỳ. Giới hạn này là tỉ số hợp lý của các phân phối của $h + Z$ và $Z$.
3. Dãy $P^n_{\theta_n}$ liền kề với $P^n_{\theta_0}$. Với $h > 0$, chiều ngược lại sai.
4. Với $n > h/\theta_0$, khoảng cách biến phân toàn phần giữa hai mẫu là $1 - (1 - \frac{h}{n \theta_0})^n$. Khoảng cách này tiến tới $1 - e^{-h/\theta_0}$.
:::

::: proof
*Phần 1.* Với $x > 0$ và $n$ lớn, ta có $P_{\theta_0}(Z_n > x) = P_{\theta_0}(M_n < \theta_0 - \frac xn) = (1 - \frac{x}{n \theta_0})^n \to e^{-x/\theta_0}$. Dưới $\theta_n$, biến $n(\theta_n - M_n) = Z_n - h$ hội tụ tới $Z$ theo cùng cách đó, vì $\theta_n \to \theta_0$.

*Phần 2.* Mật độ của mẫu dưới $\theta$ là $\theta^{-n} \mathbf{1} \{ M_n < \theta \}$, và $M_n < \theta_n$ có nghĩa là $Z_n > h$. Vậy tỉ số là $(\theta_0/\theta_n)^n \mathbf{1} \{Z_n > h\}$. Thừa số đầu tiến tới $e^{h/\theta_0}$. Hàm $z \mapsto \mathbf{1} \{z > h\}$ liên tục trừ tại $h$, và $P(Z = h) = 0$. Vậy @thm:wconv-mapping cho ta giới hạn đồng thời. Mật độ của $h + Z$ là $\frac{1}{\theta_0} e^{-(z - h)/\theta_0}$ với $z > h$, tức là $e^{h/\theta_0}$ nhân với mật độ của $Z$.

*Phần 3.* Giới hạn $V$ trong @eq:cgla-uniform-ratio có $E V = e^{h/\theta_0} P(Z > h) = 1$, và $P(V > 0) = e^{-h/\theta_0} < 1$ với $h > 0$. Bây giờ @thm:cgla-first-lemma cho ta cả hai khẳng định.

*Phần 4.* Ở nơi mật độ dưới $\theta_n$ dương, mật độ này không nhỏ hơn mật độ dưới $\theta_0$. Vậy khoảng cách là $P_{\theta_0}(M_n \ge \theta_n) = 1 - (\theta_n/\theta_0)^n$.
:::

Vậy với $h \ge 0$, các tỉ số có cùng giới hạn như với một quan sát từ một phân phối mũ có điểm đầu $h$ chưa biết. Tốc độ là $n$ chứ không phải $\sqrt n$, và ở đây không có tính chuẩn tiệm cận địa phương.

Với $\theta_0 = 1$, $h = 1$ và $n = 100$, khoảng cách là $1 - 0.99^{100} = 0.6340$, còn giới hạn là $1 - e^{-1} = 0.6321$.

::: check chk:cgla-test-bounds
1. Cho $k = 2$, cho $I$ có đường chéo $1, 1$ và các phần tử khác bằng $\rho$ với $\lvert \rho \rvert < 1$, và cho $\psi(\theta) = \theta_1$. Tìm cận. Việc không biết $\theta_2$ làm ta mất bao nhiêu?
2. Trong mô hình đó, một kiểm định chỉ giữ mức tại chính $\theta_0$. Lực giới hạn lớn nhất tại $h = (1, 1)$ là bao nhiêu?
3. Với phân phối đều, tìm giới hạn của khoảng cách biến phân toàn phần giữa hai mẫu ứng với $\theta_0$ và với $\theta_0 - h/\sqrt n$, trong đó $h > 0$.
:::
