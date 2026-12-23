---
title: Định lý Stokes
source: content/G4-manifolds/09-integration-stokes/05-stk-stokes.md
source_hash: "01cf15f9"
translator: agent
reviewed_by: ""
---

Định lý cơ bản của giải tích nói rằng $\int_a^b f'(t) \, dt = f(b) - f(a)$. Hãy đọc nó bằng ngôn ngữ dạng: $f' \, dt = df$ là một $1$-dạng trên đoạn đã định hướng $M = [a, b]$, và biên của đoạn này là điểm $b$ với dấu $+1$ và điểm $a$ với dấu $-1$ (@sec:stk-volume-forms). Vậy vế phải là tích phân của $0$-dạng $f$ trên $\partial M$, và
$$ \int_M df = \int_{\partial M} f . $$
Định lý Stokes nói điều tương tự cho mọi số chiều.

::: theorem thm:stk-stokes (Định lý Stokes) {lean="none: Mathlib không có định lý Stokes trên đa tạp"}
Cho $M$ là một đa tạp có biên đã định hướng, có số chiều $n \ge 1$, và cho $\partial M$ mang định hướng biên. Với mỗi $(n - 1)$-dạng $\omega$ có giá compact trên $M$,
$$ \int_M d\omega = \int_{\partial M} \omega . $$ {#eq:stk-stokes}
Nếu $\partial M$ rỗng, vế phải bằng $0$.
:::

Vế phải là tích phân của $\iota^*\omega$ với phép bao hàm $\iota \colon \partial M \to M$. Đây là **định lý Stokes trên đa tạp**. Chứng minh trước hết xét nửa không gian, ở đó định lý chính là định lý cơ bản của giải tích theo từng biến (@fig:stk-half-space), rồi chuyển sang $M$ nhờ các bản đồ và một phân hoạch đơn vị.

::: figure fig:stk-half-space {fig=g4-stk-half-space width=1.0}
Chứng minh trong nửa không gian $\mathbb{H}^2 = \{y \ge 0\}$. (a) Một dạng có giá compact trong phần trong $(-R, R) \times [0, R)$ của hình hộp $[-R, R] \times [0, R]$ tương đối với $\mathbb{H}^2$. Các tích phân của $\partial_x \omega_1$ dọc các đường nằm ngang bằng $0$, vì hệ số triệt tiêu ở cả hai đầu. (b) Dọc mỗi đường thẳng đứng, tích phân của $\partial_y \omega_2$ bằng $-\omega_2(x, 0)$, tức giá trị ở đáy. (c) Phần còn lại là tích phân của $\omega$ dọc đường biên, chạy từ trái sang phải, đó là định hướng biên của @eq:stk-half-space-boundary với $n = 2$.
:::

::: proof
1. Cho $M = \mathbb{H}^n$, và viết $\omega = \sum_{i=1}^n \omega_i \, dx^1 \wedge \dots \wedge \widehat{dx^i} \wedge \dots \wedge dx^n$, trong đó dấu mũ nghĩa là $dx^i$ bị bỏ đi. Khi đó
$$ d\omega = \sum_{i=1}^n (-1)^{i-1} \frac{\partial \omega_i}{\partial x^i} \, dx^1 \wedge \dots \wedge dx^n . $$
Giả sử giá của $\omega$ nằm trong phần trong $(-R, R)^{n-1} \times [0, R)$ của hình hộp $Q = [-R, R]^{n-1} \times [0, R]$ tương đối với $\mathbb{H}^n$. Tích phân số hạng thứ $i$ trên $Q$ theo định lý Fubini, trước hết theo $x^i$. Với $i < n$, tích phân trong bằng $\omega_i(\dots, R, \dots) - \omega_i(\dots, -R, \dots) = 0$. Với $i = n$, nó bằng $\omega_n(x', R) - \omega_n(x', 0) = -\omega_n(x', 0)$, với $x' = (x^1, \dots, x^{n-1})$. Vậy
$$ \int_{\mathbb{H}^n} d\omega = (-1)^{n-1} \cdot \Big( -\int_{\mathbb{R}^{n-1}} \omega_n(x', 0) \, dx' \Big) = (-1)^n \int_{\mathbb{R}^{n-1}} \omega_n(x', 0) \, dx' . $$
Trên $\partial \mathbb{H}^n$ ta có $x^n = 0$, nên $\iota^* dx^n = 0$, và $\iota^*\omega = \omega_n(x', 0) \, dx^1 \wedge \dots \wedge dx^{n-1}$. Theo @eq:stk-half-space-boundary, định hướng biên bằng $(-1)^n$ lần định hướng chuẩn, nên $\int_{\partial \mathbb{H}^n} \omega$ là cùng số đó. Trên $\mathbb{R}^n$, cùng phép tính đó không có số hạng biên, và $\int_{\mathbb{R}^n} d\omega = 0$.
2. Giả sử giá của $\omega$ nằm trong miền $U$ của một bản đồ $x$ với dấu $\epsilon$, nhận giá trị trong $\mathbb{R}^n$ hoặc trong $\mathbb{H}^n$. Mở rộng $(x^{-1})^*\omega$ bởi $0$. Phép kéo lùi giao hoán với $d$ (@thm:dfm-pullback-d), nên $\int_M d\omega = \epsilon \int d\big((x^{-1})^*\omega\big)$. Bản đồ biến các vectơ hướng ra ngoài thành các vectơ hướng ra ngoài. Nếu $\epsilon = 1$, nó bảo toàn định hướng, nên thu hẹp của nó lên $U \cap \partial M$ bảo toàn các định hướng biên. Nếu $\epsilon = -1$, nó đảo ngược cả hai định hướng. Phần 1 cho $\epsilon \int d\big((x^{-1})^*\omega\big) = \epsilon \int_{\partial \mathbb{H}^n} (x^{-1})^*\omega = \int_{\partial M} \omega$, và cho $0$ với một bản đồ phần trong, tức bản đồ có miền không giao $\partial M$.
3. Trong trường hợp tổng quát, lấy một phân hoạch đơn vị $\{\rho_\alpha\}$ ứng với một tập bản đồ gồm các bản đồ dương hoặc âm. Chỉ có hữu hạn $\rho_\alpha \omega$ khác $0$, và mỗi dạng đó có giá nằm trong một bản đồ. Vì $\omega = \sum_\alpha \rho_\alpha \omega$ và $d$ tuyến tính, phần 2 cho $\int_M d\omega = \sum_\alpha \int_M d(\rho_\alpha \omega) = \sum_\alpha \int_{\partial M} \rho_\alpha \omega = \int_{\partial M} \omega$.
:::

Chứng minh chỉ cần định lý cơ bản của giải tích và việc ghi sổ các định hướng. Công sức đã nằm ở các định nghĩa của $d$, của định hướng biên và của tích phân.

## Góc

Khối lập phương $[0, 1]^3$ và hình trụ đặc không phải là các đa tạp con trơn có biên của $\mathbb{R}^3$: gần một cạnh, chúng không là ảnh của một tập mở của $\mathbb{H}^3$ qua một vi phôi của $\mathbb{R}^3$. Chúng là các đa tạp có góc, với các bản đồ lên các tập mở của góc phần tư $\{x^{n-1} \ge 0, \ x^n \ge 0\}$ và các tập tương tự. Định lý Stokes đúng cho chúng, với $\partial M$ là hợp của các mặt trơn, mỗi mặt mang định hướng biên. Các cạnh tạo thành một tập có độ đo không trong $\partial M$ và không đóng góp gì. Ta không đưa ra chứng minh, đó là chứng minh ở trên với một góc phần tư trong phần 1 [@lee2013, Theorem 16.25]. @exr:stk-square-corners xét trường hợp hình vuông. Định lý cho các hình lập phương, @thm:stokes-cube của N2, là một trường hợp riêng.

## Các hệ quả đầu tiên

::: proposition prop:stk-exact-zero (Dạng khớp có tích phân bằng không) {lean="none: phát biểu dùng tích phân của một dạng trên một đa tạp, mà thư viện này chưa định nghĩa"}
Cho $M$ là một đa tạp compact đã định hướng không có biên, có số chiều $n$. Nếu $\omega = d\eta$ là một $n$-dạng khớp, thì $\int_M \omega = 0$. Nếu $M$ có biên và $\eta$ là một $(n - 1)$-dạng đóng trên $M$, thì $\int_{\partial M} \eta = 0$.
:::

::: proof
Cả hai đều là @eq:stk-stokes: trong trường hợp thứ nhất $\partial M$ rỗng, và trong trường hợp thứ hai $d\eta = 0$.
:::

Dạng diện tích $\omega$ của $S^2$ là đóng (@prop:dfm-area-form-closed), và $\int_{S^2} \omega = 4\pi$ (@prop:stk-sphere-area). Vậy $\omega$ không khớp, như Chương 8 đã hứa. Tương tự, @eq:stk-angle-integral cho một chứng minh thứ hai rằng $d\theta$ trên $S^1$ không khớp, và $d\theta \wedge d\varphi$ trên $T^2$ không khớp vì tích phân của nó bằng $4\pi^2$. Tích phân của một $n$-dạng trên một đa tạp compact đã định hướng không có biên chỉ phụ thuộc vào dạng đó sai khác một dạng khớp. Chương 10 biến điều này thành một mệnh đề về đối đồng điều de Rham.

::: proposition prop:stk-no-retraction (Không có phép co rút lên biên) {lean="none: chứng minh cần định lý Stokes trên đa tạp, mà Mathlib không có"}
Cho $M$ là một đa tạp compact định hướng được có biên khác rỗng. Không có ánh xạ trơn $r \colon M \to \partial M$ nào với $r(p) = p$ với mỗi $p \in \partial M$.
:::

::: proof
Định hướng $M$, và cho $\partial M$ mang định hướng biên. Lấy một dạng thể tích dương $\mu$ trên $\partial M$ (@thm:stk-volume-form-orientable). Khi đó $\int_{\partial M} \mu > 0$ theo @thm:stk-integral-well-defined, vì $\partial M$ khác rỗng. Với $n = 1$, $\partial M$ là một tập hữu hạn điểm có dấu. Khi đó ta lấy $\mu$ là hàm bằng dấu tại mỗi điểm, và $\int_{\partial M} \mu$ là số điểm. Giả sử $r$ tồn tại. Dạng $r^*\mu$ trên $M$ có $d(r^*\mu) = r^* d\mu = 0$, vì $d\mu$ là một $n$-dạng trên $(n - 1)$-đa tạp $\partial M$. Theo định lý Stokes và $r \circ \iota = \mathrm{id}$,
$$ 0 = \int_M d(r^*\mu) = \int_{\partial M} \iota^* r^*\mu = \int_{\partial M} \mu > 0 , $$
điều này mâu thuẫn.
:::

Chương 4 đã chứng minh điều này cho quả cầu đóng bằng bậc modulo $2$ (@prop:pou-no-retraction), và rút ra từ đó định lý điểm bất động Brouwer. Ở đây một tích phân thay cho phép đếm.

::: check chk:stk-stokes
1. Kiểm tra @eq:stk-stokes với $M = [0, 2\pi]$ và $\omega = \sin t$.
2. Cho $\omega = -y \, dx$ trên đĩa đơn vị đóng. Tính cả hai vế của @eq:stk-stokes.
3. @prop:stk-exact-zero có chứng tỏ được rằng $x \, dy - y \, dx$ thu hẹp lên $S^1$ là không khớp không?
:::
