---
title: "Các hàm của toàn bộ một hàm phân phối"
source: content/P7-mathematical-statistics/07-empirical-processes/06-dnkc-functional-delta.md
source_hash: "3a51c520"
translator: agent
reviewed_by: ""
---

Trung vị, trung bình cắt tỉa và toàn bộ hàm phân vị là các ánh xạ $\varphi$ của một hàm phân phối $F$. Nếu $\varphi$ có đạo hàm tại $F$ theo nghĩa thích hợp thì phân phối giới hạn của $\varphi(F_n)$ suy ra từ phân phối giới hạn của $F_n$.

## Các ánh xạ thay đổi theo $n$

::: lemma lem:dnkc-extended-mapping (Định lý ánh xạ mở rộng) {lean="none: Mathlib chỉ có kết quả loại này cho các phân phối Borel"}
Cho $\mathbb{D}$ và $\mathbb{E}$ là các không gian mêtric, và cho $g_n : \mathbb{D}_n \to \mathbb{E}$ và $g : \mathbb{D}_0 \to \mathbb{E}$ là các ánh xạ trên những tập con của $\mathbb{D}$. Giả sử $g_{n_j}(z_j) \to g(z)$ mỗi khi $n_1 < n_2 < \cdots$, $z_j \in \mathbb{D}_{n_j}$ và $z_j \to z \in \mathbb{D}_0$. Giả sử $X_n$ có các giá trị thuộc $\mathbb{D}_n$, $X_n \Rightarrow X$ với mọi giá trị của $X$ thuộc $\mathbb{D}_0$, và $g(X)$ là một phần tử ngẫu nhiên. Khi đó $g_n(X_n) \Rightarrow g(X)$.
:::

::: proof
Cho $C \subseteq \mathbb{E}$ là tập đóng, và gọi $B_k$ là bao đóng của $\bigcup_{m \ge k} g_m^{-1}(C)$. Giả sử $z \in \mathbb{D}_0$ thuộc mọi $B_k$. Khi đó ta tìm được $n_1 < n_2 < \cdots$ và $z_j \in g_{n_j}^{-1}(C)$ có khoảng cách đến $z$ nhỏ hơn $\frac1j$. Vậy $g(z) = \lim_j g_{n_j}(z_j) \in C$. Với $n \ge k$, biến cố $g_n(X_n) \in C$ kéo theo $X_n \in B_k$. Theo @lem:dnkc-portmanteau, $\limsup_n P^*(g_n(X_n) \in C) \le P(X \in B_k)$ với mỗi $k$. Khi $k \to \infty$, vế phải tiến tới $P(X \in \bigcap_k B_k) \le P(g(X) \in C)$. Bổ đề đó cho $g_n(X_n) \Rightarrow g(X)$.
:::

::: definition def:dnkc-hadamard (Đạo hàm Hadamard) {lean="none: Mathlib không có đạo hàm Hadamard"}
Cho $\mathbb{D}$ và $\mathbb{E}$ là các không gian định chuẩn, cho $\varphi : \mathbb{D}_\varphi \to \mathbb{E}$ là một ánh xạ trên một tập con của $\mathbb{D}$, cho $\theta \in \mathbb{D}_\varphi$, và cho $\mathbb{D}_0$ là một không gian con tuyến tính của $\mathbb{D}$. Một ánh xạ tuyến tính liên tục $\varphi_\theta' : \mathbb{D} \to \mathbb{E}$ là một **đạo hàm Hadamard** của $\varphi$ tại $\theta$ *theo phương tiếp xúc với* $\mathbb{D}_0$ nếu
$$ \frac{\varphi(\theta + t_j h_j) - \varphi(\theta)}{t_j} \to \varphi_\theta'(h) $$ {#eq:dnkc-hadamard}
với mọi dãy $t_j > 0$ có $t_j \to 0$ và mọi dãy $h_j \to h \in \mathbb{D}_0$ có $\theta + t_j h_j \in \mathbb{D}_\varphi$.
:::

Chỉ giới hạn của các hướng $h_j$ phải thuộc $\mathbb{D}_0$. Điều kiện này phù hợp với quá trình thực nghiệm: các quỹ đạo của quá trình có bước nhảy, nhưng giới hạn của quá trình là liên tục.

