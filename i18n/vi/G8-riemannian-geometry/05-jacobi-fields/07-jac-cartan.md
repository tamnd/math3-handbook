---
title: "Khi độ cong xác định mêtric"
source: content/G8-riemannian-geometry/05-jacobi-fields/07-jac-cartan.md
source_hash: "7f4dedcf"
translator: agent
reviewed_by: ""
---

Định lý Minding nói rằng hai mặt có cùng độ cong hằng thì đẳng cự địa phương với nhau (@thm:ccs-minding). Khẳng định đúng là gì khi độ cong không phải là hằng, và với số chiều $n$? Các trường Jacobi dọc theo các tia từ $p$ cho mêtric gần $p$, theo @eq:jac-polar. Phương trình của chúng chỉ chứa $R$. Vậy $R$ trong các khung song song dọc theo các tia phải xác định mêtric. **Định lý Cartan về các phép đẳng cự địa phương** phát biểu điều này một cách chính xác.

Cho $M$ và $\bar{M}$ là các đa tạp Riemann có cùng số chiều, với các tensor độ cong $R$ và $\bar{R}$. Cho $p \in M$ và $\bar{p} \in \bar{M}$, và cho $L \colon T_pM \to T_{\bar{p}}\bar{M}$ là một phép đẳng cự tuyến tính. Chọn $\rho > 0$ đủ nhỏ để $\exp_p$ và $\exp_{\bar{p}}$ là các vi phôi từ các hình cầu bán kính $\rho$ quanh $0$ lên các hình cầu chuẩn tắc $B_\rho(p)$ và $B_\rho(\bar{p})$. Khi đó
$$ \varphi = \exp_{\bar{p}} \circ \, L \circ (\exp_p)^{-1} \colon B_\rho(p) \to B_\rho(\bar{p}) $$ {#eq:jac-cartan-map}
là một vi phôi. Theo @eq:rgeo-exp-isometry, đây là ứng viên duy nhất cho một phép đẳng cự với $\varphi(p) = \bar{p}$ và $d\varphi_p = L$.

Với $q = \exp_p(v)$ và $|v| < \rho$, gọi $P_q \colon T_pM \to T_qM$ là phép vận chuyển song song dọc theo tia $t \mapsto \exp_p(tv)$, $0 \le t \le 1$. Gọi $\bar{P}_q \colon T_{\bar{p}}\bar{M} \to T_{\varphi(q)}\bar{M}$ là phép vận chuyển dọc theo tia tương ứng $t \mapsto \exp_{\bar{p}}(tLv)$. Khi đó
$$ I_q = \bar{P}_q \circ L \circ P_q^{-1} \colon T_qM \to T_{\varphi(q)}\bar{M} $$ {#eq:jac-transport-isometry}
là một phép đẳng cự tuyến tính, và $I_p = L$.

::: theorem thm:jac-cartan (Cartan)
Giả sử với mọi $q \in B_\rho(p)$ và mọi $X, Y, Z \in T_qM$
$$ I_q \big( R(X, Y) Z \big) = \bar{R}(I_q X, I_q Y) \, I_q Z . $$ {#eq:jac-cartan}
Khi đó $\varphi$ là một phép đẳng cự từ $B_\rho(p)$ đến $B_\rho(\bar{p})$, và $d\varphi_q = I_q$ với mọi $q \in B_\rho(p)$.
:::

::: proof
Trước hết cho $q = \exp_p(v)$ với $0 < |v| < \rho$. Đặt $\gamma(t) = \exp_p(tv)$ và $\bar{\gamma}(t) = \exp_{\bar{p}}(tLv)$ với $0 \le t \le 1$, và $I_t = I_{\gamma(t)}$. Theo định nghĩa, $I_t$ biến các trường song song dọc theo $\gamma$ thành các trường song song dọc theo $\bar{\gamma}$. Nói riêng, $I_t \gamma'(t) = \bar{\gamma}'(t)$, vì cả hai vận tốc đều song song và $L \gamma'(0) = Lv = \bar{\gamma}'(0)$.

Cho $w \in T_pM$, và gọi $J$ là trường Jacobi dọc theo $\gamma$ với $J(0) = 0$ và $J'(0) = w$. Đặt $V(t) = I_t J(t)$. Trong một khung song song $(E_i)$ dọc theo $\gamma$, viết $J = J^i E_i$. Khi đó $V = J^i \, I_t E_i$ với các trường song song $I_t E_i$, nên $V'' = I_t J''$. Cùng với @eq:jac-cartan
$$ V'' = -I_t \big( R(J, \gamma')\gamma' \big) = -\bar{R}(V, \bar{\gamma}')\bar{\gamma}' . $$
Vậy $V$ là một trường Jacobi dọc theo $\bar{\gamma}$, với $V(0) = 0$ và $V'(0) = Lw$. Theo @prop:jac-dexp
$$ J(1) = d(\exp_p)_v(w) , \qquad V(1) = d(\exp_{\bar{p}})_{Lv}(Lw) . $$
Quy tắc dây chuyền trong @eq:jac-cartan-map cho $d\varphi_q(J(1)) = V(1) = I_q(J(1))$. Vì $d(\exp_p)_v$ khả nghịch, mỗi vectơ của $T_qM$ là $J(1)$ với một $w$ nào đó. Do đó $d\varphi_q = I_q$, và đây là một phép đẳng cự tuyến tính.

Tại $p$, các đạo hàm của $\exp_p$ và $\exp_{\bar{p}}$ tại $0$ là các ánh xạ đồng nhất (@prop:rgeo-exp-local), nên $d\varphi_p = L = I_p$. Vậy vi phôi $\varphi$ là đẳng cự tại mỗi điểm.
:::

Ngược lại, một phép đẳng cự biến tia thành tia, trường song song thành trường song song và $R$ thành $\bar{R}$. Vậy @eq:jac-cartan cũng là điều kiện cần. Chứng minh chỉ dùng nó với $Y = Z = \gamma'$, tức là với $R_\gamma$ dọc theo các tia.

::: theorem thm:jac-local-isometry (Độ cong hằng)
Cho $M$ và $\bar{M}$ có cùng số chiều và cùng độ cong hằng $k$. Cho $p \in M$, $\bar{p} \in \bar{M}$, và cho $L \colon T_pM \to T_{\bar{p}}\bar{M}$ là một phép đẳng cự tuyến tính. Với mỗi $\rho$ như trên, có đúng một phép đẳng cự $\varphi \colon B_\rho(p) \to B_\rho(\bar{p})$ với $\varphi(p) = \bar{p}$ và $d\varphi_p = L$.
:::

::: proof
Theo @eq:rcur-constant, $R(X, Y)Z = k(\langle Y, Z \rangle X - \langle X, Z \rangle Y)$, và cùng công thức đó đúng với $\bar{R}$. Một phép đẳng cự tuyến tính $I_q$ bảo toàn tích trong, nên @eq:jac-cartan đúng. Theo @thm:jac-cartan, ánh xạ @eq:jac-cartan-map là một phép đẳng cự với $d\varphi_p = L$. Nó là duy nhất theo @thm:rgeo-isometry-rigidity, vì một hình cầu là liên thông.
:::

Vậy một đa tạp có độ cong hằng $1$, $0$ hoặc $-1$ đẳng cự địa phương với $S^n$, $\mathbb{R}^n$ hoặc $\mathbb{H}^n$. Với $k = 0$, đây là @thm:rcur-flat, và với $n = 2$, đây là @thm:ccs-minding. Chương 10 tìm mọi đa tạp đầy đủ thuộc loại này.

::: example ex:jac-cartan-product (Những $L$ nào được phép?)
Cho $M = \bar{M} = S^2 \times \mathbb{R}$ và $p = \bar{p}$. Đạo hàm hiệp biến của $R$ bằng $0$, vì tensor này là tổng của các tensor của hai nhân tử, và cả hai nhân tử có độ cong hằng. Vậy phép vận chuyển song song biến $R$ tại $p$ thành $R$ tại $q$, và @eq:jac-cartan đúng với mọi $q$ ngay khi nó đúng tại $p$. Các vectơ $X \in T_pM$ với $R(X, \cdot) = 0$ là các bội của $\partial_z$. Vậy một phép đẳng cự tuyến tính $L$ thỏa mãn @eq:jac-cartan tại $p$ thì có $L\partial_z = \pm\partial_z$, và mỗi $L$ như vậy đều được phép. Mỗi $L$ khác, chẳng hạn một phép quay làm đổi phương của $\partial_z$, cho một ánh xạ $\varphi$ không phải là phép đẳng cự.
:::

::: pitfall pit:jac-cartan (Các số bằng nhau là chưa đủ)
Một vi phôi $\varphi$ giữa hai mặt với $\bar{K}(\varphi(q)) = K(q)$ với mọi $q$ không nhất thiết là một phép đẳng cự. Trong mặt phẳng, mỗi vi phôi đều có tính chất này. Định lý nói về một ánh xạ đặc biệt, ánh xạ của @eq:jac-cartan-map.
:::

::: check chk:jac-cartan
1. Viết @thm:jac-cartan với $n = 2$ thành một điều kiện trên các hàm $K$ và $\bar{K}$.
2. Họ các phép đẳng cự $\varphi$ trong @thm:jac-local-isometry có bao nhiêu tham số, với $p$ cố định và mọi $\bar{p}$ gần một điểm?
3. Trong chứng minh, tại sao $\exp_p$ phải là một vi phôi trên hình cầu?
:::
