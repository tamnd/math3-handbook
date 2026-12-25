---
title: Dạng symplectic
source: content/G4-manifolds/08-forms-on-manifolds/08-dfm-symplectic.md
source_hash: "fc98d8d6"
translator: agent
reviewed_by: ""
---

Một con lắc có chiều dài $1$ dưới trọng lực $1$ có góc $q$ tính từ điểm thấp nhất và động lượng $p = q'$. Năng lượng của nó là $H = \frac12 p^2 - \cos q$, và chuyển động của nó là $q' = p$, $p' = -\sin q$. Góc nằm trên $S^1$, nên các trạng thái tạo thành mặt trụ $S^1 \times \mathbb{R}$. @fig:dfm-pendulum vẽ chuyển động này. Mỗi quỹ đạo nằm trên một đường mức của $H$, và dòng bảo toàn diện tích của mỗi miền trạng thái. Cả hai sự kiện đều đến từ một $2$-dạng duy nhất trên mặt trụ.

::: figure fig:dfm-pendulum {fig=g4-dfm-pendulum width=1.0}
Con lắc $H(q, p) = \frac12 p^2 - \cos q$. (a) Mặt phẳng pha, cắt mở dọc theo $q = \pi$. Trường Hamilton $X_H = p \, \partial_q - \sin q \, \partial_p$ tiếp xúc với các đường mức của $H$. Các quỹ đạo kín tại $H = -0.5$, $0$ và $0.5$ là các dao động, có dạng $q = 2 \arcsin(k \sin s)$, $p = 2k \cos s$ với $H = 2k^2 - 1$. Đường phân lưu $p = \pm 2 \cos(q/2)$ tại $H = 1$ chia chúng khỏi các quỹ đạo tại $H = 1.6$ và $2.6$, là các quỹ đạo quay tròn, ở phía trên và phía dưới. Các mũi tên đi theo các đường cong theo chiều của dòng. (b) Cùng các đường cong đó trên mặt trụ $S^1 \times \mathbb{R}$, với $q$ là góc quanh trục và $p$ là độ cao. Các quỹ đạo quay tròn, đường phân lưu và dao động tại $H = 0.5$ đi qua phía sau mặt trụ, và các phần của chúng ở mặt sau được vẽ bằng nét chấm.
:::

## Dạng chính tắc

Mặt trụ là phân thớ đối tiếp xúc $T^*S^1$ của @def:tgt-cotangent-bundle: một trạng thái là một điểm $q$ của đường tròn và một đối vectơ $p \, dq$ tại $q$. Mỗi phân thớ đối tiếp xúc mang một $1$-dạng không cần lựa chọn nào.

::: definition def:dfm-tautological-form (1-dạng chính tắc) {lean="none: thư viện này chưa có 1-dạng chính tắc"}
Cho $\pi \colon T^*M \to M$ là phân thớ đối tiếp xúc. **1-dạng chính tắc** $\lambda$ trên $T^*M$ là
$$ \lambda_\xi(v) = \xi\big( d\pi_\xi(v) \big) , \qquad \xi \in T^*M , \quad v \in T_\xi(T^*M) . $$
:::

