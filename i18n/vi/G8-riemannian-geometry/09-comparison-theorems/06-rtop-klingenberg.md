---
title: "Bán kính đơn ánh và độ cong"
source: content/G8-riemannian-geometry/09-comparison-theorems/06-rtop-klingenberg.md
source_hash: "7f62e7da"
translator: agent
reviewed_by: ""
---

Cận $K \le 1$ loại trừ các điểm liên hợp trước khoảng cách $\pi$. Nó không loại trừ các đường trắc địa đóng ngắn: một xuyến phẳng mảnh có $K = 0$ và có bán kính đơn ánh nhỏ. Trong số chiều chẵn, độ cong dương loại trừ chúng.

## Bán kính đơn ánh đạt được

::: lemma lem:rtop-attained (Điểm cắt gần nhất)
Cho $M$ compact và liên thông. Khi đó có các điểm $p$ và $q \in \operatorname{Cut}(p)$ với $d(p, q) = \operatorname{inj}(p) = \operatorname{inj}(M)$.
:::

::: proof
Đặt $i_0 = \operatorname{inj}(M)$, số này dương và hữu hạn (@prop:rgeo-injectivity-compact). Chọn $p_j$ với $\operatorname{inj}(p_j) \to i_0$, và các vectơ đơn vị $\xi_j$ tại $p_j$ có khoảng cách cắt là $t_j = \operatorname{inj}(p_j)$ (@thm:svar-cut-domain, @lem:svar-cut-continuous). Chuyển sang một dãy con với $p_j \to p$ và $\xi_j \to \xi$. Ta chứng minh rằng $c(\xi) \le i_0$. Khi đó $i_0 \le \operatorname{inj}(p) \le c(\xi) \le i_0$, và $q = \exp_p(i_0 \xi)$ là điểm cần tìm.

Theo @thm:svar-cut-characterization, ta có thể chuyển sang một dãy con có một trong hai tính chất. Trường hợp thứ nhất: $d\exp_{p_j}$ không khả nghịch tại $t_j \xi_j$ với mọi $j$. Khi đó $d\exp_p$ không khả nghịch tại $i_0 \xi$, và $c(\xi) \le i_0$. Trường hợp thứ hai: có các vectơ đơn vị $\zeta_j \ne \xi_j$ tại $p_j$ với $\exp_{p_j}(t_j \zeta_j) = \exp_{p_j}(t_j \xi_j)$. Ta có thể giả sử $\zeta_j \to \zeta$. Nếu $\zeta \ne \xi$, thì hai đường trắc địa có độ dài $i_0$ dẫn từ $p$ đến $\exp_p(i_0\xi)$, và $c(\xi) \le i_0$. Nếu $\zeta = \xi$, thì ánh xạ $F(x, v) = (x, \exp_x v)$ từ $TM$ đến $M \times M$ không đơn ánh ở gần $(p, i_0 \xi)$. Vậy đạo hàm của nó tại đó không khả nghịch (@thm:bder-inverse-function). Trong tọa độ địa phương, ma trận của đạo hàm này có các khối $1$ và $d(\exp_p)_{i_0 \xi}$ trên đường chéo và $0$ ở phía trên đường chéo. Vậy $d(\exp_p)_{i_0 \xi}$ không khả nghịch, và một lần nữa $c(\xi) \le i_0$.
:::

## Số chiều chẵn

::: theorem thm:rtop-klingenberg (Klingenberg)
Cho $M$ là một đa tạp Riemann compact, liên thông, đã định hướng, có số chiều chẵn với $0 < K \le 1$. Khi đó $\operatorname{inj}(M) \ge \pi$.
:::

Nếu $0 < K \le b$, hãy nhân mêtric với $b$. Kết quả là $\operatorname{inj}(M) \ge \pi/\sqrt{b}$.

::: proof
*Kế hoạch: nếu khẳng định sai, thì một đường trắc địa đóng chỉ có hai đường trắc địa ngắn nhất giữa hai điểm đối nhau của nó. Các vòng kín ngắn hơn ở gần nó cho một đường thứ ba.*

*Một đường trắc địa đóng.* Giả sử $i_0 = \operatorname{inj}(M) < \pi$, và cho $p$ và $q$ như trong @lem:rtop-attained. Theo @cor:rtop-conjugate-distance, không điểm nào liên hợp với một điểm khác dọc theo một đường trắc địa có độ dài $i_0$. Vậy theo @lem:svar-klingenberg, có đúng hai đường trắc địa ngắn nhất từ $p$ đến $q$, và các vận tốc của chúng tại $q$ ngược nhau. Vì $p \in \operatorname{Cut}(q)$ và $d(p, q) = i_0 \le \operatorname{inj}(q)$, bổ đề cũng đúng khi đổi chỗ $p$ và $q$. Vậy hai đường trắc địa đó tạo thành một đường trắc địa đóng $c \colon [0, 2i_0] \to M$ có tốc độ đơn vị với $c(0) = p$ và $c(i_0) = q$.

*Các vòng kín ngắn hơn.* Cho $P$ là phép vận chuyển song song quanh $c$, và $Q$ là thu hẹp của nó trên $c'(0)^\perp$. Vì $M$ đã định hướng, $\det Q = \det P = 1$. Số chiều $n - 1$ lẻ, nên $1$ là một trị riêng của $Q$, như trong chứng minh của @thm:svar-synge. Do đó có một trường đơn vị song song khép kín $E \perp c'$ dọc theo $c$. Đặt $c_s(t) = \exp(sE(t))$. Theo @lem:svar-synge, $L(c_s) < 2i_0$ với $s > 0$ nhỏ (@fig:rtop-klingenberg).

