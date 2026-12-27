---
title: "Định lý Darboux"
source: content/G16-symplectic-geometry/02-darboux-moser/05-darb-darboux.md
source_hash: "492c79ce"
translator: agent
reviewed_by: ""
---

Bây giờ ta dùng phương pháp Moser ở gần một điểm. Đường các dạng là một đoạn thẳng, và nguyên hàm đến từ bổ đề Poincaré. Ta cần nhiều hơn một nguyên hàm một chút: nó phải bằng không tại điểm đó, để điểm đó không di chuyển. Ta chứng minh bổ đề cho một đa tạp con thay cho một điểm, vì @sec:darb-tubular cần nó ở dạng này.

## Một nguyên hàm bằng không trên một đa tạp con

::: lemma lem:darb-relative-poincare (Bổ đề Poincaré tương đối) {lean="none: Mathlib has no homotopy formula for forms on manifolds"}
Cho $U$ là một đa tạp và $Q \subseteq U$ là một đa tạp con nhúng. Cho $H \colon U \times \mathbb{R} \to U$ là một ánh xạ trơn sao cho $H(x, 1) = x$ và $H(x, 0) \in Q$ với mọi $x \in U$, và $H(x, t) = x$ với mọi $x \in Q$. Cho $\eta$ là một $k$-dạng đóng trên $U$, $k \ge 1$, có hạn chế trên $Q$ bằng $0$.

1. Có một $(k-1)$-dạng $\beta$ trên $U$ với $d\beta = \eta$ và $\beta_x = 0$ với mỗi $x \in Q$.
2. Nếu $\eta_x = 0$ trên toàn bộ $T_xU$ với mỗi $x \in Q$, thì có thể chọn $\beta$ sao cho trong mỗi bản đồ, các đạo hàm riêng cấp một của các hệ số của nó cũng bằng không trên $Q$.
:::

::: proof
Cho $K$ là toán tử đồng luân của @def:drc-homotopy-operator, và cho $\beta = K(H^*\eta)$. Ta viết $H_t(x) = H(x, t)$. Theo @lem:drc-homotopy-formula và $d\eta = 0$,
$$ d\beta = H_1^*\eta - H_0^*\eta = \eta - 0 . $$
Số hạng thứ hai bằng $0$ vì $H_0$ là một ánh xạ tới $Q$ và hạn chế của $\eta$ trên $Q$ bằng $0$. Theo định nghĩa của $K$,
$$ \beta_x(v_2, \dots, v_k) = \int_0^1 \eta_{H_t(x)}\bigl( \partial_tH(x, t),\, dH_t(v_2), \dots, dH_t(v_k) \bigr)\,dt . $$ {#eq:darb-relative-primitive}
Với $x \in Q$, điểm $H(x, t)$ không di chuyển, nên $\partial_tH(x, t) = 0$ và $\beta_x = 0$. Đây là phần 1. Với phần 2, dùng một bản đồ quanh một điểm $x \in Q$. Với $x'$ gần $x$, các điểm $H(x', t)$, $0 \le t \le 1$, ở trong bản đồ này. Các hệ số của biểu thức dưới dấu tích phân là các tổng của các tích. Mỗi tích chứa một hệ số của $\eta$ tại $H(x', t)$ và một tọa độ của $\partial_tH(x', t)$. Cả hai nhân tử bằng $0$ tại các điểm của $Q$. Vậy các đạo hàm cấp một của tích bằng $0$ ở đó, và tích phân có cùng tính chất.
:::

