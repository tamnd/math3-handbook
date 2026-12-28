---
title: "Định lý minimax tiệm cận địa phương"
source: content/P7-mathematical-statistics/12-convolution-theorem/06-cvlm-local-minimax.md
source_hash: "6aedfbd0"
translator: agent
reviewed_by: ""
---

Bây giờ ta chấp nhận mọi dãy ước lượng, kể cả những dãy không có phân phối giới hạn nào.

## Định lý

Kết quả tiếp theo là **định lý minimax tiệm cận địa phương**.

::: theorem thm:cvlm-minimax (Minimax tiệm cận địa phương) {lean="none: không có trong Mathlib"}
Cho mô hình có tính chuẩn tiệm cận địa phương tại điểm trong $\theta_0$ của $\Theta \subseteq \mathbb{R}^k$, với $I$ khả nghịch. Cho $\psi \colon \Theta \to \mathbb{R}^m$ khả vi tại $\theta_0$, cho $\ell$ có hình bát và $Z \sim N(0, \dot\psi I^{-1} \dot\psi^{\mathsf T})$. Khi đó với mọi dãy ước lượng $T_n$
$$ \sup_J \, \liminf_{n \to \infty} \, \max_{h \in J} \, E_{n,h} \, \ell \Big( \sqrt n \, \big( T_n - \psi(\theta_0 + \tfrac{h}{\sqrt n}) \big) \Big) \ge E \, \ell(Z) , $$ {#eq:cvlm-minimax}
trong đó $J$ chạy trên mọi tập con hữu hạn của $\mathbb{R}^k$.
:::

Tập $J$ được chọn trước khi cho $n \to \infty$. Vậy với mọi số $b < E \, \ell(Z)$, có một tập hữu hạn các điểm $h$ sao cho với mọi $n$ đủ lớn, rủi ro tại một trong các tham số $\theta_0 + h/\sqrt n$ lớn hơn $b$. Rủi ro lớn nhất trên một lân cận cố định của $\theta_0$ cũng có tính chất này.

*Kế hoạch của chứng minh.*

1. Giá trị lớn nhất trên $J$ ít nhất bằng trung bình theo một phân phối tiên nghiệm trên $J$.
2. Tổn thất kỳ vọng nhỏ nhất ứng với một tiên nghiệm hữu hạn là một hàm liên tục của các tỉ số hợp lý. Các tỉ số này có phân phối giới hạn.
3. Một tiên nghiệm trên một lưới mịn thay cho tiên nghiệm chuẩn $N(0, \tau^2 \mathbf{1}_k)$.
4. Tiên nghiệm chuẩn cho ta $r_\tau$ của Mục 12.5. Sau đó cho $\tau \to \infty$.

## Rủi ro Bayes trong giới hạn

Với một tập hữu hạn $J$, các trọng số $\pi_h > 0$ có tổng $1$ và một hàm Borel $\ell_* \colon \mathbb{R}^m \to [0, K]$, đặt
$$ G(z) = \inf_{a \in \mathbb{R}^m} \sum_{h \in J} \pi_h z_h \, \ell_*(a - \dot\psi h) , \qquad z \in [0, \infty)^J . $$ {#eq:cvlm-g}
Nếu $z_h$ là tỉ số hợp lý của $h$ đối với $0$, thì $G(z)$ là tổn thất hậu nghiệm của hành động tốt nhất, sai khác một thừa số. Trong giới hạn, tỉ số hợp lý của $h$ đối với $0$ là, với $\Delta \sim N(0, I)$,
$$ \Lambda(h) = e^{h^{\mathsf T} \Delta - \frac12 h^{\mathsf T} I h} . $$ {#eq:cvlm-ratio}

::: lemma lem:cvlm-bayes-limit (Rủi ro Bayes trong giới hạn) {lean="none: dựa trên thm:cgla-lan"}
Cho mô hình có tính chuẩn tiệm cận địa phương tại $\theta_0$. Cho $a_n$ là các vectơ ngẫu nhiên trong $\mathbb{R}^m$, là hàm của dữ liệu và có thể của một số ngẫu nhiên độc lập. Khi đó
$$ \liminf_{n \to \infty} \sum_{h \in J} \pi_h E_{n,h} \, \ell_*(a_n - \dot\psi h) \ge E \, G \big( (\Lambda(h))_{h \in J} \big) . $$ {#eq:cvlm-bayes-limit}
:::

::: proof
*Hàm $G$ liên tục.* Với mỗi $a$, tổng trong @eq:cvlm-g thay đổi nhiều nhất $K \sum_h \pi_h \lvert z_h - z_h' \rvert$ nếu ta thay $z$ bằng $z'$. Infimum của các hàm có tính chất này cũng có tính chất đó.

*Cận với mỗi $n$.* Gọi $\Lambda_n(h)$ là tỉ số hợp lý với $n$ dữ liệu, tức là mật độ của phần của $P^n_{\theta_0 + h/\sqrt n}$ có mật độ đối với $P^n_{\theta_0}$. Vì $\ell_* \ge 0$,
$$ E_{n,h} \, \ell_*(a_n - \dot\psi h) \ge E_{n,0} \big[ \Lambda_n(h) \, \ell_*(a_n - \dot\psi h) \big] . $$
Ta nhân với $\pi_h$ rồi cộng lại. Biểu thức dưới dấu kỳ vọng ít nhất bằng $G((\Lambda_n(h))_h)$ với mọi $a_n$. Vậy tổng trong @eq:cvlm-bayes-limit ít nhất bằng $E_{n,0} \, G((\Lambda_n(h))_h)$.

*Giới hạn.* Theo @eq:cgla-lan, ta có $\ln \Lambda_n(h) = h^{\mathsf T} \Delta_n - \frac12 h^{\mathsf T} I h + o_P(1)$ dưới $\theta_0$ với mỗi $h$ trong số hữu hạn các $h \in J$, với cùng một dãy $\Delta_n \Rightarrow \Delta$. Vậy $(\Lambda_n(h))_{h \in J} \Rightarrow (\Lambda(h))_{h \in J}$ theo @thm:wconv-slutsky và @thm:wconv-mapping. Hàm $G$ liên tục và không âm, nên lập luận của @eq:cvlm-lsc áp dụng được cho hàm này.
:::

## Chứng minh

Hàm tổn thất phải cho phép dời đối số một đoạn nhỏ. Với $\varepsilon > 0$, *bao dưới* của $\ell$ là
$$ \ell_\varepsilon(x) = \inf_{\lvert y - x \rvert \le \varepsilon} \ell(y) . $$ {#eq:cvlm-envelope}
Một hàm nửa liên tục dưới có giá trị nhỏ nhất trên mỗi hình cầu đóng, nên infimum này đạt được. Suy ra $\{\ell_\varepsilon \le c\}$ là tập mọi tổng của một điểm thuộc $\{\ell \le c\}$ và một điểm thuộc hình cầu $\{\lvert y \rvert \le \varepsilon\}$. Một tập như vậy đóng, lồi và đối xứng, nên $\ell_\varepsilon$ có hình bát. Ta cần thêm ba tính chất:

- ta có $\ell(x) \ge \ell_\varepsilon(x')$ nếu $\lvert x - x' \rvert \le \varepsilon$;
- ta có $\ell_\varepsilon(x) \ge \ell_{2 \varepsilon}(x')$ nếu $\lvert x - x' \rvert \le \varepsilon$;
- giá trị $\ell_\varepsilon(x)$ tăng đến $\ell(x)$ khi $\varepsilon$ giảm về $0$.

Để có tính chất cuối, viết $\ell_\varepsilon(x) = \ell(y_\varepsilon)$ với $\lvert y_\varepsilon - x \rvert \le \varepsilon$. Khi đó $\liminf \ell(y_\varepsilon) \ge \ell(x)$, vì $\ell$ nửa liên tục dưới.

::: proof (Chứng minh @thm:cvlm-minimax)
Gọi $r$ là vế trái của @eq:cvlm-minimax. Cố định $K, \varepsilon, \tau > 0$, và đặt $\ell^K = \min \{\ell, K\}$. Hàm tổn thất này có hình bát, và các bao dưới $\ell^K_\varepsilon$ của nó cũng vậy.

*Bước 1: một tiên nghiệm hữu hạn.* Cho $J$ hữu hạn với các trọng số $\pi_h$, và đặt $a_n = \sqrt n \, (T_n - \psi(\theta_0))$. Theo @eq:cvlm-target, sai số tại $h$ khác $a_n - \dot\psi h$ một lượng nhỏ hơn $\varepsilon$ với mọi $h \in J$, nếu $n$ đủ lớn. Khi đó tổn thất tại $h$ ít nhất bằng $\ell^K_\varepsilon(a_n - \dot\psi h)$. Giá trị lớn nhất ít nhất bằng trung bình. Vậy @lem:cvlm-bayes-limit với $\ell_* = \ell^K_\varepsilon$ cho
$$ r \ge E \, \inf_a \sum_{h \in J} \pi_h \Lambda(h) \, \ell^K_\varepsilon(a - \dot\psi h) . $$ {#eq:cvlm-step-one}

*Bước 2: lưới.* Gọi $p$ là mật độ của $N(0, \tau^2 \mathbf{1}_k)$, và cho $Q$ là một hình lập phương quanh $0$. Chia $Q$ thành các hình lập phương nhỏ bằng nhau $Q_j$ có tâm $h_j$, nhỏ đến mức $\lvert \dot\psi (h - h_j) \rvert \le \varepsilon$ với $h \in Q_j$. Lấy $J$ là tập các tâm, với các trọng số $\pi_j = \int_{Q_j} p / \int_Q p \ge \int_{Q_j} p$. Với $h \in Q_j$, ta có $\ell^K_\varepsilon(a - \dot\psi h_j) \ge \ell^K_{2 \varepsilon}(a - \dot\psi h)$. Vậy với mọi $a$
$$ \begin{aligned} & \sum_j \pi_j \Lambda(h_j) \, \ell^K_\varepsilon(a - \dot\psi h_j) \\ & \quad \ge \sum_j \int_{Q_j} p(h) \Lambda(h_j) \, \ell^K_{2 \varepsilon}(a - \dot\psi h) \, dh \\ & \quad \ge \int_{\mathbb{R}^k} p(h) \Lambda(h) \, \ell^K_{2 \varepsilon}(a - \dot\psi h) \, dh - K (B_1 + B_2) , \end{aligned} $$
với hai sai số
$$ B_1 = \int_{\mathbb{R}^k \setminus Q} p(h) \Lambda(h) \, dh , \qquad B_2 = \sum_j \int_{Q_j} p(h) \lvert \Lambda(h) - \Lambda(h_j) \rvert \, dh . $$
Hai sai số này không phụ thuộc vào $a$. Thứ nhất, $E \Lambda(h) = 1$, nên $E B_1 = \int_{\mathbb{R}^k \setminus Q} p$, và số này nhỏ nếu hình lập phương lớn. Thứ hai, $E \Lambda(h) \Lambda(g) = e^{h^{\mathsf T} I g}$, và do đó
$$ E \big( \Lambda(h) - \Lambda(g) \big)^2 = e^{h^{\mathsf T} I h} - 2 e^{h^{\mathsf T} I g} + e^{g^{\mathsf T} I g} . $$
Đây là một hàm liên tục trên $Q \times Q$, bằng $0$ khi $g = h$. Vậy nếu các hình lập phương $Q_j$ nhỏ, thì $E \lvert \Lambda(h) - \Lambda(h_j) \rvert$ nhỏ đồng thời với mọi $j$ và mọi $h \in Q_j$, và khi đó $E B_2$ nhỏ.

*Bước 3: tiên nghiệm chuẩn.* Theo @eq:cvlm-shift-ratio, $\Lambda(h)$ là tỉ số hợp lý trong thí nghiệm $N(h, I^{-1})$ tại quan sát $I^{-1} \Delta$. Vậy, xét theo $h$, hàm $p(h) \Lambda(h)$ là một số $c(\Delta)$ nhân với mật độ của $N(V_\tau \Delta, V_\tau)$. Theo @eq:cvlm-posterior-loss cho hàm tổn thất $\ell^K_{2 \varepsilon}$, với mọi $a$,
$$ \int p(h) \Lambda(h) \, \ell^K_{2 \varepsilon}(a - \dot\psi h) \, dh \ge c(\Delta) \, E \, \ell^K_{2 \varepsilon}(Z_\tau) , $$
trong đó $Z_\tau$ là vectơ của @eq:cvlm-bayes-risk. Ở đây $c(\Delta) = \int p(h) \Lambda(h) \, dh$, và $E \, c(\Delta) = 1$. Ta lấy infimum theo $a$ rồi lấy kỳ vọng trong @eq:cvlm-step-one. Với mỗi hình lập phương $Q$, ta cho lưới mịn dần, sau đó cho $Q$ lớn dần. Kết quả là
$$ r \ge E \, \ell^K_{2 \varepsilon}(Z_\tau) . $$ {#eq:cvlm-step-three}

*Bước 4: các giới hạn cuối cùng.* Cho $\tau \to \infty$. Theo @thm:cvlm-gaussian-minimax cho hàm tổn thất $\ell^K_{2 \varepsilon}$, ta được $r \ge E \, \ell^K_{2 \varepsilon}(Z)$. Cho $\varepsilon \to 0$, rồi cho $K \to \infty$. Trong hai giới hạn này, các hàm tổn thất tăng lần lượt đến $\ell^K$ và đến $\ell$. Theo định lý hội tụ đơn điệu, $r \ge E \, \ell(Z)$.
:::

## Cận đạt được

::: corollary cor:cvlm-attained (Các ước lượng đạt cận) {lean="none: dựa trên thm:cvlm-minimax"}
Cho $T_n$ là ước lượng chính quy của $\psi$ tại $\theta_0$, với phân phối giới hạn là phân phối $N(0, \Sigma)$ của $Z$. Cho $\ell$ bị chặn và có hình bát. Giả sử $\ell$ liên tục, hoặc $\dot\psi$ có hạng $m$. Khi đó với mọi $h$
$$ E_{n,h} \, \ell \Big( \sqrt n \, \big( T_n - \psi(\theta_0 + \tfrac{h}{\sqrt n}) \big) \Big) \to E \, \ell(Z) . $$ {#eq:cvlm-attained}
Vậy trong @eq:cvlm-minimax, dấu bằng xảy ra với $T_n$.
:::

::: proof
Sai số hội tụ theo phân phối đến $Z$ dưới $\theta_0 + h/\sqrt n$. Một hàm bị chặn, liên tục bên ngoài một tập mà $Z$ thuộc vào với xác suất $0$, giữ nguyên giới hạn (@thm:wconv-mapping). Trường hợp thứ nhất đã xong.

Trong trường hợp thứ hai, $\Sigma$ khả nghịch, nên $Z$ có mật độ. Ta chỉ ra rằng $\ell$ liên tục bên ngoài một tập có độ đo Lebesgue $0$. Giả sử $\ell$ không liên tục tại $x$. Vì $\ell$ nửa liên tục dưới, có một dãy $x_n \to x$ và một số hữu tỉ $c$ với $\ell(x_n) > c > \ell(x)$. Vậy $x$ thuộc $C = \{\ell \le c\}$ nhưng không thuộc phần trong của $C$. Chỉ cần chỉ ra rằng tập $C$ bỏ đi phần trong của nó có độ đo $0$.

Tập $C$ lồi và đối xứng. Nếu $C$ là tập con của một không gian con có số chiều nhỏ hơn, thì độ đo của $C$ bằng $0$. Nếu trái lại, $C$ chứa $m$ vectơ độc lập tuyến tính và các vectơ đối của chúng, nên $C$ chứa một hình cầu $B$ quanh $0$. Với $x \in C$ và $0 < t < 1$, tập $t x + (1 - t) B$ là tập con của $C$, nên $t x$ là một điểm trong. Gọi $C'$ là phần của $C$ trong một hình cầu lớn quanh $0$. Khi đó $t C'$ là tập con của phần trong của $C$ và của cùng hình cầu lớn đó. Vậy tập các điểm của $C'$ không thuộc phần trong của $C$ có độ đo nhiều nhất là $(1 - t^m) \lvert C' \rvert$. Cho $t \to 1$.
:::

Với một hàm tổn thất không bị chặn như $\lvert x \rvert^2$, ta cần nhiều hơn: các tổn thất của $T_n$ phải khả tích đều dưới $\theta_0 + h/\sqrt n$ (@prop:wconv-ui-means).

Một quy tắc có thể có rủi ro nhỏ hơn tại một số $h$ (@fig:cvlm-minimax). Với kỳ vọng của một phân phối chuẩn và tổn thất bình phương, rủi ro minimax cũng nhỏ hơn nếu ta chỉ chấp nhận $\lvert h \rvert \le c$ với một số $c$ cố định (@exr:cvlm-ball).

::: figure fig:cvlm-minimax {fig=p7-cvlm-minimax width=0.8}
Rủi ro $n E_{n,h} (T_n - h/\sqrt n)^2$ theo $h$, đối với kỳ vọng của một phân phối chuẩn, với $\theta_0 = 0$ và $n = 100$: trung bình mẫu (nét liền), ước lượng Hodges (đường đậm có màu) và $\frac34 \bar X$ (nét đứt). Cận của @thm:cvlm-minimax cho rủi ro lớn nhất là $1$.
:::

::: check chk:cvlm-local-minimax
1. Cho $T_n = \psi(\theta_0)$. Tính vế trái của @eq:cvlm-minimax với $k = m = 1$, $\dot\psi = 1$ và tổn thất bình phương.
2. Cận này có đúng với riêng tập $J = \{0\}$ thay cho supremum theo $J$ không?
3. Cho $m = 1$, $\ell = \mathbf{1}\{\lvert x \rvert > 0\}$ và $\dot\psi \ne 0$. Cận là bao nhiêu? Cận là bao nhiêu với $\dot\psi = 0$?
:::
