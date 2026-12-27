---
title: "Tính chuẩn tiệm cận"
source: content/P7-mathematical-statistics/05-m-estimators/04-mzes-normality.md
source_hash: "90a4b639"
translator: agent
reviewed_by: ""
---

Gần đích, một phương trình trơn gần như tuyến tính (@fig:mzes-linearization), nên định lý giới hạn trung tâm cho phân phối của sai số.

## Các điều kiện cổ điển

Với một ánh xạ $\theta \mapsto \psi_\theta(x) \in \mathbb{R}^k$, gọi $\dot\psi_\theta(x)$ là ma trận $k \times k$ các đạo hàm riêng của nó, và gọi $\lvert \cdot \rvert$ là chuẩn toán tử đối với các ma trận.

::: definition def:mzes-classical (Các điều kiện cổ điển)
Cho $\Theta \subseteq \mathbb{R}^k$. Các hàm $\psi_\theta$ thỏa mãn *các điều kiện cổ điển* tại $\theta_0$ dưới $P$ nếu:

1. $\theta_0$ là một điểm trong của $\Theta$, và $P \psi_{\theta_0} = 0$;
2. có một hình cầu $U \subseteq \Theta$ quanh $\theta_0$ và một hàm $M$ với $P M < \infty$ sao cho với $P$-hầu hết mọi $x$, ánh xạ $\theta \mapsto \psi_\theta(x)$ khả vi liên tục trên $U$, với $\lvert \dot\psi_\theta(x) \rvert \le M(x)$;
3. $P \lvert \psi_{\theta_0} \rvert^2 < \infty$, và ma trận $V = -P \dot\psi_{\theta_0}$ khả nghịch.

Ta viết $S = P \psi_{\theta_0} \psi_{\theta_0}^{\mathsf T}$, và viết $V^{-\mathsf T}$ cho ma trận chuyển vị của $V^{-1}$.
:::

