---
title: "Đối đạo hàm và tiêu chuẩn Mordukhovich"
source: content/C17-convex-analysis/06-variational-analysis/06-vrnl-coderivative.md
source_hash: "a03b864e"
translator: agent
reviewed_by: ""
---

Ta xét lại $F(x) = x^2$ trên $\mathbb{R}$ và đồ thị $G$ của nó. Tại $(1, 1)$, đồ thị là một đường cong với các pháp tuyến $\mathbb{R} (2, -1)$, và không pháp tuyến nào có dạng $(0, w)$ với $w \ne 0$. Tại $(0, 0)$, các pháp tuyến là $\mathbb{R} (0, 1)$, tất cả đều có dạng $(0, w)$. Theo @sec:vrnl-regularity, ánh xạ này chính quy mêtric tại $1$ ứng với $1$ và không chính quy mêtric tại $0$ ứng với $0$. Mục này chứng tỏ rằng cách kiểm tra bằng pháp tuyến như vậy dùng được cho mọi ánh xạ đa trị có đồ thị đóng trong không gian hữu hạn chiều.

Ta làm việc trong $\mathbb{R}^n \times \mathbb{R}^m$ với chuẩn Euclid, như ở @sec:vrnl-normals.

## Đối đạo hàm

::: definition def:vrnl-coderivative (Đối đạo hàm) {lean="none: Mathlib không có đối đạo hàm của một ánh xạ đa trị"}
Cho $F \colon \mathbb{R}^n \rightrightarrows \mathbb{R}^m$ có đồ thị $G$ đóng địa phương tại $(\bar x, \bar y) \in G$. **Đối đạo hàm** của $F$ tại $\bar x$ ứng với $\bar y$ là ánh xạ đa trị $D^* F(\bar x \mid \bar y) \colon \mathbb{R}^m \rightrightarrows \mathbb{R}^n$ với
$$ D^* F(\bar x \mid \bar y)(w) = \{ v \in \mathbb{R}^n : (v, -w) \in N_G(\bar x, \bar y) \} . $$
:::

