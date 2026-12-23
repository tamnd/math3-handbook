---
title: "Định lý biểu diễn"
source: content/N12-spectral-theory/06-quadratic-forms/03-qfrm-representation.md
source_hash: "dc0fc3e4"
translator: agent
reviewed_by: ""
---

**Định lý biểu diễn cho dạng** biến một dạng đóng thành một toán tử tự liên hợp. Chứng minh của nó là định lý Riesz-Fréchet trong miền xác định của dạng.

::: theorem thm:qfrm-representation (Định lý biểu diễn cho dạng)
Cho $q$ là một dạng đóng bị chặn dưới bởi $m$. Có đúng một toán tử tự liên hợp $A$ với $D(A) \subset Q(q)$ và
$$ q(u, v) = \langle u, A v \rangle \qquad (u \in Q(q), \ v \in D(A)) . $$
Hơn nữa:

1. Ta có $A \ge m$, và $\inf \sigma(A) = \inf \{ q(u) : u \in Q(q), \ \lVert u \rVert = 1 \}$.
2. Miền xác định $D(A)$ là một lõi của dạng $q$.
3. Ta có $Q(q) = D((A - m)^{1/2})$, và $q(u, v) = \langle (A - m)^{1/2} u, (A - m)^{1/2} v \rangle + m \langle u, v \rangle$ trên $Q(q)$.
4. Miền xác định $D(A)$ là tập các $v \in Q(q)$ mà với một $f \in \mathcal{H}$ nào đó, $q(u, v) = \langle u, f \rangle$ đúng cho mọi $u \in Q(q)$, và khi đó $A v = f$.

Ngược lại, với mọi toán tử tự liên hợp $A \ge m$, vế phải của phần 3 là một dạng đóng trên $D((A - m)^{1/2})$, và toán tử của nó là $A$.
:::

::: proof
Cộng $(1 - m) \lVert u \rVert^2$ vào $q$ thì cộng $1 - m$ vào $A$ và không làm thay đổi khẳng định nào, nên ta có thể giả sử $m = 1$. Khi đó $\langle u, v \rangle_q = q(u, v)$ và $\lVert u \rVert \le \lVert u \rVert_q$.

*Toán tử ngược.* Với $f \in \mathcal{H}$, $u \mapsto \langle f, u \rangle$ là một phiếm hàm tuyến tính bị chặn trên không gian Hilbert $Q(q)$, vì $|\langle f, u \rangle| \le \lVert f \rVert \lVert u \rVert_q$. Theo @thm:hilb-riesz-frechet có đúng một $G f \in Q(q)$ với $\langle f, u \rangle = q(G f, u)$, tức là
$$ q(u, G f) = \langle u, f \rangle \qquad (u \in Q(q)) . $$ {#eq:qfrm-inverse}
Ánh xạ $G$ tuyến tính, và $u = G f$ cho $\lVert G f \rVert_q^2 = \langle G f, f \rangle \le \lVert G f \rVert_q \lVert f \rVert$, nên $\lVert G f \rVert \le \lVert G f \rVert_q \le \lVert f \rVert$. Với $u = G g$, $\langle G g, f \rangle = q(G g, G f) = \langle g, G f \rangle$, nên $G$ tự liên hợp. Nếu $G f = 0$ thì $f \perp Q(q)$, nên $f = 0$. Nếu $w \in Q(q)$ có $q(w, G f) = \langle w, f \rangle = 0$ với mọi $f$, thì $w = 0$. Vậy $\operatorname{ran} G$ trù mật trong $Q(q)$ theo chuẩn của dạng, và trù mật trong $\mathcal{H}$.

*Toán tử.* Đặt $A = G^{-1}$, với $D(A) = \operatorname{ran} G$. Với $v = G f$ và $v' = G f'$, $\langle v, A v' \rangle = \langle G f, f' \rangle = \langle f, G f' \rangle = \langle A v, v' \rangle$, nên $A$ đối xứng, và ảnh của nó là $\mathcal{H}$. Theo @prop:sadj-real-point với điểm thực $0$, $A$ tự liên hợp. Đẳng thức @eq:qfrm-inverse với $v = G f$ chính là $q(u, v) = \langle u, A v \rangle$.

*Các phần 1, 2 và 4.* Ta có $\langle v, A v \rangle = q(v) \ge \lVert v \rVert^2$, nên $A \ge 1$. Phần 2 là tính trù mật của $\operatorname{ran} G$. Từ đó cận dưới đúng của $q(u)$ trên các vectơ đơn vị của $Q(q)$ bằng cận dưới đúng trên $D(A)$, tức là $\inf \sigma(A)$ theo @eq:qfrm-bottom. Với phần 4, nếu $q(u, v) = \langle u, f \rangle$ với mọi $u$, thì $q(u, v - G f) = 0$ với mọi $u \in Q(q)$, và $u = v - G f$ cho $v = G f \in D(A)$ với $A v = f$.

*Tính duy nhất.* Nếu $A'$ tự liên hợp với $D(A') \subset Q(q)$ và $q(u, v) = \langle u, A' v \rangle$, thì phần 4 cho $A' \subset A$, và $A' = A$ theo @prop:sadj-maximal.

