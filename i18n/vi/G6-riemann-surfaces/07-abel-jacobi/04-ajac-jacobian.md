---
title: "Đa tạp Jacobi"
source: content/G6-riemann-surfaces/07-abel-jacobi/04-ajac-jacobian.md
source_hash: "b598b2c9"
translator: agent
reviewed_by: ""
---

Mục này chứng minh rằng các vectơ chu kỳ lập thành một lưới, rồi ánh xạ mặt vào thương của $\mathbb{C}^g$ theo lưới này.

## Lưới chu kỳ

Cho $X$ là một mặt Riemann compact giống $g$ và $\omega_1, \dots, \omega_g$ là một cơ sở của $\Omega(X)$. Với một lớp $c \in H_1(X, \mathbb{Z})$, đặt $\Pi(c) = \big( \int_c \omega_1, \dots, \int_c \omega_g \big) \in \mathbb{C}^g$. Tập $\Lambda = \{ \Pi(c) : c \in H_1(X, \mathbb{Z}) \}$ là một nhóm con của $\mathbb{C}^g$. Một *lưới* trong $\mathbb{C}^g$ là một nhóm con $\mathbb{Z} v_1 + \dots + \mathbb{Z} v_{2g}$, trong đó $v_1, \dots, v_{2g}$ độc lập tuyến tính trên $\mathbb{R}$.

::: theorem thm:ajac-lattice (Lưới chu kỳ) {lean="none: chứng minh dùng ma trận chu kỳ và các hệ thức song tuyến Riemann, mà Mathlib không có"}
Tập $\Lambda$ là một lưới trong $\mathbb{C}^g$, và $\Pi \colon H_1(X, \mathbb{Z}) \to \Lambda$ là một đẳng cấu. Nếu $\omega_1, \dots, \omega_g$ là cơ sở chuẩn hóa ứng với một cơ sở đồng điều chính tắc có ma trận chu kỳ $Z$ thì $\Lambda = \mathbb{Z}^g + Z \mathbb{Z}^g$.
:::

::: proof
Cho $c_1, \dots, c_{2g}$ là một cơ sở của $H_1(X, \mathbb{Z})$. Các vectơ $\Pi(c_i)$ sinh ra $\Lambda$. Giả sử $\sum_i r_i \Pi(c_i) = 0$ với $r_i \in \mathbb{R}$. Khi đó $\sum_i r_i \int_{c_i} \omega = 0$ với mọi $\omega \in \Omega(X)$. Các $r_i$ là số thực, nên điều tương tự đúng với $\bar\omega$, và do đó đúng với mỗi tổng $\alpha + \bar\beta$ với $\alpha, \beta \in \Omega(X)$. Theo phần 3 của @thm:hodg-dimension, có một tổng như vậy với $\int_{c_i} (\alpha + \bar\beta) = r_i$ với mọi $i$. Vậy $\sum_i r_i^2 = 0$, và mọi $r_i$ bằng $0$.

Trong cơ sở chuẩn hóa, $\Pi(a_k) = (\delta_{k1}, \dots, \delta_{kg})$ là một vectơ đơn vị, và $\Pi(b_k) = (Z_{k1}, \dots, Z_{kg})$ là hàng $k$ của $Z$. Theo @prop:ajac-symmetric, nó cũng là cột $k$.
:::

## Đa tạp Jacobi và ánh xạ vào nó

::: definition def:ajac-jacobian (Đa tạp Jacobi) {lean="none: định nghĩa dùng lưới các chu kỳ của các vi phân chỉnh hình, mà Mathlib không có"}
**Jacobi của một mặt Riemann compact** $X$ là nhóm thương $\operatorname{Jac} X = \mathbb{C}^g / \Lambda$. Nó còn được gọi là đa tạp Jacobi của $X$.
:::

