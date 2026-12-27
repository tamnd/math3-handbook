---
title: "Móc nối"
source: content/G16-symplectic-geometry/10-non-squeezing/07-nsqz-linking.md
source_hash: "1b89705f"
translator: agent
reviewed_by: ""
---

Hàm $\Phi_N$ ít nhất là $\beta$ trên mặt cầu $\Gamma_N$ và nhiều nhất là $0$ trên biên của nửa hình cầu $\Sigma_N$. Mục này chứng tỏ rằng khi đó $\Phi_N$ có một điểm tới hạn với giá trị ít nhất là $\beta$. Lý do mang tính tôpô: ta không thể kéo nửa hình cầu ra khỏi mặt cầu trong khi biên của nó vẫn ở dưới mức $\beta$.

## Ý tưởng trong ba chiều

Lấy một hàm độ cao trên $\mathbb{R}^3$, một đường tròn $\Gamma$ và một nửa đĩa $\Sigma$ cắt $\Gamma$ tại một điểm. Biên của $\Sigma$ là một đường cong đóng móc nối với đường tròn, như hai mắt của một sợi xích. Độ cao ít nhất là $\beta$ trên $\Gamma$ và nhiều nhất là $0$ trên $\partial\Sigma$. Bây giờ cho mọi điểm chạy xuống dốc. Đường cong $\partial\Sigma$ vẫn ở dưới mức $\beta$, nên nó không bao giờ chạm vào đường tròn. Do đó nó vẫn móc nối với đường tròn, và mặt đang chuyển động luôn cắt $\Gamma$. Vậy tại mỗi thời điểm, có một điểm nào đó của mặt có độ cao ít nhất là $\beta$. Một điểm chạy xuống dốc trong một thời gian dài mà không xuống dưới $\beta$ thì phải đi qua những điểm mà tại đó độ dốc nhỏ tùy ý. Nếu kiểm soát đủ tốt ở vô cực, thì khi đó có một điểm mà tại đó độ dốc bằng $0$. Đây là một **lập luận móc nối** (linking argument). @fig:nsqz-linking cho thấy hai tập.

::: figure fig:nsqz-linking {fig=g16-nsqz-linking width=0.9}
Nửa hình cầu $\Sigma$, màu xanh lam, trong không gian của các hướng $E^- \oplus E^0$ và $e$, và mặt cầu $\Gamma$, màu cam, trong $E^+$. Một hướng đại diện cho $E^- \oplus E^0$, và hai hướng đại diện cho $E^+$. Hai tập cắt nhau tại một điểm, trên trục của $e$. Đường cong $\partial\Sigma$ và đường tròn $\Gamma$ móc nối với nhau.
:::

Trong trường hợp của ta, các không gian có nhiều chiều. Ở đó ta dùng bậc của một ánh xạ giữa các mặt cầu thay cho hình vẽ.

## Dòng gradient

