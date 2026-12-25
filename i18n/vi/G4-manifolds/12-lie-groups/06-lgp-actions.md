---
title: Tác động và không gian thuần nhất
source: content/G4-manifolds/12-lie-groups/06-lgp-actions.md
source_hash: "98e35a65"
translator: agent
reviewed_by: ""
---

Nhóm $SO(3)$ di chuyển các điểm của $S^2$, và nó có thể đưa mỗi điểm tới mọi điểm khác. Các phép quay giữ cố định cực bắc $N = e_3$ là các phép quay quanh trục $z$, một bản sao của $SO(2)$. Hai phép quay $A$ và $B$ đưa $N$ tới cùng một điểm đúng khi $A^{-1}B$ giữ cố định $N$, tức là khi $B \in A \, SO(2)$. Vậy các điểm của $S^2$ tương ứng với các lớp kề của $SO(2)$ trong $SO(3)$, như trong @thm:erl-homogeneous. Mục này làm cho sự tương ứng đó trở nên trơn.

::: definition def:lgp-smooth-action (Tác động trơn)
Một **tác động trơn** của một nhóm Lie $G$ lên một đa tạp $M$ là một ánh xạ trơn $G \times M \to M$, $(g, x) \mapsto g \cdot x$, với $e \cdot x = x$ và $g \cdot (h \cdot x) = (gh) \cdot x$ với mọi $g, h \in G$ và $x \in M$.
:::

::: lean def:lgp-smooth-action
:::

Quỹ đạo $G \cdot x$ và nhóm con ổn định $G_x$ là quỹ đạo và nhóm con ổn định của tác động nhóm nền (@def:act-stabilizer), và tác động là bắc cầu nếu chỉ có một quỹ đạo. Với mỗi $g$, ánh xạ $\theta_g(x) = g \cdot x$ là một vi phôi với ánh xạ ngược $\theta_{g^{-1}}$. Một vài ví dụ:

1. $\mathrm{GL}_n(\mathbb{R})$ tác động lên $\mathbb{R}^n$ bởi $A \cdot x = Ax$, với hai quỹ đạo $\{0\}$ và $\mathbb{R}^n \setminus \{0\}$. Nhóm con $SO(n)$ của nó tác động lên mỗi mặt cầu $\lVert x \rVert = r$.
2. Nhóm afin tác động lên $\mathbb{R}$ bởi $(a, b) \cdot x = ax + b$. Nhóm con ổn định của $0$ là nhóm con $b = 0$, một bản sao của $\mathbb{R}_{>0}$.
3. Cùng nhóm đó tác động lên nửa mặt phẳng trên $\{ z \in \mathbb{C} : \operatorname{Im} z > 0 \}$ bởi $(a, b) \cdot z = az + b$. Mỗi $z = x + iy$ bằng $(y, x) \cdot i$ với đúng một phần tử của nhóm, nên tác động là bắc cầu với các nhóm con ổn định tầm thường, và ánh xạ quỹ đạo $(a, b) \mapsto (a, b) \cdot i$ đồng nhất nhóm với nửa mặt phẳng.
4. Một nhóm Lie tác động lên chính nó bởi các phép tịnh tiến trái, và bởi các phép liên hợp $C_g$.
5. $S^1$ tác động lên $S^3 \subset \mathbb{C}^2$ bởi $\lambda \cdot (z_1, z_2) = (\lambda z_1, \lambda z_2)$. Các quỹ đạo là các đường tròn của ánh xạ Hopf trong @prop:sie-hopf-map, và mọi nhóm con ổn định đều tầm thường.

::: proposition prop:lgp-sphere-quotient (Mặt cầu như một thương) {lean="none: thư viện này chưa phát biểu kết quả này"}
Ánh xạ $\pi \colon SO(3) \to S^2$, $\pi(A) = A e_3$, là một phép ngập toàn ánh, và thớ của nó qua $A$ là lớp kề $A \, SO(2)$, trong đó $SO(2)$ là nhóm các phép quay quanh trục $z$.
:::