::: theorem thm:dnkc-functional-delta (Phương pháp delta phiếm hàm) {lean="none: Mathlib không có loại hội tụ yếu này"}
Cho $\varphi$ có đạo hàm Hadamard $\varphi_\theta'$ tại $\theta$ theo phương tiếp xúc với $\mathbb{D}_0$. Giả sử $T_n$ có các giá trị thuộc $\mathbb{D}_\varphi$, $r_n \to \infty$ và $r_n (T_n - \theta) \Rightarrow X$, với mọi giá trị của $X$ thuộc $\mathbb{D}_0$. Khi đó
$$ r_n \big( \varphi(T_n) - \varphi(\theta) \big) \Rightarrow \varphi_\theta'(X) , $$
và $r_n ( \varphi(T_n) - \varphi(\theta) ) - \varphi_\theta' ( r_n(T_n - \theta) ) \to 0$ theo xác suất ngoài.
:::

::: proof
Đặt $\mathbb{D}_n = \{ h : \theta + h/r_n \in \mathbb{D}_\varphi \}$ và $g_n(h) = r_n ( \varphi(\theta + h/r_n) - \varphi(\theta) )$ trên $\mathbb{D}_n$. Theo @eq:dnkc-hadamard với $t_j = 1/r_{n_j}$, ta có $g_{n_j}(h_j) \to \varphi_\theta'(h)$ khi $h_j \to h \in \mathbb{D}_0$. Ánh xạ $\varphi_\theta'$ liên tục, nên $\varphi_\theta'(X)$ là một phần tử ngẫu nhiên. Áp dụng @lem:dnkc-extended-mapping cho $X_n = r_n (T_n - \theta)$, ta được khẳng định thứ nhất. Các ánh xạ $g_n - \varphi_\theta'$ thỏa mãn giả thiết của bổ đề này với giới hạn $g = 0$. Vậy các giá trị của chúng tại $X_n$ hội tụ yếu đến $0$, và theo @lem:dnkc-portmanteau, hội tụ đến $0$ theo xác suất ngoài.
:::

Bước này, từ $T_n$ đến $\varphi(T_n)$, là **phương pháp delta phiếm hàm**.

## Các phân vị

Đặt $G^{-1}(u) = \inf \{ y : G(y) \ge u \}$ với một hàm phân phối $G$ và $0 < u < 1$. Khi đó $G^{-1}(u) \le y$ khi và chỉ khi $G(y) \ge u$.

::: lemma lem:dnkc-quantile (Đạo hàm của ánh xạ phân vị) {lean="none: Mathlib không có ánh xạ phân vị"}
Cho $0 < a < b < 1$. Cho $F$ là một hàm phân phối có đạo hàm $f$ liên tục và dương trên một khoảng mở $I$ chứa $[F^{-1}(a), F^{-1}(b)]$. Gọi $\mathbb{D}_\varphi \subset \ell^\infty(\mathbb{R})$ là tập mọi hàm phân phối, và gọi $\varphi(G) \in \ell^\infty([a, b])$ là hàm $u \mapsto G^{-1}(u)$. Cho $\mathbb{D}_0$ gồm các hàm trong $\ell^\infty(\mathbb{R})$ liên tục tại mỗi điểm của $[F^{-1}(a), F^{-1}(b)]$. Khi đó $\varphi$ có đạo hàm Hadamard tại $F$ theo phương tiếp xúc với $\mathbb{D}_0$, đó là
$$ \varphi_F'(h)(u) = - \frac{h(F^{-1}(u))}{f(F^{-1}(u))} . $$ {#eq:dnkc-quantile-derivative}
:::

::: proof
Cho $G_j = F + t_j h_j$ là các hàm phân phối với $t_j \to 0$, $t_j > 0$ và $h_j \to h \in \mathbb{D}_0$. Đặt $q = F^{-1}$ và $q_j = G_j^{-1}$ trên $[a, b]$, và cho $M > 0$ là một cận của mọi $\lVert h_j \rVert$. Chọn $\eta > 0$ với $L = [q(a) - \eta, q(b) + \eta] \subset I$, và gọi $c > 0$ là giá trị nhỏ nhất của $f$ trên $L$. Khi đó $F(q(u)) = u$.

*Sai số có cấp $t_j$.* Đặt $s = 2 M t_j / c$, và lấy $j$ đủ lớn để $s \le \eta$. Khi đó
$$ G_j(q(u) - s) \le u - c s + M t_j < u , \qquad G_j(q(u) + s) \ge u + c s - M t_j \ge u . $$
Vậy $\lvert q_j(u) - q(u) \rvert \le 2 M t_j / c$ với mọi $u \in [a, b]$.