Định nghĩa đọc một vectơ $v$ tại điểm $\xi$ của $T^*M$, chiếu nó xuống $M$, và đưa kết quả vào chính $\xi$. Một bản đồ $(q^1, \dots, q^n)$ của $M$ cho bản đồ $(q^1, \dots, q^n, p_1, \dots, p_n)$ của $T^*M$, với $\xi = \sum_i p_i \, dq^i$. Phép chiếu $\pi$ quên $p$, nên $d\pi(\partial_{q^i}) = \partial_{q^i}$ và $d\pi(\partial_{p_i}) = 0$. Khi đó $\lambda(\partial_{q^i}) = p_i$ và $\lambda(\partial_{p_i}) = 0$, tức là
$$ \lambda = \sum_{i=1}^n p_i \, dq^i . $$ {#eq:dfm-tautological}
Trên mặt trụ, $\lambda = p \, dq$. Công thức này trông như phụ thuộc vào một cách chọn tọa độ, nhưng định nghĩa cho thấy nó như nhau trong mọi bản đồ chính tắc.

## Dạng symplectic

::: definition def:dfm-symplectic-form (Dạng symplectic) {lean="none: định nghĩa dùng đạo hàm ngoài trên đa tạp, mà thư viện này chưa định nghĩa"}
Một **dạng symplectic** trên một đa tạp $M$ là một $2$-dạng đóng $\omega$ không suy biến tại mỗi điểm: nếu $\omega_p(v, w) = 0$ với mọi $w \in T_pM$, thì $v = 0$. Cặp $(M, \omega)$ là một đa tạp symplectic.
:::

Tại mỗi điểm, $\omega_p$ là một dạng thay phiên không suy biến, nên theo @thm:form-symplectic-basis của A2, số chiều của $M$ là chẵn. Một $2$-dạng trên một mặt là không suy biến đúng tại những điểm nó khác $0$, và mỗi $2$-dạng trên một mặt đều đóng. Vậy dạng diện tích $\omega$ của $S^2$ và dạng $d\theta \wedge d\varphi$ của $T^2$ là symplectic. Các ví dụ chính là các phân thớ đối tiếp xúc.

::: theorem thm:dfm-symplectic-canonical (Dạng symplectic chính tắc) {lean="none: phát biểu dùng đạo hàm ngoài trên đa tạp, mà thư viện này chưa định nghĩa"}
Trên phân thớ đối tiếp xúc $T^*M$ của một $n$-đa tạp, $\omega = -d\lambda$ là một dạng symplectic. Trong mỗi bản đồ chính tắc
$$ \omega = \sum_{i=1}^n dq^i \wedge dp_i , \qquad \omega^n = (-1)^{n(n-1)/2} \, n! \; dq^1 \wedge \dots \wedge dq^n \wedge dp_1 \wedge \dots \wedge dp_n . $$ {#eq:dfm-canonical}
:::

::: proof
Dạng $\omega$ là khớp, nên nó đóng. Theo @eq:dfm-tautological, $d\lambda = \sum_i dp_i \wedge dq^i$, và điều này cho công thức thứ nhất. Với một vectơ $v = \sum_i (a^i \partial_{q^i} + b_i \partial_{p_i})$, @eq:dfm-interior-covectors cho $i_v \omega = \sum_i (a^i \, dp_i - b_i \, dq^i)$. Biểu thức này bằng $0$ chỉ khi $v = 0$, nên $\omega$ không suy biến. Với $\omega^n$, các $2$-dạng $\tau_i = dq^i \wedge dp_i$ giao hoán với nhau, và $\tau_i \wedge \tau_i = 0$. Trong $(\tau_1 + \dots + \tau_n)^n$ chỉ còn lại các tích của những nhân tử phân biệt, và mỗi thứ tự trong $n!$ thứ tự cho $\tau_1 \wedge \dots \wedge \tau_n$. Chuyển mỗi $dp_i$ sang phải qua $dq^{i+1}, \dots, dq^n$ tốn $n - i$ lần đổi chỗ, và tổng của các $n - i$ là $n(n-1)/2$.
:::

Dạng $\omega^n$ là dạng thể tích Liouville của $T^*M$, và nó khác $0$ tại mọi điểm. Với $n = 2$, định lý cho $\omega^2 = -2 \, dq^1 \wedge dq^2 \wedge dp_1 \wedge dp_2$. A2 đã chứng minh rằng mỗi dạng thay phiên không suy biến có một cơ sở trong đó nó có dạng như công thức thứ nhất của @eq:dfm-canonical. Định lý Darboux nói rằng điều tương tự đúng trong một bản đồ gần mỗi điểm của một đa tạp symplectic. Định lý này được chứng minh trong G16, Hình học symplectic.

## Trường vectơ Hamilton

Tại mỗi điểm $p$, ánh xạ $v \mapsto i_v \omega$ từ $T_pM$ đến $T_p^*M$ là tuyến tính và đơn ánh, và hai không gian có cùng số chiều. Vậy nó là một đẳng cấu, và mỗi đối vectơ là $i_v \omega$ với đúng một vectơ $v$.

::: definition def:dfm-hamiltonian-field (Trường vectơ Hamilton)
Cho $(M, \omega)$ là một đa tạp symplectic và $H$ là một hàm trơn trên $M$. **Trường vectơ Hamilton** của $H$ là trường vectơ $X_H$ với
$$ i_{X_H} \omega = dH . $$ {#eq:dfm-hamiltonian}
:::

::: lean def:dfm-hamiltonian-field
:::

Trường $X_H$ là trơn, vì nghịch đảo của đẳng cấu có các thành phần trơn trong một bản đồ. Trong tọa độ chính tắc với $\omega = \sum_i dq^i \wedge dp_i$, chứng minh ở trên cho thấy $i_{X} \omega = dH$ có nghĩa là
$$ X_H = \sum_{i=1}^n \Big( \frac{\partial H}{\partial p_i} \, \partial_{q^i} - \frac{\partial H}{\partial q^i} \, \partial_{p_i} \Big) , \qquad q^{i\prime} = \frac{\partial H}{\partial p_i} , \quad p_i' = -\frac{\partial H}{\partial q^i} . $$ {#eq:dfm-hamilton-equations}
Đây là các phương trình Hamilton. Với con lắc, $X_H = p \, \partial_q - \sin q \, \partial_p$, chính là chuyển động ở đầu mục. Trên $S^2$ với dạng diện tích, lấy độ cao $H = z$. Khi đó $i_X \omega = dz$ với trường quay $X = -y \, \partial_x + x \, \partial_y$, theo @eq:dfm-rotation-interior. Vậy trường Hamilton của độ cao là phép quay quanh trục thẳng đứng, và các quỹ đạo của nó là các vĩ tuyến.

::: theorem thm:dfm-hamiltonian-flow (Dòng Hamilton) {lean="none: phát biểu dùng đạo hàm Lie, mà thư viện này chưa định nghĩa"}
Cho $(M, \omega)$ là một đa tạp symplectic số chiều $2n$, cho $H$ là một hàm trơn, và cho $\theta$ là dòng của $X_H$.

1. $X_H H = 0$, nên $H$ là hằng dọc theo mỗi đường cong tích phân.
2. $\mathcal{L}_{X_H} \omega = 0$, nên $\theta_t^* \omega = \omega$ trên miền xác định của $\theta_t$.
3. $\mathcal{L}_{X_H} \omega^n = 0$, nên dòng bảo toàn dạng thể tích $\omega^n$.
:::

::: proof
Với 1, $X_H H = dH(X_H) = \omega(X_H, X_H) = 0$, vì $\omega$ thay phiên. Theo @thm:dfm-cartan và $d\omega = 0$,
$$ \mathcal{L}_{X_H} \omega = d(i_{X_H} \omega) + i_{X_H} d\omega = d(dH) = 0 , $$
và @thm:tlie-invariance cho khẳng định về dòng. Với 3, quy tắc tích của @sec:dfm-cartan cho $\mathcal{L}_{X_H} \omega^n = n \, \mathcal{L}_{X_H} \omega \wedge \omega^{n-1} = 0$.
:::

Phần 3 là định lý Liouville: dòng của một hệ Hamilton bảo toàn thể tích của mỗi miền trạng thái. Với con lắc, $n = 1$ và $\omega^1$ là dạng diện tích $dq \wedge dp$ của mặt trụ. Trong các tọa độ của $\mathbb{R}^{2n}$, $X_H$ có độ phân kỳ $\sum_i (\partial_{q^i} \partial_{p_i} H - \partial_{p_i} \partial_{q^i} H) = 0$, và @prop:dfm-divergence-free lại cho phần 3. Gói kiểm tra các phần 1 và 2 cho $20$ hàm đa thức ngẫu nhiên $H$ trên $\mathbb{R}^4$, sau khi xác nhận $i_{X_H} \omega = dH$ từ @eq:dfm-hamilton-equations.

Định lý có một chiều đảo. Cho $X$ là một trường với $\mathcal{L}_X \omega = 0$. Theo công thức Cartan, $i_X \omega$ là đóng. Nếu nó khớp, $i_X \omega = dH$, thì $X = X_H$. Trên $S^2$ mọi $1$-dạng đóng đều khớp, điều mà Chương 10 chứng minh, nên mỗi trường có dòng bảo toàn dạng diện tích của mặt cầu đều là trường Hamilton. Trên xuyến với $\omega = d\theta \wedge d\varphi$, trường $\partial_\varphi$ bảo toàn $\omega$. Nhưng $i_{\partial_\varphi} \omega = -d\theta$ không khớp, theo @sec:dfm-closed-exact, nên trường này không phải là trường Hamilton.

## Hệ Hamilton {#sec:dfm-symplectic-link-n4 link=N4}

N4 đã viết một [[hamiltonian-system|hệ Hamilton]] trên một tập mở của $\mathbb{R}^{2m}$ dưới dạng $\mathbf{x}' = J \nabla H$ (@def:lyap-hamiltonian), với $\mathbf{x} = (\mathbf{u}, \mathbf{v})$ và $\mathbf{u}' = \partial H / \partial \mathbf{v}$, $\mathbf{v}' = -\partial H / \partial \mathbf{u}$. Với $\mathbf{u} = q$ và $\mathbf{v} = p$, đó là @eq:dfm-hamilton-equations. Ma trận $J$ là ma trận của $\omega$ trong cơ sở $\partial_q$, $\partial_p$, sai khác một dấu, và sự kiện của N4 rằng $H$ là hằng dọc theo các nghiệm là phần 1 của @thm:dfm-hamiltonian-flow. Phiên bản dạng vi phân dùng được trên mọi đa tạp symplectic, chẳng hạn $S^2$ hay $T^*S^1$, nơi không có tọa độ toàn cục. C8, Cơ học cổ điển, xây dựng cơ học trên bức tranh này.

::: check chk:dfm-symplectic
1. Tính $X_H$ với $H = \frac12 (q^2 + p^2)$ trên $\mathbb{R}^2$ với $\omega = dq \wedge dp$, và mô tả dòng của nó.
2. Chứng minh rằng $\omega = dx \wedge dy + dz \wedge dw$ trên $\mathbb{R}^4$ là symplectic, và tính $\omega \wedge \omega$.
3. Trên $S^2$ với dạng diện tích, trường nào là $X_H$ với $H = x$?
:::