Với $F$ thuộc lớp $C^1$ ở gần $\bar x$ và $\bar y = F(\bar x)$, @exr:vrnl-smooth-coderivative chứng tỏ rằng $D^* F(\bar x \mid \bar y)(w) = \{ F'(\bar x)^{\mathsf T} w \}$. Vậy đối đạo hàm là toán tử liên hợp của đạo hàm, và $0 \in D^* F(\bar x \mid \bar y)(w)$ với $w \ne 0$ nghĩa là $F'(\bar x)^{\mathsf T}$ có hạt nhân khác không, tức là $F'(\bar x)$ không phải là toàn ánh.

## Tiêu chuẩn

::: theorem thm:vrnl-mordukhovich (Tiêu chuẩn Mordukhovich) {lean="none: Mathlib không có đối đạo hàm của một ánh xạ đa trị"}
Cho $F \colon \mathbb{R}^n \rightrightarrows \mathbb{R}^m$ có đồ thị đóng $G$, và cho $(\bar x, \bar y) \in G$. Khi đó $F$ chính quy mêtric tại $\bar x$ ứng với $\bar y$ khi và chỉ khi
$$ 0 \in D^* F(\bar x \mid \bar y)(w) \implies w = 0 . $$ {#eq:vrnl-mordukhovich}
Nếu $F$ chính quy mêtric với hằng số $\kappa$, thì $\lVert w \rVert \le \kappa \lVert v \rVert$ với mọi $v \in D^* F(\bar x \mid \bar y)(w)$.
:::

Chứng minh gồm bốn bước. Với điều kiện cần, ta dời $y$ theo hướng của một pháp tuyến và dùng tính chính quy để tìm các điểm của đồ thị ở gần đó, từ đó chặn được pháp tuyến ấy. Với điều kiện đủ, một lập luận compact biến @eq:vrnl-mordukhovich thành một cận $\lVert u \rVert \le \kappa \lVert v \rVert$ cho các pháp tuyến Fréchet $(v, u)$ ở gần $(\bar x, \bar y)$. Sau đó nguyên lý Ekeland trên đồ thị cho một điểm mà tại đó phần dư không giảm được nữa. Quy tắc tổng mờ tại điểm này cho một pháp tuyến vi phạm cận đó, trừ khi điểm đó là nghiệm của phương trình.

::: proof
Điều kiện cần. Giả sử @eq:vrnl-regular đúng với $\kappa$ trên các hình cầu $B(\bar x, \rho)$ và $B(\bar y, \rho)$. Cho $(x, y) \in G$ với $\lVert x - \bar x \rVert < \rho / 2$ và $\lVert y - \bar y \rVert < \rho / 2$, và cho $(v, u) \in \hat N_G(x, y)$ với $u \ne 0$. Đặt $e = u / \lVert u \rVert$ và $y_t = y + t e$. Với $t > 0$ nhỏ, $y_t \in B(\bar y, \rho)$, và @eq:vrnl-regular cùng với $y \in F(x)$ cho $\operatorname{dist}(x, F^{-1}(y_t)) \le \kappa t$. Chọn $x_t$ với $y_t \in F(x_t)$ và $\lVert x_t - x \rVert \le \kappa t + t^2$. Các điểm $(x_t, y_t)$ thuộc $G$ và cách $(x, y)$ một khoảng không vượt quá $(\kappa + 1) t + t^2$, nên định nghĩa của $\hat N_G$ cho
$$ t \lVert u \rVert = \langle u, y_t - y \rangle \le - \langle v, x_t - x \rangle + o(t) \le \lVert v \rVert (\kappa t + t^2) + o(t) . $$
Chia cho $t$ và cho $t \downarrow 0$, ta được $\lVert u \rVert \le \kappa \lVert v \rVert$. Điều này cũng đúng với $u = 0$. Một pháp tuyến giới hạn tại $(\bar x, \bar y)$ là giới hạn của các $(v, u)$ như vậy, nên $\lVert u \rVert \le \kappa \lVert v \rVert$ với $(v, u) \in N_G(\bar x, \bar y)$. Với $u = -w$, đây là cận của định lý, và $v = 0$ buộc $w = 0$.

Điều kiện đủ, bước 1. Ta khẳng định rằng có $r > 0$ và $\kappa > 0$ với $\lVert u \rVert \le \kappa \lVert v \rVert$ cho mọi $(v, u) \in \hat N_G(x, y)$ với $(x, y) \in G \cap B((\bar x, \bar y), r)$. Nếu không, có $(x_k, y_k) \to (\bar x, \bar y)$ trong $G$ và $(v_k, u_k) \in \hat N_G(x_k, y_k)$ với $\lVert u_k \rVert > k \lVert v_k \rVert$. Nón bất biến khi nhân với một số dương, nên ta lấy $\lVert u_k \rVert = 1$. Khi đó $v_k \to 0$, và một dãy con có $u_k \to u$ với $\lVert u \rVert = 1$. Vậy $(0, u) \in N_G(\bar x, \bar y)$, tức là $0 \in D^* F(\bar x \mid \bar y)(-u)$, trái với @eq:vrnl-mordukhovich.

Bước 2. Đặt $\kappa' = \kappa + 2$ và $\gamma = r / (4 (2 \kappa' + 1))$. Cho $(x, y_0) \in G$ và $y \in \mathbb{R}^m$ với $\lVert x - \bar x \rVert < \gamma$, $\lVert y_0 - \bar y \rVert < \gamma$ và $\lVert y - \bar y \rVert < \gamma$. Ta chứng tỏ rằng $\operatorname{dist}(x, F^{-1}(y)) \le \kappa' \varepsilon_0$, trong đó $\varepsilon_0 = \lVert y - y_0 \rVert$. Nếu $\varepsilon_0 = 0$ thì điều này đúng, nên giả sử $\varepsilon_0 > 0$. Tập $G$ đóng, nên nó đầy đủ với mêtric $d((x_1, y_1), (x_2, y_2)) = \lVert x_1 - x_2 \rVert + \lVert y_1 - y_2 \rVert$. Hàm $\varphi(x', y') = \lVert y' - y \rVert$ trên $G$ liên tục và không âm, và $\varphi(x, y_0) = \varepsilon_0 \le \inf \varphi + \varepsilon_0$. Theo @thm:cvsd-ekeland với $\varepsilon = \varepsilon_0$ và $\lambda = \kappa' \varepsilon_0$, có $z = (x_1, y_1) \in G$ với
$$ d(z, (x, y_0)) \le \kappa' \varepsilon_0 , \qquad \varphi(p) + \tfrac{1}{\kappa'} d(p, z) > \varphi(z) \quad \text{với } p \in G , \ p \ne z . $$
Nếu $y_1 = y$, thì $x_1 \in F^{-1}(y)$ và $\lVert x_1 - x \rVert \le \kappa' \varepsilon_0$, như đã khẳng định.

