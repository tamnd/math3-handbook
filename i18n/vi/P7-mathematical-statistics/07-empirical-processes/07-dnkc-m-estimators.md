---
title: "Trở lại với các ước lượng M"
source: content/P7-mathematical-statistics/07-empirical-processes/07-dnkc-m-estimators.md
source_hash: "f56760c8"
translator: agent
reviewed_by: ""
---

Mục 5.7 dùng tính lồi của một tiêu chuẩn. Ở đây, một cận cho quá trình thực nghiệm trên các hình cầu nhỏ thay cho tính chất đó. Từ đây trở đi, $F$ lại là một hàm bao.

::: theorem thm:dnkc-lipschitz (Phân phối giới hạn cho các tiêu chuẩn Lipschitz) {lean="none: kết quả này dựa trên phương pháp xâu chuỗi"}
Cho $\Theta \subseteq \mathbb{R}^k$ chứa hình cầu $\lvert \theta - \theta_0 \rvert \le \delta_0$ với $\delta_0 > 0$, và cho $m_\theta$ là các hàm đo được có $P \lvert m_\theta \rvert < \infty$ với $\theta$ trong hình cầu này. Giả sử các điều kiện sau.

1. Có một hàm đo được $L : S \to [0, \infty)$ sao cho $P L^2 < \infty$ và $\lvert m_\theta - m_{\theta'} \rvert \le L \, \lvert \theta - \theta' \rvert$ với mọi $\theta, \theta'$ trong hình cầu.
2. Có một hàm $\dot m : S \to \mathbb{R}^k$ sao cho $P \lvert \dot m \rvert^2 < \infty$ và $\lVert m_\theta - m_{\theta_0} - (\theta - \theta_0)^{\mathsf T} \dot m \rVert_{P,2} = o(\lvert \theta - \theta_0 \rvert)$ khi $\theta \to \theta_0$.
3. Có một ma trận đối xứng xác định dương $V$ sao cho $P m_\theta = P m_{\theta_0} - \frac12 (\theta - \theta_0)^{\mathsf T} V (\theta - \theta_0) + o(\lvert \theta - \theta_0 \rvert^2)$.
4. Ta có $\hat\theta_n \to \theta_0$ theo xác suất, và $P_n m_{\hat\theta_n} \ge \sup_\theta P_n m_\theta - o_P(1/n)$ với cận trên đúng lấy trên hình cầu.

Khi đó $\sqrt n \, (\hat\theta_n - \theta_0) = V^{-1} G_n \dot m + o_P(1)$, và do đó
$$ \sqrt n \, (\hat\theta_n - \theta_0) \Rightarrow N \big( 0, \, V^{-1} P(\dot m \dot m^{\mathsf T}) \, V^{-1} \big) . $$ {#eq:dnkc-lipschitz-law}
:::

Điều kiện 2 đòi hỏi một đạo hàm theo trung bình bình phương, nên hàm $\theta \mapsto m_\theta(x)$ có thể có các điểm gãy.

::: proof
Các điều kiện 2 và 3 cho $P \dot m = 0$. Nếu $P L^2 = 0$ thì $P m_\theta$ là hằng số ở gần $\theta_0$, trái với điều kiện 3. Vậy $P L^2 > 0$.

*Bước 1: các hình cầu nhỏ.* Với $0 < \delta \le \delta_0$, cho $\mathcal{M}_\delta$ gồm các hàm $m_\theta - m_{\theta_0}$ có $\lvert \theta - \theta_0 \rvert \le \delta$. Lớp này có hàm bao $\delta L$ và thỏa mãn quy tắc về cận trên đúng. Theo điều kiện 1, một lưới của hình cầu với bán kính $\varepsilon \delta$ cho một lưới của $\mathcal{M}_\delta$ với bán kính $\varepsilon \lVert \delta L \rVert_{Q,2}$ đối với mọi $Q$. Vậy theo @prop:rmn-volume
$$ N \big( \mathcal{M}_\delta, L_2(Q), \varepsilon \lVert \delta L \rVert_{Q,2} \big) \le (3/\varepsilon)^k , \qquad 0 < \varepsilon \le 1 . $$ {#eq:dnkc-ball-covering}
Do đó các hàm $J$ của tất cả các lớp này có một cận chung $\bar J$ với $\bar J(a) \to 0$ khi $a \to 0$, và theo @eq:dnkc-size, có một hằng số $C$ sao cho
$$ E \sup_{\lvert \theta - \theta_0 \rvert \le \delta} \lvert G_n(m_\theta - m_{\theta_0}) \rvert \le C \delta \qquad \text{với mọi } n \text{ và } \delta \le \delta_0 . $$ {#eq:dnkc-ball}

*Bước 2: tốc độ.* Theo điều kiện 3, có $c > 0$ và $\delta_1 \le \delta_0$ sao cho $P(m_\theta - m_{\theta_0}) \le - c \lvert \theta - \theta_0 \rvert^2$ với $\lvert \theta - \theta_0 \rvert \le \delta_1$. Ta cắt hình cầu này thành các lớp vỏ $2^{j-1} < \sqrt n \, \lvert \theta - \theta_0 \rvert \le 2^j$. Giả sử $\hat\theta_n$ thuộc lớp vỏ $j$ và sai số trong điều kiện 4 không vượt quá $\frac1n$. Khi đó
$$ - \tfrac1n \le P_n (m_{\hat\theta_n} - m_{\theta_0}) \le - c \, \frac{4^{j-1}}{n} + \frac1{\sqrt n} \, G_n (m_{\hat\theta_n} - m_{\theta_0}) . $$
Nếu $c \, 4^{j-1} \ge 2$ thì $G_n(m_{\hat\theta_n} - m_{\theta_0}) \ge c \, 4^{j-1} / (2 \sqrt n)$. Theo bất đẳng thức Markov và @eq:dnkc-ball với $\delta = 2^j / \sqrt n$ (hoặc $\delta_1$, nếu số này nhỏ hơn), xác suất của biến cố này không vượt quá
$$ \frac{C \, 2^j}{\sqrt n} \cdot \frac{2 \sqrt n}{c \, 4^{j-1}} = \frac{8 C}{c} \, 2^{-j} . $$
Tổng trên các $j > j_0$ là $\frac{8C}{c} 2^{-j_0}$, với mọi $n$. Cùng với điều kiện 4, ta được $\hat h_n = \sqrt n \, (\hat\theta_n - \theta_0) = O_P(1)$.

*Bước 3: quá trình là tuyến tính.* Với $R > 0$ và $\lvert h \rvert \le R$, đặt
$$ Z_n(h) = G_n \big( \sqrt n \, ( m_{\theta_0 + h/\sqrt n} - m_{\theta_0} ) \big) - h^{\mathsf T} G_n \dot m . $$
Khi đó $\sup_{\lvert h \rvert \le R} \lvert Z_n(h) \rvert \to 0$ theo xác suất. Thật vậy, với một $h$ cố định, phương sai của $Z_n(h)$ tiến tới $0$ theo điều kiện 2. Các hàm trong số hạng thứ nhất tạo thành lớp $\sqrt n \, \mathcal{M}_{R/\sqrt n}$ với hàm bao $R L$, và hai hàm trong lớp ứng với $\lvert h - h' \rvert \le \eta$ khác nhau nhiều nhất là $\eta L = \frac\eta R \cdot R L$. Vậy @lem:dnkc-maximal cho
$$ E \sup_{\lvert h - h' \rvert \le \eta} \lvert Z_n(h) - Z_n(h') \rvert \le 52 \, \bar J(\eta/R) \, R \, \lVert L \rVert_{P,2} + \eta \, E \lvert G_n \dot m \rvert . $$
Ở đây $E \lvert G_n \dot m \rvert \le (P \lvert \dot m \rvert^2)^{1/2}$. Cận này không phụ thuộc vào $n$ và tiến tới $0$ khi $\eta \to 0$. So sánh $h$ với một lưới hữu hạn của hình cầu có bán kính $\eta$, cho $n \to \infty$ rồi cho $\eta \to 0$.

*Bước 4: điểm cao nhất.* Đặt $U_n = G_n \dot m$. Theo điều kiện 3 và Bước 3, đều theo $\lvert h \rvert \le R$,
$$ n P_n ( m_{\theta_0 + h/\sqrt n} - m_{\theta_0} ) = h^{\mathsf T} U_n - \tfrac12 h^{\mathsf T} V h + o_P(1) . $$ {#eq:dnkc-quadratic}
Khi bỏ sai số, vế phải là $\frac12 h_n^{\mathsf T} V h_n - \frac12 (h - h_n)^{\mathsf T} V (h - h_n)$ với $h_n = V^{-1} U_n$. Cả $\hat h_n$ và $h_n$ đều là $O_P(1)$, nên với xác suất gần $1$, chúng thuộc hình cầu $\lvert h \rvert \le R$ khi $R$ lớn. Trong hình cầu đó, vế trái tại $\hat h_n$ ít nhất bằng vế trái tại $h_n$ trừ đi $o_P(1)$. Vậy $(\hat h_n - h_n)^{\mathsf T} V (\hat h_n - h_n) = o_P(1)$, và $\hat h_n - h_n = o_P(1)$. Theo @thm:lind-multivariate, $U_n \Rightarrow N(0, P \dot m \dot m^{\mathsf T})$.
:::

::: example ex:dnkc-lipschitz (Ba tiêu chuẩn có điểm gãy)
Theo định lý hội tụ trội, điều kiện 2 được thỏa mãn nếu $\theta \mapsto m_\theta(x)$ có đạo hàm $\dot m(x)$ tại $\theta_0$ với hầu hết mọi $x$.

1. *Trung vị.* Đặt $m_\theta(x) = \lvert x \rvert - \lvert x - \theta \rvert$, và giả sử hàm phân phối của dữ liệu có đạo hàm $f(\theta_0) > 0$ tại trung vị $\theta_0$. Khi đó $L = 1$, $\dot m = \operatorname{sgn}(x - \theta_0)$ và $V = 2 f(\theta_0)$.
2. *Tiêu chuẩn Huber* với ngưỡng $b$. Đặt $h(u) = \frac12 u^2$ với $\lvert u \rvert \le b$ và $h(u) = b \lvert u \rvert - \frac12 b^2$ với các $u$ còn lại. Đặt $m_\theta(x) = h(x) - h(x - \theta)$, và giả sử $\theta_0$ cực đại hóa $P m_\theta$. Khi đó $L = b$, và $\dot m$ là $x - \theta_0$ bị cắt ở $-b$ và $b$. Nếu các điểm $\theta_0 \pm b$ không có khối lượng thì $V = P(\lvert X - \theta_0 \rvert < b)$, và số này phải dương.
3. *Sai số tuyệt đối.* Cho $Y = z^{\mathsf T} \beta_0 + e$ với $z$ và $e$ ngẫu nhiên và độc lập, trong đó $E \lvert z \rvert^2 < \infty$ và $E z z^{\mathsf T}$ khả nghịch. Giả sử phân phối của $e$ có trung vị $0$ và có hàm phân phối với đạo hàm $f(0) > 0$ tại $0$. Với $m_\beta = \lvert Y \rvert - \lvert Y - z^{\mathsf T} \beta \rvert$, ta được $L = \lvert z \rvert$, $\dot m = z \operatorname{sgn}(e)$ và $V = 2 f(0) \, E z z^{\mathsf T}$. Điều kiện 3 suy ra từ định lý hội tụ trội, vì $E( \lvert e - s \rvert - \lvert e \rvert ) \le C s^2$ với mọi $s$.
:::

Các tiêu chuẩn này là lõm, nên phương pháp của Mục 5.7 cũng dùng được cho chúng. Tiêu chuẩn tiếp theo không lõm.

::: example ex:dnkc-cut-criterion (Khoảng cách có ngưỡng)
Đặt $m_\theta(x) = - \min(\lvert x - \theta \rvert, c)$. Giả sử dữ liệu có mật độ liên tục $f$ đối xứng quanh $0$ và giảm ngặt trên $[0, \infty)$. Khi đó $P m_\theta = - \int_0^c P(\lvert X - \theta \rvert > t) \, dt$ đạt giá trị lớn nhất tại một điểm duy nhất là $0$. Gọi $\hat\theta_n$ là điểm cực đại hóa $P_n m_\theta$ trên $[-A, A]$. Theo @ex:dnkc-criteria và @thm:mzes-argmax, ước lượng này là vững. Các điều kiện 1 đến 3 được thỏa mãn với $L = 1$, $\dot m = \operatorname{sgn}(x) \mathbf{1}\{\lvert x \rvert < c\}$ và $V = 2 (f(0) - f(c))$. Phương sai của phân phối giới hạn là
$$ \frac{P(\lvert X \rvert < c)}{4 \, (f(0) - f(c))^2} . $$
Với $N(0, 1)$ và $c = 2$, số này là $0.9545 / 0.6899^2 = 2.005$. Trung vị có $\pi/2 = 1.571$.
:::

::: check chk:dnkc-m-estimators
1. Bước nào của chứng minh không còn đúng nếu ta chỉ biết rằng $P L < \infty$?
2. Trong @ex:dnkc-cut-criterion, cho $f$ là mật độ đều trên $[-3, 3]$ và $c = 2$. Điều kiện nào không được thỏa mãn?
3. Giả sử $P_n m_{\hat\theta_n} \ge \sup_\theta P_n m_\theta - \frac1n$. Khi đó chứng minh vẫn cho ta kết luận gì?
:::
