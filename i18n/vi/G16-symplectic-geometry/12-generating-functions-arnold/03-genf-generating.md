---
title: "Từ một dòng đến một hàm"
source: content/G16-symplectic-geometry/12-generating-functions-arnold/03-genf-generating.md
source_hash: "e9f174d9"
translator: agent
reviewed_by: ""
---

Mục này thay một dòng Hamilton trên $T^{2n}$ bằng một hàm duy nhất trên một không gian hữu hạn chiều. Trước hết ta mô tả một ánh xạ symplectic nhỏ bằng một hàm $V$. Sau đó ta cắt dòng thành $N$ ánh xạ nhỏ và cộng các hàm của chúng dọc theo một đường đóng có $N$ góc.

## Các ánh xạ nhỏ

Ta viết các điểm của $\mathbb{R}^{2n}$ là $z = (x, y)$. Với một hàm $V(x, y)$, các vectơ $\partial_xV$ và $\partial_yV$ gồm các đạo hàm theo $n$ biến đầu và theo $n$ biến cuối.

::: definition def:genf-small-map (Ánh xạ nhỏ) {lean="none: Mathlib has no symplectic diffeomorphisms"}
Một *ánh xạ nhỏ* là một vi phôi symplectic $\Phi$ của $(\mathbb{R}^{2n}, \omega_0)$ với
$$ \Phi(z + k) = \Phi(z) + k \quad (k \in \mathbb{Z}^{2n}) , \qquad \lVert d\Phi(z) - 1 \rVert \le \tfrac13 \quad (z \in \mathbb{R}^{2n}) . $$ {#eq:genf-small}
Ta viết $(x', y') = \Phi(x, y)$.
:::

Độ dịch chuyển $\Phi(z) - z$ là tuần hoàn, và $\Phi$ xác định một vi phôi symplectic của $T^{2n}$. Điều kiện thứ hai chỉ nói về đạo hàm. Vậy mỗi phép tịnh tiến là một ánh xạ nhỏ, dù nó dời các điểm đi xa đến đâu.

::: proposition prop:genf-generating (Hàm sinh của một ánh xạ nhỏ) {lean="none: Mathlib has no symplectic diffeomorphisms"}
Cho $\Phi$ là một ánh xạ nhỏ.

1. Ánh xạ $G(x, y) = (x', y)$ là một vi phôi của $\mathbb{R}^{2n}$, và $G(z + k) = G(z) + k$ với $k \in \mathbb{Z}^{2n}$.
2. Có một hàm trơn $V$ trên $\mathbb{R}^{2n}$, duy nhất sai khác một hằng số cộng, sao cho với mọi $(x, y)$
$$ x' - x = \partial_yV(x', y) , \qquad y' - y = -\partial_xV(x', y) . $$ {#eq:genf-step}
3. Các đạo hàm của $V$ là tuần hoàn. Cho $c \in \mathbb{R}^{2n}$ là trung bình của $dV$ trên khối lập phương đơn vị. Khi đó $V(w + k) = V(w) + \langle c, k \rangle$ với $k \in \mathbb{Z}^{2n}$. Vậy $V$ tuần hoàn khi và chỉ khi $c = 0$.
4. Các điểm bất động của $\Phi$ là các điểm tới hạn của $V$.
5. Ngược lại, cho $V$ là một hàm trơn có các đạo hàm tuần hoàn, và giả sử ma trận các đạo hàm cấp hai của nó có chuẩn $\le \frac14$ ở mọi nơi. Khi đó @eq:genf-step xác định một ánh xạ nhỏ.
:::

::: proof
*Phần 1.* Viết $\Phi(x, y) = (x + a(x, y), y + b(x, y))$ với $a$ và $b$ tuần hoàn. Đạo hàm của $a$ gồm $n$ hàng của $d\Phi - 1$, nên $\lVert da \rVert \le \frac13$. Với $w, y \in \mathbb{R}^n$ cho trước, phương trình $x' = w$ là $x = w - a(x, y)$. Vế phải là một ánh xạ co theo $x$ với hằng số $\frac13$. Theo @thm:cmap-banach có đúng một nghiệm $x$. Vậy $G$ là song ánh. Nếu $dG(\delta x, \delta y) = 0$ thì $\delta y = 0$ và $|\delta x| = |da(\delta x, 0)| \le \frac13|\delta x|$, nên $\delta x = 0$. Theo @thm:inverse-function ánh xạ ngược của $G$ là trơn. Quy tắc cho $z + k$ suy ra từ quy tắc cho $\Phi$.

*Phần 2.* Với $x'$ và $y'$ là các hàm của $(x, y)$, xét $1$-dạng
$$ \beta = \langle y - y', dx' \rangle + \langle x' - x, dy \rangle . $$ {#eq:genf-beta}
Trong $d\beta$ các số hạng $\sum dy_j \wedge dx_j'$ và $\sum dx_j' \wedge dy_j$ triệt tiêu nhau. Vậy $d\beta = \sum dx_j' \wedge dy_j' - \sum dx_j \wedge dy_j = \Phi^*\omega_0 - \omega_0 = 0$. Theo phần 1 ta có thể dùng $w = (x', y)$ làm tọa độ của $\mathbb{R}^{2n}$. Theo @thm:drc-poincare-lemma có một hàm $V(x', y)$ với $\beta = dV$. Các đạo hàm của nó là các hệ số trong @eq:genf-beta, và đây là @eq:genf-step. Hai hàm có cùng vi phân thì sai khác nhau một hằng số.

*Phần 3.* Các độ dịch chuyển $x' - x$ và $y' - y$ là các hàm tuần hoàn của $(x, y)$, và theo phần 1 cũng là các hàm tuần hoàn của $w$. Vậy với mỗi $k$, hàm $V(w + k) - V(w)$ có đạo hàm bằng không, và nó là một hằng số $c(k)$. Các hằng số này thỏa mãn $c(k + l) = c(k) + c(l)$, nên $c(k) = \sum_i k_ic(e_i)$ với các vectơ đơn vị $e_i$. Với mỗi $w$, số $c(e_i)$ là tích phân của $\partial_iV(w + se_i)$ trên $0 \le s \le 1$. Ta lấy tích phân theo $w$ trong khối lập phương đơn vị. Một phép dịch không làm thay đổi trung bình của hàm tuần hoàn $\partial_iV$, nên $c(e_i)$ là trung bình này.

*Phần 4.* Nếu $\Phi(z) = z$ thì theo @eq:genf-step các đạo hàm của $V$ bằng không tại $(x', y) = z$. Nếu chúng bằng không tại $w = G(z)$ thì $x' = x$ và $y' = y$, nên $w = z$ là điểm bất động.

*Phần 5.* Với $(x, y)$ cho trước, phương trình thứ nhất là $x' = x + \partial_yV(x', y)$. Vế phải là một ánh xạ co theo $x'$ với hằng số $\frac14$, nên phương trình có đúng một nghiệm. Theo @thm:implicit-function nghiệm này trơn theo $(x, y)$. Phương trình thứ hai cho $y'$. Điều này xác định một ánh xạ trơn $\Phi$, và nó giao hoán với các phép dịch nguyên, vì nghiệm là duy nhất và các đạo hàm là tuần hoàn. Bây giờ $\beta = dV$, nên $d\beta = 0$, và phép tính trong phần 2 cho $\Phi^*\omega_0 = \omega_0$.

Cho $u = d\Phi(\delta z) - \delta z = (\delta x' - \delta x, \delta y' - \delta y)$. Theo @eq:genf-step vectơ $u$ có cùng độ dài với tích của ma trận của $V$ và $(\delta x', \delta y)$. Vậy $|u| \le \frac14(|\delta z| + |u|)$, do đó $|u| \le \frac13|\delta z|$. Vậy $\lVert d\Phi - 1 \rVert \le \frac13$, và $d\Phi$ khả nghịch. Phương trình $\Phi(z) = w$ là $z = w - (\Phi(z) - z)$, và vế phải của nó là một ánh xạ co. Vậy nó có đúng một nghiệm, và $\Phi$ là một vi phôi.
:::

Hàm $S(x', y) = \langle x', y \rangle - V(x', y)$ có vi phân $\langle y', dx' \rangle + \langle x, dy \rangle$. Theo nghĩa của @def:hjac-generating-function, $S$ sinh ra ánh xạ ngược $(x', y') \mapsto (x, y)$. Kết quả trong C8 có tính địa phương. Ở đây một hàm mô tả toàn bộ ánh xạ.

::: example ex:genf-translation (Một phép tịnh tiến)
Phép tịnh tiến $\Phi(x, y) = (x + \frac13, y)$ của $\mathbb{R}^2$ là một ánh xạ nhỏ với $V = \frac13y$. Các đạo hàm của hàm này là tuần hoàn, và $c = (0, \frac13)$. Vậy $V$ không tuần hoàn, và nó không có điểm tới hạn.
:::

::: example ex:genf-standard (Ánh xạ chuẩn với một tham số nhỏ)
Cho $\tau, \kappa > 0$. Một bánh xe quay tự do trong một thời gian $\tau$ rồi nhận một cú đẩy:
$$ x' = x + \tau y , \qquad y' = y - \kappa\sin 2\pi x' , \qquad V(x', y) = \frac{\tau}{2}y^2 - \frac{\kappa}{2\pi}\cos 2\pi x' . $$ {#eq:genf-standard}
Đây là một dạng của ánh xạ chuẩn. Hàm $V$ tuần hoàn theo $x'$ nhưng không tuần hoàn theo $y$. Vậy đây là một ánh xạ của hình trụ $T^*S^1$, và các ánh xạ như vậy trở lại trong @sec:genf-link-dynamics. Với $x' = x + a\sin 2\pi y$ ở bước thứ nhất ta được hai phép trượt của @ex:genf-two-shears, và $V$ là @eq:genf-two-shears-v. Trong cả hai trường hợp @eq:genf-step xác định ánh xạ với mọi giá trị của các tham số.
:::

## Hàm của một dòng ngắn

::: lemma lem:genf-moving (Đạo hàm theo thời gian) {lean="none: Mathlib has no pullback of differential forms on manifolds"}
Cho $\Phi_t$ là các ánh xạ nhỏ với $t$ trong một khoảng, trơn theo $(t, z)$. Cho $V_t$ là các hàm sinh của $\Phi_t$, trơn theo $(t, w)$, cho $G_t(x, y) = (x', y)$, và cho $X_t$ là trường với $\partial_t\Phi_t = X_t \circ \Phi_t$. Khi đó
$$ \Phi_t^*\bigl( i_{X_t}\omega_0 \bigr) = d\bigl( (\partial_tV_t) \circ G_t \bigr) , $$ {#eq:genf-moving}
trong đó $d$ là đạo hàm theo $(x, y)$.
:::

::: proof
Xem $x'$, $y'$ và $V = V_t(x', y)$ là các hàm của $(t, x, y)$. Theo @eq:genf-step vi phân toàn phần là $dV = \beta + f\,dt$ với $\beta$ như trong @eq:genf-beta và $f = (\partial_tV_t) \circ G_t$. Ta áp dụng $d$ như trong phần 2 của chứng minh trước và được
$$ 0 = \sum_j dx_j' \wedge dy_j' - \sum_j dx_j \wedge dy_j + df \wedge dt . $$
Tổng thứ nhất là kéo lùi của $\omega_0$ bởi $(t, z) \mapsto \Phi_t(z)$. Nó bằng $\Phi_t^*\omega_0 + dt \wedge \Phi_t^*(i_{X_t}\omega_0)$, và $\Phi_t^*\omega_0 = \omega_0$. Vậy $dt \wedge \bigl( \Phi_t^*(i_{X_t}\omega_0) - df \bigr) = 0$. Với $df$ lấy tại một $t$ cố định, dạng trong ngoặc không có số hạng chứa $dt$. Vậy nó bằng không.
:::

Bổ đề giải thích vectơ $c$ của @prop:genf-generating. Cho $\Phi_t$ với $0 \le t \le 1$ bắt đầu từ ánh xạ đồng nhất với $V_0 = 0$. Ta lấy tích phân @eq:genf-moving dọc theo một vòng tọa độ và theo $t$. Vậy $c$ với $t = 1$ liệt kê các giá trị của thông lượng (@def:hflw-flux) trên $2n$ vòng tọa độ. Với phép tịnh tiến theo $(\frac13, 0)$ đây là thông lượng $\frac13[dy]$ của @ex:hflw-torus-flux.

Với một hàm Hamilton $H$ cho trước trên $T^{2n}$, cho $\tilde\varphi_t$ là dòng của $X_{H_t}$ trên $\mathbb{R}^{2n}$. Nó là phép nâng của $\varphi_H^t$ với $\tilde\varphi_0 = \mathrm{id}$, và $\tilde\varphi_t(z + k) = \tilde\varphi_t(z) + k$.

::: lemma lem:genf-small-steps (Các bước nhỏ) {lean="none: Mathlib has no flows of time-dependent fields on manifolds"}
Cho $H$ là một hàm Hamilton trên $T^{2n}$ với $0 \le t \le 1$.

1. Có một số $N_0$ sao cho $\tilde\varphi_t \circ \tilde\varphi_s^{-1}$ là một ánh xạ nhỏ nếu $0 \le s \le t \le 1$ và $t - s \le \frac1{N_0}$.
2. Với một $s$ cố định và $t$ như trong phần 1, các ánh xạ $\Phi_t = \tilde\varphi_t \circ \tilde\varphi_s^{-1}$ có đúng một họ hàm sinh $V_t$, trơn theo $(t, w)$, với $V_s = 0$ và
$$ \partial_tV_t(x', y) = H_t(x', y') \quad \text{với } (x', y') = \Phi_t(x, y) . $$ {#eq:genf-hamilton-jacobi}
Các hàm này là tuần hoàn.
:::

::: proof
*Phần 1.* Ma trận $d(\tilde\varphi_t \circ \tilde\varphi_s^{-1})(z)$ liên tục theo $(s, t, z)$ và tuần hoàn theo $z$, và nó là ma trận đơn vị khi $s = t$. Vậy nó liên tục đều trên $[0, 1]^2 \times \mathbb{R}^{2n}$, và nó khác ma trận đơn vị nhiều nhất là $\frac13$ nếu $|t - s|$ đủ nhỏ.

*Phần 2.* Cho $W_t$ là hàm sinh của $\Phi_t$ với $W_t(0) = 0$. Nó là tích phân của vi phân của nó dọc theo các đoạn thẳng xuất phát từ $0$, nên nó trơn theo $(t, w)$. Các ánh xạ $\Phi_t$ có trường $X_{H_t}$. Vậy theo @eq:genf-moving $(\partial_tW_t) \circ G_t = H_t \circ \Phi_t + k(t)$ với một hàm $k$ của $t$. Với $t = s$ ánh xạ là ánh xạ đồng nhất, nên $W_s$ là hằng. Các hàm $V_t = W_t - W_s - \int_s^tk$ sinh ra $\Phi_t$, và chúng thỏa mãn @eq:genf-hamilton-jacobi với $V_s = 0$. Hai điều kiện này xác định $V_t$, và phép lấy tích phân cho
$$ V_t(w) = \int_s^tH_r\bigl( \Phi_r(G_r^{-1}(w)) \bigr)\,dr . $$ {#eq:genf-v-integral}
Các ánh xạ $\Phi_r$ và $G_r$ giao hoán với các phép dịch nguyên, và $H_r$ tuần hoàn. Vậy $V_t$ tuần hoàn.
:::

Vậy $V_t$ gần với $(t - s)H_s$ nếu $t - s$ nhỏ.

## Trên xuyến ta đếm những điểm bất động nào

::: proposition prop:genf-lift (Phép nâng của một ánh xạ Hamilton) {lean="none: Mathlib has no flows of time-dependent fields on manifolds"}
Cho $\varphi = \varphi_H \in \operatorname{Ham}(T^{2n})$, và cho $\tilde\varphi = \tilde\varphi_1$ là ánh xạ cuối của dòng nâng.

1. Tích phân của $\tilde\varphi(z) - z$ trên khối lập phương đơn vị bằng $0$.
2. Nếu $\varphi = \varphi_K$ với một hàm Hamilton $K$ khác, thì dòng nâng của $K$ kết thúc ở cùng ánh xạ $\tilde\varphi$.
3. Một điểm bất động của $\varphi$ co rút được đối với $H$ khi và chỉ khi $\tilde\varphi$ giữ cố định các điểm của $\mathbb{R}^{2n}$ nằm phía trên nó.
:::

::: proof
*Phần 1.* Đạo hàm theo $t$ của tích phân của $\tilde\varphi_t(z) - z$ là tích phân của $X_{H_t}(\varphi_H^t(z))$ trên $T^{2n}$. Ánh xạ $\varphi_H^t$ giữ nguyên thể tích, nên đây là tích phân của $X_{H_t}$. Các thành phần của $X_{H_t}$ là các đạo hàm của các hàm tuần hoàn, và tích phân của chúng bằng $0$.

*Phần 2.* Cả hai ánh xạ cuối đều là phép nâng của $\varphi$. Vậy hiệu của chúng liên tục với các giá trị trong $\mathbb{Z}^{2n}$, và nó là một hằng số $k$. Theo phần 1 cả hai có độ dịch chuyển trung bình bằng $0$, nên $k = 0$.

*Phần 3.* Cho $\tilde z$ là một điểm nằm phía trên $z$. Đường $\tilde\varphi_t(\tilde z)$ nâng vòng $\varphi_H^t(z)$. Vòng này co rút được trong $T^{2n}$ khi và chỉ khi phép nâng này đóng, vì $\mathbb{R}^{2n}$ là phủ phổ dụng.
:::

Vậy trên xuyến ta có thể nói về các điểm bất động co rút được mà không cần nói đến $H$. Chúng là các điểm của $T^{2n}$ nằm phía dưới các điểm bất động của $\tilde\varphi$.

## Tác dụng rời rạc

Cho $\Phi_0, \dots, \Phi_{N - 1}$ là các vi phôi symplectic của $\mathbb{R}^{2n}$, và cho $V_0, \dots, V_{N - 1}$ là các hàm tuần hoàn sao cho @eq:genf-step với $V_j$ có đúng một nghiệm $(x', y') = \Phi_j(x, y)$ với mỗi $(x, y)$. Với các ánh xạ nhỏ có hàm tuần hoàn, điều này đúng theo @prop:genf-generating, và với các phép trượt thì theo @ex:genf-standard.

::: definition def:genf-discrete-action (Đường rời rạc và tác dụng rời rạc) {lean="none: planned for the Lean file of this chapter"}
Một đường đóng có $N$ góc là một danh sách $(z_0, \dots, z_{N - 1})$ các điểm $z_j = (x_j, y_j)$ của $\mathbb{R}^{2n}$. Ta đặt $z_N = z_0$. Đường này là một **đường Hamilton rời rạc** đối với các ánh xạ $\Phi_j$ nếu $z_{j + 1} = \Phi_j(z_j)$ với $j = 0, \dots, N - 1$. *Tác dụng rời rạc* của một đường đóng có $N$ góc là
$$ \mathcal{A}(z_0, \dots, z_{N - 1}) = \sum_{j = 0}^{N - 1}\Bigl( \langle y_j, x_{j + 1} - x_j \rangle - V_j(x_{j + 1}, y_j) \Bigr) . $$ {#eq:genf-action}
:::

@fig:genf-steps cho thấy cả hai loại đường. Trong một đường tổng quát, điểm $\Phi_j(z_j)$ không phải là $z_{j + 1}$.

::: figure fig:genf-steps {fig=g16-genf-steps width=0.95}
Các đường đóng có sáu góc trong mặt phẳng, ứng với sáu ánh xạ, mỗi ánh xạ là tích của hai phép trượt với biên độ $.2$. (a) Một đường tổng quát. Các mũi tên liền nét đi từ $z_j$ đến $\Phi_j(z_j)$, và các đường nét đứt là các bước nhảy đến $z_{j + 1}$. (b) Một đường Hamilton rời rạc. Không có bước nhảy nào. Các bậc thang chấm chấm đi từ $(x_j, y_j)$ đến $(x_{j + 1}, y_j)$ rồi đến $(x_{j + 1}, y_{j + 1})$, và tổng của $y\,dx$ dọc theo chúng là phần thứ nhất của tác dụng.
:::

Nếu ta cộng cùng một vectơ $k \in \mathbb{Z}^{2n}$ vào mọi góc thì $\mathcal{A}$ không thay đổi. Các hàm $V_j$ tuần hoàn, và tổng của $x_{j + 1} - x_j$ trên đường đóng bằng $0$. Vậy $\mathcal{A}$ là một hàm trên không gian thương $X_N = (\mathbb{R}^{2n})^N/\mathbb{Z}^{2n}$.

::: proposition prop:genf-critical-fixed (Điểm tới hạn và điểm bất động) {lean="none: planned for the Lean file of this chapter"}
Cho $\Phi = \Phi_{N - 1} \circ \dots \circ \Phi_0$.

1. Các đạo hàm của tác dụng rời rạc là
$$ \frac{\partial\mathcal{A}}{\partial y_j} = x_{j + 1} - x_j - \partial_yV_j(x_{j + 1}, y_j) , \qquad \frac{\partial\mathcal{A}}{\partial x_{j + 1}} = y_j - y_{j + 1} - \partial_xV_j(x_{j + 1}, y_j) . $$ {#eq:genf-gradient}
Các điểm tới hạn của $\mathcal{A}$ là các đường Hamilton rời rạc.
2. Ánh xạ $(z_0, \dots, z_{N - 1}) \mapsto z_0$ là một song ánh từ các điểm tới hạn của $\mathcal{A}$ trên $X_N$ lên các điểm của $T^{2n}$ nằm phía dưới các điểm bất động của $\Phi$.
3. Cho $H$ là một hàm Hamilton trên $T^{2n}$, cho $N \ge N_0$, và cho $\Phi_j$ và $V_j$ là ánh xạ và hàm của @lem:genf-small-steps với $s = \frac jN$ và $t = \frac{j + 1}N$. Khi đó $\Phi = \tilde\varphi$, và các điểm tới hạn của $\mathcal{A}$ tương ứng với các điểm bất động co rút được của $\varphi_H$. Giá trị của $\mathcal{A}$ là tác dụng của quỹ đạo $(x(t), y(t))$, tức là tích phân của $\langle y, dx \rangle - H_t\,dt$ trên $0 \le t \le 1$.
4. Với $j = 1, \dots, N - 1$ cho $\eta_j = y_j - y_0$ và $\zeta_j = x_{j + 1} - x_j$. Các tọa độ $(z_0, \eta, \zeta)$ cho một vi phôi $X_N \cong T^{2n} \times \mathbb{R}^{2n(N - 1)}$, và trong các tọa độ này
$$ \mathcal{A} = Q + g , \qquad Q = \sum_{j = 1}^{N - 1}\langle \eta_j, \zeta_j \rangle . $$ {#eq:genf-quadratic-bounded}
Ở đây $Q$ là một dạng toàn phương không có hạt nhân, với $n(N - 1)$ bình phương dương và $n(N - 1)$ bình phương âm, và $g$ là một hàm bị chặn có các đạo hàm thuộc mỗi cấp đều bị chặn.
:::

::: proof
*Phần 1.* Điểm $y_j$ chỉ xuất hiện trong số hạng mang số $j$. Điểm $x_{j + 1}$ xuất hiện trong số hạng này và trong $-\langle y_{j + 1}, x_{j + 1} \rangle$ của số hạng tiếp theo. Với $N = 1$ cả hai là cùng một số hạng, và công thức đúng với $z_1 = z_0$. Điều này cho @eq:genf-gradient. Các đạo hàm bằng không khi và chỉ khi @eq:genf-step đúng cho $V_j$ với $(x, y) = z_j$ và $(x', y') = z_{j + 1}$. Theo giả thiết, điều này nói rằng $z_{j + 1} = \Phi_j(z_j)$.

*Phần 2.* Một đường Hamilton rời rạc được xác định bởi $z_0$, và nó đóng khi và chỉ khi $\Phi(z_0) = z_0$. Một phép dịch chung của mọi góc dịch $z_0$ theo cùng vectơ đó.

*Phần 3.* Tích của các ánh xạ $\tilde\varphi_{(j + 1)/N} \circ \tilde\varphi_{j/N}^{-1}$ là $\tilde\varphi_1$. Vậy khẳng định thứ nhất là phần 2 cùng với phần 3 của @prop:genf-lift. Với giá trị, hãy xét một bước từ $s$ đến $t$ dọc theo quỹ đạo. Giữ $(x, y) = z(s)$ cố định, và cho $(x', y') = z(t)$ chuyển động với vận tốc $(\dot x', \dot y')$. Theo @eq:genf-step và @eq:genf-hamilton-jacobi
$$ \frac{d}{dt}\Bigl( \langle y, x' - x \rangle - V_t(x', y) \Bigr) = \langle y, \dot x' \rangle - \langle y - y', \dot x' \rangle - H_t(x', y') = \langle y', \dot x' \rangle - H_t(x', y') . $$
Tại $t = s$ biểu thức trong ngoặc ở vế trái bằng $0$. Vậy số hạng mang số $j$ trong @eq:genf-action là tác dụng của quỹ đạo giữa $\frac jN$ và $\frac{j + 1}N$.

*Phần 4.* Từ $x_N = x_0$ và $x_j = x_{j + 1} - \zeta_j$ ta lần lượt tìm được $x_{N - 1}, \dots, x_1$, và $y_j = y_0 + \eta_j$. Vậy $(z_0, \eta, \zeta)$ là các tọa độ tuyến tính của $(\mathbb{R}^{2n})^N$. Một phép dịch chung chỉ làm thay đổi $z_0$. Tổng của mọi hiệu $x_{j + 1} - x_j$ bằng $0$, nên ta được phép trừ $y_0$ khỏi mỗi $y_j$ trong phần thứ nhất của @eq:genf-action. Điều này cho $Q$. Với $\eta\zeta = \frac14(\eta + \zeta)^2 - \frac14(\eta - \zeta)^2$ cho mỗi cặp trong $n(N - 1)$ cặp tọa độ, ta thấy các bình phương. Cuối cùng $g = -\sum_jV_j(x_{j + 1}, y_j)$. Các hàm $V_j$ trơn và tuần hoàn, nên chúng và các đạo hàm của chúng bị chặn, và phép đổi tọa độ là tuyến tính.
:::

Với $N = 1$ không có các biến $\eta$ và $\zeta$, và $\mathcal{A} = -V_0$ trên $T^{2n}$.

::: example ex:genf-two-steps (Hai bước)
Cho $n = 1$, $N = 2$, $H = \varepsilon(\cos 2\pi x + \cos 2\pi y)$ và $V_0 = V_1 = \frac12H$. Mỗi ánh xạ là tích của hai phép trượt. Với $\eta = y_1 - y_0$ và $\zeta = x_0 - x_1$, trên $T^2 \times \mathbb{R}^2$ ta có
$$ \mathcal{A} = \eta\zeta - \frac{\varepsilon}{2}\bigl( \cos 2\pi x_0 + \cos 2\pi(x_0 - \zeta) + \cos 2\pi y_0 + \cos 2\pi(y_0 + \eta) \bigr) . $$
*Các điểm tới hạn.* Cho $u = \sin 2\pi x_0$ và $v = \sin 2\pi y_0$. Các đạo hàm theo $x_0$ và $y_0$ cho $\sin 2\pi(x_0 - \zeta) = -u$ và $\sin 2\pi(y_0 + \eta) = -v$. Các đạo hàm theo $\zeta$ và $\eta$ cho $\eta = -\pi\varepsilon u$ và $\zeta = \pi\varepsilon v$. Vậy $2|u| \le 2\pi|\zeta| = 2\pi^2\varepsilon|v|$, và tương tự $|v| \le \pi^2\varepsilon|u|$. Nếu $\varepsilon < 1/\pi^2$ thì $u = v = 0$. Vậy $\mathcal{A}$ có đúng bốn điểm tới hạn với $x_0, y_0 \in \{ 0, \frac12 \}$ và $\eta = \zeta = 0$.

*Các chỉ số.* Cho $\mu = \pi^2\varepsilon$ và cho $s, r = \pm1$ là các giá trị của $\cos 2\pi x_0$ và $\cos 2\pi y_0$. Viết $x$ và $y$ cho các số gia của $x_0$ và $y_0$, phần cấp hai là
$$ \eta\zeta + \mu s\bigl( x^2 + (x - \zeta)^2 \bigr) + \mu r\bigl( y^2 + (y + \eta)^2 \bigr) = \eta\zeta + \tfrac{\mu}{2}(s\zeta^2 + r\eta^2) + 2\mu s\bigl( x - \tfrac{\zeta}{2} \bigr)^2 + 2\mu r\bigl( y + \tfrac{\eta}{2} \bigr)^2 . $$
Dạng theo $(\eta, \zeta)$ có định thức $\frac14(\mu^2sr - 1) < 0$, nên nó có một bình phương âm. *Chỉ số*, tức là số các bình phương âm, bằng $1$ tại $(0, 0)$, bằng $2$ tại $(\frac12, 0)$ và $(0, \frac12)$, và bằng $3$ tại $(\frac12, \frac12)$. Các giá trị là $-2\varepsilon$, $0$, $0$ và $2\varepsilon$. So với hàm $-H$ trên $T^2$, mọi chỉ số đều tăng thêm $1 = n(N - 1)$.
:::

::: check chk:genf-generating
1. Cho $\Phi$ là một ánh xạ nhỏ với hàm $V$. Viết độ dịch chuyển của $\Phi^{-1}$ bằng hàm $-V$. Đối với $\Phi^{-1}$, những biến nào của nó là cũ và những biến nào là mới?
2. Chứng minh của @prop:genf-critical-fixed dùng giả thiết đường đóng ở chỗ nào?
3. Tính $\mathcal{A}$ với $N = 2$ và $V_0 = V_1 = 0$. Những điểm nào là tới hạn, và ánh xạ nào nhận chúng làm điểm bất động?
:::