Với một điểm $Q = \{ 0 \}$ trong một hình cầu $U$ của $\mathbb{R}^m$, ta lấy $H(x, t) = h(t)x$ với hàm bậc thang trơn $h$ của @lem:pou-step. Khi đó $H$ được xác định với mọi $t \in \mathbb{R}$. Với một $2$-dạng, @eq:darb-relative-primitive trở thành
$$ \beta_x(v) = \int_0^1 s\,\eta_{sx}(x, v)\,ds $$ {#eq:darb-radial-primitive}
sau phép thế $s = h(t)$. Với các hệ số là hằng số, đây là $\frac12\eta(x, v)$.

## Định lý

::: theorem thm:darb-darboux (Định lý Darboux) {lean="none: Mathlib has no symplectic manifolds"}
Cho $(M, \omega)$ là một đa tạp symplectic có số chiều $2n$, và cho $x \in M$. Khi đó có một bản đồ $\Phi \colon W \to \mathbb{R}^{2n}$ với $x \in W$, $\Phi(x) = 0$ và $\omega = \Phi^*\omega_0$ trên $W$. Nói cách khác, có các tọa độ $q_1, \dots, q_n, p_1, \dots, p_n$ ở gần $x$ với $\omega = \sum_i dq_i \wedge dp_i$.
:::

::: proof
*Một bản đồ đúng tại điểm này.* Lấy một bản đồ quanh $x$ gửi $x$ tới $0$. Dạng $\omega$ trở thành một dạng symplectic ở gần $0$ trong $\mathbb{R}^{2n}$. Giá trị của nó tại $0$ là một dạng thay phiên không suy biến, nên nó có một cơ sở symplectic (@thm:form-symplectic-basis). Sau một phép đổi tọa độ tuyến tính, giá trị tại $0$ là $\omega_0$. Ta gọi dạng trong các tọa độ này là $\omega_1$. Nó được xác định trên một hình cầu $V$ quanh $0$, và $\omega_1 = \omega_0$ tại điểm $0$.

*Đường.* Cho $\eta = \omega_1 - \omega_0$ và $\omega_t = \omega_0 + t\eta$. Các dạng này đóng. Tại $0$ tất cả chúng đều bằng $\omega_0$. Tập các $(t, y) \in \mathbb{R} \times V$ mà $\omega_t$ không suy biến tại $y$ là mở và chứa $[0, 1] \times \{ 0 \}$. Vậy ta có thể thu nhỏ $V$ sao cho $\omega_t$ là symplectic trên $V$ với mọi $t$ trong một khoảng mở $J \supset [0, 1]$.

*Dòng.* Theo @lem:darb-relative-poincare, có một $1$-dạng $\beta$ trên $V$ với $d\beta = \eta$ và $\beta_0 = 0$. Cho $X_t$ là trường với $i_{X_t}\omega_t = -\beta$. Khi đó $X_t(0) = 0$ với mọi $t$. Theo sự kiện 4 của @sec:darb-moser, dòng $\varphi_t$ được xác định với $0 \le t \le 1$ trên một lân cận $U$ của $0$. Theo @lem:darb-moser-equation, $\varphi_1^*\omega_1 = \omega_0$ trên $U$. Ánh xạ $\varphi_1$ là một vi phôi từ $U$ lên một lân cận của $0$, và $\varphi_1(0) = 0$. Vậy bản đồ thứ nhất, tiếp theo là $\varphi_1^{-1}$, là bản đồ $\Phi$.
:::

Kết quả này là **định lý Darboux**. Một bản đồ như trong định lý là một **bản đồ Darboux**. Các tọa độ của nó là các [[canonical-coordinates|tọa độ chính tắc]] của C8. Ở đó định lý được phát biểu mà không chứng minh (@thm:cano-darboux), và đây là chứng minh. Một bản đồ Darboux còn xa mới là duy nhất: hợp nó với bất kỳ vi phôi symplectic nào giữa các tập mở của $\mathbb{R}^{2n}$ cho một bản đồ Darboux khác.

::: example ex:darb-chart-by-hand (Các tọa độ Darboux bằng tay)
Cho $\omega = (1 + q^2)\,dq \wedge dp$ trên $\mathbb{R}^2$. Hệ số chỉ phụ thuộc vào $q$, nên
$$ Q = q + \tfrac13q^3 , \quad P = p $$
thỏa mãn $dQ \wedge dP = (1 + q^2)\,dq \wedge dp$. Ánh xạ $(q, p) \mapsto (Q, P)$ là một vi phôi của $\mathbb{R}^2$, nên ở đây một bản đồ Darboux phủ tất cả. Một bản đồ khác là
$$ Q = q , \quad P = (1 + q^2)\,p , $$
vì $dP = (1 + q^2)\,dp + 2qp\,dq$, và số hạng cuối mất đi trong $dQ \wedge dP$.

Phương pháp Moser với nguyên hàm $\sigma = \frac13q^3dp$ của $q^2dq \wedge dp$ cho bản đồ thứ nhất. Với $\omega_t = (1 + tq^2)\,dq \wedge dp$, trường là $-\frac{q^3}{3(1 + tq^2)}\,\partial_q$, và $q + \frac13tq^3$ là hằng dọc theo dòng của nó. Vậy $\varphi_1^{-1}(q, p) = (q + \frac13q^3, p)$. Một nguyên hàm khác cho một trường khác và một bản đồ khác.
:::

@fig:darb-chart cho thấy một bản đồ Darboux làm gì. Mọi ô có cùng diện tích đối với $\omega$, nhưng hình dạng và diện tích thông thường của chúng thì khác nhau.

::: figure fig:darb-chart {fig=g16-darb-chart width=0.95}
Bản đồ thứ hai của @ex:darb-chart-by-hand. (a) Các đường mà trên đó $Q$ hoặc $P$ là hằng, trong mặt phẳng của $q$ và $p$. (b) Cùng các đường đó trong mặt phẳng của $Q$ và $P$. Mỗi ô bên trái có diện tích $\frac14$ đối với $\omega$, và mỗi hình vuông bên phải cũng vậy. Hai ô và ảnh của chúng được tô nền.
:::

## Hai so sánh

*Với một mêtric.* Với một mêtric Riemann, ta cũng có thể chọn các tọa độ mà trong đó mêtric là chuẩn tại một điểm. Cũng có một đường các mêtric, nhưng không có gì đóng vai trò của nguyên hàm. Với một mêtric, các tọa độ mà trong đó nó là chuẩn ở gần một điểm chỉ tồn tại khi độ cong bằng $0$ ở gần điểm đó. Một dạng symplectic không có bất biến địa phương nào như thế. Vậy hình học symplectic là toàn cục ngay từ đầu. Mọi câu hỏi về một đa tạp symplectic mà có thể trả lời trong một lân cận nhỏ của một điểm là một câu hỏi về $(\mathbb{R}^{2n}, \omega_0)$.

*Với chứng minh cũ hơn.* Chứng minh trước Moser đi theo quy nạp trên $n$. Chọn một hàm $p_1$ với $p_1(x) = 0$ và $dp_1 \ne 0$ tại $x$. Hộp dòng của trường $X_{p_1}$ (@thm:vff-flow-box) cho một hàm $q_1$ có đạo hàm dọc theo $X_{p_1}$ bằng $1$. Khi đó $\omega(X_{q_1}, X_{p_1}) = dq_1(X_{p_1}) = 1$, nên tập $q_1 = p_1 = 0$ là một đa tạp con symplectic có số chiều $2n - 2$ ở gần $x$. Phép quy nạp cho các tọa độ trên nó. Chúng được mang tới một lân cận bởi các dòng của $X_{q_1}$ và $X_{p_1}$, hai dòng này giao hoán. Chứng minh này không cần đường nào và không cần bổ đề Poincaré. Nhưng nó không mở rộng được cho cả một đa tạp con hay cho một tác động của nhóm, còn phương pháp Moser thì được.

::: check chk:darb-darboux
1. Tìm các tọa độ Darboux cho $\omega = e^{q_1}dq_1 \wedge dp_1 + dq_2 \wedge dp_2$ trên $\mathbb{R}^4$.
2. Trong chứng minh của @thm:darb-darboux, việc $\omega$ đóng được dùng ở đâu?
3. Tính nguyên hàm @eq:darb-radial-primitive với $\eta = x_1\,dx_1 \wedge dx_2$ trên $\mathbb{R}^2$, và kiểm tra đạo hàm của nó.
:::