::: proof
Ánh xạ $\pi$ là thu hẹp của một ánh xạ tuyến tính, nên nó trơn. Mỗi vectơ đơn vị $u$ là cột thứ ba của một $A \in SO(3)$ nào đó: bổ sung $u$ thành một cơ sở trực chuẩn $(v, w, u)$ và đổi chỗ $v$ và $w$ nếu định thức bằng $-1$. Vậy $\pi$ là toàn ánh. Theo @prop:lgp-exp-local, $d\pi_I(\hat{\mathbf{w}}) = \hat{\mathbf{w}} e_3 = \mathbf{w} \times e_3$, và khi $\mathbf{w}$ chạy khắp $\mathbb{R}^3$ các vectơ này lấp đầy mặt phẳng $e_3^{\perp} = T_{e_3} S^2$. Vậy $d\pi_I$ là toàn ánh. Với $B \in SO(3)$, $\pi \circ L_B = B \circ \pi$, trong đó $B$ tác động lên $S^2$ như một vi phôi. Lấy vi phân tại $I$: $d\pi_B \circ d(L_B)_I = B \circ d\pi_I$, là toàn ánh, nên $d\pi_B$ là toàn ánh. Cuối cùng $\pi(A) = \pi(B)$ nghĩa là $A^{-1} B e_3 = e_3$, tức là $A^{-1}B \in SO(2)$ (@lem:smf-axis).
:::

Các thớ của $\pi$ là các đường tròn, mỗi điểm của $S^2$ ứng với một đường tròn. Một phép quay $A$ là một khung trực chuẩn dương $(Ae_1, Ae_2, Ae_3)$, và $\pi$ gửi khung tới vectơ thứ ba của nó. Thớ trên $u$ là đường tròn các khung tại $u$ sai khác nhau một phép xoay quanh $u$ (@fig:lgp-sphere-quotient). Cũng ánh xạ đó đồng nhất $SO(3)$ với phân thớ tiếp xúc đơn vị của $S^2$. Thật vậy, $Ae_1$ là một vectơ đơn vị tiếp xúc với $S^2$ tại $Ae_3$, và khi đó $Ae_2 = Ae_3 \times Ae_1$ được xác định.

::: figure fig:lgp-sphere-quotient {fig=g4-lgp-sphere-quotient width=1.0}
Phép ngập $\pi(A) = Ae_3$ từ $SO(3)$ lên $S^2$, với một phép quay được vẽ thành khung $(Ae_1, Ae_2, Ae_3)$. (a) Các khung trên bốn điểm: mỗi khung được đặt tại điểm $Ae_3$, là ảnh của nó. (b) Thớ trên một điểm $u$, sáu khung của lớp kề $A \, SO(2)$ sai khác nhau các phép xoay quanh $u$.
:::

Khuôn mẫu này đúng với mọi tác động bắc cầu.

::: definition def:lgp-homogeneous-space (Không gian thuần nhất trơn)
Một **không gian thuần nhất trơn** của một nhóm Lie $G$ là một đa tạp $M$ cùng với một tác động trơn bắc cầu của $G$. Đó là một không gian thuần nhất theo nghĩa của @def:erl-homogeneous-space, có thêm tính trơn.
:::

::: lean def:lgp-homogeneous-space
:::

::: theorem thm:lgp-homogeneous (Không gian thuần nhất là thương) {lean="none: chứng minh cần định lý nhóm con đóng, mà Mathlib không có"}
Cho $G$ tác động trơn và bắc cầu lên $M$, cho $x \in M$, và đặt $H = G_x$.

1. $H$ là một nhóm con đóng của $G$, nên là một nhóm Lie.
2. Ánh xạ quỹ đạo $\pi_x \colon G \to M$, $\pi_x(g) = g \cdot x$, là một phép ngập toàn ánh, và các thớ của nó là các lớp kề $gH$. Vậy $\dim M = \dim G - \dim H$.
3. Một hàm $f$ trên $M$ trơn đúng khi $f \circ \pi_x$ trơn trên $G$.
:::