Là một nhóm Lie thực, $\operatorname{Jac} X \cong \mathbb{R}^{2g}/\mathbb{Z}^{2g}$ compact và liên thông. Các quả cầu nhỏ trong $\mathbb{C}^g$ được ánh xạ đơn ánh vào $\operatorname{Jac} X$. Các ánh xạ ngược của chúng là các bản đồ, và các phép đổi bản đồ là phép tịnh tiến theo các phần tử của $\Lambda$. Vậy $\operatorname{Jac} X$ là một đa tạp phức số chiều $g$, và các phép toán nhóm là chỉnh hình. Ánh xạ thương $\mathbb{C}^g \to \operatorname{Jac} X$ là một ánh xạ phủ. Một cơ sở khác của $\Omega(X)$ biến đổi $\mathbb{C}^g$ bởi một ánh xạ tuyến tính khả nghịch chuyển lưới cũ thành lưới mới. Vì vậy các đa tạp Jacobi ứng với hai cơ sở đẳng cấu với nhau như các nhóm Lie phức. Khi $g = 0$, đa tạp Jacobi là một điểm.

::: definition def:ajac-abel-jacobi (Ánh xạ Abel-Jacobi) {lean="none: định nghĩa lấy tích phân các vi phân chỉnh hình dọc các đường trên mặt, và Mathlib không có dạng vi phân trên đa tạp"}
Cho $p_0 \in X$. **Ánh xạ Abel-Jacobi của một mặt Riemann** $X$ với điểm gốc $p_0$ là
$$ A \colon X \to \operatorname{Jac} X , \qquad A(p) = \Big( \int_{p_0}^p \omega_1 , \dots , \int_{p_0}^p \omega_g \Big) \bmod \Lambda , $$ {#eq:ajac-abel-jacobi}
trong đó cả $g$ tích phân dùng cùng một đường đi. Với một ước $D = \sum_p n_p \, p$ trên $X$, đặt $A(D) = \sum_p n_p A(p)$.
:::

Giá trị $A(p)$ không phụ thuộc vào đường đi, vì hai đường đi từ $p_0$ tới $p$ sai khác một đường đi kín, mà vectơ của nó nằm trong $\Lambda$. Ánh xạ $D \mapsto A(D)$ là một đồng cấu $\operatorname{Div}(X) \to \operatorname{Jac} X$. Nếu thay $p_0$ bằng $p_1$ thì $A(p)$ thay đổi một hằng số $-A(p_1)$, và $A(D)$ thay đổi $- \deg(D) \, A(p_1)$. Vậy trên các ước bậc $0$, ánh xạ $A$ không phụ thuộc vào điểm gốc.

Nếu $D$ có bậc $0$, ta có thể viết $D = \sum_k (p_k - q_k)$ với các điểm có thể lặp lại, và chọn các đường đi $\gamma_k$ từ $q_k$ tới $p_k$. Khi đó
$$ A(D) = \sum_k \Pi(\gamma_k) \bmod \Lambda , \qquad \Pi(\gamma) = \Big( \int_\gamma \omega_1, \dots, \int_\gamma \omega_g \Big) . $$ {#eq:ajac-chain}

Trong một bản đồ $z$ trên một đĩa quanh $p$, viết $\omega_j = h_j(z) \, dz$, và cho $H_j$ là một nguyên hàm của $h_j$. Ở đó $A$ là ánh xạ $z \mapsto (H_1(z), \dots, H_g(z))$ cộng một hằng số, modulo $\Lambda$. Vậy $A$ chỉnh hình, và đạo hàm của nó tại $p$ là vectơ
$$ \big( h_1(p), \dots, h_g(p) \big) . $$ {#eq:ajac-derivative}
Nếu $g \geq 1$ thì có một vi phân chỉnh hình khác $0$ tại $p$ (@prop:rroc-canonical), nên vectơ này khác $0$. Một ánh xạ chỉnh hình từ một mặt Riemann vào một đa tạp phức là một *phép dìm* nếu đạo hàm của nó khác $0$ tại mọi điểm. Vậy khi $g \geq 1$, ánh xạ Abel-Jacobi là một phép dìm.

::: proposition prop:ajac-torus-period (Xuyến) {lean="none: phát biểu dùng một cơ sở đồng điều chính tắc và ánh xạ Abel-Jacobi, mà Mathlib không có"}
Cho $\operatorname{Im} \tau > 0$, cho $X = \mathbb{C}/(\mathbb{Z} + \tau\mathbb{Z})$ và cho $a$ và $b$ là các lớp của các đường đi $t \mapsto [t]$ và $t \mapsto [t\tau]$, $0 \leq t \leq 1$. Khi đó $a, b$ là một cơ sở đồng điều chính tắc, $dz$ là cơ sở chuẩn hóa của $\Omega(X)$, và $Z = (\tau)$. Đa tạp Jacobi của $X$ là $X$, và $A(p) = p - p_0$.
:::

::: proof
Viết $z = s + t \tau$ với $s, t \in \mathbb{R}$. Các dạng $ds$ và $dt$ đóng trên $X$, và $\int_X ds \wedge dt = 1$, vì $\operatorname{Im} \tau > 0$. Với $\eta_a = - dt$ và $\eta_b = ds$, ta có $\int_X \eta_a \wedge ds = 1 = \int_a ds$ và $\int_X \eta_a \wedge dt = 0 = \int_a dt$, và tương tự $\int_X \eta_b \wedge \theta = \int_b \theta$ với $\theta = ds, dt$. Mỗi dạng đóng là tổ hợp của $ds$, $dt$ và một dạng khớp, nên đây là các dạng của @eq:ajac-dual-form. Do đó $a \cdot b = \int_a \eta_b = \int_a ds = 1$. Theo phần 2 của @prop:ajac-intersection, $a, b$ là một cơ sở, và cơ sở này chính tắc. Ta có $\int_a dz = 1$ và $\int_b dz = \tau$. Lưới các chu kỳ là $\mathbb{Z} + \tau\mathbb{Z}$, và khẳng định cuối cùng là @eq:ajac-torus-map.
:::

@fig:ajac-lattice cho thấy lưới trong trường hợp giống $1$, và trong $\mathbb{C}^2$ là lưới của một tích của hai xuyến. Ở đây ta không nghiên cứu những lưới nào trong $\mathbb{C}^g$ là lưới chu kỳ của các mặt.

::: figure fig:ajac-lattice {fig=g6-ajac-lattice width=0.95}
Các lưới chu kỳ. (a) Lưới $\mathbb{Z} + \tau\mathbb{Z}$ của một xuyến trong $\mathbb{C}$. (b) Với ma trận đường chéo $Z$ có các phần tử $\tau_1, \tau_2$, một điểm của lưới $\mathbb{Z}^2 + Z\mathbb{Z}^2$ trong $\mathbb{C}^2$ là một cặp điểm (được khoanh tròn), một điểm từ $\mathbb{Z} + \tau_1\mathbb{Z}$ và một điểm từ $\mathbb{Z} + \tau_2\mathbb{Z}$.
:::

::: example ex:ajac-two-torsion (Các điểm cấp 2)
Cho $X$ là mặt $y^2 = x^5 - 1$, với điểm gốc $p_0 = \infty$, và cho $\sigma(x, y) = (x, -y)$. Vì $\sigma^* \omega_j = - \omega_j$ và $\sigma(\infty) = \infty$, ta có $A(\sigma(p)) = - A(p)$. Một điểm phân nhánh $w_k = (\zeta^k, 0)$ được $\sigma$ giữ cố định, nên $2 A(w_k) = 0$ trong $\operatorname{Jac} X$. Theo @ex:ajac-half-periods, $A(w_1) - A(w_0)$ là lớp của một nửa vectơ $\Pi(\pm c_1)$ của lưới. Vì $c_1$ là một phần tử của một cơ sở của $H_1(X, \mathbb{Z})$, một nửa vectơ của nó không thuộc $\Lambda$, và $A(w_1) \neq A(w_0)$.
:::

::: check chk:ajac-jacobian
1. Chứng minh của @thm:ajac-lattice dùng ở đâu việc các hệ số $r_i$ là số thực?
2. Cho $X$ có giống $g \geq 1$. Có bao nhiêu điểm $x \in \operatorname{Jac} X$ thỏa $2x = 0$?
3. Cho $D = p + q$ trên một mặt giống $1$. Nếu điểm gốc đổi từ $p_0$ sang $p_1$ thì $A(D)$ thay đổi thế nào?
:::
