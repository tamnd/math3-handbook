---
title: Trường đầy đủ
source: content/G4-manifolds/05-vector-fields-flows/04-vff-complete.md
source_hash: "a83d799d"
translator: agent
reviewed_by: ""
---

Phép quay của mặt cầu kéo dài mãi mãi, còn các đường cong của $x^2 \, \partial/\partial x$ thì dừng lại. Sự khác biệt này là một tính chất của trường.

::: definition def:vff-complete (Trường đầy đủ)
Một trường vectơ trơn $X$ trên $M$ là một **trường vectơ đầy đủ** khi mỗi đường cong tích phân cực đại của nó xác định trên toàn $\mathbb{R}$, tức là khi $\mathcal{D} = \mathbb{R} \times M$.
:::

::: lean def:vff-complete
:::

Các trường của $S^1$, $S^2$, $T^2$ và $S^3$ trong @sec:vff-fields là đầy đủ, vì ta đã tìm được các đường cong của chúng trên $\mathbb{R}$. Trường $x^2 \, \partial/\partial x$ trên $\mathbb{R}$ không đầy đủ. Trường $\partial/\partial x$ trên $(0, 1)$ cũng vậy, trong khi cùng công thức đó trên $\mathbb{R}$ cho một trường đầy đủ. Vậy tính đầy đủ phụ thuộc vào đa tạp chứ không chỉ vào công thức.

## Trường có giá compact

Giá của một trường $X$ là bao đóng của tập các điểm mà tại đó $X_p \ne 0$.

::: lemma lem:vff-uniform-time (Một thời gian đều) {lean="none: phát biểu dùng dòng cực đại của một trường vectơ, mà thư viện này chưa định nghĩa"}
Cho $K \subseteq M$ là tập compact. Tồn tại $\varepsilon > 0$ sao cho $(-\varepsilon, \varepsilon) \times K \subseteq \mathcal{D}$.
:::

::: proof
Theo @thm:vff-fundamental-flows, $\mathcal{D}$ mở và chứa $\{0\} \times K$. Vậy mỗi $p \in K$ có một lân cận $(-\varepsilon_p, \varepsilon_p) \times U_p$ nằm trong $\mathcal{D}$. Hữu hạn tập $U_p$ phủ $K$. Lấy $\varepsilon$ là số nhỏ nhất trong các $\varepsilon_p$ của chúng.
:::

::: theorem thm:vff-compact-complete (Giá compact cho tính đầy đủ) {lean="none: thư viện này chưa phát biểu kết quả này"}
Một trường vectơ trơn có giá compact là đầy đủ. Nói riêng, mọi trường vectơ trơn trên một đa tạp compact đều đầy đủ.
:::

::: proof
Cho $K$ là giá của $X$, và lấy $\varepsilon$ từ @lem:vff-uniform-time. Với $p \notin K$ ta có $X_p = 0$, và đường cong hằng tại $p$ là một đường cong tích phân trên $\mathbb{R}$. Vậy $(-\varepsilon, \varepsilon) \times M \subseteq \mathcal{D}$: mọi đường cong tích phân cực đại đều xác định với $|t| < \varepsilon$ quanh mỗi điểm xuất phát của nó.

Giả sử $J_p = (a, b)$ với $b < \infty$. Lấy $s \in J_p$ với $s > b - \varepsilon$, và đặt $q = \theta_s(p)$. Theo @lem:vff-group-law, $J_q = J_p - s$, có đầu mút phải là $b - s < \varepsilon$. Nhưng $J_q \supseteq (-\varepsilon, \varepsilon)$. Đây là một mâu thuẫn, nên $b = \infty$. Tương tự, $a = -\infty$.
:::

Chứng minh cho ta nhiều hơn thế. Nếu một đường cong tích phân cực đại có một đầu mút hữu hạn, nó không thể ở lại trong một tập compact gần đầu mút đó.

::: proposition prop:vff-escape (Bổ đề thoát) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $\gamma \colon J \to M$ là một đường cong tích phân cực đại của một trường trơn $X$, và cho $b = \sup J < \infty$. Khi đó với mỗi tập compact $K \subseteq M$ có một $t_0 \in J$ sao cho $\gamma(t) \notin K$ với $t_0 < t < b$.
:::