Cố định $N \ge 1$. Cho $\kappa$ và $B_0$ là các số
$$ \kappa = \min\Bigl(2\varepsilon,\ 2\pi - 2\varepsilon,\ \frac{2(\pi + \varepsilon)}{M^2}\Bigr) > 0 , \qquad B_0 = \max_{z}|b(z)| , $$ {#eq:nsqz-kappa}
trong đó $b$ là ánh xạ có giá compact của @lem:nsqz-bounds. Chúng không phụ thuộc vào $N$. Viết $Qz = 2(\pi + \varepsilon)(\mu_1z_1, \dots, \mu_nz_n)$, để có $\nabla K(z) = Qz + b(z)$.

::: lemma lem:nsqz-gap (Không có cộng hưởng ở vô cực) {lean="none: depends on the constants of the extended function"}
Với mỗi $x \in E_N$ ta có $\lVert ix' - Qx \rVert_2 \ge \kappa\lVert x \rVert_2$, và
$$ \kappa\lVert x \rVert_2 \le B_0 + \sqrt{2\pi N}\,\lVert \nabla\Phi_N(x) \rVert . $$ {#eq:nsqz-coercive}
Nói riêng, $\lVert x \rVert_2 \le B_0/\kappa$ nếu $x$ là một điểm tới hạn của $\Phi_N$.
:::

::: proof
Ánh xạ $x \mapsto ix' - Qx$ nhân tọa độ thứ $j$ của hệ số $x_k$ với $2\pi k - 2(\pi + \varepsilon)\mu_j$. Với $j = 1$, số này là $2\pi(k - 1) - 2\varepsilon$. Giá trị tuyệt đối của nó là $2\varepsilon$ với $k = 1$. Nó ít nhất là $2\pi - 2\varepsilon$ với $k \ge 2$, và ít nhất là $2\pi$ với $k \le 0$. Với $j \ge 2$ ta có $2(\pi + \varepsilon)\mu_j \le \frac12(\pi + \varepsilon) < \pi$, vì $M \ge 2$. Vậy giá trị tuyệt đối là $2(\pi + \varepsilon)/M^2$ với $k = 0$ và lớn hơn $\pi$ với $k \ne 0$. Số $\kappa$ nhiều nhất là $\pi$, vì $2\varepsilon$ và $2\pi - 2\varepsilon$ có tổng $2\pi$. Vậy mọi giá trị tuyệt đối này đều ít nhất là $\kappa$, và @eq:nsqz-parseval cho khẳng định thứ nhất.

Cho $w = \nabla\Phi_N(x)$. Theo @eq:nsqz-gradient, vòng $ix' - P_N(\nabla K(x))$ có các hệ số $2\pi|k|w_k$ với $k \ne 0$ và $w_0$ với $k = 0$. Chuẩn của nó thỏa mãn
$$ \lVert ix' - P_N(\nabla K(x)) \rVert_2^2 = |w_0|^2 + \sum_{k \ne 0}2\pi|k| \cdot 2\pi|k||w_k|^2 \le 2\pi N\lVert w \rVert^2 . $$
Vì $Qx \in E_N$, ta có $P_N(\nabla K(x)) = Qx + P_N(b(x))$, và $\lVert P_N(b(x)) \rVert_2 \le \lVert b(x) \rVert_2 \le B_0$. Vậy $\kappa\lVert x \rVert_2 \le \lVert ix' - Qx \rVert_2 \le B_0 + \sqrt{2\pi N}\lVert w \rVert$. Tại một điểm tới hạn, $w = 0$.
:::

Bổ đề này thay cho tính compact. Với các vòng lớn, phương trình gần như là phương trình tuyến tính $ix' = Qx$. Các nghiệm của phương trình tuyến tính quay với tần số $1 + \varepsilon/\pi$ trong tọa độ thứ nhất, và chậm hơn trong các tọa độ khác, và ngoài $0$ không nghiệm nào như vậy khép kín sau thời gian $1$.

Hàm $\Phi_N$ là trơn trên $E_N$, vì ta có thể lấy đạo hàm của $\int K(x(t))\,dt$ dưới dấu tích phân. Xét phương trình
$$ \frac{dx}{d\tau} = -\nabla\Phi_N(x) \qquad \text{trên } E_N . $$ {#eq:nsqz-flow}
Trường của nó là trơn. Theo @eq:nsqz-gradient và $\lVert x \rVert_2 \le \lVert x \rVert$, độ dài của trường thỏa mãn
$$ \lVert \nabla\Phi_N(x) \rVert \le \lVert x \rVert + \lVert \nabla K(x) \rVert_2 \le \bigl(1 + 2(\pi + \varepsilon)\bigr)\lVert x \rVert + B_0 . $$
Vậy theo @prop:exu-linear-growth, mọi nghiệm tồn tại với mọi thời gian $\tau$. Cho $\varphi_\tau(x)$ là nghiệm bắt đầu tại $x$. Theo @cor:dep-ck, nó liên tục theo $(\tau, x)$. Dọc theo nghiệm này
$$ \frac{d}{d\tau}\Phi_N(\varphi_\tau(x)) = -\lVert \nabla\Phi_N(\varphi_\tau(x)) \rVert^2 \le 0 . $$ {#eq:nsqz-descent}

## Nửa hình cầu cắt mặt cầu tại mọi thời điểm

::: lemma lem:nsqz-intersection (Giao) {lean="none: the proof uses the degree of a map of spheres, which this library has not defined yet"}
Với mỗi $\tau \ge 0$, các tập $\varphi_\tau(\Sigma_N)$ và $\Gamma_N$ có một điểm chung.
:::

::: proof
Cho $V = E_N^- \oplus E^0 \oplus \mathbb{R}$. Trên $V$ ta dùng chuẩn $(\lVert y \rVert^2 + s^2)^{1/2}$. Ta xem $\Sigma_N$ là tập các điểm $(y, s) \in V$ với $\lVert y \rVert \le \rho$ và $0 \le s \le \rho$. Với $x \in \Sigma_N$ và $0 \le \sigma \le \tau$, đặt
$$ F_\sigma(x) = \bigl(\varphi_\sigma(x)^- + \varphi_\sigma(x)^0 ,\ \lVert \varphi_\sigma(x)^+ \rVert - \sqrt{2\pi S_0}\bigr) \in V . $$ {#eq:nsqz-degree-map}
Ánh xạ này liên tục theo $(\sigma, x)$, và $F_\sigma(x) = 0$ khi và chỉ khi $\varphi_\sigma(x) \in \Gamma_N$. Ta phải tìm một không điểm của $F_\tau$.

*Trên biên không có không điểm nào.* Với $x \in \partial\Sigma_N$ và mỗi $\sigma \ge 0$, @lem:nsqz-linking-values và @eq:nsqz-descent cho $\Phi(\varphi_\sigma(x)) \le \Phi(x) \le 0 < \beta$. Trên $\Gamma_N$ ta có $\Phi \ge \beta$. Vậy $\varphi_\sigma(x) \notin \Gamma_N$.

*Thời điểm $0$.* Ở đây $F_0(y, s) = (y, \sqrt{2\pi}(s - \sqrt{S_0}))$. Đây là $A(x - p)$ với điểm $p = (0, \sqrt{S_0})$ và một ánh xạ tuyến tính khả nghịch $A$ của $V$. Vì $C > 2\pi$, ta có $S_0 < \frac14$. Vì $\nu \le \frac12$, ta có $\rho^2 \ge 2(\pi + \varepsilon) > 1$. Vậy $0 < \sqrt{S_0} < \rho$, và $p$ là một điểm trong của $\Sigma_N$.

*Các mặt cầu.* Tập $\Sigma_N$ là compact và lồi, và $p$ nằm trong phần trong của nó. Vậy mỗi tia xuất phát từ $p$ cắt $\partial\Sigma_N$ tại đúng một điểm. Cho $S$ là mặt cầu đơn vị của $V$. Ánh xạ $x \mapsto (x - p)/\lVert x - p \rVert$ từ $\partial\Sigma_N$ đến $S$ là một song ánh liên tục giữa hai không gian compact, nên nghịch đảo $\vartheta \colon S \to \partial\Sigma_N$ của nó liên tục. Số chiều của $V$ là $2nN + 2n + 1 \ge 5$, nên $S$ là một mặt cầu có số chiều $4$ hoặc lớn hơn. Theo bước thứ nhất, các ánh xạ
$$ G_\sigma = \frac{F_\sigma \circ \vartheta}{\lVert F_\sigma \circ \vartheta \rVert} \colon S \to S , \qquad 0 \le \sigma \le \tau , $$
là một phép đồng luân từ $G_0$ đến $G_\tau$. Ánh xạ $G_0$ là $v \mapsto Av/\lVert Av \rVert$. Đây là một phép đồng phôi của $S$, với nghịch đảo $w \mapsto A^{-1}w/\lVert A^{-1}w \rVert$. Vậy $\deg G_0 = \pm 1$, và $\deg G_\tau = \deg G_0$ (@thm:cell-degree-properties, phần 4 và 2).

*Mâu thuẫn.* Giả sử $F_\tau$ không có không điểm nào trên $\Sigma_N$. Với $0 \le \lambda \le 1$, điểm $p + \lambda(\vartheta(v) - p)$ nằm trong $\Sigma_N$. Vậy
$$ (\lambda, v) \mapsto \frac{F_\tau(p + \lambda(\vartheta(v) - p))}{\lVert F_\tau(p + \lambda(\vartheta(v) - p)) \rVert} $$
là một phép đồng luân từ một ánh xạ hằng đến $G_\tau$. Một ánh xạ hằng không toàn ánh, nên bậc của nó là $0$ (phần 3 của cùng định lý), và $\deg G_\tau = 0$. Đây là một mâu thuẫn.
:::

@fig:nsqz-flow minh họa bổ đề cho một hàm trên một mặt phẳng.

::: figure fig:nsqz-flow {fig=g16-nsqz-flow width=0.95}
Dòng @eq:nsqz-flow cho mô hình $\Phi(y, s) = 3s^2 - 2s^3 - 3y^2$ trên một mặt phẳng, tại các thời điểm $0$, $.04$ và $.08$. Màu xanh lam: ảnh của tập $0 \le s \le 1.6$, $|y| \le 1.3$, tập này đại diện cho $\Sigma$. Màu cam: hai điểm $(0, \pm\frac12)$, đại diện cho $\Gamma$. Màu xám: phần của $\{ \Phi \ge \frac12 \}$ với $s > 0$. Biên chạy xuống dốc và không bao giờ cắt tập màu xám, nên ảnh vẫn chứa điểm ở trên. Chấm đen là điểm tới hạn $(0, 1)$.
:::

## Các điểm tới hạn

::: proposition prop:nsqz-critical-points (Các điểm tới hạn với các cận không phụ thuộc vào $N$) {lean="none: the proof uses the degree of a map of spheres, which this library has not defined yet"}
Với mỗi $N \ge 1$, hàm $\Phi_N$ có một điểm tới hạn $x_N \in E_N$ với
$$ \beta \le \Phi(x_N) \le \pi\rho^2 . $$ {#eq:nsqz-critical-value}
:::

::: proof
Cho $A = \{ x \in E_N : \beta \le \Phi_N(x) \le \pi\rho^2 \}$, và giả sử $A$ không chứa điểm tới hạn nào.

*Gradient bị chặn dưới.* Ta khẳng định rằng có một $\eta > 0$ với $\lVert \nabla\Phi_N \rVert \ge \eta$ trên $A$. Nếu không, có các điểm $x^{(i)} \in A$ với $\nabla\Phi_N(x^{(i)}) \to 0$. Theo @eq:nsqz-coercive, các số $\lVert x^{(i)} \rVert_2$ bị chặn. Không gian $E_N$ có số chiều hữu hạn, nên một dãy con hội tụ đến một điểm $x \in E_N$. Vì $A$ là đóng và $\nabla\Phi_N$ liên tục, $x \in A$ và $\nabla\Phi_N(x) = 0$. Điều này mâu thuẫn với giả sử.

*Dòng đi quá lâu.* Lấy $\tau > \pi\rho^2/\eta^2$. Theo @lem:nsqz-intersection, có một $x \in \Sigma_N$ với $\varphi_\tau(x) \in \Gamma_N$, nên $\Phi(\varphi_\tau(x)) \ge \beta$. Ngoài ra $\Phi(x) \le \pi\rho^2$ theo @lem:nsqz-linking-values. Giá trị giảm dọc theo dòng, nên $\varphi_\sigma(x) \in A$ với $0 \le \sigma \le \tau$. Theo @eq:nsqz-descent
$$ \Phi(\varphi_\tau(x)) \le \pi\rho^2 - \eta^2\tau < 0 < \beta . $$
Đây là một mâu thuẫn.
:::

Số $\eta$ có thể phụ thuộc vào $N$, và thời gian $\tau$ cũng vậy. Điều này không gây hại gì, vì kết quả @eq:nsqz-critical-value không chứa số nào trong hai số đó. Một cận của giá trị từ cả hai phía là điều mà ta mang theo sang giới hạn.

::: check chk:nsqz-linking
1. Vì sao chứng minh cần dòng của $-\nabla\Phi_N$ chứ không phải dòng của $+\nabla\Phi_N$?
2. Điều gì hỏng trong @lem:nsqz-gap nếu độ dốc ở vô cực là $2\pi$ thay vì $\pi + \varepsilon$?
3. Hàm $\Phi(y, s) = e^{-s} - y^2$ trên $\mathbb{R}^2$ không có điểm tới hạn nào. Gradient của nó có bị chặn dưới bởi một số dương trên dải $\frac12 \le \Phi \le 1$ hay không?
4. Mặt cầu $S$ trong chứng minh của @lem:nsqz-intersection có số chiều bao nhiêu với $n = 2$ và $N = 3$?
:::