*Đạo hàm.* Theo định nghĩa của $q_j$
$$ G_j \big( q_j(u) - t_j^2 \big) < u \le G_j \big( q_j(u) \big) . $$ {#eq:dnkc-squeeze}
Cho $y$ là $q_j(u)$ hoặc $q_j(u) - t_j^2$. Khi đó $y - q(u) = O(t_j)$ đều theo $u$. Vì $f$ liên tục đều trên $L$, ta được $F(y) = u + f(q(u)) (y - q(u)) + o(t_j)$. Vì $h$ liên tục tại mỗi điểm của tập compact $[q(a), q(b)]$ và $h_j \to h$ đều, ta có $h_j(y) = h(q(u)) + o(1)$. Hai ước lượng sai số này đều theo $u$. Vậy
$$ G_j(y) = u + f(q(u)) \, (q_j(u) - q(u)) + t_j h(q(u)) + o(t_j) $$
với cả hai cách chọn $y$. Theo @eq:dnkc-squeeze, số này ít nhất là $u$ với một cách chọn và nhỏ hơn $u$ với cách chọn kia. Do đó $f(q(u)) (q_j(u) - q(u)) / t_j + h(q(u)) \to 0$ đều theo $u$. Chia cho $f(q(u)) \ge c$.
:::

::: theorem thm:dnkc-quantile-process (Quá trình phân vị) {lean="none: Mathlib không có ánh xạ phân vị"}
Cho $F$, $a$ và $b$ như trong @lem:dnkc-quantile, và cho $F_n$ là hàm phân phối thực nghiệm của dữ liệu độc lập có hàm phân phối $F$. Khi đó trong $\ell^\infty([a, b])$
$$ \sqrt n \, \big( F_n^{-1}(u) - F^{-1}(u) \big) \Rightarrow - \frac{B(u)}{f(F^{-1}(u))} , $$ {#eq:dnkc-quantile-process}
trong đó $B$ là một cầu Brown. Giới hạn là một quá trình Gauss có kỳ vọng $0$ và hiệp phương sai $\frac{\min(s, t) - s t}{f(F^{-1}(s)) \, f(F^{-1}(t))}$.
:::

::: proof
Theo @eq:dnkc-donsker-line, $\sqrt n \, (F_n - F) \Rightarrow B \circ F$. Hàm $F$ liên tục trên $I$, nên mọi quỹ đạo của $B \circ F$ thuộc $\mathbb{D}_0$. Bây giờ @thm:dnkc-functional-delta và @lem:dnkc-quantile cho giới hạn $\varphi_F'(B \circ F)$, và $F(F^{-1}(u)) = u$.
:::

Quá trình ở vế trái là **quá trình phân vị** (@fig:dnkc-quantile-process).

::: figure fig:dnkc-quantile-process {fig=p7-dnkc-quantile-process width=0.85}
Quá trình phân vị của $200$ giá trị mô phỏng từ $N(0, 1)$ trên $[0.1, 0.9]$ (đường cong nét đậm), và số hạng tuyến tính $-\sqrt n \, (F_n - F)(F^{-1}(u)) / f(F^{-1}(u))$ của cùng dữ liệu đó (đường cong nét mảnh). Các đường cong nét đứt nằm ở $\pm 1.96$ lần độ lệch chuẩn của giới hạn.
:::

::: example ex:dnkc-median (Trung vị là một ánh xạ)
Đặt $m = F^{-1}(\frac12)$. Theo @eq:dnkc-quantile-derivative, đạo hàm của trung vị là $h \mapsto -h(m)/f(m)$. Cho $F = \Phi$, và chuyển một phần khối lượng có tỉ lệ $t$ đến điểm $5$. Khi đó $h = \mathbf{1}_{[5, \infty)} - \Phi$ và $h(0) = -\frac12$, nên trung vị dịch chuyển khoảng $t \sqrt{\pi/2}$. Với $t = 0.1$, số này là $0.1253$, còn độ dịch chuyển chính xác là $\Phi^{-1}(0.5/0.9) = 0.1397$. Với dữ liệu từ $N(0, 1)$, phân phối giới hạn của $\sqrt n$ lần trung vị là phân phối của $-B(\frac12) \sqrt{2\pi}$, có phương sai $\frac\pi2$.
:::

Trung bình cắt tỉa là một ánh xạ tuyến tính liên tục của hàm phân vị, nên ta cũng suy ra được phân phối giới hạn của nó (@exr:dnkc-trimmed-mean).

::: example ex:dnkc-roc (Diện tích dưới đường cong ROC)
Cho các điểm số $X_1, \ldots, X_n$ và $Y_1, \ldots, Y_m$ của hai nhóm là các biến độc lập, với các hàm phân phối liên tục $F$ và $G$. Diện tích dưới đường cong ROC là $\theta = P(X < Y) = \int F \, dG$. Ước lượng $\hat\theta = \int F_n \, dG_m$ của diện tích này là tỉ lệ các cặp có $X_i \le Y_j$. Vì $\int F \, d(G_m - G) = - \int (G_m - G) \, dF$, ta có
$$ \hat\theta - \theta = \int (F_n - F) \, dG - \int (G_m - G) \, dF + R , \quad R = \int (F_n - F) \, d(G_m - G) . $$
Đại lượng $R$ là trung bình của $nm$ biến $\mathbf{1}\{X_i \le Y_j\} - F(Y_j) + G(X_i) - 1 + \theta$. Mỗi biến này có kỳ vọng $0$ khi biết $X_i$ và cũng có kỳ vọng $0$ khi biết $Y_j$, nên chúng không tương quan. Giá trị tuyệt đối của chúng không vượt quá $2$, nên $E R^2 \le \frac{4}{nm}$. Cho $n, m \to \infty$ với $\frac{n}{n+m} \to \lambda$. Hai số hạng còn lại là các ánh xạ tuyến tính liên tục của hai quá trình độc lập. Ở đây không gian là không gian con đóng gồm các hàm đo được bị chặn, như trong lời giải của @exr:dnkc-cramer-mises. Vậy theo @cor:dnkc-slutsky và @prop:dnkc-mapping
$$ \sqrt{\tfrac{nm}{n+m}} \, ( \hat\theta - \theta ) \Rightarrow \sqrt{1 - \lambda} \int B(F) \, dG - \sqrt\lambda \int B'(G) \, dF $$
với hai cầu Brown độc lập $B$ và $B'$. Vì $\int F_n \, dG$ là trung bình của các số $1 - G(X_i)$ và $\int G_m \, dF$ là trung bình của các số $1 - F(Y_j)$, giới hạn có phương sai $(1 - \lambda) \operatorname{Var} G(X) + \lambda \operatorname{Var} F(Y)$, như trong Mục 6.5.
:::

## Bootstrap

Gọi $P_n^*$ là phân phối thực nghiệm của $n$ lần rút độc lập từ $P_n$, và đặt $G_n^* f = \sqrt n \, (P_n^* f - P_n f)$.

::: theorem thm:dnkc-bootstrap (Bootstrap của một lớp Donsker, phát biểu mà không chứng minh) {lean="none: Mathlib không có bootstrap"}
1. Cho $\mathcal{F}$ là một lớp Donsker đối với $P$, như trong @def:dnkc-donsker. Khi đó với hầu hết mọi dãy dữ liệu $X_1, X_2, \ldots$, được giữ cố định, $G_n^* \Rightarrow G_P$ trong $\ell^\infty(\mathcal{F})$.
2. Cho $\varphi$ như trong @thm:dnkc-functional-delta, với $r_n = \sqrt n$, và gọi $T_n^*$ là bản sao của $T_n$ được tính từ các lần rút. Nếu khi biết dữ liệu, $\sqrt n \, (T_n^* - T_n)$ có cùng phân phối giới hạn với $\sqrt n \, (T_n - \theta)$, theo xác suất, thì $\sqrt n \, (\varphi(T_n^*) - \varphi(T_n))$ và $\sqrt n \, (\varphi(T_n) - \varphi(\theta))$ cũng có cùng một phân phối giới hạn theo nghĩa đó.
:::

Phần 1 là một định lý của Giné và Zinn, và hai tác giả này cũng chỉ ra một chiều đảo [@ginezinn1990]. Đối với phần 2, xem [@gill1989; @beutnerzahle2016]. Cùng với @lem:dnkc-quantile, hai phần này cho bootstrap của các phân vị và của trung bình cắt tỉa.

::: check chk:dnkc-functional-delta
1. Trong @eq:dnkc-hadamard, vì sao chỉ lấy $h_j = h$ với mọi $j$ là chưa đủ?
2. Chứng minh của @lem:dnkc-quantile dùng tính liên tục của $h$ trên $[q(a), q(b)]$ ở đâu?
3. Tìm phương sai của giới hạn của $\sqrt n \, (F_n^{-1}(\frac12) - \frac12)$ với dữ liệu đều trên $[0, 1]$.
:::
