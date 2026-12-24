---
title: "Ảnh và đồng luân"
source: content/N20-geometric-measure-theory/08-currents/04-curr-pushforward.md
source_hash: "6842b8cb"
translator: agent
reviewed_by: ""
---

Một ánh xạ trơn kéo các dạng lùi lại, nên nó đẩy các dòng tới. Nếu ánh xạ chuyển động, thì ảnh quét ra một dòng có số chiều lớn hơn một đơn vị. Điều này cho công thức đồng luân và nón.

## Ảnh

Cho $V \subset \mathbb{R}^p$ mở, và cho $f \colon U \to V$ trơn. Cho $T \in \mathcal{D}_m(U)$, và cho $f$ *riêng trên* $\operatorname{supp} T$: với mỗi tập compact $K \subset V$, tập $f^{-1}(K) \cap \operatorname{supp} T$ là compact. Điều này đúng với mọi $f$ nếu $T$ có giá compact. *Ảnh* $f_\# T \in \mathcal{D}_m(V)$ là
$$ f_\# T(\omega) = T(\chi \, f^*\omega) , $$ {#eq:curr-image}
trong đó $\chi \in C_c^\infty(U)$ bằng $1$ ở gần $f^{-1}(\operatorname{supp} \omega) \cap \operatorname{supp} T$. Hai hàm $\chi$ như vậy cho cùng một số, vì hiệu của hai dạng triệt tiêu ở gần $\operatorname{supp} T$. Nếu $\omega_j \to \omega$ trong $\mathcal{D}^m(V)$, thì một hàm $\chi$ dùng được cho mọi $j$, nên $f_\# T$ là một dòng.

