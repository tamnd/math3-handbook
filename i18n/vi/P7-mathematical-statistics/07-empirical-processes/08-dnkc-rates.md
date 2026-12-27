---
title: "Tốc độ hội tụ nhờ phép bóc lớp"
source: content/P7-mathematical-statistics/07-empirical-processes/08-dnkc-rates.md
source_hash: "7fc675a4"
translator: agent
reviewed_by: ""
---

Trong Bước 2 của Mục 7.7, quá trình trên một hình cầu có độ lớn $C \delta$. Cách cắt thành các lớp vỏ như vậy dùng được cho mọi độ lớn.

## Định lý tổng quát

Cho $\Theta$ là một tập với $\theta_0 \in \Theta$, và cho $d : \Theta \to [0, \infty)$ là một hàm bất kỳ có $d(\theta_0) = 0$, được hiểu là một khoảng cách đến $\theta_0$.

::: theorem thm:dnkc-rate (Tốc độ hội tụ) {lean="none: Mathlib không có lý thuyết về ước lượng"}
Giả sử $m_\theta - m_{\theta_0}$ khả tích với mọi $\theta \in \Theta$. Cho $c, \delta_0 > 0$, $\alpha < 2$ và $r_n > 0$. Giả sử các điều kiện sau.

1. Ta có $P(m_\theta - m_{\theta_0}) \le - c \, d(\theta)^2$ nếu $d(\theta) \le \delta_0$.
2. Với $0 < \delta \le \delta_0$, có các số $\omega_n(\delta)$ sao cho
$$ E^* \sup_{d(\theta) \le \delta} \lvert G_n(m_\theta - m_{\theta_0}) \rvert \le \omega_n(\delta) , $$ {#eq:dnkc-size-function}
và $\delta \mapsto \delta^{-\alpha} \omega_n(\delta)$ là một hàm không tăng.
3. Ta có $r_n^2 \, \omega_n(1/r_n) \le \sqrt n$ và $1/r_n \le \delta_0$.
4. Ta có $d(\hat\theta_n) \to 0$ theo xác suất ngoài, và $P_n m_{\hat\theta_n} \ge P_n m_{\theta_0} - O_P(r_n^{-2})$.

Khi đó $r_n \, d(\hat\theta_n) = O_P(1)$, theo xác suất ngoài.
:::

::: proof
Ta có thể giả sử $\alpha \ge 0$, vì khi tăng $\alpha$ thì điều kiện 2 vẫn đúng. Cho $A > 0$, và giả sử sai số trong điều kiện 4 không vượt quá $A r_n^{-2}$ và $d(\hat\theta_n) \le \delta_0$. Khi $A$ lớn, xác suất của biến cố này gần $1$ với mọi $n$ lớn. Giả sử $\hat\theta_n$ thuộc lớp vỏ $2^{j-1} < r_n d(\theta) \le 2^j$ (@fig:dnkc-shells) với $c \, 4^{j-1} \ge 2A$. Khi đó
$$ \frac1{\sqrt n} \, G_n (m_{\hat\theta_n} - m_{\theta_0}) \ge - P(m_{\hat\theta_n} - m_{\theta_0}) - \frac{A}{r_n^2} \ge \frac{c \, 4^{j-1} - A}{r_n^2} \ge \frac{c \, 4^j}{8 r_n^2} . $$
Đặt $\delta = \min(2^j/r_n, \delta_0)$. Khi đó $1/r_n \le \delta \le 2^j / r_n$, nên điều kiện 2 cho $\omega_n(\delta) \le 2^{\alpha j} \omega_n(1/r_n)$. Theo bất đẳng thức Markov và điều kiện 3, xác suất ngoài của lớp vỏ này không vượt quá
$$ \frac{8 r_n^2}{c \, 4^j \sqrt n} \, 2^{\alpha j} \, \omega_n(1/r_n) \le \frac8c \, 2^{(\alpha - 2) j} . $$ {#eq:dnkc-shell}
Vì $\alpha < 2$, tổng trên các $j > j_0$ tiến tới $0$ khi $j_0 \to \infty$, đều theo $n$.
:::

::: figure fig:dnkc-shells {fig=p7-dnkc-shells width=0.85}
Các lớp vỏ cho $d(\theta) = \lvert \theta - \theta_0 \rvert$, với các đường thẳng đứng tại các khoảng cách $1/r_n$, $2/r_n$, $4/r_n$ và $8/r_n$. Đường cong nét liền là độ giảm $c \, d^2$ của kỳ vọng, và đường cong nét đứt là nhiễu $\omega_n(d)/\sqrt n$ với $\omega_n(\delta) = \sqrt\delta$. Bên ngoài đường thẳng đứng thứ nhất, độ giảm lớn hơn nhiễu.
:::

Cách cắt thành các lớp vỏ này là một **phép bóc lớp**. Để tìm tốc độ, ta cân bằng độ giảm $\delta^2$ với nhiễu $\omega_n(\delta)/\sqrt n$. Nếu $\omega_n(\delta) = C \delta^\beta$ với $\beta < 2$ thì $r_n = n^{1/(4 - 2\beta)}$, sai khác một hằng số nhân. Với $\beta = 1$, tốc độ này là $\sqrt n$, và với $\beta = \frac12$, tốc độ này là $n^{1/3}$. Birgé và Massart thu được các tốc độ từ entropy của các mô hình [@birgemassart1993].

## Khoảng tốt nhất

Khoảng có độ dài $2$ chứa nhiều quan sát nhất nằm ở đâu? Đặt $m_\theta = \mathbf{1}_{(\theta - 1, \theta + 1]}$, và gọi $\hat\theta_n$ là tâm của khoảng tốt nhất.

::: proposition prop:dnkc-cube-root (Tâm của khoảng tốt nhất) {lean="none: kết quả này dựa trên phương pháp xâu chuỗi"}
Cho $P$ có mật độ $p$ trên $\mathbb{R}$. Giả sử $\theta_0$ là điểm duy nhất tại đó hàm $\theta \mapsto P m_\theta = P(\theta - 1 < X \le \theta + 1)$ đạt giá trị lớn nhất. Giả sử $p$ liên tục ở gần $\theta_0 - 1$ và $\theta_0 + 1$ và có đạo hàm tại hai điểm này với
$$ V = p'(\theta_0 - 1) - p'(\theta_0 + 1) > 0 . $$ {#eq:dnkc-cube-v}
Nếu $P_n m_{\hat\theta_n} \ge \sup_\theta P_n m_\theta - O_P(n^{-2/3})$ thì $\hat\theta_n - \theta_0 = O_P(n^{-1/3})$.
:::

::: proof
*Tính vững.* Các khoảng $(\theta - 1, \theta + 1]$ với $\theta$ hữu tỉ cho quy tắc về cận trên đúng: ta cho $\theta$ giảm dần đến giới hạn của nó. Vậy $\sup_\theta \lvert (P_n - P) m_\theta \rvert \to 0$ hầu chắc chắn, theo @thm:dnkc-gc-vc. Hàm $M(\theta) = P m_\theta$ liên tục, tiến tới $0$ khi $\lvert \theta \rvert \to \infty$, và $M(\theta_0) > 0$. Vậy cực đại duy nhất của hàm này là tách biệt, và ta áp dụng được @thm:mzes-argmax.

*Điều kiện 1.* Ở gần $\theta_0$, ta có $M'(\theta) = p(\theta + 1) - p(\theta - 1)$. Đạo hàm này bằng $0$ tại điểm cực đại và có đạo hàm $-V$ tại đó, nên $M(\theta) = M(\theta_0) - \frac12 V (\theta - \theta_0)^2 + o((\theta - \theta_0)^2)$. Điều kiện 1 được thỏa mãn với $d(\theta) = \lvert \theta - \theta_0 \rvert$ và $c = \frac V4$.

*Điều kiện 2.* Cho $\delta \le \delta_0 < 1$. Với $\theta_0 < \theta \le \theta_0 + \delta$, ta có
$$ m_\theta - m_{\theta_0} = \mathbf{1}_{(\theta_0 + 1, \, \theta + 1]} - \mathbf{1}_{(\theta_0 - 1, \, \theta - 1]} , $$
và với $\theta < \theta_0$, đây là một hiệu có cùng dạng. Vậy các hàm này đến từ bốn lớp khoảng. Trong mỗi lớp, với hai khoảng bất kỳ, luôn có một khoảng chứa khoảng kia, nên số chiều VC của lớp không vượt quá $1$. Tất cả các khoảng này là tập con của tập $A_\delta$ gồm các điểm có khoảng cách đến $\theta_0 - 1$ hoặc đến $\theta_0 + 1$ không vượt quá $\delta$. Với hàm bao $\mathbf{1}_{A_\delta}$, các bất đẳng thức @eq:dnkc-subgraph-bound và @eq:dnkc-size cho mỗi lớp một cận không vượt quá một hằng số nhân với $P(A_\delta)^{1/2}$. Vì $p$ bị chặn ở gần hai điểm đó, ta có $P(A_\delta) \le C_1 \delta$. Tổng của bốn cận là $\omega_n(\delta) = C \sqrt\delta$, và $\alpha = \frac12$.

*Tốc độ.* Điều kiện 3 được thỏa mãn với $r_n = (n / C^2)^{1/3}$ và $n$ lớn.
:::

Ở đây, quá trình trên các hình cầu nhỏ lớn hơn vì $m_\theta$ có bước nhảy: hàm này thay đổi một lượng $1$ trên một tập có khối lượng cấp $\delta$.

::: theorem thm:dnkc-kim-pollard (Phân phối giới hạn của khoảng tốt nhất, phát biểu mà không chứng minh) {lean="none: Mathlib không có loại hội tụ yếu này"}
Trong @prop:dnkc-cube-root, giả sử $P_n m_{\hat\theta_n} \ge \sup_\theta P_n m_\theta - o_P(n^{-2/3})$, và đặt $a = p(\theta_0 - 1) + p(\theta_0 + 1) > 0$. Cho $W(t)$ và $W(-t)$ với $t \ge 0$ là hai chuyển động Brown độc lập có $W(0) = 0$. Khi đó
$$ n^{1/3} (\hat\theta_n - \theta_0) \Rightarrow \operatorname*{arg\,max}_{t \in \mathbb{R}} \Big( \sqrt a \, W(t) - \tfrac12 V t^2 \Big) . $$ {#eq:dnkc-chernoff}
:::

Các phân phối giới hạn có dạng này được gọi là **tiệm cận căn bậc ba**. Chernoff [@chernoff1964] đã tìm ra phân phối cho ước lượng này, và Kim và Pollard [@kimpollard1990] đã chứng minh một định lý tổng quát. Bootstrap thông thường, tức là bootstrap rút mẫu từ $P_n$, không cho phân phối giới hạn này. Cattaneo, Jansson và Nagasawa đưa ra một tiêu chuẩn đã thay đổi mà với nó bootstrap cho phân phối giới hạn này [@cattaneo2020].

::: example ex:dnkc-best-interval (Tâm của khoảng tốt nhất với dữ liệu chuẩn)
Với $N(0, 1)$, ta có $\theta_0 = 0$ và $a = V = 2 p(1) = 0.4839$. Bảng dưới đây ghi căn bậc hai của trung bình bình phương sai số trong $500$ mẫu mô phỏng, cho tâm của khoảng tốt nhất và cho trung vị.

| $n$ | $100$ | $1000$ | $10{,}000$ |
| --- | --- | --- | --- |
| khoảng tốt nhất | $0.225$ | $0.107$ | $0.049$ |
| trung vị | $0.124$ | $0.037$ | $0.013$ |

Khi dữ liệu nhiều gấp $100$ lần, sai số thứ nhất giảm $4.6$ lần, gần với $100^{1/3} = 4.64$, và sai số thứ hai giảm $9.7$ lần, gần với $100^{1/2} = 10$ (@fig:dnkc-cube-root).
:::

::: figure fig:dnkc-cube-root {fig=p7-dnkc-cube-root width=0.8}
Sai số trong $500$ mẫu mô phỏng từ $N(0, 1)$, trên các thang logarit: tâm của khoảng tốt nhất (điểm tô đặc) và trung vị (điểm rỗng). Đường thẳng nét liền có hệ số góc $-\frac13$ và đường thẳng nét đứt có hệ số góc $-\frac12$.
:::

::: check chk:dnkc-rates
1. Chứng minh của @thm:dnkc-rate dùng $\alpha < 2$ ở đâu?
2. Tìm tốc độ ứng với $\omega_n(\delta) = \sqrt{\delta}$ nếu trong điều kiện 1 có $c \, d(\theta)$ thay cho $c \, d(\theta)^2$.
3. Trong @prop:dnkc-cube-root, cho $p$ là mật độ đều trên $[-1, 1]$. Vì sao không áp dụng được mệnh đề này, và $\theta_0$ là số nào?
:::
