---
title: "Các hàm Hamilton phụ thuộc vào thời gian"
source: content/G16-symplectic-geometry/03-hamiltonian-flows/03-hflw-time.md
source_hash: "20434d9d"
translator: agent
reviewed_by: ""
---

Bây giờ ta cho hàm thay đổi theo thời gian. Điều này cho nhiều ánh xạ hơn, và tập các ánh xạ ở cuối các dòng đóng đối với phép lấy tích.

Cho $(M, \omega)$ là một đa tạp symplectic. Trong chương này, một *hàm Hamilton có giá compact* là một hàm trơn $H \colon [0, 1] \times M \to \mathbb{R}$, $H_t = H(t, \cdot)$, bằng $0$ bên ngoài $[0, 1] \times K$ với một tập compact $K \subseteq M$ nào đó. Trơn trên $[0, 1] \times M$ có nghĩa là $H$ mở rộng được thành một hàm trơn trên $J \times M$ với một khoảng mở $J \supset [0, 1]$. Một hàm cắt theo $x$ làm cho hàm mở rộng bằng $0$ bên ngoài $J \times K'$ với $K'$ compact. Nếu $M$ là đa tạp đóng, thì mọi $H$ trơn đều được phép.

Các trường $X_{H_t}$ bằng $0$ bên ngoài một tập compact. Vậy lập luận của sự kiện 3 trong @sec:darb-moser cho thấy dòng tồn tại trên toàn bộ $M$ với $0 \le t \le 1$. Ta viết $\varphi_H^t$ cho nó, và $\varphi_H = \varphi_H^1$ cho ánh xạ cuối:
$$ \frac{d}{dt}\varphi_H^t(x) = X_{H_t}(\varphi_H^t(x)) , \qquad \varphi_H^0(x) = x . $$ {#eq:hflw-time-flow}
Vì $L_{X_{H_t}}\omega = 0$, @lem:darb-time-derivative cho $(\varphi_H^t)^*\omega = \omega$. Giá trị của $H_t$ dọc theo một nghiệm nói chung không phải là hằng số. Đạo hàm của nó theo $t$ là $\frac{\partial H}{\partial t}$ (@prop:cano-first-integral).

::: example ex:hflw-sphere-height (Độ cao với chu kỳ một)
Cho $S^2$ có dạng diện tích $\sigma = d\theta \wedge dh$ của @ex:darb-cylinder. Vì $\sigma(\partial_\theta, \cdot) = dh$, trường của độ cao là $X_h = \partial_\theta$. Tại điểm $u$ đây là vectơ $e_3 \times u$, như trong @prop:hmec-sphere. Dòng của nó quay mặt cầu ngược chiều kim đồng hồ, khi nhìn từ trên xuống, và có chu kỳ $2\pi$. Vậy hàm $H = 2\pi h$ có dòng với chu kỳ $1$, và $\varphi_H$ là ánh xạ đồng nhất. Hàm này không hằng. Vậy $\varphi_H$ không xác định $H$, và một dòng Hamilton có thể là một vòng các ánh xạ. Các con số khớp nhau: $H$ nhận các giá trị từ $-2\pi$ đến $2\pi$, và độ dài $4\pi$ của khoảng này là diện tích của mặt cầu.
:::

@fig:hflw-sphere-height cho thấy dòng này. Một điểm ở gần một cực di chuyển chậm, và mọi điểm cần cùng một thời gian để quay một vòng.

::: figure fig:hflw-sphere-height {fig=g16-hflw-sphere-height width=0.85}
Dòng của $H = 2\pi h$ trên mặt cầu đơn vị. Các quỹ đạo là các đường tròn có độ cao không đổi, và hai cực đứng yên. Các chấm trên một kinh tuyến ứng với thời điểm $0$. Tại thời điểm $\frac18$ chúng ở trên kinh tuyến thứ hai, tại đầu các mũi tên.
:::

## Các quy tắc

::: proposition prop:hflw-group-rules (Tích, nghịch đảo, liên hợp) {lean="none: Mathlib has no flows of time-dependent fields on manifolds"}
Cho $H$ và $K$ là các hàm Hamilton có giá compact, cho $\psi$ là một vi phôi symplectic của $M$, và cho $\rho \colon [0, 1] \to [0, 1]$ trơn với $\rho(0) = 0$. Khi đó các đường ánh xạ sau là dòng của các hàm ở bên phải, và các hàm này có giá compact.
$$ \begin{aligned} \varphi_H^t \circ \varphi_K^t &: \quad H_t + K_t \circ (\varphi_H^t)^{-1} , \\ (\varphi_H^t)^{-1} &: \quad -H_t \circ \varphi_H^t , \\ \psi^{-1} \circ \varphi_H^t \circ \psi &: \quad H_t \circ \psi , \\ \varphi_H^{\rho(t)} &: \quad \rho'(t)\,H_{\rho(t)} . \end{aligned} $$ {#eq:hflw-rules}
:::

::: proof
*Chuyển một trường qua một ánh xạ.* Với một vi phôi symplectic $\psi$ và một hàm $f$, cho $(\psi_*X_f)(\psi(x)) = d\psi_x(X_f(x))$. Ta khẳng định rằng
$$ \psi_*X_f = X_{f \circ \psi^{-1}} . $$ {#eq:hflw-transport}
Thật vậy, dạng kéo lùi của $i_{\psi_*X_f}\omega$ qua $\psi$ là $i_{X_f}(\psi^*\omega) = i_{X_f}\omega = df$. Đây cũng là dạng kéo lùi của $d(f \circ \psi^{-1})$.

*Tích.* Theo quy tắc dây chuyền, đạo hàm của $\varphi_H^t(\varphi_K^t(x))$ theo $t$ là
$$ X_{H_t}(y) + d\varphi_H^t\bigl( X_{K_t}(\varphi_K^t(x)) \bigr) , \qquad y = \varphi_H^t(\varphi_K^t(x)) . $$
Theo @eq:hflw-transport, số hạng thứ hai là trường của $K_t \circ (\varphi_H^t)^{-1}$ tại điểm $y$.

*Nghịch đảo.* Cho $K_t = -H_t \circ \varphi_H^t$. Theo quy tắc thứ nhất, $\varphi_H^t \circ \varphi_K^t$ là dòng của hàm $0$, nên nó là ánh xạ đồng nhất với mọi $t$.

*Liên hợp và đổi thời gian.* Đạo hàm của $\psi^{-1} \circ \varphi_H^t \circ \psi$ là ảnh của $X_{H_t}$ qua $\psi^{-1}$, và đây là trường của $H_t \circ \psi$. Quy tắc cuối là quy tắc dây chuyền.

*Giá.* Cho $H$ và $K$ bằng $0$ bên ngoài $[0, 1] \times A$ và $[0, 1] \times B$ với các tập compact $A$ và $B$. Các ánh xạ $\varphi_H^t$ giữ cố định mỗi điểm bên ngoài $A$, nên chúng biến $A$ thành $A$. Do đó hàm thứ nhất bằng $0$ với $x \notin A \cup B$, hàm thứ hai với $x \notin A$, hàm thứ ba với $x \notin \psi^{-1}(A)$, và hàm cuối với $x \notin A$. Cả bốn hàm trơn theo $(t, x)$, vì $\varphi_H^t$ và nghịch đảo của nó trơn.
:::

Hàm của một tích không phải là $H_t + K_t$. Dòng thứ nhất mang hàm thứ hai đi theo.

::: example ex:hflw-two-rotations (Hai phép quay của mặt cầu)
Cho $H = \frac{\pi}{2}u_3$ và $K = \frac{\pi}{2}u_1$ trên $S^2$. Khi đó $\varphi_H^t$ là phép quay $R_t$ quanh $e_3$ một góc $\frac{\pi}{2}t$, và $\varphi_K^t$ là phép quay quanh $e_1$ cũng với góc đó. Tích có hàm
$$ H(u) + K(R_t^{-1}u) = \tfrac{\pi}{2}\,\bigl\langle u,\, e_3 + R_te_1 \bigr\rangle = \tfrac{\pi}{2}\bigl( u_3 + u_1\cos\tfrac{\pi t}{2} + u_2\sin\tfrac{\pi t}{2} \bigr) , $$
và hàm này phụ thuộc vào thời gian, dù $H$ và $K$ thì không. Tại $t = 1$ tích đưa $e_1$ đến $e_2$, $e_2$ đến $e_3$ và $e_3$ đến $e_1$. Vậy nó là phép quay quanh $w = (1, 1, 1)/\sqrt3$ một góc $\frac{2\pi}{3}$. Theo @ex:hflw-sphere-height, áp dụng cho trục $w$, nó cũng là ánh xạ $\varphi_G$ của hàm $G(u) = \frac{2\pi}{3}\langle u, w \rangle$, không phụ thuộc vào thời gian.
:::

## Nhóm

::: definition def:hflw-hamiltonian-diffeomorphism (Vi phôi Hamilton) {lean="none: Mathlib has no flows of time-dependent fields on manifolds"}
Một **vi phôi Hamilton** của $(M, \omega)$ là một ánh xạ $\varphi_H$ với một hàm Hamilton $H$ có giá compact. Tập các ánh xạ này là $\operatorname{Ham}(M)$, **nhóm các vi phôi Hamilton**.
:::

::: theorem thm:hflw-ham-group (Các ánh xạ Hamilton tạo thành một nhóm) {lean="none: Mathlib has no flows of time-dependent fields on manifolds"}
$\operatorname{Ham}(M)$ là một [[normal-subgroup|nhóm con chuẩn tắc]] của $\operatorname{Symp}(M)$. Mỗi $\varphi_H$ được nối với ánh xạ đồng nhất bằng đường $\varphi_H^t$ bên trong $\operatorname{Ham}(M)$. Nhóm này chứa nhóm $\mathcal{G}(M)$ của @sec:darb-transitive.
:::

::: proof
Lấy $t = 1$ trong ba quy tắc đầu của @prop:hflw-group-rules. Chúng nói rằng tích, nghịch đảo và liên hợp của các phần tử là các phần tử. Với $s \in [0, 1]$, quy tắc cuối với $\rho(t) = st$ cho thấy $\varphi_H^s$ là ánh xạ cuối của dòng của $sH_{st}$. Nhóm $\mathcal{G}(M)$ gồm các tích hữu hạn của các ánh xạ $\varphi_H$ ứng với các hàm $H$ có giá compact không phụ thuộc vào $t$. Các tích này thuộc $\operatorname{Ham}(M)$.
:::

Vậy một hàm phụ thuộc vào thời gian thay thế được một tích của nhiều dòng. Nếu $M$ liên thông, @thm:darb-transitive cho thấy $\operatorname{Ham}(M)$ đưa $k$ điểm khác nhau bất kỳ đến $k$ điểm khác nhau bất kỳ.

Hai dòng cũng có thể chạy lần lượt, dòng này sau dòng kia. Cho $h$ là hàm bậc thang trơn của @lem:pou-step. Theo quy tắc cuối, $\varphi_H^{h(t)}$ là một dòng bắt đầu và kết thúc với tốc độ $0$. Vậy đường bằng $\varphi_K^{h(2t)}$ với $t \le \frac12$ và bằng $\varphi_H^{h(2t - 1)} \circ \varphi_K$ với $t \ge \frac12$ là trơn. Nó là dòng của hàm
$$ 2h'(2t)\,K_{h(2t)} \quad (t \le \tfrac12) , \qquad 2h'(2t - 1)\,H_{h(2t - 1)} \quad (t \ge \tfrac12) . $$ {#eq:hflw-join}
Ánh xạ cuối của nó lại là $\varphi_H \circ \varphi_K$.

## Nhận ra một dòng Hamilton

Ta thường có một đường các ánh xạ chứ không có một hàm. Một *phép đẳng luân qua các vi phôi symplectic* là một họ vi phôi $\varphi_t$ của $M$, $0 \le t \le 1$, trơn theo $(t, x)$, với $\varphi_0 = \mathrm{id}$ và $\varphi_t^*\omega = \omega$ với mọi $t$. Trường của nó là $X_t = \bigl( \frac{d}{dt}\varphi_t \bigr) \circ \varphi_t^{-1}$, và theo @lem:darb-time-derivative mỗi $X_t$ là symplectic. Nếu mỗi $i_{X_t}\omega$ khớp, ta có thể chọn một hàm cho mỗi thời điểm. Bổ đề tiếp theo chọn chúng trơn theo $t$.

::: lemma lem:hflw-primitive (Các nguyên hàm trơn theo thời gian) {lean="none: Mathlib has no de Rham cohomology of manifolds"}
Cho $\alpha_t$, $0 \le t \le 1$, là một họ $1$-dạng trên một đa tạp $N$ trơn theo $(t, x)$. Giả sử $\int_\gamma \alpha_t = 0$ với mỗi $t$ và mỗi đường cong đóng trơn từng khúc $\gamma$. Chọn một điểm $x_j$ trong mỗi thành phần của $N$. Khi đó có đúng một họ hàm $H_t$ với $dH_t = \alpha_t$ và $H_t(x_j) = 0$ với mọi $j$. Nó trơn theo $(t, x)$.
:::

::: proof
Hai nguyên hàm của $\alpha_t$ sai khác một hàm hằng địa phương, nên có nhiều nhất một họ. Với $x$ trong thành phần của $x_j$, cho $H_t(x)$ là tích phân của $\alpha_t$ dọc theo một đường cong trơn từng khúc từ $x_j$ đến $x$. Theo giả thiết, việc chọn đường cong không ảnh hưởng gì. Trong một bản đồ quanh một điểm $x'$, lấy một đường cong cố định từ $x_j$ đến $x'$, rồi đoạn thẳng từ $x'$ đến $x$. Tích phân là một hàm trơn của $(t, x)$, và vi phân của nó tại $x'$ là $\alpha_t$. Điểm $x'$ là tùy ý.
:::

Một dạng khớp thỏa mãn giả thiết này. Vậy nếu $M$ là đa tạp đóng và $\varphi_t$ là một phép đẳng luân qua các vi phôi symplectic với $i_{X_t}\omega$ khớp với mỗi $t$, thì $\varphi_t = \varphi_H^t$ với một $H$ trơn. Nếu $M$ không compact, các nguyên hàm còn phải có giá compact. Trên $\mathbb{R}/\mathbb{Z} \times \mathbb{R}$ với $\omega = dq \wedge dp$ cho $H = f(p)$, trong đó $f$ bằng $0$ với $p \le 0$ và bằng $1$ với $p \ge 1$. Trường $f'(p)\,\partial_q$ có giá compact, nhưng không nguyên hàm nào của $f'(p)\,dp$ có giá compact. @exr:hflw-annulus cho thấy ánh xạ tại thời điểm $1$ không thuộc $\operatorname{Ham}$.

Một *đường trơn trong* $\operatorname{Ham}(M)$ sẽ luôn có nghĩa là một dòng $\varphi_H^t$ thuộc loại này, tiếp theo là một phần tử cố định của nhóm nếu đường không bắt đầu tại ánh xạ đồng nhất.

::: check chk:hflw-time
1. Tìm hàm của $\varphi_H^t \circ \varphi_H^t$ khi $H$ không phụ thuộc vào $t$. Bạn dùng quy tắc nào?
2. Trên $\mathbb{R}^2$ các phép tịnh tiến theo $ta$ và theo $tb$ có các hàm tuyến tính $H$ và $K$. Tìm $K \circ (\varphi_H^t)^{-1}$, và so sánh dòng của $H + K$ với tích.
3. Mỗi phần tử của $\operatorname{Ham}(\mathbb{R}^2)$ có bằng ánh xạ đồng nhất bên ngoài một hình cầu nào đó không? Phép tịnh tiến theo $(1, 0)$ có thuộc $\operatorname{Ham}(\mathbb{R}^2)$ không?
:::