Vì $d(f^*\omega) = f^*d\omega$ (@thm:dfm-pullback-d) và $d\chi = 0$ ở gần phần liên quan của giá, $\partial f_\# T = f_\# \partial T$. Ngoài ra $(g \circ f)_\# T = g_\#(f_\# T)$ nếu cả hai vế đều xác định, và $\operatorname{supp} f_\# T \subset f(\operatorname{supp} T)$. Theo phần 5 của @prop:curr-comass-rules, với $T$ có khối lượng hữu hạn, ta có
$$ \mathbf{M}(f_\# T) \le \int_U \lVert \Lambda_m Df \, \vec{T} \rVert \, d\lVert T \rVert \le \Big( \sup_{\operatorname{supp} T} \lVert Df \rVert \Big)^m \mathbf{M}(T) . $$ {#eq:curr-image-mass}

::: example ex:curr-cube-map (Đường tròn đơn vị qua ánh xạ lập phương)
Cho $S$ là đường tròn đơn vị, chạy ngược chiều kim đồng hồ, và $f(z) = z^3$ trên $\mathbb{C} = \mathbb{R}^2$. Thu hẹp của $f$ lên $S$ là $\theta \mapsto 3\theta$. Với một $1$-dạng mà $\omega = a(\theta) \, d\theta$ trên $S$, $f_\#[\![S]\!](\omega) = \int_0^{2\pi} a(3\theta) \, 3 \, d\theta = 3 \int_0^{2\pi} a(\theta) \, d\theta$. Vậy $f_\#[\![S]\!] = 3 [\![S]\!]$. Khối lượng tăng theo nhân tử $3 = \sup_S \lVert Df \rVert$, và @eq:curr-image-mass là một đẳng thức. Trong @fig:curr-multiplicity, các phần của một đường cong triệt tiêu nhau hoặc cộng lại qua phép chiếu lên một đường thẳng.
:::

::: figure fig:curr-multiplicity {fig=n20-curr-multiplicity width=0.95}
(a) Đường tròn đơn vị qua $z \mapsto z^3$, được vẽ hơi lệch khỏi đường tròn. Dòng này là $3 [\![S]\!]$. (b) Một đường cong hình chữ S và hình chiếu của nó lên một đường thẳng. Ở trên phần giữa, đường cong chạy sang phải, sang trái rồi sang phải. Số bội ở đó là $1 - 1 + 1 = 1$.
:::

## Công thức đồng luân

Cho $J$ là một khoảng mở với $[0, 1] \subset J$. Một dạng trên $J \times U$ là $\omega = \alpha_t + dt \wedge \beta_t$, trong đó $\alpha_t$ và $\beta_t$ không chứa $dt$ và phụ thuộc trơn vào $t$. Với $T \in \mathcal{D}_m(U)$, đặt
$$ ([\![0, 1]\!] \times T)(\omega) = \int_0^1 T(\beta_t) \, dt \qquad \text{với } \omega \in \mathcal{D}^{m+1}(J \times U) . $$ {#eq:curr-product}
Hàm $T(\beta_t)$ liên tục theo $t$. Với một mặt có định hướng $M$, đây là $[\![ [0, 1] \times M ]\!]$ với hướng $\partial_t$ đứng trước. Cho $\omega$ có bậc $m$. Khi đó $d\omega = d_x \alpha_t + dt \wedge ( \partial_t \alpha_t - d_x \beta_t )$, trong đó $d_x$ là đạo hàm trong $U$. Vậy
$$ ([\![0, 1]\!] \times T)(d\omega) = \int_0^1 \frac{d}{dt} T(\alpha_t) \, dt - \int_0^1 \partial T(\beta_t) \, dt , $$
và với $([\![s]\!] \times T)(\omega) = T(\alpha_s)$, đây là
$$ \partial( [\![0, 1]\!] \times T ) = [\![1]\!] \times T - [\![0]\!] \times T - [\![0, 1]\!] \times \partial T . $$ {#eq:curr-product-boundary}

::: theorem thm:curr-homotopy (Công thức đồng luân) {lean="none: Mathlib has no currents"}
Cho $h \colon J \times U \to V$ trơn, và riêng trên $[0, 1] \times \operatorname{supp} T$. Cho $f = h(0, \cdot)$ và $g = h(1, \cdot)$. Khi đó với $T \in \mathcal{D}_m(U)$, ta có
$$ g_\# T - f_\# T = \partial \, h_\#( [\![0, 1]\!] \times T ) + h_\#( [\![0, 1]\!] \times \partial T ) , $$ {#eq:curr-homotopy}
và số hạng cuối bằng $0$ khi $m = 0$. Nếu $T$ có khối lượng hữu hạn, thì
$$ \mathbf{M} \big( h_\#( [\![0, 1]\!] \times T ) \big) \le \int_0^1 \int_U |\partial_t h| \, \lVert D_x h \rVert^m \, d\lVert T \rVert \, dt . $$ {#eq:curr-homotopy-mass}
:::

::: proof
Giá của $[\![0, 1]\!] \times T$ nằm trong $[0, 1] \times \operatorname{supp} T$, nên các ảnh được xác định. Áp dụng $h_\#$ cho @eq:curr-product-boundary và dùng $h_\# \partial = \partial h_\#$. Vì $h$ là $g$ trên $\{1\} \times U$ và là $f$ trên $\{0\} \times U$, hai số hạng đầu cho $g_\# T - f_\# T$. Đây là @eq:curr-homotopy.

Với khối lượng, cho $\omega$ có đối khối lượng không quá $1$. Phần $\beta_t$ của $h^*\omega$ thỏa mãn $\langle \beta_t, \xi \rangle = \langle h^*\omega, \partial_t \wedge \xi \rangle = \langle \omega, \partial_t h \wedge \Lambda_m D_x h \, \xi \rangle$ với $\xi \in \Lambda_m \mathbb{R}^n$. Theo các phần 4 và 5 của @prop:curr-comass-rules, số này không quá $|\partial_t h| \, \lVert D_x h \rVert^m \lVert \xi \rVert$. Đặt $\xi = \vec{T}(x)$ rồi lấy tích phân.
:::

::: example ex:curr-moving-segment (Một đoạn thẳng chuyển động)
Cho $h(t, x) = x + t e_2$ trên $\mathbb{R}^2$. Với $T = [\![0, e_1]\!]$, dòng $Q = h_\#([\![0, 1]\!] \times T)$ có $2$-vectơ $e_2 \wedge e_1$. Vậy $Q$ là hình vuông đơn vị với định hướng cùng chiều kim đồng hồ. Biên của nó gồm cạnh trên từ trái sang phải, là $g_\# T$, cạnh dưới từ phải sang trái, là $-f_\# T$, cạnh phải đi xuống và cạnh trái đi lên. Hai cạnh bên này là $-h_\#([\![0, 1]\!] \times \partial T)$, vì $\partial T = [\![e_1]\!] - [\![0]\!]$. Mọi dấu đều phù hợp với @eq:curr-homotopy và @fig:curr-homotopy.
:::

::: figure fig:curr-homotopy {fig=n20-curr-homotopy width=0.95}
(a) Một đường cong $T$ chuyển động tới $g_\# T$. Nó quét ra $Q = h_\#([\![0, 1]\!] \times T)$, và các đầu mút của nó quét ra hai cạnh bên. Các mũi tên chỉ $\partial Q$, một đường cong chạy cùng chiều kim đồng hồ, nên trên đường cong dưới chúng ngược hướng với $T$. (b) Nón trên một đường cong kín $T$ với đỉnh $a$.
:::

Trong *đồng luân affine* $h(t, x) = (1 - t) f(x) + t g(x)$, cho $f$ và $g$ có đạo hàm với chuẩn không quá $L$ trên $\operatorname{supp} T$. Khi đó $\lVert D_x h \rVert \le L$ ở đó, và
$$ \mathbf{M} \big( h_\#( [\![0, 1]\!] \times T ) \big) \le \sup_{\operatorname{supp} T} |g - f| \; L^m \, \mathbf{M}(T) . $$ {#eq:curr-affine-homotopy}

::: corollary cor:curr-cone (Nón) {lean="none: Mathlib has no currents"}
Cho $m \ge 1$ và cho $T \in \mathcal{D}_m(\mathbb{R}^n)$ có giá compact nằm trong hình cầu đóng $\overline{B}(a, R)$. Cho $h(t, x) = a + t(x - a)$, và cho $C_a(T) = h_\#([\![0, 1]\!] \times T)$ là *nón* trên $T$ với đỉnh $a$. Nếu $\partial T = 0$, thì $\partial C_a(T) = T$. Nếu $T$ có khối lượng hữu hạn, thì $\mathbf{M}(C_a(T)) \le \frac{R}{m + 1} \mathbf{M}(T)$.
:::

::: proof
Ở đây $f$ là hằng, nên $f^*\omega = 0$ với mỗi dạng có bậc $m \ge 1$ và $f_\# T = 0$. Ánh xạ $g$ là ánh xạ đồng nhất. Công thức suy ra từ @eq:curr-homotopy. Trong @eq:curr-homotopy-mass, ta có $|\partial_t h| = |x - a| \le R$ và $\lVert D_x h \rVert = t$, và $\int_0^1 t^m \, dt = \frac{1}{m + 1}$.
:::

Khi $m = 0$, cùng phép tính đó cho $T - T(1) [\![a]\!] = \partial h_\#([\![0, 1]\!] \times T)$. Vậy một $0$-dòng có giá compact là biên của một dòng có giá compact khi và chỉ khi $T(1) = 0$. Nếu bỏ điều kiện thứ hai về giá thì điều này sai: trên $\mathbb{R}$, điểm $[\![0]\!]$ là biên của $[\![(-\infty, 0]]\!]$.

## Ánh xạ Lipschitz

Các cận chỉ chứa đạo hàm bậc nhất của các ánh xạ. Vậy ảnh có nghĩa cho các ánh xạ Lipschitz, nếu biên cũng có khối lượng hữu hạn.

::: proposition prop:curr-lipschitz-image (Ảnh qua các ánh xạ Lipschitz) {lean="none: Mathlib has no currents"}
Cho $T \in \mathcal{D}_m(\mathbb{R}^n)$ có giá compact và $\mathbf{M}(T) + \mathbf{M}(\partial T) < \infty$. Cho $f \colon \operatorname{supp} T \to \mathbb{R}^p$ là Lipschitz với hằng số $L$. Có đúng một dòng $f_\# T$ sao cho $f_{j\#} T \to f_\# T$ với mọi dãy ánh xạ trơn $f_j \colon \mathbb{R}^n \to \mathbb{R}^p$ hội tụ đều tới $f$ trên $\operatorname{supp} T$ và có $\sup_j \sup_{\operatorname{supp} T} \lVert D f_j \rVert < \infty$. Nó thỏa mãn
$$ \partial f_\# T = f_\# \partial T , \qquad \mathbf{M}(f_\# T) \le L^m \, \mathbf{M}(T) , \qquad \operatorname{supp} f_\# T \subset f(\operatorname{supp} T) . $$ {#eq:curr-lipschitz-image}
Nếu $g \colon f(\operatorname{supp} T) \to \mathbb{R}^q$ là Lipschitz, thì $(g \circ f)_\# T = g_\#(f_\# T)$.
:::

::: proof
Các dãy như vậy tồn tại. Mở rộng $f$ lên $\mathbb{R}^n$ với cùng hằng số $L$ (@thm:lipf-kirszbraun). Các hàm được làm trơn $f_j = f * \rho_{1/j}$ hội tụ đều tới $f$ và có hằng số Lipschitz $L$.

Cho $(f_j)$ và $(g_j)$ là hai dãy như trong khẳng định, và cho $L'$ là một cận của mọi đạo hàm. Cho $\delta_{ij}$ là cận trên đúng của $|g_j - f_i|$ trên $\operatorname{supp} T$. Đồng luân affine từ $f_i$ đến $g_j$ và @eq:curr-affine-homotopy, dùng cho $T$ và cho $\partial T$, cho
$$ g_{j\#} T - f_{i\#} T = \partial Q + R , \quad \mathbf{M}(Q) \le \delta_{ij} L'^m \, \mathbf{M}(T) , \quad \mathbf{M}(R) \le \delta_{ij} L'^{m-1} \, \mathbf{M}(\partial T) , $$ {#eq:curr-cauchy}
với $R = 0$ khi $m = 0$. Vậy với mỗi $\omega \in \mathcal{D}^m(\mathbb{R}^p)$, ta có
$$ |g_{j\#} T(\omega) - f_{i\#} T(\omega)| \le \mathbf{M}(Q) \sup \lVert d\omega \rVert + \mathbf{M}(R) \sup \lVert \omega \rVert \to 0 \qquad (i, j \to \infty) . $$
Với $g_j = f_j$, điều này cho thấy $f_{j\#} T(\omega)$ là một dãy Cauchy. Trong trường hợp tổng quát, nó cho thấy mọi dãy có cùng giới hạn $f_\# T(\omega)$. Theo @eq:curr-image-mass cho các hàm được làm trơn, $|f_\# T(\omega)| \le L^m \mathbf{M}(T) \sup \lVert \omega \rVert$. Vậy $f_\# T$ là một dòng với cận đã nêu trong khẳng định. Công thức cho biên vẫn đúng khi qua giới hạn, vì $\partial T$ là một dòng cùng loại. Nếu $\operatorname{supp} \omega$ không gặp tập compact $f(\operatorname{supp} T)$, thì nó không gặp $f_j(\operatorname{supp} T)$ khi $j$ lớn, và $f_\# T(\omega) = 0$.

Với khẳng định cuối, cho $g_i$ là các hàm được làm trơn của một mở rộng của $g$. Với $i$ cố định, các ánh xạ $g_i \circ f_j$ hội tụ tới $g_i \circ f$, với đạo hàm bị chặn. Vậy $g_{i\#}(f_\# T) = \lim_j g_{i\#}(f_{j\#} T) = \lim_j (g_i \circ f_j)_\# T = (g_i \circ f)_\# T$. Vế trái hội tụ tới $g_\#(f_\# T)$ khi $i \to \infty$. Ở vế phải, chọn $j(i)$ đủ lớn để $|g_i \circ f_{j(i)} - g_i \circ f| \le \frac1i$ trên $\operatorname{supp} T$ và $(g_i \circ f_{j(i)})_\# T(\omega)$ cách $(g_i \circ f)_\# T(\omega)$ không quá $\frac1i$. Các ánh xạ $g_i \circ f_{j(i)}$ hội tụ tới $g \circ f$, nên giới hạn là $(g \circ f)_\# T(\omega)$.
:::

Công thức @eq:curr-homotopy và cận @eq:curr-affine-homotopy cũng đúng cho các ánh xạ Lipschitz $f, g$ và các dòng $T$ như vậy, nhờ cùng phép qua giới hạn đó. Nói riêng, $f_\# T$ chỉ phụ thuộc vào $f$ trên $\operatorname{supp} T$. Điều kiện $\mathbf{M}(\partial T) < \infty$ là cần thiết. Với $T(\omega) = \omega_1(0)$ trên $\mathbb{R}^2$, ảnh phải là vectơ $\partial_1 f(0)$ tại $f(0)$, và một ánh xạ Lipschitz không nhất thiết có đạo hàm này.

::: check chk:curr-pushforward
1. Cho $f(x, y) = (x, 0)$, và cho $S$ là đường tròn đơn vị. Tính $f_\#[\![S]\!]$ theo hai cách: từ nửa đường tròn trên và nửa đường tròn dưới, và từ biên của $f_\#[\![D]\!]$.
2. Trong @ex:curr-moving-segment, những dấu nào thay đổi nếu đoạn thẳng chạy từ $e_1$ đến $0$?
3. Cận của nón trong @cor:curr-cone có là một đẳng thức với một đường tròn và tâm của nó không? Còn với một hình vuông và tâm của nó thì sao?
:::