*Phần 3.* Đặt $B = A^{1/2}$ (@def:spub-functional-calculus). Theo @prop:spub-integral, $D(A) \subset D(B)$, $\langle B u, B v \rangle = \langle u, A v \rangle = q(u, v)$ với $u, v \in D(A)$, và $\lVert B x \rVert^2 = \int \lambda \, d\mu_x \ge \lVert x \rVert^2$ với $x \in D(B)$. Miền $D(A)$ là một lõi của $B$: với $x \in D(B)$, $x_n = E([0, n]) x \in D(A)$, $x_n \to x$ và $B x_n = E([0, n]) B x \to B x$. Vậy $D(B)$ và, theo phần 2, $Q(q)$ là các bổ sung đầy đủ của $D(A)$ theo cùng một chuẩn, và cả hai gồm các giới hạn trong $\mathcal{H}$ của cùng các dãy Cauchy. Do đó $Q(q) = D(B)$ và $q(u, v) = \langle B u, B v \rangle$ trên đó. Bỏ phép dịch chuyển đi thì được phần 3, vì $\int (\lambda + 1 - m) \, d\mu_x = \int (\lambda - m) \, d\mu_x + \lVert x \rVert^2$.

*Chiều ngược lại.* Với $A \ge m$, chuẩn của dạng trong phần 3 là chuẩn đồ thị của toán tử đóng $(A - m)^{1/2}$, nên dạng này đóng. Vì $(A - m)^{1/2}$ tự liên hợp, $\langle (A - m)^{1/2} u, (A - m)^{1/2} v \rangle = \langle u, (A - m) v \rangle$ với $u \in D((A - m)^{1/2})$ và $v \in D(A)$. Vậy giá trị của dạng tại $(u, v)$ là $\langle u, A v \rangle$, và tính duy nhất chứng tỏ rằng toán tử của nó là $A$.
:::

Vậy các dạng đóng và các toán tử tự liên hợp bị chặn dưới tương ứng một-một với nhau. Ta gọi $A$ là toán tử của $q$, và $q$ là dạng đóng của $A$; $Q(A) = Q(q)$ là miền xác định của dạng của $A$. Ánh xạ $G$ của chứng minh là toán tử nghiệm của định lý Lax-Milgram (@thm:hilb-lax-milgram) trong không gian Hilbert $Q(q)$.

## Dạng như một giới hạn

Với $A \ge 0$ có dạng đóng $q$, các toán tử nhiệt cho lại $q$. Cho $u \in \mathcal{H}$ và $t > 0$. Theo @prop:spub-integral,
$$ \frac1t \langle u, (1 - e^{-tA}) u \rangle = \int \frac{1 - e^{-t\lambda}}{t} \, d\mu_u(\lambda) . $$
Vì $(1 - e^{-s})/s$ giảm theo $s > 0$, hàm dưới dấu tích phân tăng tới $\lambda$ khi $t \downarrow 0$. Theo định lý hội tụ đơn điệu (@thm:mct-monotone) và phần 3,
$$ \lim_{t \to 0} \frac1t \langle u, (1 - e^{-tA}) u \rangle = \int \lambda \, d\mu_u = \begin{cases} q(u) , & u \in Q(q) , \\ \infty , & u \notin Q(q) , \end{cases} $$ {#eq:qfrm-form-limit}
và giới hạn này là giới hạn tăng. @sec:qfrm-positivity sẽ dùng nó.

::: check chk:qfrm-representation
1. Cho $A$ là phép nhân với $(k\pi)^2$ trên tọa độ thứ $k$ của $\ell^2$, $k \ge 1$. Tìm dạng đóng của nó và miền xác định của dạng đó.
2. Với dạng của phần 1, tìm toán tử $G$ của chứng minh sau phép dịch chuyển về $m = 1$.
:::