Kết quả sau đây được dùng nhiều lần. Cho $f_\theta(x)$ là một số, một vectơ hoặc một ma trận, liên tục theo $\theta \in U$, với $\lvert f_\theta \rvert \le M$ và $PM < \infty$. Nếu các $\tilde\theta_n$ đo được hội tụ về $\theta_0$ theo xác suất thì
$$ P_n f_{\tilde\theta_n} \to P f_{\theta_0} \quad \text{theo xác suất.} $$ {#eq:mzes-local-lln}
Để chứng minh, đặt $q_\delta = \sup \{ \lvert f_\theta - f_{\theta_0} \rvert : \lvert \theta - \theta_0 \rvert \le \delta \}$. Hàm này không vượt quá $2M$ và tiến tới $0$ cùng với $\delta$, nên $P q_\delta \to 0$ theo định lý hội tụ trội (@thm:mct-dominated). Khi $\lvert \tilde\theta_n - \theta_0 \rvert \le \delta$, ta có $\lvert P_n f_{\tilde\theta_n} - P_n f_{\theta_0} \rvert \le P_n q_\delta$. Theo bất đẳng thức Markov, vế phải vượt quá $\varepsilon$ với xác suất nhiều nhất là $P q_\delta / \varepsilon$. Phần còn lại là luật số lớn cho $f_{\theta_0}$.

::: theorem thm:mzes-asymptotic-normal (Tính chuẩn tiệm cận của ước lượng Z) {lean="none: Mathlib không có lý thuyết tiệm cận của ước lượng"}
Cho $\psi_\theta$ thỏa mãn các điều kiện cổ điển tại $\theta_0$. Giả sử $\hat\theta_n \to \theta_0$ theo xác suất và $P_n \psi_{\hat\theta_n} = o_P(1/\sqrt n)$. Khi đó
$$ \sqrt n \, (\hat\theta_n - \theta_0) = V^{-1} G_n \psi_{\theta_0} + o_P(1) \Rightarrow N \big( 0, V^{-1} S V^{-\mathsf T} \big) . $$ {#eq:mzes-linear}
:::

::: proof
Với xác suất tiến tới $1$, đoạn thẳng từ $\theta_0$ đến $\hat\theta_n$ nằm trong $U$. Định lý giá trị trung bình với một điểm trung gian không đúng cho các ánh xạ vào $\mathbb{R}^k$ với $k \ge 2$. Vì vậy ta lấy tích phân của đạo hàm dọc theo đoạn thẳng:
$$ \begin{aligned} P_n \psi_{\hat\theta_n} - P_n \psi_{\theta_0} &= - W_n (\hat\theta_n - \theta_0) , \\ W_n &= - \int_0^1 P_n \dot\psi_{\theta_0 + u (\hat\theta_n - \theta_0)} \, du . \end{aligned} $$ {#eq:mzes-segment}
Chứng minh của @eq:mzes-local-lln cho $f = \dot\psi$ cũng áp dụng được cho trung bình dọc theo đoạn thẳng này. Vậy $W_n \to V$ theo xác suất. Do đó $W_n$ khả nghịch với xác suất tiến tới $1$, và $W_n^{-1} \to V^{-1}$. Ta nhân @eq:mzes-segment với $\sqrt n$. Vì $P \psi_{\theta_0} = 0$, ta được $\sqrt n \, (\hat\theta_n - \theta_0) = W_n^{-1} (G_n \psi_{\theta_0} + o_P(1))$. Theo định lý giới hạn trung tâm, $G_n \psi_{\theta_0} \Rightarrow N(0, S)$, nên dãy này là $O_P(1)$, và ta có thể thay $W_n^{-1}$ bằng $V^{-1}$ với sai số $o_P(1)$. Sai số này không làm thay đổi phân phối giới hạn, theo @thm:wconv-slutsky cho mỗi dạng tuyến tính và theo @thm:chf-cramer-wold. Ánh xạ $V^{-1}$ biến $N(0, S)$ thành $N(0, V^{-1} S V^{-\mathsf T})$.
:::

::: figure fig:mzes-linearization {fig=p7-mzes-linearization width=0.8}
Với $30$ giá trị mô phỏng từ phân phối Cauchy có tâm $\theta_0 = 0$, đường cong là trung bình $P_n \psi_\theta$ của hàm điểm. Tại $\theta_0$, đường thẳng có độ cao $P_n \psi_{\theta_0} = 0.186$, và độ dốc của nó là $-V = -\frac12$. Không điểm $0.371$ của đường thẳng là $V^{-1} P_n \psi_{\theta_0}$, tức là số hạng thứ nhất của @eq:mzes-linear khi bỏ thừa số $\sqrt n$. Không điểm của đường cong là $\hat\theta_n = 0.280$.
:::

## Hợp lý cực đại

::: corollary cor:mzes-mle (Phân phối giới hạn của ước lượng hợp lý cực đại) {lean="none: Mathlib không có mô hình thống kê khả vi"}
Cho mô hình thỏa mãn các điều kiện thông tin của @def:unbi-regular trên một hình cầu quanh $\theta_0$, và cho hàm điểm $s_\theta$ thỏa mãn các điều kiện cổ điển tại $\theta_0$ dưới $P_{\theta_0}$. Khi đó $V = S = I(\theta_0)$. Nếu $\hat\theta_n \to \theta_0$ theo xác suất và $P_n s_{\hat\theta_n} = o_P(1/\sqrt n)$ thì dưới $P_{\theta_0}$
$$ \sqrt n \, (\hat\theta_n - \theta_0) = I(\theta_0)^{-1} G_n s_{\theta_0} + o_P(1) \Rightarrow N \big( 0, I(\theta_0)^{-1} \big) . $$ {#eq:mzes-mle-law}
:::

::: proof
Theo định nghĩa, $S = I(\theta_0)$. Ta chứng minh $V = I(\theta_0)$ bằng hai khai triển của $D_t = D(P_{\theta_0} \Vert P_{\theta_0 + t h})$ với $h$ cố định và $t \to 0$. Đặt $P = P_{\theta_0}$, $s = s_{\theta_0}$, $p_t = p_{\theta_0 + th}$ và $l_t = \ln (p_t/p_0)$ trên tập chung $\mathcal{X}_0$.

*Với lôgarit.* Trên $\mathcal{X}_0$, công thức Taylor cho $l_t = t h^{\mathsf T} s + t^2 \int_0^1 (1 - u) \, h^{\mathsf T} \dot s_{\theta_0 + uth} h \, du$. Ở đây $P s = 0$. Theo cận $M$ và định lý hội tụ trội,
$$ D_t = - P l_t = \tfrac12 t^2 \, h^{\mathsf T} V h + o(t^2) , \qquad \lvert l_t \rvert \le t \lvert h^{\mathsf T} s \rvert + t^2 \lvert h \rvert^2 M . $$ {#eq:mzes-first-expansion}

*Với căn bậc hai của mật độ.* Đặt $W = 2(\sqrt{p_t/p_0} - 1)$ trên $\mathcal{X}_0$. Theo phần 2 của @lem:unbi-interchange, $W/t \to h^{\mathsf T} s$ trong $L^2(P)$, nên $P W^2 = t^2 h^{\mathsf T} I(\theta_0) h + o(t^2)$. Cả hai mật độ đều tập trung trên $\mathcal{X}_0$, nên $\int_{\mathcal{X}_0} p_t \, d\mu = 1$ và
$$ P W = 2 \int_{\mathcal{X}_0} \sqrt{p_t p_0} \, d\mu - 2 = - \int_{\mathcal{X}_0} \big( \sqrt{p_t} - \sqrt{p_0} \big)^2 d\mu = - \tfrac14 P W^2 . $$
Ta có $l_t = 2 \ln(1 + \frac W2) = W - \frac14 W^2 + R$. Với $\lvert W \rvert \le 1$, chuỗi của lôgarit cho $\lvert R \rvert \le \lvert W \rvert^3$. Với $\lvert W \rvert > 1$, ta có $\lvert R \rvert \le \lvert l_t \rvert + 2 W^2$. Với $0 < \eta < 1$, ta được
$$ P \lvert R \rvert \le \eta P W^2 + 2 P W^2 \mathbf{1}\{\lvert W \rvert > \eta\} + P \lvert l_t \rvert \mathbf{1}\{\lvert W \rvert > 1\} . $$
Số hạng thứ hai là $o(t^2)$, vì $W/t$ hội tụ trong $L^2(P)$ và $P(\lvert W \rvert > \eta) \to 0$. Với số hạng thứ ba, ta cần cận trong @eq:mzes-first-expansion, vì lôgarit không bị chặn dưới tại những nơi $W < -1$. Phần chứa $M$ là $o(t^2)$. Theo bất đẳng thức Cauchy-Schwarz, phần chứa $h^{\mathsf T} s$ không vượt quá $t \, ( P (h^{\mathsf T} s)^2 \mathbf{1}\{\lvert W \rvert > 1\} )^{1/2} P(\lvert W \rvert > 1)^{1/2}$. Phần này cũng là $o(t^2)$, vì $P(\lvert W \rvert > 1) \le P W^2 = O(t^2)$. Cho $t \to 0$, rồi cho $\eta \to 0$. Ta được $P \lvert R \rvert = o(t^2)$, nên $D_t = - P W + \frac14 P W^2 + o(t^2) = \frac12 P W^2 + o(t^2) = \frac12 t^2 h^{\mathsf T} I(\theta_0) h + o(t^2)$.

Vậy $h^{\mathsf T} V h = h^{\mathsf T} I(\theta_0) h$ với mọi $h$. Ma trận $V$ đối xứng, vì $-\dot s_\theta$ là một ma trận các đạo hàm cấp hai. Do đó $V = I(\theta_0)$, và @thm:mzes-asymptotic-normal cho @eq:mzes-mle-law.
:::

Với $k = 1$, kết quả này gần với @thm:mle-asymptotic-normal. Một cận cho $\dot s_\theta$ thay cho cận của đạo hàm cấp ba, và thông tin phải liên tục ở gần $\theta_0$.

::: example ex:mzes-cauchy-law (Phân phối giới hạn cho tâm của phân phối Cauchy)
Hàm điểm là $s_\theta(x) = \frac{2u}{1 + u^2}$ với $u = x - \theta$. Đạo hàm của nó bị chặn bởi $2$, và $I = \frac12$. Vậy ước lượng hợp lý cực đại, vốn là vững theo @ex:mzes-cauchy-consistent, có $\sqrt n \, (\hat\theta_n - \theta_0) \Rightarrow N(0, 2)$.
:::

::: pitfall pit:mzes-support (Hai ma trận có thể khác nhau)
Cho $X$ bằng $1$ với xác suất $\theta^2$ và bằng $0$ trong trường hợp còn lại, và cho $\theta_0 = 0$. Dưới $P_0$, chỉ có giá trị $X = 0$ xảy ra, với $\ln p_\theta(0) = \ln(1 - \theta^2)$. Tại $\theta = 0$, đạo hàm cấp một của hàm này là $0$ và đạo hàm cấp hai là $-2$, nên $S = 0$ và $V = 2$. Tập các điểm có mật độ dương thay đổi tại $\theta_0$, nên các điều kiện thông tin không đúng.
:::

## Có không điểm, nhưng là không điểm nào?

::: proposition prop:mzes-roots (Một không điểm ở gần đích) {lean="none: Mathlib có định lý điểm bất động, nhưng không có lý thuyết về ước lượng"}
Cho $\psi_\theta$ thỏa mãn các điều kiện cổ điển tại $\theta_0$. Khi đó có $\varepsilon > 0$ sao cho, với xác suất tiến tới $1$, phương trình $P_n \psi_\theta = 0$ có đúng một nghiệm $\hat\theta_n$ thỏa mãn $\lvert \theta - \theta_0 \rvert \le \varepsilon$. Đặt $\hat\theta_n = \theta_0$ ở ngoài biến cố được dùng trong chứng minh. Khi đó $\hat\theta_n$ đo được, và $\hat\theta_n \to \theta_0$ theo xác suất.
:::

::: proof
Gọi $B$ là hình cầu đóng có tâm $\theta_0$ và bán kính $\varepsilon$, và đặt $g_n(\theta) = \theta + V^{-1} P_n \psi_\theta$. Các điểm bất động của $g_n$ chính là các nghiệm. Với $q_\varepsilon$ như trong chứng minh của @eq:mzes-local-lln cho $f = \dot\psi$, chuẩn của đạo hàm $V^{-1} (V + P_n \dot\psi_\theta)$ của $g_n$ trên $B$ không vượt quá $\lvert V^{-1} \rvert \, \big( \lvert V + P_n \dot\psi_{\theta_0} \rvert + P_n q_\varepsilon \big)$. Chọn $\varepsilon$ sao cho $\lvert V^{-1} \rvert \, P q_\varepsilon < \frac14$. Theo luật số lớn, với xác suất tiến tới $1$, chuẩn này không vượt quá $\frac12$ trên $B$, và $\lvert V^{-1} P_n \psi_{\theta_0} \rvert \le \frac\varepsilon2$. Khi đó $g_n$ là một ánh xạ co trên $B$, và $\lvert g_n(\theta) - \theta_0 \rvert \le \frac12 \lvert \theta - \theta_0 \rvert + \lvert V^{-1} P_n \psi_{\theta_0} \rvert \le \varepsilon$. Vậy $g_n$ biến $B$ vào $B$, và theo định lý điểm bất động Banach (@thm:cmap-banach), nó có đúng một điểm bất động. Điểm này là giới hạn của các bước lặp bắt đầu từ $\theta_0$, nên nó đo được. Bất đẳng thức cuối cùng với $\theta = \hat\theta_n$ cho $\lvert \hat\theta_n - \theta_0 \rvert \le 2 \lvert V^{-1} P_n \psi_{\theta_0} \rvert \to 0$.
:::

Nhưng hình cầu này phụ thuộc vào $\theta_0$, là giá trị chưa biết.

::: pitfall pit:mzes-several-zeros (Một nghiệm của phương trình hợp lý không nhất thiết là vững)
Trong mô hình Cauchy, sáu giá trị $-5.1$, $-4.3$, $0.2$, $0.9$, $6.4$, $7.0$ có hàm log hợp lý với ba cực đại địa phương, ở gần $-4.21$, $0.51$ và $6.34$. Mỗi điểm này là một không điểm của hàm điểm. Có thêm dữ liệu cũng không khắc phục được hiện tượng này [@reeds1985]. Cho $\theta_0 = 0$, và giả sử giá trị lớn nhất $X_{(n)}$ lớn hơn $3n + 1$ còn mọi giá trị khác không vượt quá $n$. Tại $\theta = X_{(n)} - 1$, giá trị lớn nhất đóng góp $1$ vào tổng các hàm điểm, và mỗi giá trị khác đóng góp một số lớn hơn $-\frac1n$. Vậy tổng dương tại điểm đó, còn tại $\theta = X_{(n)}$ thì tổng âm. Giữa hai điểm này có một không điểm lớn hơn $3n$. Xác suất của biến cố này là $n \, P(X > 3n + 1) \, P(X \le n)^{n - 1} \to \frac{1}{3 \pi} e^{-1/\pi} = 0.077$. Vậy không điểm lớn nhất không phải là một ước lượng vững.
:::

::: check chk:mzes-normality
1. Tính $V$ và $S$ cho $\psi_\theta(x) = 2(x - \theta)$. Vì sao thừa số $2$ không ảnh hưởng đến phân phối giới hạn?
2. Ta dùng giả thiết rằng mọi mật độ đều dương trên cùng một tập ở bước nào trong chứng minh của @cor:mzes-mle?
3. Với phân phối Cauchy, định lý cho sai số chuẩn nào khi $n = 200$?
:::
