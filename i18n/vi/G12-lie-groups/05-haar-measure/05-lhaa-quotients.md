---
title: "Độ đo trên các thương"
source: content/G12-lie-groups/05-haar-measure/05-lhaa-quotients.md
source_hash: "9b329304"
translator: agent
reviewed_by: ""
---

Các phép quay di chuyển mặt cầu $S^2$, và các phép dời hình di chuyển các đường thẳng của mặt phẳng. Cả hai là các không gian $G/H$. Khi nào $G/H$ có một độ đo mà $G$ bảo toàn, và nó khớp với $\mu_G$ và $\mu_H$ như thế nào?

Cho $H$ là một nhóm con đóng của $G$ và $\pi \colon G \to G/H$ là ánh xạ đến các [[coset|lớp kề]]. Theo @thm:gsub-quotient, $G/H$ là một đa tạp. Một độ đo Radon $\lambda$ trên $G/H$ là $G$-bất biến nếu $\lambda(gA) = \lambda(A)$ với mọi $g \in G$ và mọi tập Borel $A$. Cho $C_c(M)$ là không gian các hàm thực liên tục có giá compact trên $M$.

## Tích phân trên các lớp kề

Với $f \in C_c(G)$, ta lấy tích phân trên lớp kề $gH$:
$$ f^H(gH) = \int_H f(gh) \, d\mu_H(h) . $$ {#eq:lhaa-fiber}
Một phần tử khác $gh'$ của lớp kề cho cùng giá trị, vì $\mu_H$ bất biến trái.

::: lemma lem:lhaa-fiber (Tích phân trên các lớp kề) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Ánh xạ $f \mapsto f^H$ là một ánh xạ tuyến tính từ $C_c(G)$ lên $C_c(G/H)$. Mỗi $F \ge 0$ trong $C_c(G/H)$ là $f^H$ với một $f \ge 0$ nào đó.
:::

::: proof
Cho $S$ là giá của $f$. Nếu $g$ ở trong một tập compact $C$ thì $f(gh) \ne 0$ chỉ với $h$ trong tập compact $C^{-1}S \cap H$. Trên $C$, hàm $f(gh)$ liên tục theo $g$, đều theo $h$ trong tập compact này. Vậy $g \mapsto f^H(gH)$ liên tục trên $G$, và do đó $f^H$ liên tục trên $G/H$. Giá của nó nằm trong $\pi(S)$.

Cho $F \in C_c(G/H)$ với giá $L$. Các ảnh qua $\pi$ của các tập mở của $G$ có bao đóng compact phủ $L$, và chỉ cần hữu hạn ảnh trong số đó. Vậy có một tập compact $C \subseteq G$ với $\pi(C) \supseteq L$. Theo @thm:rmk-urysohn-lch, có một hàm $u \ge 0$ trong $C_c(G)$ với $u = 1$ trên $C$. Khi đó $u^H > 0$ trên $L$. Cho $f(g) = u(g)F(gH)/u^H(gH)$ ở nơi $u^H(gH) > 0$, và $f(g) = 0$ ở nơi khác. Hàm này liên tục, vì các tập mở $\{u^H \circ \pi > 0\}$ và $G \setminus \pi^{-1}(L)$ phủ $G$. Giá của nó nằm trong giá của $u$. Nhân tử $F/u^H$ là hằng trên các lớp kề, nên $f^H = Fu^H/u^H = F$. Nếu $F \ge 0$ thì $f \ge 0$.
:::

## Định lý

::: theorem thm:lhaa-quotient-measure (Độ đo bất biến trên các thương) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $H$ là một nhóm con đóng của một nhóm Lie $G$. Một độ đo Radon $G$-bất biến $\lambda \ne 0$ trên $G/H$ tồn tại khi và chỉ khi
$$ \Delta_G(h) = \Delta_H(h) \qquad \text{với mọi } h \in H . $$ {#eq:lhaa-quotient-condition}
Khi đó nó là duy nhất sai khác một hằng số nhân dương. Với một nhân tử thích hợp, với mọi $f \in C_c(G)$ và mọi hàm Borel $f \ge 0$ trên $G$,
$$ \int_G f \, d\mu_G = \int_{G/H} \Big( \int_H f(gh) \, d\mu_H(h) \Big) d\lambda(gH) . $$ {#eq:lhaa-weil}
:::

@eq:lhaa-weil là **công thức tích phân Weil**: trước hết ta lấy tích phân trên các thớ $gH$, rồi trên $G/H$ (@fig:lhaa-fibres).

::: proof
*Điều kiện là cần.* Cho $\lambda \ne 0$ bất biến. Phiếm hàm $\Lambda(f) = \int f^H \, d\lambda$ trên $C_c(G)$ là dương. Nó khác $0$ theo @lem:lhaa-fiber. Nó không thay đổi nếu $f$ được dời bởi một phép tịnh tiến trái. Theo @thm:rmk-riesz, nó là tích phân theo một độ đo Radon, và đó là một độ đo Haar trái. Vậy ta có thể nhân $\lambda$ với một nhân tử dương sao cho $\Lambda(f) = \int f \, d\mu_G$. Đó là @eq:lhaa-weil với $f \in C_c(G)$. Nó cho giá trị của $\int F \, d\lambda$ với mọi $F \in C_c(G/H)$, vì $F = f^H$ với một $f$ nào đó. Vậy $\lambda$ là duy nhất sai khác một hằng số nhân.

Cố định $k \in H$ và $f \in C_c(G)$ với $\int f \, d\mu_G \ne 0$, và cho $f_1(g) = f(gk^{-1})$. Theo @eq:lhaa-right-translate trong $G$ và trong $H$, ta có $\int f_1 \, d\mu_G = \Delta_G(k)\int f \, d\mu_G$ và $f_1^H = \Delta_H(k)f^H$. Bây giờ @eq:lhaa-weil với $f$ và $f_1$ cho $\Delta_G(k) = \Delta_H(k)$.

*Điều kiện là đủ.* Ta muốn định nghĩa $\int f^H \, d\lambda$ là $\int f \, d\mu_G$. Muốn vậy, ta phải chứng minh rằng $f^H = 0$ kéo theo $\int f \, d\mu_G = 0$. Cho $f^H = 0$ và $\varphi \in C_c(G)$. Hàm $\varphi(g)f(gh)$ trên $G \times H$ liên tục và có giá compact, và hai độ đo σ-hữu hạn. Vậy ta có thể đổi thứ tự các tích phân (@thm:fub-fubini):
$$ 0 = \int_G \varphi(g)f^H(gH) \, dg = \int_H\!\int_G \varphi(g)f(gh) \, dg \, dh = \int_H \Delta_G(h)^{-1} \int_G \varphi(gh^{-1})f(g) \, dg \, dh . $$
Bước cuối là @eq:lhaa-right-translate. Ta đổi thứ tự một lần nữa. Theo điều kiện, ta có thể viết $\Delta_H$ thay cho $\Delta_G$, và $\int_H \varphi(gh^{-1})\Delta_H(h)^{-1} \, dh = \varphi^H(gH)$ theo @eq:lhaa-inversion cho $H$. Vậy $0 = \int_G f(g)\varphi^H(gH) \, dg$ với mọi $\varphi$. Theo @thm:rmk-urysohn-lch và @lem:lhaa-fiber, có một $\varphi$ với $\varphi^H = 1$ trên tập compact $\pi(\operatorname{supp} f)$. Do đó $\int f \, d\mu_G = 0$.

Vậy $f^H \mapsto \int f \, d\mu_G$ là một phiếm hàm tuyến tính trên $C_c(G/H)$. Nó dương theo @lem:lhaa-fiber, và $G$ bảo toàn nó. Độ đo $\lambda$ của @thm:rmk-riesz bất biến theo tính duy nhất ở đó, và @eq:lhaa-weil đúng với $f \in C_c(G)$.

*Các hàm Borel.* Cho $A \subseteq G$ là một tập Borel. Theo @thm:fub-tonelli trên $G \times H$, hàm $g \mapsto \int_H 1_A(gh) \, dh$ là hàm Borel. Nó là hằng trên các lớp kề, và $\pi$ có các lát cắt địa phương trơn theo @thm:gsub-bundle, nên nó là một hàm Borel trên $G/H$. Do đó vế phải của @eq:lhaa-weil với $f = 1_A$ là một độ đo theo $A$. Với $A$ compact, nó hữu hạn, vì $1_A \le f$ với một $f \in C_c(G)$ nào đó. Vậy nó là một độ đo Radon (@thm:rmk-regular) có cùng các tích phân trên $C_c(G)$ với $\mu_G$, và nó là $\mu_G$. Điều này cho công thức với các tổng của các hàm chỉ thị có hệ số $\ge 0$, và bằng các giới hạn đơn điệu, với mọi hàm Borel $f \ge 0$.
:::

::: figure fig:lhaa-fibres {fig=g12-lhaa-fibres width=1.0}
Công thức Weil cho các ánh xạ $ax + b$ và nhóm con $H$ gồm các phép tịnh tiến $x \mapsto x + b$. (a) Các đường mức của một hàm $f$ trên $G$ có giá compact. Các đường thẳng ngang là các thớ $gH$. (b) Tích phân $f^H$ của nó trên các thớ, một hàm của $a$. Tích phân của $f^H$ theo $da/a$ là tích phân của $f$ theo $da \, db/a^2$.
:::

Điều kiện đúng nếu $H$ compact, vì khi đó cả hai vế là $1$ trên $H$. Nó đúng nếu $G$ và $H$ đơn modula.

::: example ex:lhaa-quotients (Hai thương của các nhóm ma trận)
**Một mặt cầu.** $O(n)$ tác động lên $S^{n-1} = O(n)/O(n - 1)$, và độ đo mặt $\sigma$ bất biến. Vậy nó là độ đo bất biến duy nhất sai khác một hằng số nhân. @eq:lhaa-weil với $f = F \circ \pi$ là $\int_{O(n)} F(g\mathbf{e}_1) \, dg = \int F \, d\lambda$. Vậy nếu $g$ ngẫu nhiên trong $O(n)$ với phân phối $\mu_{O(n)}$ thì cột đầu tiên $g\mathbf{e}_1$ của nó là một điểm phân phối đều trên mặt cầu.

**Một đường thẳng không có độ đo.** $SL(2, \mathbb{R})$ tác động lên đường thẳng xạ ảnh, tập các đường thẳng qua $0$ trong $\mathbb{R}^2$. Nhóm con ổn định $H$ của $\mathbb{R}\mathbf{e}_1$ gồm các ma trận $h = \begin{pmatrix} a & b \\ 0 & 1/a \end{pmatrix}$ với $a \ne 0$. Trên $\mathfrak{h}$ với cơ sở $\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$, $\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$, ánh xạ $\operatorname{Ad}(h)$ có định thức $a^2$. Vậy $\Delta_H(h) = a^{-2}$, nhưng $\Delta_G = 1$ theo @prop:lhaa-unimodular. Không có độ đo Radon bất biến nào ngoài $0$ trên đường thẳng xạ ảnh.
:::

::: example ex:lhaa-lines (Các đường thẳng ngẫu nhiên)
Cho $M$ là nhóm các phép dời hình $x \mapsto Ax + v$ của mặt phẳng với $A \in SO(2)$. Một đường thẳng được cho bởi một pháp tuyến đơn vị $(\cos\varphi, \sin\varphi)$ với $0 \le \varphi < \pi$ và một số $p \in \mathbb{R}$:
$$ \ell(p, \varphi) = \{ (x_1, x_2) : x_1\cos\varphi + x_2\sin\varphi = p \} . $$ {#eq:lhaa-line}
Nhóm $M$ tác động bắc cầu lên tập các đường thẳng. Độ đo $dp \, d\varphi$ bất biến. Một phép xoay quanh $0$ một góc $\alpha$ cộng $\alpha$ vào $\varphi$. Nếu khi đó $\varphi$ ra khỏi $[0, \pi)$, ta thay $(p, \varphi)$ bằng $(-p, \varphi - \pi)$, và điều này bảo toàn độ đo. Một phép tịnh tiến theo $v$ cộng $v_1\cos\varphi + v_2\sin\varphi$ vào $p$ và không làm thay đổi $\varphi$. Vậy nó bảo toàn độ đo trên mỗi đường thẳng $\varphi = \text{const}$.

Các đường thẳng gặp một hình tròn bán kính $r$ quanh $0$ là các đường thẳng với $|p| \le r$. Chúng có độ đo $2r \cdot \pi$, tức là độ dài của đường tròn. Với một tập lồi có biên là một đường cong trơn, độ đo của các đường thẳng gặp nó là độ dài của đường cong, theo @exr:lhaa-crofton. Vậy một đường thẳng ngẫu nhiên trong các đường thẳng gặp hình tròn cũng gặp một tập lồi $B$ trong hình tròn với xác suất $L(\partial B)/(2\pi r)$ (@fig:lhaa-lines).
:::

::: figure fig:lhaa-lines {fig=g12-lhaa-lines width=0.6}
Sáu mươi đường thẳng ngẫu nhiên gặp hình tròn bán kính $1$. Góc $\varphi$ phân phối đều trên $[0, \pi)$ và $p$ phân phối đều trên $[-1, 1]$. Elip có các nửa trục $0.7$ và $0.4$ và có độ dài $3.52$. Vậy một đường thẳng gặp nó với xác suất $3.52/(2\pi) \approx 0.560$. Ở đây $36$ trong $60$ đường thẳng gặp nó.
:::

::: check chk:lhaa-quotients
1. Cho $G = \mathbb{R}^2$ và $H = \mathbb{Z}^2$. $\lambda$ trên mặt xuyến $G/H$ là gì, và @eq:lhaa-weil nói gì?
2. Cho $H$ là một nhóm con chuẩn tắc đóng của $G$. Chứng minh rằng $G/H$ có một độ đo bất biến, và do đó $\Delta_G = \Delta_H$ trên $H$.
3. Chọn hai điểm phân phối đều và độc lập trên đường tròn bán kính $r$ và nối chúng bằng một đường thẳng. Đây có phải là phân phối của @ex:lhaa-lines không?
:::