Giả sử $y_1 \ne y$. Khi đó $z$ là một điểm cực tiểu của $\iota_G + \psi$ trên $\mathbb{R}^n \times \mathbb{R}^m$, trong đó $\psi(x', y') = \lVert y' - y \rVert + \frac{1}{\kappa'} (\lVert x' - x_1 \rVert + \lVert y' - y_1 \rVert)$ là hàm Lipschitz. Vậy $0 \in \hat\partial (\iota_G + \psi)(z)$. Cố định $\eta > 0$ nhỏ hơn $1 / ((\kappa + 1)(\kappa + 2))$, $r / 2$ và $\lVert y_1 - y \rVert$. @lem:vrnl-fuzzy-sum cho $z' \in G$ và $p' = (x'', y'')$, cả hai cách $z$ một khoảng nhỏ hơn $\eta$, với $(v, u) \in \hat N_G(z')$ và $(a, b) \in \hat\partial \psi(p')$, và $\lVert (v + a, u + b) \rVert < \eta$. Ở đây ta đã dùng phần 3 của @prop:vrnl-limiting-subgradients cho $\iota_G$.

Ta chặn $(a, b)$. Hàm $\psi$ là $\frac{1}{\kappa'}$-Lipschitz theo $x'$, nên lập luận của phần 6 trong @prop:vrnl-limiting-subgradients cho $\lVert a \rVert \le 1/\kappa'$. Vì $\lVert y'' - y_1 \rVert < \lVert y_1 - y \rVert$, ta có $y'' \ne y$. Đặt $e = (y'' - y)/\lVert y'' - y \rVert$. Với $t > 0$ nhỏ, $\psi(x'', y'' - t e) - \psi(p') \le -t + t / \kappa'$, còn định nghĩa của $\hat\partial \psi(p')$ cho một cận dưới $-t \langle b, e \rangle - o(t)$. Vậy $\lVert b \rVert \ge \langle b, e \rangle \ge 1 - 1/\kappa'$. Khi đó
$$ \lVert v \rVert < \frac{1}{\kappa'} + \eta , \qquad \lVert u \rVert > 1 - \frac{1}{\kappa'} - \eta . $$
Điểm $z'$ ở gần $(\bar x, \bar y)$. Thật vậy, $\varepsilon_0 < 2 \gamma$, nên $\lVert z - (\bar x, \bar y) \rVert \le 2 \gamma + d(z, (x, y_0)) < 2 \gamma (1 + \kappa') < r / 2$, và $\lVert z' - z \rVert < r / 2$. Bước 1 cho $\lVert u \rVert \le \kappa \lVert v \rVert$, nên $1 - \frac{1}{\kappa + 2} - \eta < \frac{\kappa}{\kappa + 2} + \kappa \eta$. Điều này nói rằng $\frac{1}{\kappa + 2} < (\kappa + 1) \eta$, trái với cách chọn $\eta$. Vậy $y_1 = y$.

