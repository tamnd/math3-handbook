---
title: "Các dạng trơn trù mật"
source: content/N15-several-complex-variables/05-l2-estimates/05-dbar-density.md
source_hash: "58976bbe"
translator: agent
reviewed_by: ""
---

Ta có thể tích phân từng phần đối với các dạng trơn có giá compact. @lem:dbar-functional thì cần một bất đẳng thức cho mọi dạng thuộc $\operatorname{dom} T^* \cap \ker S$. Để đi từ lớp thứ nhất sang lớp thứ hai, ta xấp xỉ một dạng $f$ đồng thời với $T^* f$ và $S f$. Theo @ex:dbar-boundary-condition, cách này không thể thành công với các trọng tùy ý. Với ba trọng thích hợp thì cách này thành công.

## Các hàm cắt và một hàm $\psi$

::: lemma lem:dbar-cutoffs (Các hàm cắt với một cận chung) {lean="none: thư viện không có bổ đề này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở và $K \subset \Omega$ là một tập compact. Khi đó tồn tại các hàm $\eta_1, \eta_2, \ldots \in C^\infty_c(\Omega)$ và $\psi \in C^\infty(\Omega)$ với các tính chất sau.

1. Ta có $0 \le \eta_\nu \le 1$. Với mỗi tập compact $L \subset \Omega$ tồn tại $\nu_0$ sao cho $\eta_\nu = 1$ trên một lân cận của $L$ với mọi $\nu \ge \nu_0$.
2. Ta có $\psi \ge 0$, và $\psi = 0$ trên $K$.
3. Ta có $\lvert \bar\partial \eta_\nu \rvert^2 = \sum_j \lvert \bar\partial_j \eta_\nu \rvert^2 \le e^{\psi}$ trên $\Omega$ với mọi $\nu$.
:::

::: proof
Như trong @lem:pou-compact-exhaustion, tồn tại các tập compact $K = K_0, K_1, K_2, \ldots$ trong $\Omega$ có hợp bằng $\Omega$ sao cho mỗi tập là tập con của phần trong của tập tiếp theo. Theo @prop:pou-cutoff, chọn $\eta_\nu \in C^\infty_c(\Omega)$ thỏa mãn $0 \le \eta_\nu \le 1$ và $\eta_\nu = 1$ trên một lân cận của $K_\nu$, với $\nu \ge 1$.

Với $m \ge 2$, gọi $c_m$ là giá trị lớn nhất trên $\Omega$ của các hàm $\lvert \bar\partial \eta_\nu \rvert^2$ với $\nu < m$. Giá trị này hữu hạn, vì các hàm đó có giá compact. Chọn $\theta_m \in C^\infty(\Omega)$ có giá trị trong $[0, 1]$, sao cho $\theta_m = 0$ trên $K_{m-2}$ và $\theta_m = 1$ ở ngoài phần trong của $K_{m-1}$. Ta đặt
$$ \psi = \sum_{m=2}^\infty \theta_m \, \log(1 + c_m) . $$ {#eq:dbar-psi}
Trên $K_l$ chỉ các số hạng với $m < l + 2$ mới có thể khác 0. Vậy tổng này hữu hạn địa phương, hàm $\psi$ trơn, và $\psi = 0$ trên $K_0 = K$.

Để chứng minh tính chất 3, cho $z \in \Omega$, và gọi $m \ge 0$ là chỉ số nhỏ nhất sao cho $z \in K_m$. Với $\nu \ge m$ và $\nu \ge 1$, hàm $\eta_\nu$ bằng 1 ở gần $z$. Vì vậy ta chỉ cần xét $\nu < m$, và khi đó $m \ge 2$. Vì $z \notin K_{m-1}$, ta có $\theta_m(z) = 1$ và $\lvert \bar\partial \eta_\nu(z) \rvert^2 \le c_m \le e^{\psi(z)}$.
:::

Trong @fig:dbar-cutoffs, hàm $\psi$ tăng ở gần biên của $\Omega$, nơi các hàm $\eta_\nu$ giảm từ 1 xuống 0 trên những đoạn ngày càng ngắn.

::: figure fig:dbar-cutoffs {fig=n15-dbar-cutoffs width=0.85 panels=2}
Bên trái: ba hàm cắt $\eta_1, \eta_2, \eta_3$ trên khoảng từ 0 đến 1, trong đó 1 là một điểm biên của $\Omega$. Bên phải: bình phương các hệ số góc của chúng, và một hàm $e^\psi$ nằm phía trên tất cả các bình phương này và bằng 1 trên tập $K$.
:::

Với một hàm thực $\varphi \in C^\infty(\Omega)$, ta lấy ba trọng
$$ \varphi_1 = \varphi - 2 \psi , \qquad \varphi_2 = \varphi - \psi , \qquad \varphi_3 = \varphi . $$ {#eq:dbar-three-weights}

## Bổ đề Friedrichs

Tích chập với một hàm làm trơn $\kappa_\varepsilon$ làm cho các hệ số trở nên trơn. Phép này giao hoán với $\partial_j$, nhưng không giao hoán với phép nhân với một hàm. Bổ đề tiếp theo nói rằng sai số là nhỏ. Bổ đề được phát biểu cho các tọa độ thực $x \in \mathbb{R}^N$ với $D_j = \frac{\partial}{\partial x_j}$, còn đối với $\partial_j$ và $\bar\partial_j$ thì ta lấy các tổ hợp.

::: lemma lem:dbar-friedrichs (Bổ đề Friedrichs về hoán tử) {lean="none: thư viện không có bổ đề này"}
Cho $a \in C^\infty_c(\mathbb{R}^N)$, cho $\kappa$ là một hàm làm trơn và $1 \le j \le N$. Với $v \in L^2(\mathbb{R}^N)$, đặt
$$ R_\varepsilon v = a \, D_j (v * \kappa_\varepsilon) - (a \, D_j v) * \kappa_\varepsilon , $$ {#eq:dbar-commutator}
trong đó $D_j v$ là đạo hàm theo nghĩa phân bố. Khi đó $R_\varepsilon v \in L^2(\mathbb{R}^N)$, và $\lVert R_\varepsilon v \rVert \to 0$ khi $\varepsilon \to 0$.
:::

::: proof
Giá trị tại $x$ của tích chập của một phân bố với $\kappa_\varepsilon$ là giá trị của phân bố đó tại hàm thử $y \mapsto \kappa_\varepsilon(x - y)$. Vậy $(a \, D_j v) * \kappa_\varepsilon (x)$ bằng $- \int v(y) \, \frac{\partial}{\partial y_j} \big( a(y) \, \kappa_\varepsilon(x - y) \big) dy$, và
$$ R_\varepsilon v(x) = \int v(y) \Big( \big( a(x) - a(y) \big) \, (D_j \kappa_\varepsilon)(x - y) + (D_j a)(y) \, \kappa_\varepsilon(x - y) \Big) dy . $$ {#eq:dbar-commutator-kernel}

*Một cận đều.* Đặt $M = \sup \lvert \nabla a \rvert$. Ở những chỗ hàm dưới dấu tích phân khác 0, ta có $\lvert x - y \rvert \le \varepsilon$ và $\lvert a(x) - a(y) \rvert \le M \varepsilon$. Vậy $\lvert R_\varepsilon v \rvert \le \lvert v \rvert * k_\varepsilon$ với $k_\varepsilon = M \varepsilon \, \lvert D_j \kappa_\varepsilon \rvert + M \kappa_\varepsilon$. Tích phân của $k_\varepsilon$ bằng $C = M \int \lvert D_j \kappa \rvert + M$ với mọi $\varepsilon$, vì $D_j \kappa_\varepsilon(x) = \varepsilon^{-N-1} (D_j \kappa)(x / \varepsilon)$. Theo bất đẳng thức Cauchy-Schwarz, $(\lvert v \rvert * k_\varepsilon)^2 \le C \, (\lvert v \rvert^2 * k_\varepsilon)$. Ta lấy tích phân theo $x$ và được $\lVert R_\varepsilon v \rVert \le C \, \lVert v \rVert$.

*Các hàm trơn.* Cho $w \in C^\infty_c(\mathbb{R}^N)$. Cả hai số hạng của $R_\varepsilon w$ đều hội tụ đều đến $a \, D_j w$, và với $\varepsilon \le 1$ chúng bằng 0 ở ngoài một tập compact chung. Vậy $\lVert R_\varepsilon w \rVert \to 0$.

*Mọi hàm.* Cho trước $v$ và $\delta > 0$, chọn $w \in C^\infty_c(\mathbb{R}^N)$ sao cho $\lVert v - w \rVert < \delta$, theo @thm:lcvx-mollifier-density. Khi đó $\lVert R_\varepsilon v \rVert \le C \delta + \lVert R_\varepsilon w \rVert$, và số hạng cuối cùng nhỏ hơn $\delta$ khi $\varepsilon$ đủ nhỏ.
:::

Kết quả này được gọi là **bổ đề Friedrichs về hoán tử** [@friedrichs1944]. Từng số hạng riêng lẻ của @eq:dbar-commutator không nhất thiết bị chặn trong $L^2$. Chỉ có hiệu của chúng là nhỏ.

## Phép xấp xỉ

::: proposition prop:dbar-density (Các dạng trơn trù mật) {lean="none: thư viện không có mệnh đề này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở và $\varphi \in C^\infty(\Omega)$ là một hàm thực. Cho $\eta_\nu$ và $\psi$ như trong @lem:dbar-cutoffs, và cho $T$ và $S$ là các toán tử của @def:dbar-weighted với $q = 1$ và với các trọng @eq:dbar-three-weights. Khi đó với mỗi $f \in \operatorname{dom} T^* \cap \operatorname{dom} S$ tồn tại các dạng $g_i$ kiểu $(0, 1)$ có hệ số trong $C^\infty_c(\Omega)$ sao cho khi $i \to \infty$ ta có
$$ \lVert g_i - f \rVert_{\varphi_2} + \lVert T^* g_i - T^* f \rVert_{\varphi_1} + \lVert S g_i - S f \rVert_{\varphi_3} \to 0 . $$ {#eq:dbar-graph-norm}
:::

::: proof
**Bước 1: cắt.** Ta chứng minh rằng $\eta_\nu f$ thỏa mãn @eq:dbar-graph-norm khi $\nu \to \infty$. Theo phần 3 của @prop:dbar-adjoint-formula, ta có $\eta_\nu f \in \operatorname{dom} T^*$, và
$$ \lVert T^*(\eta_\nu f) - \eta_\nu T^* f \rVert_{\varphi_1}^2 = \int_\Omega \Big\lvert \sum_{j=1}^n (\partial_j \eta_\nu) \, f_j \Big\rvert^2 e^{\varphi_1 - 2 \varphi_2} \, d\lambda \le \int_\Omega \lvert \bar\partial \eta_\nu \rvert^2 \, \lvert f \rvert^2 e^{- \varphi} \, d\lambda , $$ {#eq:dbar-error-t}
vì $2(\varphi_1 - \varphi_2) - \varphi_1 = \varphi_1 - 2 \varphi_2 = - \varphi$ và $\lvert \partial_j \eta_\nu \rvert = \lvert \bar\partial_j \eta_\nu \rvert$ đối với một hàm thực. Ta cũng có $\bar\partial(\eta_\nu f) = \eta_\nu \, \bar\partial f + \bar\partial \eta_\nu \wedge f$. Với các số $a_j$ và $f_j$, ta có
$$ \sum_{j < k} \lvert a_j f_k - a_k f_j \rvert^2 = \lvert a \rvert^2 \lvert f \rvert^2 - \Big\lvert \sum_{j=1}^n \bar a_j f_j \Big\rvert^2 \le \lvert a \rvert^2 \lvert f \rvert^2 , $$ {#eq:dbar-lagrange}
như ta thấy khi khai triển các tích. Vậy $\eta_\nu f \in \operatorname{dom} S$, và
$$ \lVert S(\eta_\nu f) - \eta_\nu S f \rVert_{\varphi_3}^2 \le \int_\Omega \lvert \bar\partial \eta_\nu \rvert^2 \, \lvert f \rvert^2 e^{- \varphi} \, d\lambda . $$ {#eq:dbar-error-s}

Bây giờ $\lvert \bar\partial \eta_\nu \rvert^2 e^{-\varphi} \le e^{\psi - \varphi} = e^{-\varphi_2}$. Vậy hàm dưới dấu tích phân trong cả hai sai số không vượt quá $\lvert f \rvert^2 e^{-\varphi_2}$, là một hàm khả tích. Tại mỗi điểm, các hàm dưới dấu tích phân này bằng 0 khi $\nu$ đủ lớn. Theo @thm:mct-dominated, cả hai sai số đều dần đến 0. Tương tự, $\eta_\nu f \to f$, $\eta_\nu T^* f \to T^* f$ và $\eta_\nu S f \to S f$ trong ba không gian.

**Bước 2: làm trơn.** Theo Bước 1, ta có thể giả sử rằng $f$ bằng 0 ở ngoài một tập compact $L \subset \Omega$. Với $\varepsilon$ đủ nhỏ, các dạng $f * \kappa_\varepsilon$, trong đó tích chập được lấy ở từng hệ số, là trơn và bằng 0 ở ngoài một tập con compact chung của $\Omega$. Trên tập compact đó mọi trọng đều bị chặn, nên hội tụ theo các chuẩn có trọng chính là hội tụ trong $L^2$. Theo @prop:lsp-mollify, $f * \kappa_\varepsilon \to f$.

Theo @eq:dbar-adjoint-formula, $T^*$ là một toán tử cấp một với các hệ số trơn, và ta có thể nhân các hệ số này với một hàm cắt. Áp dụng @lem:dbar-friedrichs cho từng số hạng có chứa đạo hàm, ta được $T^*(f * \kappa_\varepsilon) - (T^* f) * \kappa_\varepsilon \to 0$. Đối với các số hạng cấp không $b f_j$, cả $b \, (f_j * \kappa_\varepsilon)$ và $(b f_j) * \kappa_\varepsilon$ đều dần đến $b f_j$. Vì $(T^* f) * \kappa_\varepsilon \to T^* f$, ta được $T^*(f * \kappa_\varepsilon) \to T^* f$. Toán tử $S$ có hệ số hằng, nên $S(f * \kappa_\varepsilon) = (S f) * \kappa_\varepsilon \to S f$.
:::

Ba trọng được tạo ra cho hai số hạng sai số: thừa số $\lvert \bar\partial \eta_\nu \rvert^2$ được bù lại bởi hiệu của $\varphi_2$ và $\varphi$. Cái giá phải trả là $\psi$ vẫn còn trong các trọng.

::: check chk:dbar-density
1. Chứng minh của @prop:dbar-density dùng bất đẳng thức $\lvert \bar\partial \eta_\nu \rvert^2 \le e^\psi$ với cùng một hàm $\psi$ cho mọi $\nu$ ở những chỗ nào?
2. Tính $R_\varepsilon v$ trong @eq:dbar-commutator khi thay $a \in C^\infty_c(\mathbb{R}^N)$ bằng một hàm hằng $a$.
3. Số hạng nào trong ba số hạng của @eq:dbar-graph-norm sẽ gây khó khăn khi $\varphi_1 = \varphi_2 = \varphi_3 = 0$ và $\Omega = \Delta$, nếu ta lấy $\eta_\nu$ như trước?
:::