::: proof
Lấy $\varepsilon$ cho $K$ từ @lem:vff-uniform-time. Nếu $\gamma(s) \in K$ với một $s \in J$ nào đó thỏa $s > b - \varepsilon$, thì đường cong qua $q = \gamma(s)$ xác định với $|t| < \varepsilon$. Theo @lem:vff-group-law, $J - s = J_q \supseteq (-\varepsilon, \varepsilon)$, nên $J \supseteq (s - \varepsilon, s + \varepsilon)$. Vì $s + \varepsilon > b = \sup J$, điều này sai. Vậy mọi $t_0 \in J$ với $t_0 > b - \varepsilon$ đều dùng được.
:::

Với $x^2 \, \partial/\partial x$, sự thoát được thấy rõ trong @fig:vff-escape: đường cong qua $x_0 > 0$ rời khỏi mỗi khoảng $[-R, R]$ trước thời điểm $1/x_0$. Trên $(0, 1)$, trường $\partial/\partial x$ cũng thoát, về phía đầu mút bị thiếu $1$. Một đường cong trên một đa tạp compact không có chỗ nào để thoát ra, và đây là một chứng minh khác của @thm:vff-compact-complete.

Định lý này có ích cả ngoài các đa tạp compact. Nhân một trường $X$ bất kỳ với một hàm trơn $\beta$ có giá compact. Trường $\beta X$ đầy đủ, và gần các điểm mà tại đó $\beta = 1$, các đường cong của nó là các đường cong của $X$. Thủ thuật này, cùng với các hàm bướu của @lem:tgt-bump, biến nhiều câu hỏi địa phương về dòng thành các câu hỏi về dòng đầy đủ.

## Nhóm một tham số

Dòng của một trường đầy đủ là một ánh xạ trơn $\theta \colon \mathbb{R} \times M \to M$ với
$$ \theta_0 = \mathrm{id}_M , \qquad \theta_s \circ \theta_t = \theta_{s + t} \quad \text{với mọi } s, t \in \mathbb{R} . $$ {#eq:vff-one-parameter}
Mỗi $\theta_t$ là một vi phôi của $M$, với ánh xạ ngược $\theta_{-t}$. Một ánh xạ trơn $\theta \colon \mathbb{R} \times M \to M$ có các tính chất @eq:vff-one-parameter là một **nhóm một tham số các vi phôi** của $M$. Vậy $t \mapsto \theta_t$ là một đồng cấu từ nhóm cộng $\mathbb{R}$ vào nhóm các vi phôi của $M$.

::: proposition prop:vff-one-parameter (Nhóm một tham số là dòng) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $\theta$ là một nhóm một tham số các vi phôi của $M$. Đặt $X_p = \frac{d}{dt}\big|_{t = 0} \theta_t(p)$, vận tốc tại $0$ của đường cong $t \mapsto \theta_t(p)$. Khi đó $X$ là một trường vectơ trơn đầy đủ, và $\theta$ là dòng của nó.
:::

::: proof
Trong một bản đồ, các thành phần của $X_p$ là các đạo hàm riêng theo $t$ tại $t = 0$ của ánh xạ trơn $\theta$ viết trong tọa độ, nên chúng trơn theo $p$. Với $p$ và $t$ cố định, @eq:vff-one-parameter cho $\theta_{t + s}(p) = \theta_s(\theta_t(p))$. Đạo hàm theo $s$ tại $s = 0$ ở vế trái là vận tốc của $t \mapsto \theta_t(p)$ tại $t$, còn ở vế phải là $X_{\theta_t(p)}$. Vậy đường cong này là một đường cong tích phân của $X$ trên $\mathbb{R}$ xuất phát tại $p$. Nó là cực đại, và nó chính là $\gamma_p$.
:::

Vậy trường đầy đủ và nhóm một tham số các vi phôi là cùng một thứ. Lie gọi trường $X$ là phép biến đổi vô cùng bé của nhóm. Các phép quay $R_t$ của @ex:vff-sphere-flow tạo thành một nhóm một tham số của $S^2$, với trường $Z$. Dòng Kronecker trên $T^2$ là nhóm các phép tịnh tiến theo $(t, \alpha t)$ trong các góc. Trên $S^{2n - 1}$, dòng của trường @eq:vff-odd-field là nhóm một tham số $\theta_t(z) = e^{it} z$ trong tọa độ phức.

::: check chk:vff-complete
1. Trường $(1 + x^2) \, \partial/\partial x$ trên $\mathbb{R}$ có đầy đủ không? Tìm đường cong của nó qua $0$.
2. Trường $x \, \partial/\partial x$ có đầy đủ trên $\mathbb{R}$ không? Trên $(0, \infty)$? Trên $(0, 1)$?
3. Chứng minh rằng $\theta_t(x) = e^t x$ là một nhóm một tham số của $\mathbb{R}$, và tìm trường của nó.
:::