Bước 3. Cho $\tau = \gamma / 3$, $x \in B(\bar x, \tau)$ và $y \in B(\bar y, \tau)$. Nếu $\operatorname{dist}(y, F(x)) < \gamma / 2$, thì mỗi $y_0 \in F(x)$ với $\lVert y - y_0 \rVert < \gamma / 2$ có $\lVert y_0 - \bar y \rVert < \gamma$, và bước 2 cho $\operatorname{dist}(x, F^{-1}(y)) \le \kappa' \lVert y - y_0 \rVert$. Lấy cận dưới đúng trên các $y_0$ này, ta được $\operatorname{dist}(x, F^{-1}(y)) \le \kappa' \operatorname{dist}(y, F(x))$. Nếu $\operatorname{dist}(y, F(x)) \ge \gamma / 2$, thì bước 2 tại $(\bar x, \bar y)$ cho $\operatorname{dist}(\bar x, F^{-1}(y)) \le \kappa' \tau$. Khi đó
$$ \operatorname{dist}(x, F^{-1}(y)) < (1 + \kappa') \tau \le \kappa' \frac{\gamma}{2} \le \kappa' \operatorname{dist}(y, F(x)) , $$
vì $\kappa' \ge 2$. Vậy $F$ chính quy mêtric tại $\bar x$ ứng với $\bar y$ với hằng số $\kappa + 2$.
:::

Định lý này thay việc quét qua một lân cận trong @def:vrnl-metric-regularity bằng một phép kiểm tra duy nhất tại điểm đang xét. Chứng minh cần không gian hữu hạn chiều ở bước 1, nơi các dãy pháp tuyến bị chặn có dãy con hội tụ. Trong không gian vô hạn chiều, nón pháp tuyến giới hạn có thể quá nhỏ. A. D. Ioffe lưu ý rằng dưới vi phân Fréchet giới hạn của $-\lVert \cdot \rVert$ trên $C[0, 1]$ rỗng tại mọi điểm [@ioffe2016]. Ioffe cho biết rằng Mordukhovich đã thông báo một dạng của định lý này trong một cuốn sách năm 1988, và ông cũng nhắc tới một bài báo năm 1993 [@ioffe2016; @mordukhovich1993]. Ông nói thêm rằng bước chính, tức ước lượng dưới, suy ra ngay từ các công trình trước đó của chính ông.

## Các hệ ràng buộc

Cho $g \colon \mathbb{R}^n \to \mathbb{R}^p$ và $h \colon \mathbb{R}^n \to \mathbb{R}^q$ thuộc lớp $C^1$, và định nghĩa $F \colon \mathbb{R}^n \rightrightarrows \mathbb{R}^p \times \mathbb{R}^q$ bởi
$$ F(x) = \{ (y, z) : g(x) \le y , \ h(x) = z \} . $$
Khi đó $F^{-1}(y, z)$ là tập các điểm thỏa mãn các ràng buộc bị nhiễu $g(x) \le y$ và $h(x) = z$. Đồ thị của $F$ đóng. Để tính các pháp tuyến của nó, ta làm phẳng nó bằng một phép đổi biến.

::: lemma lem:vrnl-diffeo (Pháp tuyến qua một phép đổi biến) {lean="none: Mathlib không có nón pháp tuyến Fréchet của một tập"}
Cho $W, W' \subseteq \mathbb{R}^N$ mở, và cho $\Psi \colon W \to W'$ là một song ánh thuộc lớp $C^1$ có ánh xạ ngược thuộc lớp $C^1$. Cho $S \subseteq W$ và $p \in S$. Khi đó
$$ \hat N_S(p) = \Psi'(p)^{\mathsf T} \hat N_{\Psi(S)}(\Psi(p)) , \qquad N_S(p) = \Psi'(p)^{\mathsf T} N_{\Psi(S)}(\Psi(p)) , $$
đẳng thức thứ hai đúng khi $S$ đóng địa phương tại $p$.
:::

::: proof
Cho $q \in S$ và $\zeta \in \hat N_{\Psi(S)}(\Psi(q))$. Gần $q$, các ánh xạ $\Psi$ và $\Psi^{-1}$ là Lipschitz, nên $\lVert \Psi(u) - \Psi(q) \rVert$ và $\lVert u - q \rVert$ chỉ hơn kém nhau những nhân tử hằng số. Với $u \in S$ gần $q$,
$$ \langle \Psi'(q)^{\mathsf T} \zeta, u - q \rangle = \langle \zeta, \Psi(u) - \Psi(q) \rangle + o(\lVert u - q \rVert) \le o(\lVert u - q \rVert) . $$
Vậy $\Psi'(q)^{\mathsf T} \zeta \in \hat N_S(q)$. Cùng lập luận đó cho $\Psi^{-1}$, có đạo hàm tại $\Psi(q)$ là $\Psi'(q)^{-1}$, cho bao hàm thức ngược lại. Với các nón giới hạn, ánh xạ $q \mapsto \Psi'(q)^{\mathsf T}$ liên tục và có các giá trị khả nghịch, nên $v_k = \Psi'(q_k)^{\mathsf T} \zeta_k$ hội tụ khi và chỉ khi $\zeta_k$ hội tụ. Tập $\Psi(S)$ đóng địa phương tại $\Psi(p)$, vì $\Psi$ là một phép đồng phôi.
:::

::: corollary cor:vrnl-mfcq (Tính chính quy của các hệ ràng buộc) {lean="none: Mathlib không có tính chính quy mêtric của một ánh xạ đa trị"}
Cho $g$, $h$ và $F$ như trên, và cho $g(\bar x) \le 0$, $h(\bar x) = 0$. Khi đó $F$ chính quy mêtric tại $\bar x$ ứng với $(0, 0)$ khi và chỉ khi [[mfcq|điều kiện Mangasarian-Fromovitz]] của @def:kkt-mfcq đúng tại $\bar x$.
:::

::: proof
Cho $\mathcal A = \{ i : g_i(\bar x) = 0 \}$ là tập các chỉ số tích cực của @def:kkt-active. Ánh xạ $\Psi(x, y, z) = (x, y - g(x), z - h(x))$ thuộc lớp $C^1$ với ánh xạ ngược $(x, a, b) \mapsto (x, a + g(x), b + h(x))$ cũng thuộc lớp $C^1$. Nó biến $G = \operatorname{gra} F$ thành tập lồi đóng $K = \mathbb{R}^n \times \mathbb{R}^p_+ \times \{ 0 \}$, và biến $p = (\bar x, 0, 0)$ thành $(\bar x, -g(\bar x), 0)$. Theo phần 5 của @prop:vrnl-limiting-subgradients, $N_K$ là nón pháp tuyến lồi:
$$ N_K(\bar x, -g(\bar x), 0) = \{ 0 \} \times \{ a \in \mathbb{R}^p : a \le 0 , \ a_i = 0 \text{ với } i \notin \mathcal A \} \times \mathbb{R}^q . $$
Chuyển vị của $\Psi'(p)$ biến $(0, a, b)$ thành $(- g'(\bar x)^{\mathsf T} a - h'(\bar x)^{\mathsf T} b, a, b)$. Theo @lem:vrnl-diffeo,
$$ N_G(p) = \{ (- g'(\bar x)^{\mathsf T} a - h'(\bar x)^{\mathsf T} b, a, b) : a \le 0 , \ a_i = 0 \text{ với } i \notin \mathcal A , \ b \in \mathbb{R}^q \} . $$
Đặt $\lambda = -a$ và $\mu = -b$. Theo @thm:vrnl-mordukhovich, $F$ chính quy mêtric khi và chỉ khi điều sau đúng:
$$ \sum_{i \in \mathcal A} \lambda_i \nabla g_i(\bar x) + \sum_{j} \mu_j \nabla h_j(\bar x) = 0 , \ \lambda \ge 0 \implies \lambda = 0 , \ \mu = 0 . $$ {#eq:vrnl-positive-independence}
Giả sử MFCQ đúng với hướng $d$. Nếu tổng trong @eq:vrnl-positive-independence bằng $0$, thì tích vô hướng của nó với $d$ cho $\sum_{i \in \mathcal A} \lambda_i \langle \nabla g_i(\bar x), d \rangle = 0$ với các thừa số âm, nên $\lambda = 0$. Khi đó $\mu = 0$, vì các $\nabla h_j(\bar x)$ độc lập tuyến tính.

Ngược lại, giả sử @eq:vrnl-positive-independence đúng. Với $\lambda = 0$, nó nói rằng các $\nabla h_j(\bar x)$ độc lập tuyến tính. Cho $P$ là phép chiếu trực giao lên $\ker h'(\bar x)$. Nếu $\mathcal A = \varnothing$, thì $d = 0$ thỏa mãn MFCQ. Trong trường hợp khác, áp dụng @cor:cvxs-gordan cho ma trận có các hàng $(P \nabla g_i(\bar x))^{\mathsf T}$, $i \in \mathcal A$. Nếu có $\lambda \ge 0$, $\lambda \ne 0$ với $\sum_{i \in \mathcal A} \lambda_i P \nabla g_i(\bar x) = 0$, thì $\sum_{i \in \mathcal A} \lambda_i \nabla g_i(\bar x)$ thuộc bao tuyến tính của các $\nabla h_j(\bar x)$, trái với @eq:vrnl-positive-independence. Vậy có $d'$ với $\langle P \nabla g_i(\bar x), d' \rangle < 0$ với $i \in \mathcal A$. Khi đó $d = P d'$ thuộc $\ker h'(\bar x)$ và $\langle \nabla g_i(\bar x), d \rangle = \langle P \nabla g_i(\bar x), d' \rangle < 0$, nên MFCQ đúng.
:::

## Hai hệ bất đẳng thức

Lấy $p = 2$ và $q = 0$. Hệ chính quy là $g_1 = x_1^2 - x_2$ và $g_2 = x_1 + x_2 - 2$ tại $\bar x = (1, 1)$, nơi cả hai ràng buộc đều tích cực. Các gradient là $(2, -1)$ và $(1, 1)$, và $d = (-1, 0)$ cho $\langle \nabla g_1, d \rangle = -2$ và $\langle \nabla g_2, d \rangle = -1$. Vậy MFCQ đúng và hệ chính quy mêtric. Hệ có điểm lùi là $g_1 = -x_2$ và $g_2 = x_2 - x_1^3$ tại $0$, với tập chấp nhận được $\{ 0 \le x_2 \le x_1^3 \}$. Các gradient $(0, -1)$ và $(0, 1)$ có tổng bằng $0$, nên @eq:vrnl-positive-independence không đúng với $\lambda = (1, 1)$, và hệ không chính quy.

Ta có thể thấy trực tiếp vì sao hệ này không chính quy. Với $y = (-t, 0)$ và $t > 0$, tập bị nhiễu là $\{ t \le x_2 \le x_1^3 \}$, và điểm của nó gần $0$ nhất là $(t^{1/3}, t)$. Phần dư tại $x = 0$ là $\operatorname{dist}(y, F(0)) = t$. Vậy tỉ số trong @eq:vrnl-regular là $\sqrt{t^{2/3} + t^2} / t \approx t^{-2/3}$, bằng $100.005$ tại $t = 10^{-3}$. Tại $x = (-s, 0)$ và $y = 0$, phần dư là $s^3$ và khoảng cách là $s$, với tỉ số $s^{-2}$.

Hàm `KappaGrid` tính tỉ số lớn nhất trên một lưới có $7$ điểm trên mỗi trục. Các điểm $x$ phủ hình vuông có nửa cạnh $r$ quanh $\bar x$, và các điểm $y$ phủ hình vuông có nửa cạnh $r$ quanh $0$. Khoảng cách được tính bằng cách quét theo $x_1$.

```go file=examples/C17/variational/variational.go region=grid
pt := func(i int) float64 { return -r + 2*r*float64(i)/float64(n-1) }
kappa := 0.0
for i := 0; i < n; i++ {
    for j := 0; j < n; j++ {
        x := [2]float64{xbar[0] + pt(i), xbar[1] + pt(j)}
        for k := 0; k < n; k++ {
            for l := 0; l < n; l++ {
                y := [2]float64{pt(k), pt(l)}
                if res := s.Residual(y, x); res > 1e-12 {
                    kappa = math.Max(kappa, s.Dist(y, x)/res)
                }
            }
        }
    }
}
```

| Hệ | $r = 0.1$ | $r = 0.05$ |
|---|---|---|
| chính quy tại $(1, 1)$ | $0.7071$ | $0.7071$ |
| điểm lùi tại $0$ | $900.099$ | $3600.504$ |

Với hệ có điểm lùi, lưới chứa $x = (-r/3, 0)$ và $y = 0$, với tỉ số $9 / r^2$. Tỉ số tăng khi hình vuông thu nhỏ, đúng như phải thế khi không hằng số nào dùng được.

::: check chk:vrnl-coderivative
1. Tính $D^* F(0 \mid 0)$ cho $F(x) = x^2$ trên $\mathbb{R}$, và kiểm tra @eq:vrnl-mordukhovich.
2. Cho $F(x) = [x, \infty)$ trên $\mathbb{R}$, một ánh xạ có đồ thị đóng. Tính $N_{\operatorname{gra} F}(0, 0)$ và cho biết $F$ có chính quy mêtric tại $0$ ứng với $0$ hay không.
3. Kiểm tra MFCQ tại $(1, 1)$ cho một ràng buộc duy nhất $g(x) = x_1^2 + x_2^2 - 2 \le 0$.
:::
