---
title: "Liên kết: dạng modula"
source: content/G6-riemann-surfaces/10-fuchsian-groups/08-fuch-link-t4.md
source_hash: "bc3fec23"
translator: agent
reviewed_by: ""
---

Mục này dành cho bạn đọc T4. Phần còn lại của tập sách không dùng nó.

## Dạng cusp trọng số 2 như các vi phân {#sec:fuch-link-t4-modular-forms link=T4}

T4 định nghĩa các dạng modula và dạng cusp trọng số $2$ đối với $\Gamma_0(N)$ (@def:bsdm-modular-form, @def:bsdm-cusp-form), và nói rằng $\dim S_2(\Gamma_0(N))$ là giống của $X_0(N)$. Bây giờ ta có thể thấy vì sao.

Với $\gamma \in \Gamma_0(N)$ có hàng dưới $(c, d)$, ta có $d(\gamma \tau) = (c \tau + d)^{-2} \, d\tau$. Vậy $f(\gamma \tau) = (c \tau + d)^2 f(\tau)$ đúng với mọi $\gamma$ đúng khi vi phân $f(\tau) \, d\tau$ trên $H$ bất biến dưới $\Gamma_0(N)$. Ta kiểm tra xem nó trở thành gì trong các bản đồ của @thm:fuch-quotient.

*Các điểm eliptic.* Cho $w$ là một tọa độ đĩa tại một điểm cấp $m$, và viết $f(\tau) \, d\tau = \varphi(w) \, dw$. Tính bất biến dưới $w \mapsto \zeta w$, với $\zeta^m = 1$, nói rằng $\varphi(\zeta w) \zeta = \varphi(w)$. Vậy chỉ các lũy thừa $w^{mk - 1}$ với $k \geq 1$ xuất hiện trong $\varphi$. Trong bản đồ $u = w^m$, ta có $w^{mk - 1} \, dw = \frac{1}{m} u^{k - 1} \, du$, và vi phân là chỉnh hình.

*Các điểm nhọn.* Cho $\sigma \infty$ là một điểm nhọn có bề rộng $h$. Hàm $f_\sigma(\tau) = (c \tau + d)^{-2} f(\sigma \tau)$, với hàng dưới $(c, d)$ của $\sigma$, có chu kỳ $h$. Vậy nó là một hàm $\tilde{f}(q)$ của $q = e^{2 \pi i \tau/h}$. Kéo lùi của $f(\tau) \, d\tau$ qua $\sigma$ là
$$ f_\sigma(\tau) \, d\tau = \frac{h}{2 \pi i} \, \tilde{f}(q) \, \frac{dq}{q} . $$ {#eq:fuch-cusp-differential}
Với một dạng modula, hàm $\tilde{f}$ bị chặn, nên nó chỉnh hình tại $q = 0$. Khi đó vi phân chỉnh hình tại điểm nhọn hoặc có một cực điểm đơn. Nó chỉnh hình đúng khi $\tilde{f}(0) = 0$, và đó là điều kiện để có một dạng cusp.

Ngược lại, một vi phân chỉnh hình trên $X_0(N)$ kéo lùi thành một $f(\tau) \, d\tau$ nào đó trên $H$ có các tính chất này. Vậy $f \mapsto f(\tau) \, d\tau$ là một đẳng cấu từ $S_2(\Gamma_0(N))$ lên $\Omega(X_0(N))$, và
$$ \dim S_2(\Gamma_0(N)) = g(X_0(N)) . $$ {#eq:fuch-cusp-forms-genus}
Một dạng modula không phải là dạng cusp cho một vi phân có các cực điểm đơn tại một số điểm nhọn, với tổng các thặng dư bằng $0$.

Theo @prop:fuch-x011, không gian ứng với $N = 11$ có số chiều $1$, và theo chương trình, nó bằng $0$ với $N \leq 10$. Điều này chứng minh @eq:bsdm-small-levels, mà T4 trích dẫn. Dạng $f_{11}$ của @prop:bsdm-level-11 sinh ra không gian đó. Bậc của ước của $f_{11}(\tau) \, d\tau$ là $2g - 2 = 0$, nên $f_{11}$ không có không điểm trong $H$. Tích @eq:bsdm-f11 cũng cho thấy điều này.
