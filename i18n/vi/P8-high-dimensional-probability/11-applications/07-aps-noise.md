---
title: "Nhiễu và các tập tổng quát"
source: content/P8-high-dimensional-probability/11-applications/07-aps-noise.md
source_hash: "0d4f52a6"
translator: agent
reviewed_by: ""
---

Khôi phục chính xác cần một nón có độ rộng nhỏ. Bây giờ ta chỉ biết rằng $x$ nằm trong một tập bị chặn $T$, và các phép đo có thể có sai số. Trước hết ta hỏi các lát cắt của $T$ bởi một không gian con ngẫu nhiên lớn đến mức nào.

Với một ma trận $A$ kích thước $m \times n$, hai điểm của $T$ có cùng các phép đo nếu hai điểm này nằm trong cùng một tập tịnh tiến của $\ker A$. Số
$$ \Delta_A(T) = \max \{ \lvert p - q \rvert : p, q \in T, \ A(p - q) = 0 \} $$ {#eq:aps-section-diameter}
là đường kính lớn nhất của một lát cắt $T \cap (y + \ker A)$ trên mọi $y$.

::: theorem thm:aps-section (Đường kính của một lát cắt ngẫu nhiên) {lean="none: dựa trên thm:gcp-escape"}
Cho $T \subset \mathbb{R}^n$ là một tập compact khác rỗng, và cho $A$ là một ma trận $m \times n$ có các phần tử $N(0, 1)$ độc lập, $m \ge 1$. Khi đó
$$ \mathbb{E} \Delta_A(T) \le \frac{C w(T)}{\sqrt m} , $$ {#eq:aps-section}
và $C = 9$ là đủ.
:::

::: proof
*Giá trị lớn nhất là một biến ngẫu nhiên.* Cho $A_k \to A$, và cho $p_k, q_k \in T$ thỏa mãn $A_k(p_k - q_k) = 0$ và $\lvert p_k - q_k \rvert \ge \rho$. Một dãy con hội tụ đến các điểm $p, q \in T$ với $A(p - q) = 0$ và $\lvert p - q \rvert \ge \rho$. Vậy giá trị lớn nhất tồn tại, và tập các ma trận có $\Delta_A(T) \ge \rho$ là đóng với mỗi $\rho > 0$.

*Hướng của các hiệu dài.* Đặt $w = w(T)$. Nếu $w = 0$ thì theo phần 4 của @prop:gcp-width, tập $T$ chỉ có một điểm, và cả hai vế đều là $0$. Giả sử $w > 0$, và đặt $\rho = 4w/a_m$ và
$$ V = \Big\{ \frac{h}{\lvert h \rvert} : h \in T - T, \ \lvert h \rvert \ge \rho \Big\} . $$ {#eq:aps-long-directions}
Đây là một tập con đóng của mặt cầu đơn vị. Nếu $h$ là một vectơ như trong $V$ thì $h/\lvert h \rvert$ bằng $\frac{\rho}{\lvert h \rvert} \cdot \frac h\rho$ với nhân tử thứ nhất trong $(0, 1]$. Vì $0 \in T - T$, đây là một điểm của bao lồi của $\frac1\rho (T - T)$. Vậy theo @prop:gcp-width, nếu $V$ khác rỗng thì
$$ w(V) \le \frac{w(T - T)}\rho = \frac{2w}\rho = \frac{a_m}2 . $$

*Định lý thoát.* Theo @thm:gcp-escape, ta có $\ker A \cap V = \emptyset$ với xác suất ít nhất là $1 - e^{-a_m^2/8}$. Khi đó không có $h \in T - T$ nào với $\lvert h \rvert \ge \rho$ thỏa mãn $Ah = 0$, nên $\Delta_A(T) \le \rho$. Trong trường hợp còn lại, ta dùng đường kính $\Delta(T)$ của $T$. Theo phần 4 của @prop:gcp-width, ta có $\Delta_A(T) \le \Delta(T) \le \sqrt{2\pi} \, w$. Vậy
$$ \mathbb{E} \Delta_A(T) \le \frac{4w}{a_m} + \sqrt{2\pi} \, w \, e^{-a_m^2/8} \le \frac{7.05 \, w}{a_m} , $$
vì $e^{-u} \le (2eu)^{-1/2}$ với $u > 0$. Cuối cùng, $a_m \ge \sqrt{2m/\pi}$, vì $\lvert g \rvert \ge \frac1{\sqrt m} \sum_{i \le m} \lvert g_i \rvert$.
:::

Với $m \le n$, hạt nhân hầu chắc chắn là một không gian con ngẫu nhiên có số chiều $n - m$, và mọi vị trí của không gian con này đều có khả năng như nhau. Tập $T$ không nhất thiết phải lồi hoặc đối xứng. Cận này nói về kỳ vọng. Một không gian con riêng lẻ có thể cắt $T$ theo một đoạn thẳng dài nhất, như trong @fig:aps-section, nhưng trường hợp này hiếm khi xảy ra nếu $w(T)$ nhỏ hơn $\Delta(T) \sqrt m$ nhiều.

::: figure fig:aps-section {fig=p8-aps-section width=0.85 panels=2}
(a) Một tập lồi mỏng và các dây cung dài nhất của tập này theo hai hướng. (b) Độ dài của dây cung dài nhất theo hướng $(\cos\theta, \sin\theta)$ theo $\theta$, với $\theta$ từ $0$ đến $\pi$. Nét đứt là kỳ vọng với một hướng có phân phối đều, bằng $1.47$, và giá trị lớn nhất là đường kính $3.35$.
:::

::: example ex:aps-l1-ball (Các lát cắt của hình cầu $\ell^1$)
Hình cầu $\lVert x \rVert_1 \le 1$ có đường kính $2$ và, theo @prop:gcp-width-table, có độ rộng không vượt quá $\sqrt{2 \log(2n)}$. Vậy lát cắt lớn nhất bởi một không gian con ngẫu nhiên có số đối chiều $m$ có đường kính với kỳ vọng không vượt quá $9 \sqrt{2 \log(2n)/m}$. Với $m = n/2$, số này có cỡ $\sqrt{\log(n)/n}$. Hình cầu này chứa một hình cầu Euclid bán kính $1/\sqrt n$, nên chỉ cần bỏ đi một nửa số chiều là đã loại được mọi hướng dài, sai khác một lôgarit.
:::

Vậy từ $b = Ax$, ta biết một điểm $x \in T$ với một sai số có kỳ vọng không vượt quá $C w(T)/\sqrt m$. Mọi điểm $z \in T$ với $Az = b$ đều là một ước lượng. Một sai số trong $b$ thêm vào một số hạng.

::: corollary cor:aps-noise (Khôi phục khi có nhiễu) {lean="none: dựa trên thm:gcp-escape"}
Cho $T$ và $A$ như trong @thm:aps-section và $\eta \ge 0$. Với xác suất ít nhất là $1 - e^{-m/13}$, ma trận $A$ có tính chất sau: với mọi $x, z \in T$ và $b \in \mathbb{R}^m$ thỏa mãn $\lvert Ax - b \rvert \le \eta \sqrt m$ và $\lvert Az - b \rvert \le \eta \sqrt m$, ta có
$$ \lvert x - z \rvert \le C \Big( \frac{w(T)}{\sqrt m} + \eta \Big) , $$ {#eq:aps-noise}
và $C = 6$ là đủ.
:::

Chứng minh là @exr:aps-noise. Ở đây $x$ là vectơ thật và $b - Ax$ là nhiễu, và ta chỉ biết độ lớn $\eta$ của nhiễu trên mỗi phép đo. Nhiễu có thể phụ thuộc vào $A$. Ước lượng $z$ là một điểm bất kỳ của $T$ phù hợp với dữ liệu, sai khác nhiễu, chẳng hạn một nghiệm của một quy hoạch lồi nếu $T$ lồi.

::: example ex:aps-nearly-sparse (Các vectơ gần thưa)
Cho $T$ là tập các $x$ với $\lvert x \rvert \le 1$ và $\lVert x \rVert_1 \le \sqrt s$. Tập này chứa các vectơ $s$-thưa có độ dài không vượt quá $1$ và chứa cả những vectơ không có tọa độ nào bằng $0$. Độ rộng của $T$ không vượt quá $\sqrt{2 s \log(2n)}$. Vậy số phép đo $m$ có cỡ $s \log(2n)/\eta^2$ với mức nhiễu $\eta$ cho một sai số có cỡ $\eta$. Ta có thể lấy $z$ là điểm có $\lVert z \rVert_1$ nhỏ nhất với $\lvert z \rvert \le 1$ và $\lvert Az - b \rvert \le \eta\sqrt m$. Vì $x$ cũng thỏa mãn các điều kiện này, ta có $\lVert z \rVert_1 \le \lVert x \rVert_1$, và $z \in T$. Quy hoạch này không chứa $s$.
:::

::: check chk:aps-noise
1. @thm:aps-section cho biết gì khi $m > n$, và thật ra điều gì đúng?
2. Cho $T$ là hình cầu đơn vị của $\mathbb{R}^n$. Hãy so sánh @eq:aps-section với giá trị thật khi $m \le n/2$.
3. Vì sao @cor:aps-noise không cho khôi phục chính xác khi $\eta = 0$?
:::