Ta đưa ra một phác thảo chứng minh. Phần 1 đúng vì $H = \pi_x^{-1}(x)$ đóng, và định lý nhóm con đóng áp dụng được, trong phiên bản cho một nhóm Lie bất kỳ. Với phần 2, các thớ là các lớp kề theo @thm:erl-homogeneous. Hệ thức $\pi_x \circ L_g = \theta_g \circ \pi_x$ cho thấy, như trong chứng minh của @prop:lgp-sphere-quotient, rằng $d\pi_x$ có cùng hạng $r$ tại mọi điểm. Nếu $r < \dim M$, định lý hạng (@thm:sie-rank-theorem) cho thấy $\pi_x$ biến mỗi tập mở nhỏ thành một tập có độ đo không. Vì $G$ là một hợp đếm được của các tập như vậy, ảnh sẽ có độ đo không, và $\pi_x$ sẽ không là toàn ánh. Chi tiết có trong @lee2013. Phần 3 suy ra từ phần 2 theo @cor:sie-characteristic. Vậy $M$ là tập $G/H$ của @thm:erl-homogeneous, với cấu trúc trơn làm cho $G \to G/H$ là một phép ngập.

Định lý này dựng lại nhiều đa tạp của cuốn sách này từ các nhóm.

1. $S^n = SO(n+1)/SO(n)$, theo lập luận của @prop:lgp-sphere-quotient với $e_{n+1}$ thay cho $e_3$. Số chiều khớp nhau: $\frac{(n+1)n}{2} - \frac{n(n-1)}{2} = n$.
2. $\mathbb{R}P^n = SO(n+1)/H$, trong đó $SO(n+1)$ tác động lên các đường thẳng qua $0$ và $H$ là nhóm con ổn định của đường thẳng chứa $e_{n+1}$. Một ma trận của $H$ có dạng $\operatorname{diag}(B, \pm 1)$ với $\det B = \pm 1$, nên $B \mapsto \operatorname{diag}(B, \det B)$ là một đẳng cấu $O(n) \cong H$.
3. Đa tạp Grassmann $G(k, n)$ của @def:smf-grassmannian là $O(n) / \big( O(k) \times O(n - k) \big)$, trong đó $O(n)$ tác động lên các $k$-phẳng trong $\mathbb{R}^n$ và nhóm con ổn định của mặt phẳng sinh bởi $e_1, \dots, e_k$ là nhóm các ma trận chéo khối. Số chiều là $\frac{n(n-1)}{2} - \frac{k(k-1)}{2} - \frac{(n-k)(n-k-1)}{2} = k(n - k)$, như trong @prop:smf-grassmannian-dimension.
4. Mặt phẳng hyperbolic $\mathbf{H}^2$ của @def:hyb-hyperboloid là $O^+(2, 1) / O(2)$. Theo @lem:hyb-transitive, nhóm $O^+(2, 1)$ tác động bắc cầu lên tầng trên, và nhóm con ổn định của $e_3$ là nhóm các ma trận $\operatorname{diag}(Q, 1)$ với $Q \in O(2)$ (@fig:lgp-hyperboloid).

::: figure fig:lgp-hyperboloid {fig=g4-lgp-hyperboloid width=1.0}
Mặt phẳng hyperbolic như một không gian thuần nhất. (a) Tầng trên của $x^2 + y^2 - z^2 = -1$. Nhóm con ổn định $O(2)$ của $e_3$ di chuyển các điểm dọc theo các đường tròn nằm ngang, và các phép tăng tốc $B_r$ trong mặt phẳng $xz$ di chuyển $e_3$ dọc theo một hyperbol. Một phép quay sau một phép tăng tốc đạt tới mọi điểm. (b) Nhóm afin tác động lên nửa mặt phẳng trên: nhóm con $b = 0$ đưa $i$ đi lên dọc theo trục ảo, và nhóm con $a = 1$ di chuyển các điểm dọc theo các đường thẳng nằm ngang. Lưới cho thấy các ảnh của $i$ qua $(a, b)$.
:::