*Điểm xa nhất.* Đặt $x_s = c_s(0)$, và cho $y_s = c_s(t_s)$ là một điểm của $c_s$ có khoảng cách lớn nhất $r_s$ đến $x_s$. Vòng kín có hai phần từ $x_s$ đến $y_s$, nên $0 < r_s \le \frac12 L(c_s) < i_0 \le \operatorname{inj}(x_s)$. Vậy chỉ có một đường trắc địa ngắn nhất $\sigma_s$ có tốc độ đơn vị từ $x_s$ đến $y_s$, và $d(x_s, \cdot)$ trơn ở gần $y_s$ với gradient $\sigma_s'(r_s)$. Thu hẹp của nó trên $c_s$ có một cực đại tại $t_s$, và $0 < t_s < 2i_0$. Vậy $\sigma_s'(r_s) \perp c_s'(t_s)$.

*Giới hạn.* Cho $s \to 0$ dọc theo một dãy sao cho $t_s \to t_*$ và các vectơ $\sigma_s'(0)$ hội tụ đến một vectơ đơn vị $\xi \in T_pM$. Các hàm $t \mapsto d(x_s, c_s(t))$ hội tụ đều đến $d(p, c(t)) = \min(t, 2i_0 - t)$. Vậy $t_*$ là điểm cực đại của hàm này, nghĩa là $t_* = i_0$, và $r_s \to i_0$. Do đó $\sigma(t) = \exp_p(t\xi)$, $0 \le t \le i_0$, là một đường trắc địa từ $p$ đến $q$ có độ dài $i_0 = d(p, q)$, và $\sigma'(i_0) \perp c'(i_0)$. Nhưng hai đường trắc địa ngắn nhất từ $p$ đến $q$ có các vận tốc $\pm c'(i_0)$ tại $q$. Vậy $\sigma$ là một đường thứ ba. Đây là một mâu thuẫn.
:::

::: figure fig:rtop-klingenberg {fig=g8-rtop-klingenberg width=1.0}
Các điểm xa nhất trên mặt ellipsoid tròn xoay có các bán trục $1$, $1$, $0.6$. (a) Xích đạo $c$ và các vòng kín $c_s$ với $s = 0.2$, $0.4$ và $0.6$. Đường trắc địa ngắn nhất từ $x_s$ đến điểm xa nhất $y_s$ của vòng kín gặp vòng kín theo góc vuông. (b) Khoảng cách trong mặt từ $x_s$ đến $c_s(t)$. Đường cong cao nhất ứng với $s = 0$, đường thấp nhất ứng với $s = 0.6$. Mỗi đường có cực đại tại $t = \pi$. Khi $s \to 0$, các đường trắc địa tiến đến một nửa kinh tuyến có độ dài $2.5527$. Vậy các nửa của xích đạo, có độ dài $\pi$, không ngắn nhất.
:::

::: example ex:rtop-injectivity (Các giả thiết)
*Cận này là chặt.* Trên $S^n$, ta có $\operatorname{inj} = \pi$. Mêtric của $\mathbb{C}P^n$ với $1 \le K \le 4$ có $\operatorname{inj} = \frac{\pi}{2}$ (@ex:rgeo-cpn). Nhân với $4$, nó có $\frac14 \le K \le 1$ và $\operatorname{inj} = \pi$.

*Tính định hướng được.* Mặt phẳng $\mathbb{R}P^2$ với $K = 1$ có $\operatorname{inj} = \frac{\pi}{2}$. Đường trắc địa đóng có độ dài $\pi$ của nó đổi định hướng, nên $Q = -1$, và không trường pháp tuyến song song nào khép kín.

*Số chiều chẵn.* Nhóm cấp $m$ sinh bởi $(z, w) \mapsto (e^{2\pi i/m} z, e^{2\pi i/m} w)$ tác động trên $S^3$. Không gian thương có $K = 1$, định hướng được, và có các đường trắc địa đóng có độ dài $\frac{2\pi}{m}$. Vậy bán kính đơn ánh của nó không quá $\frac{\pi}{m}$.
:::

## Số chiều lẻ

Trong số chiều lẻ, ta phải giả sử $M$ đơn liên, và ngay cả điều này cũng không đủ. Berger tìm được các mêtric trên $S^3$ với $\varepsilon^2 \le K \le 4 - 3\varepsilon^2$ và có các đường trắc địa đóng có độ dài $2\pi\varepsilon$, với mỗi $\varepsilon \in (0, 1]$ [@abreschmeyer1997, Section 1]. Khi $\varepsilon \to 0$, bán kính đơn ánh tiến đến $0$, trong khi $0 < K \le 4$. Một cận dưới của $K$ thì có ích. Klingenberg đã chứng minh điều sau bằng các phương pháp khác [@klingenberg1961]. *Cho $M$ là một đa tạp Riemann compact, đơn liên với $\frac14 < K \le 1$. Khi đó $\operatorname{inj}(M) \ge \pi$.* Ta dùng phát biểu này mà không chứng minh, và chỉ với $n$ lẻ. Bài tổng quan [@abreschmeyer1997, Theorem 1.6] nêu nó và mô tả chứng minh.

::: check chk:rtop-klingenberg
1. Cho $M$ là một mặt compact, liên thông, đã định hướng với $0 < K \le 4$. Tìm một cận dưới cho bán kính đơn ánh và một cận dưới cho đường kính của nó.
2. Chứng minh của @thm:rtop-klingenberg dùng $K > 0$ ở đâu, và dùng $K \le 1$ ở đâu?
3. Tại sao đường trắc địa thứ ba không thể lại là một nửa của $c$?
:::
