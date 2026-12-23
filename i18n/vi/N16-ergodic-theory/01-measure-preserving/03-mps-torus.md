---
title: "Phép quay và ánh xạ của xuyến"
source: content/N16-ergodic-theory/01-measure-preserving/03-mps-torus.md
source_hash: "8c86d7d0"
translator: agent
reviewed_by: ""
---

Xuyến $\mathbb{T}^d$ là hình lập phương $[0, 1)^d$ với phép cộng modulo $1$ trong mỗi tọa độ, và độ đo của nó là độ đo Lebesgue $m$. Với $d = 1$ nó là đường tròn $\mathbb{T}$. Ở đây $A$ là một ma trận; trong hầu hết các mục khác nó là một tập.

::: example ex:mps-rotation (Phép quay và phép tịnh tiến)
Với $\alpha \in \mathbb{R}^d$, ánh xạ $R_\alpha x = x + \alpha \bmod 1$ trên $\mathbb{T}^d$ là một *phép tịnh tiến*, và với $d = 1$ nó là *phép quay* theo $\alpha$. Nó bảo toàn $m$. Để thấy điều này, hãy mở rộng $f \ge 0$ trên $\mathbb{T}^d$ thành một hàm tuần hoàn trên $\mathbb{R}^d$. Tích phân của một hàm như vậy là như nhau trên mọi hình lập phương cạnh $1$. Vậy $\int f(x + \alpha) \, dx = \int f(x) \, dx$ trên $[0, 1)^d$. Ánh xạ ngược là $R_{-\alpha}$, nên hệ khả nghịch.
:::

Một ma trận có thể gấp xuyến nhiều lần lên chính nó, và khi đó lập luận này không đủ. Ta dùng các hệ số Fourier. Với $k \in \mathbb{Z}^d$ đặt $e_k(x) = e^{2 \pi i \, k \cdot x}$ trên $\mathbb{T}^d$. Ta gọi các hàm này là các sóng. Với $k \ne 0$ ta có $\int e_k \, dm = 0$, vì tích phân theo một tọa độ $x_j$ với $k_j \ne 0$ bằng $0$.

::: lemma lem:mps-fourier (Các hệ số Fourier xác định một độ đo)
Cho $\nu$ là một độ đo xác suất trên các tập Borel của $\mathbb{T}^d$ sao cho $\int e_k \, d\nu = 0$ với mọi $k \in \mathbb{Z}^d$ mà $k \ne 0$. Khi đó $\nu = m$. Các sóng $e_k$ tạo thành một cơ sở trực chuẩn của $L^2(\mathbb{T}^d, m)$.
:::

::: proof
Các tổ hợp tuyến tính hữu hạn của các sóng tạo thành một đại số các hàm liên tục trên không gian compact $\mathbb{T}^d$. Đại số này chứa các hằng số và chứa liên hợp phức của mỗi phần tử của nó, và nó tách các điểm. Theo @thm:sw-complex nó trù mật trong $C(\mathbb{T}^d, \mathbb{C})$ đối với chuẩn cực đại. Các độ đo xác suất $\nu$ và $m$ cho cùng một tích phân với mỗi sóng, nên với mỗi tổ hợp, và nhờ giới hạn đều với mỗi hàm liên tục. Theo @thm:rmk-riesz chúng bằng nhau.

Các sóng là trực chuẩn, vì $e_k \overline{e_l} = e_{k - l}$. Các hàm liên tục trù mật trong $L^2$ (@thm:rmk-cc-dense), và một giới hạn theo chuẩn cực đại cũng là một giới hạn trong $L^2$. Vậy các tổ hợp của các sóng trù mật trong $L^2$.
:::

Cho $A$ là một ma trận nguyên cỡ $d \times d$. Nếu $x \in \mathbb{R}^d$ thay đổi một vectơ nguyên, thì $Ax$ thay đổi một vectơ nguyên. Vậy ánh xạ $T x = Ax \bmod 1$ của $\mathbb{T}^d$ được xác định tốt và liên tục. Nó là **tự đồng cấu của xuyến** cho bởi $A$. Với $d = 1$ và $A = (2)$ nó là ánh xạ nhân đôi.