Nửa mặt phẳng trên cũng là một mô hình của $\mathbf{H}^2$ (@thm:pdh-half-plane-isometries). Ví dụ 3 cho thấy nhóm afin tác động bắc cầu lên nó với các nhóm con ổn định tầm thường. Các ánh xạ $z \mapsto az + b$ với $a > 0$ là các phép đẳng cự của nửa mặt phẳng, nên nhóm afin là một nhóm $2$ chiều các phép đẳng cự tác động lên $\mathbf{H}^2$ giống như nhóm này tác động lên chính nó.

## Các trường của một tác động

Một tác động trơn biến mỗi $v \in \mathfrak{g}$ thành một trường vectơ trên $M$, gọi là **phần tử sinh vô cùng bé** của $v$:
$$ V_v(x) = \frac{d}{dt} \Big|_{t = 0} \exp(tv) \cdot x . $$ {#eq:lgp-generator}
Dòng của nó là $\theta_t(x) = \exp(tv) \cdot x$, theo @thm:lgp-exponential. Với $SO(3)$ tác động lên $\mathbb{R}^3$ và $v = \hat{\mathbf{a}}$, @prop:lgp-rodrigues cho $V_v(\mathbf{x}) = \hat{\mathbf{a}} \mathbf{x} = \mathbf{a} \times \mathbf{x}$, tức là trường quay $V_{\mathbf{a}}$ của Chương 5.

Bây giờ ta có thể giải thích dấu trong @sec:lgp-lie-algebra. Cho một nhóm ma trận tác động lên $\mathbb{R}^n$ bởi $A \cdot x = Ax$, nên $V_A(x) = Ax$. Với $[X, Y] = DY \, X - DX \, Y$ từ @prop:vff-bracket-coordinates,
$$ [V_A, V_B](x) = BAx - ABx = -[A, B] x = -V_{[A, B]}(x) . $$
Vậy $A \mapsto V_A$ đảo ngược móc, và $[V_{\mathbf{a}}, V_{\mathbf{b}}] = -V_{\mathbf{a} \times \mathbf{b}}$ là quy tắc này cho $SO(3)$. Lý do là dòng $\exp(tA) \cdot x$ nhân ở bên trái, trong khi một trường bất biến trái có dòng $g \exp(tA)$, nhân ở bên phải (@thm:lgp-exponential). Các phần tử sinh vô cùng bé của một tác động trái là các trường bất biến phải được chuyển sang $M$, và các trường bất biến phải có móc ngược dấu. Thật vậy, phép nghịch đảo $\iota$ có $d\iota_e = -\mathrm{id}$ và chuyển mỗi trường bất biến trái $v^L$ thành trường bất biến phải $-v^R$, nên $[v^R, w^R] = -[v, w]^R$ (@exr:lgp-right-invariant). Một số sách tránh dấu này bằng cách định nghĩa móc của $\mathfrak{g}$ từ các trường bất biến phải.

::: check chk:lgp-actions
1. Tìm các quỹ đạo và các nhóm con ổn định của tác động của $SO(2)$ lên $\mathbb{R}^2$ bởi các phép quay. Những quỹ đạo nào là không gian thuần nhất có dạng $SO(2)/H$?
2. Chứng minh rằng $SL(2, \mathbb{R})$ tác động lên nửa mặt phẳng trên bởi $z \mapsto \frac{az + b}{cz + d}$ và nhóm con ổn định của $i$ là $SO(2)$. $\dim SL(2, \mathbb{R}) - \dim SO(2)$ bằng bao nhiêu?
3. Tính các phần tử sinh vô cùng bé của nhóm afin tác động lên $\mathbb{R}$ bởi $x \mapsto ax + b$, với $v_1 = \partial/\partial a$ và $v_2 = \partial/\partial b$ tại $(1, 0)$, và móc của chúng.
:::