::: theorem thm:mps-toral (Các ánh xạ của xuyến)
Cho $T$ là tự đồng cấu của xuyến cho bởi một ma trận nguyên $A$ cỡ $d \times d$.

1. Ánh xạ $T$ bảo toàn $m$ khi và chỉ khi $\det A \ne 0$.
2. Nếu $\det A \ne 0$, hệ $(\mathbb{T}^d, m, T)$ khả nghịch khi và chỉ khi $\lvert \det A \rvert = 1$.
:::

::: proof
1. Từ $k \cdot Ax = A^{\mathsf T} k \cdot x$ ta được
$$ e_k \circ T = e_{A^{\mathsf T} k} . $$ {#eq:mps-wave-toral}
Cho $\det A \ne 0$ và $k \ne 0$. Khi đó $A^{\mathsf T} k \ne 0$, nên $\int e_k \, d(T_*m) = \int e_{A^{\mathsf T} k} \, dm = 0$. Theo @lem:mps-fourier độ đo ảnh là $m$. Nếu $\det A = 0$, hệ phương trình $A^{\mathsf T} k = 0$ có một nghiệm hữu tỉ $k \ne 0$, và một bội của nghiệm này là một vectơ nguyên. Với $k$ này ta có $e_k \circ T = 1$. Vậy $\int e_k \circ T \, dm = 1$, nhưng $\int e_k \, dm = 0$, và $T$ không bảo toàn $m$.
2. Nếu $\lvert \det A \rvert = 1$, ma trận nghịch đảo có các phần tử nguyên theo công thức với các phần bù đại số. Vậy $x \mapsto A^{-1} x \bmod 1$ được xác định tốt, và nó là một ánh xạ ngược liên tục của $T$. Cho $\lvert \det A \rvert \ge 2$. Ma trận $A^{-1}$ có định thức $1 / \det A$, không phải là số nguyên. Vậy có một cột $h$ của $A^{-1}$ không phải là vectơ nguyên, nhưng $Ah$ là một cột của ma trận đơn vị. Điều này cho $h \ne 0$ trong $\mathbb{T}^d$ và $T(x + h) = T x$ với mọi $x$. Nếu $X'$ có độ đo $1$, thì $X' \cap (X' - h)$ cũng vậy. Với một điểm $x$ của tập này, $x$ và $x + h$ là hai điểm của $X'$ có cùng một ảnh. Vậy $T$ không đơn ánh trên $X'$.
:::

::: example ex:mps-toral (Một nghịch ảnh và sáu nghịch ảnh)
[[hyperbolic-toral-automorphism|Ánh xạ con mèo]] của @def:sst-cat-map có ma trận với các hàng $(2, 1)$ và $(1, 1)$, và định thức là $1$. Vậy nó bảo toàn $m$ và khả nghịch, và mỗi điểm có một nghịch ảnh (@fig:mps-cat).

Ma trận $\operatorname{diag}(2, 3)$ có định thức $6$. Ánh xạ của nó bảo toàn $m$ và không khả nghịch. Các nghịch ảnh của $(u, v)$ là các điểm $\left( \frac{u + i}{2}, \frac{v + j}{3} \right)$ với $i \in \{0, 1\}$ và $j \in \{0, 1, 2\}$. Đó là $6$ điểm. @exr:mps-det-preimages cho thấy $T$ nhận mỗi giá trị $\lvert \det A \rvert$ lần.
:::

::: figure fig:mps-cat {fig=n16-mps-cat width=0.95}
Ánh xạ con mèo. Trái: ảnh của hình vuông đơn vị qua ma trận, được lưới nguyên cắt thành bốn mảnh. Phải: các mảnh modulo $1$ lấp đầy hình vuông đơn vị, và mỗi điểm được phủ một lần.
:::

::: check chk:mps-torus
1. Vì sao @thm:mps-toral cần các phần tử nguyên?
2. Với những ma trận $A$ nào thì ánh xạ của xuyến là ánh xạ đồng nhất, và với những ma trận nào thì nó là hằng?
3. Tính $\int \cos(2 \pi (3x + 5y)) \, d(T_*m)$ với ánh xạ con mèo $T$.
:::
